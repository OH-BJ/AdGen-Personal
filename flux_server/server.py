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
# [0. 자동 설정 구간] - 팀원들이 환경변수 설정 안 해도 되게 만드는 마법
# ============================================================================

# 1. 현재 이 파일(server.py)의 위치를 기준으로 잡습니다.
BASE_DIR = Path(__file__).resolve().parent

# 2. 'src' 폴더를 파이썬 라이브러리 경로에 자동 추가 (PYTHONPATH 대체)
SRC_DIR = BASE_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

# 3. 모델 경로 자동 설정 (심볼릭 링크된 'models' 폴더를 자동으로 찾음)
MODELS_DIR = BASE_DIR / "models"

# 4. 환경변수 강제 주입
os.environ["FLUX_MODEL_PATH"] = os.environ.get("FLUX_MODEL_PATH", str(MODELS_DIR / "flux-2-klein-4b.safetensors"))
os.environ["AE_MODEL_PATH"] = os.environ.get("AE_MODEL_PATH", str(MODELS_DIR / "ae.safetensors"))

DEFAULT_TE_PATH = str(MODELS_DIR / "hub/models--Qwen--Qwen3-4B-FP8/snapshots/96b30dc13593a244a5e59e84687309f53c375cfa")
os.environ["TE_MODEL_PATH"] = os.environ.get("TE_MODEL_PATH", DEFAULT_TE_PATH)

print(f"✅ [설정] 모델 기본 경로: {MODELS_DIR}")

# ============================================================================
# [1. 핵심 모듈 가져오기]
# ============================================================================
from flux2.util import load_ae, load_flow_model, load_text_encoder
from flux2.sampling import get_schedule, denoise, scatter_ids, batched_prc_txt, batched_prc_img, encode_image_refs

# ============================================================================
# [2. 가로채기(Monkey Patch) 설정]
# ============================================================================
def local_download_patch(repo_id, filename, **kwargs):
    if "flux-2-klein" in filename or filename.endswith(".safetensors"):
        if filename == "ae.safetensors":
            print(f"🔄 [Patch] AE 모델 요청 -> 로컬 연결")
            return os.environ.get("AE_MODEL_PATH")
        elif "flux" in filename or "klein" in filename:
            print(f"🔄 [Patch] Flux 모델 요청 -> 로컬 연결")
            return os.environ.get("FLUX_MODEL_PATH")
    return filename

huggingface_hub.hf_hub_download = local_download_patch

# ============================================================================
# [3. 서버 및 모델 로딩 로직]
# ============================================================================
MODEL_NAME = "flux.2-klein-4b"
DEVICE = "cuda"

app = FastAPI()
MODELS = {}

class AEWrapper:
    def __init__(self, ae):
        self.ae = ae
    def encode(self, x):
        return self.ae.encode(x.to(dtype=torch.bfloat16))
    def __getattr__(self, name):
        return getattr(self.ae, name)

def load_models_intercept():
    if "model" in MODELS: return
    print(f"🚀 [API 서버] 모델 로딩 시작... (Local Intercept Mode)")

    print(f"📂 Flux 모델 로드 중...")
    flow_model = load_flow_model(MODEL_NAME, device=DEVICE)
    MODELS["model"] = flow_model.to(dtype=torch.bfloat16).eval()
    
    print(f"📂 VAE 모델 로드 중...")
    ae = load_ae(MODEL_NAME, device=DEVICE)
    MODELS["ae"] = ae.to(dtype=torch.bfloat16).eval()
    
    te_path = os.environ.get("TE_MODEL_PATH")
    print(f"📂 Text Encoder 로드 중: {te_path}")
    try:
        text_encoder = load_text_encoder(te_path, device=DEVICE)
    except:
        print("⚠️ 경로 로드 실패, 기본 이름으로 재시도 (HF_HOME 확인 필요)")
        text_encoder = load_text_encoder(MODEL_NAME, device=DEVICE)
        
    MODELS["text_encoder"] = text_encoder
    print("✅ 모든 모델 로딩 완료!")

@app.on_event("startup")
async def startup_event():
    load_models_intercept()
    print("✨ [API 서버] 준비 완료! (T2I / I2I 지원)")

# ============================================================================
# [4. 이미지 생성 로직]
# ============================================================================
def preprocess_image(pil_img, width, height):
    img = pil_img.convert("RGB").resize((width, height), Image.LANCZOS)
    img = torch.from_numpy(np.array(img)).to(device=DEVICE)
    img = (img.to(torch.float32) / 127.5 - 1.0).to(dtype=torch.bfloat16)
    img = rearrange(img, "h w c -> 1 c h w")
    return img

def generate_image_internal(prompt, width=1360, height=768, num_steps=4, seed=42, guidance=1.0, init_image=None, strength=0.8):
    model = MODELS["model"]
    ae = MODELS["ae"]
    text_encoder = MODELS["text_encoder"]
    
    if seed is None: seed = 42
    generator = torch.Generator(device=DEVICE).manual_seed(int(seed))

    with torch.no_grad():
        print(f"🎨 생성 시작: '{prompt}' (Mode: {'I2I' if init_image else 'T2I'})")
        if hasattr(text_encoder, "encode"): txt = text_encoder([prompt]).to(DEVICE)
        else: txt = text_encoder([prompt]).to(DEVICE)
        txt, txt_ids = batched_prc_txt(txt)

        packed_height = height // 16; packed_width = width // 16
        noise = torch.randn((1, 128, packed_height, packed_width), generator=generator, dtype=torch.bfloat16, device=DEVICE)
        img_cond_seq = None; img_cond_seq_ids = None
        
        if init_image:
            ae_model = MODELS["ae"].to(dtype=torch.bfloat16)
            input_tensor = preprocess_image(init_image, width, height).to(dtype=torch.bfloat16)
            z = ae_model.encode(input_tensor)
            img_cond_seq, img_cond_seq_ids = encode_image_refs(AEWrapper(ae_model), [init_image])
            t_start = strength
            x = t_start * noise + (1.0 - t_start) * z
            x, x_ids = batched_prc_img(x)
            full_timesteps = get_schedule(num_steps, x.shape[1])
            start_idx = int((1.0 - strength) * num_steps)
            timesteps = full_timesteps[start_idx:]
        else:
            x = noise
            x, x_ids = batched_prc_img(x)
            timesteps = get_schedule(num_steps, x.shape[1])

        x = denoise(model, x, x_ids, txt, txt_ids, timesteps=timesteps, guidance=guidance, img_cond_seq=img_cond_seq, img_cond_seq_ids=img_cond_seq_ids)
        x = torch.cat(scatter_ids(x, x_ids)).squeeze(2)
        x = ae.decode(x)
        x = x.float().clamp(-1, 1)
        x = rearrange(x[0], "c h w -> h w c")
        img = Image.fromarray((127.5 * (x + 1.0)).cpu().byte().numpy())
        return img

@app.post("/generate/t2i")
async def t2i_endpoint(prompt: str = Form(...), seed: int = Form(42), width: int = Form(1360), height: int = Form(768)):
    try:
        img = generate_image_internal(prompt, width, height, num_steps=4, seed=seed)
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        return Response(content=img_byte_arr.getvalue(), media_type="image/png")
    except Exception as e:
        print(f"💥 T2I 에러: {e}")
        return Response(content=f"Error: {str(e)}", status_code=500)

@app.post("/generate/i2i")
async def i2i_endpoint(prompt: str = Form(...), image: UploadFile = File(...), strength: float = Form(0.80), seed: int = Form(42), width: int = Form(1360), height: int = Form(768)):
    try:
        contents = await image.read()
        pil_image = Image.open(io.BytesIO(contents)).convert("RGB")
        img = generate_image_internal(prompt, width, height, num_steps=4, seed=seed, init_image=pil_image, strength=strength)
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        return Response(content=img_byte_arr.getvalue(), media_type="image/png")
    except Exception as e:
        print(f"💥 I2I 에러: {e}")
        return Response(content=f"Error: {str(e)}", status_code=500)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)