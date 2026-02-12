import os
import io
import sys
import torch
import uvicorn
import numpy as np
from pathlib import Path
from fastapi import FastAPI, Form, Response, UploadFile, File
from PIL import Image
from einops import rearrange
import huggingface_hub

# ============================================================================
# [NEW] 라이브러리 추가
# ============================================================================
import base64 
from openai import OpenAI 
from rembg import new_session, remove # rembg 다시 사용 (하지만 고성능 세션으로!)
from utils import get_object_prompt, get_random_bg_prompt, get_text_style_prompt, get_text_refine_prompt

# ============================================================================
# [UPDATED] 누끼 따기 엔진 (IS-Net General Use)
# ============================================================================
# transformers 충돌을 피하기 위해 ONNX 기반의 rembg 고성능 모델을 사용합니다.
# 처음 실행 시 모델 파일(~170MB)을 자동으로 다운로드합니다.
print(f"✂️ [초기화] 고성능 누끼 모델(IS-Net) 준비 중...")
# 'isnet-general-use': 텍스트 구멍, 머리카락 등 디테일에 강한 SOTA 모델
rmbg_session = new_session(model_name="isnet-general-use") 

def remove_background_sota(pil_image):
    """
    rembg의 IS-Net 모델을 사용하여 배경을 제거합니다.
    Flux 라이브러리와 충돌 없이 고품질 누끼를 따줍니다.
    """
    try:
        # alpha_matting=True: 반투명/털 같은 경계선을 부드럽게 처리
        return remove(pil_image, session=rmbg_session, alpha_matting=True, alpha_matting_foreground_threshold=240)
    except Exception as e:
        print(f"💥 누끼 에러: {e}")
        return remove(pil_image, session=rmbg_session) # 에러나면 기본 옵션으로 재시도

# ============================================================================
# [0. 자동 설정 구간]
# ============================================================================
BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

MODELS_DIR = BASE_DIR / "models"
os.environ["FLUX_MODEL_PATH"] = os.environ.get("FLUX_MODEL_PATH", str(MODELS_DIR / "flux-2-klein-4b.safetensors"))
os.environ["AE_MODEL_PATH"] = os.environ.get("AE_MODEL_PATH", str(MODELS_DIR / "ae.safetensors"))
DEFAULT_TE_PATH = str(MODELS_DIR / "hub/models--Qwen--Qwen3-4B-FP8/snapshots/96b30dc13593a244a5e59e84687309f53c375cfa")
os.environ["TE_MODEL_PATH"] = os.environ.get("TE_MODEL_PATH", DEFAULT_TE_PATH)

print(f"✅ [설정] 모델 기본 경로: {MODELS_DIR}")

# ============================================================================
# [1. Flux 모듈 가져오기]
# ============================================================================
from flux2.util import load_ae, load_flow_model, load_text_encoder
from flux2.sampling import get_schedule, denoise, scatter_ids, batched_prc_txt, batched_prc_img, encode_image_refs

# ============================================================================
# [2. Monkey Patch]
# ============================================================================
def local_download_patch(repo_id, filename, **kwargs):
    if "flux-2-klein" in filename or filename.endswith(".safetensors"):
        if filename == "ae.safetensors":
            return os.environ.get("AE_MODEL_PATH")
        elif "flux" in filename or "klein" in filename:
            return os.environ.get("FLUX_MODEL_PATH")
    return filename

huggingface_hub.hf_hub_download = local_download_patch

# ============================================================================
# [3. 서버 및 모델 로딩]
# ============================================================================
MODEL_NAME = "flux.2-klein-4b"
DEVICE = "cuda"

app = FastAPI()
MODELS = {}

class AEWrapper:
    def __init__(self, ae): self.ae = ae
    def encode(self, x): return self.ae.encode(x.to(dtype=torch.bfloat16))
    def __getattr__(self, name): return getattr(self.ae, name)

def load_models_intercept():
    if "model" in MODELS: return
    print(f"🚀 [API 서버] 모델 로딩 시작...")
    
    flow_model = load_flow_model(MODEL_NAME, device=DEVICE)
    MODELS["model"] = flow_model.to(dtype=torch.bfloat16).eval()
    
    ae = load_ae(MODEL_NAME, device=DEVICE)
    MODELS["ae"] = ae.to(dtype=torch.bfloat16).eval()
    
    te_path = os.environ.get("TE_MODEL_PATH")
    try:
        text_encoder = load_text_encoder(te_path, device=DEVICE)
    except:
        text_encoder = load_text_encoder(MODEL_NAME, device=DEVICE)
    MODELS["text_encoder"] = text_encoder
    print("✅ Flux 모델 로딩 완료!")

@app.on_event("startup")
async def startup_event():
    load_models_intercept()

# ============================================================================
# [4. Flux 생성 함수 (만능형)]
# ============================================================================
def preprocess_image(pil_img, width, height):
    img = pil_img.convert("RGB").resize((width, height), Image.LANCZOS)
    img = torch.from_numpy(np.array(img)).to(device=DEVICE)
    img = (img.to(torch.float32) / 127.5 - 1.0).to(dtype=torch.bfloat16)
    img = rearrange(img, "h w c -> 1 c h w")
    return img

def generate_image_internal(prompt, width=1360, height=768, num_steps=4, seed=42, guidance=1.0, init_image=None, init_images=None, strength=1.0):
    model = MODELS["model"]
    ae = MODELS["ae"]
    text_encoder = MODELS["text_encoder"]
    
    if seed is None: seed = 42
    generator = torch.Generator(device=DEVICE).manual_seed(int(seed))

    # [호환성 처리]
    if init_images is None: init_images = []
    if init_image is not None: init_images.insert(0, init_image)

    with torch.no_grad():
        print(f"🎨 생성 시작: '{prompt}' (Input Images: {len(init_images)})")
        if hasattr(text_encoder, "encode"): txt = text_encoder([prompt]).to(DEVICE)
        else: txt = text_encoder([prompt]).to(DEVICE)
        txt, txt_ids = batched_prc_txt(txt)

        packed_height = height // 16; packed_width = width // 16
        noise = torch.randn((1, 128, packed_height, packed_width), generator=generator, dtype=torch.bfloat16, device=DEVICE)
        
        img_cond_seq = None; img_cond_seq_ids = None
        
        if len(init_images) > 0:
            ae_model = MODELS["ae"].to(dtype=torch.bfloat16)
            # 다중 참조 인코딩
            img_cond_seq, img_cond_seq_ids = encode_image_refs(AEWrapper(ae_model), init_images)
            
            # I2I 베이스 설정 (첫 번째 이미지 기준)
            t_start = strength
            base_img = preprocess_image(init_images[0], width, height).to(dtype=torch.bfloat16)
            z = ae_model.encode(base_img)
            
            x = t_start * noise + (1.0 - t_start) * z
            x, x_ids = batched_prc_img(x)
            
            full_timesteps = get_schedule(num_steps, x.shape[1])
            start_idx = int((1.0 - strength) * num_steps)
            timesteps = full_timesteps[start_idx:]
        else:
            x, x_ids = batched_prc_img(noise)
            timesteps = get_schedule(num_steps, x.shape[1])

        x = denoise(model, x, x_ids, txt, txt_ids, timesteps=timesteps, guidance=guidance, img_cond_seq=img_cond_seq, img_cond_seq_ids=img_cond_seq_ids)
        x = torch.cat(scatter_ids(x, x_ids)).squeeze(2)
        x = ae.decode(x)
        x = x.float().clamp(-1, 1)
        x = rearrange(x[0], "c h w -> h w c")
        img = Image.fromarray((127.5 * (x + 1.0)).cpu().byte().numpy())
        return img

# ============================================================================
# [엔드포인트] Easy Mode
# ============================================================================

# OpenAI API Key
OPENAI_API_KEY = "sk-proj-..." # 👈 준영님의 키가 여기에 이미 들어가 있다고 가정합니다! (코드에 직접 넣으신 것 유지)
client = OpenAI(api_key=OPENAI_API_KEY)

# Step 1: 객체 생성
@app.post("/easy/step1_generate_object")
async def easy_step1(mode: str = Form(...), category: str = Form(None), image: UploadFile = File(None), seed: int = Form(42)):
    try:
        if mode == 't2i':
            prompt = get_object_prompt(category)
            print(f"🎲 [Step 1] T2I 생성: {category}")
            gen_img = generate_image_internal(prompt, width=1024, height=1024, num_steps=4, seed=seed)
            no_bg_img = remove_background_sota(gen_img)
        else:
            print(f"🎲 [Step 1] I2I 업스케일")
            contents = await image.read()
            pil_image = Image.open(io.BytesIO(contents)).convert("RGB")
            upscaled = generate_image_internal("high quality upscale", init_image=pil_image, strength=1.0, width=1024, height=1024, seed=seed)
            no_bg_img = remove_background_sota(upscaled)

        out = io.BytesIO()
        no_bg_img.save(out, format='PNG')
        return Response(content=out.getvalue(), media_type="image/png")
    except Exception as e:
        print(f"Error Step1: {e}")
        return Response(content=f"Error: {e}", status_code=500)

# Step 2: 배경 합성 (가챠)
@app.post("/easy/step2_gacha_background")
async def easy_step2(object_image: UploadFile = File(...), ratio: str = Form(...), seed: int = Form(42)):
    try:
        width, height = (1360, 768) if ratio == "16:9" else (768, 1360) if ratio == "9:16" else (1024, 1024)
        bg_prompt = get_random_bg_prompt()
        print(f"🎰 [Step 2] 가챠 배경: {bg_prompt}")
        
        contents = await object_image.read()
        pil_obj = Image.open(io.BytesIO(contents)).convert("RGBA")
        
        # 캔버스 합성
        bg = Image.new("RGB", (width, height), (255, 255, 255))
        target_size = int(min(width, height) * 0.75)
        # 비율 계산
        ar = pil_obj.width / pil_obj.height
        nw, nh = (target_size, int(target_size/ar)) if ar > 1 else (int(target_size*ar), target_size)
        
        resized = pil_obj.resize((nw, nh), Image.LANCZOS)
        bg.paste(resized, ((width-nw)//2, (height-nh)//2), mask=resized)
        
        # Flux 생성
        final = generate_image_internal(f"product photography, {bg_prompt}, high quality", init_image=bg, strength=1.0, width=width, height=height, seed=seed)
        
        out = io.BytesIO()
        final.save(out, format='PNG')
        return Response(content=out.getvalue(), media_type="image/png")
    except Exception as e:
        print(f"Error Step2: {e}")
        return Response(content=f"Error: {e}", status_code=500)

# Step 3: 텍스트 스티커 (GPT -> Flux -> Rembg[IS-Net])
@app.post("/easy/step3_text_sticker")
async def easy_step3(text_content: str = Form(...), text_style: str = Form("기본 (Basic)"), seed: int = Form(42)):
    try:
        # GPT 호출
        style_prompt = get_text_style_prompt(text_style)
        
        # GPT Prompt: Green Screen 말고 White Screen이 사실 가장 안전합니다 (빛 반사 문제 없음)
        # 하지만 사용자가 Green을 원하면 Green으로 유지 가능. 여기선 안전하게 White로 둡니다.
        gpt_prompt = (
            f"A typography design of the word '{text_content}'. "
            f"{style_prompt}. "
            "Isolated on a pure solid white background. "
            "High quality, vector illustration style, no shadow, high contrast, clean edges."
        )
        print(f"✍️ [Step 3] GPT 생성 요청: {text_content}")
        
        # OpenAI 호출 로직 (간소화)
        res = client.images.generate(model="gpt-image-1-mini", prompt=gpt_prompt, size="1024x1024", quality="high", n=1)
        item = res.data[0]
        
        if hasattr(item, 'b64_json') and item.b64_json:
            gpt_img = Image.open(io.BytesIO(base64.b64decode(item.b64_json)))
        elif hasattr(item, 'url') and item.url:
            import requests
            gpt_img = Image.open(io.BytesIO(requests.get(item.url).content))
        else:
            return Response("GPT Error", status_code=500)

        # Flux Refine
        print(f"✨ [Step 3] Flux 리터칭...")
        refine_prompt = get_text_refine_prompt(text_style)
        refined = generate_image_internal(prompt=refine_prompt, init_image=gpt_img, strength=0.40, width=1024, height=1024, seed=seed, num_steps=4)
        
        # Rembg (IS-Net)
        print(f"✂️ [Step 3] 배경 제거 (IS-Net)...")
        final = remove_background_sota(refined)
        
        out = io.BytesIO()
        final.save(out, format='PNG')
        return Response(content=out.getvalue(), media_type="image/png")
    except Exception as e:
        print(f"Error Step3: {e}")
        return Response(content=f"Error: {e}", status_code=500)

# Step 4: 멀티 레퍼런스 합성
@app.post("/easy/step4_composite")
async def easy_step4(background_image: UploadFile = File(...), sticker_image: UploadFile = File(...), seed: int = Form(42)):
    try:
        bg = Image.open(io.BytesIO(await background_image.read())).convert("RGB")
        stk = Image.open(io.BytesIO(await sticker_image.read())).convert("RGB")
        
        print(f"🧪 [Step 4] Flux Multi-Reference 합성...")
        prompt = (
            "A high-quality advertisement composite. "
            "1. The background and main food object are from the first image. "
            "2. The text overlay is from the second image. "
            "Action: Place the text from the second image naturally into the scene of the first image. "
            "Condition: Do not cover the main food object. If the text overlaps, move it to an empty space (top or bottom). "
            "Style: Cinematic lighting, seamless blending, photorealistic, 4k."
        )
        
        final = generate_image_internal(prompt=prompt, init_images=[bg, stk], strength=1.0, width=bg.width, height=bg.height, seed=seed, num_steps=4)
        
        out = io.BytesIO()
        final.save(out, format='PNG')
        return Response(content=out.getvalue(), media_type="image/png")
    except Exception as e:
        print(f"Error Step4: {e}")
        return Response(content=f"Error: {e}", status_code=500)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)