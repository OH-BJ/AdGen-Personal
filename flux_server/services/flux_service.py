import sys
import os
import torch
import numpy as np
from pathlib import Path
from PIL import Image
from einops import rearrange
import huggingface_hub

# ============================================================================
# [0] 경로 및 환경 설정 (중요!)
# ============================================================================
# 현재 파일(services/flux_service.py) 기준 2단계 상위 폴더(flux_server)를 찾음
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
SRC_DIR = PROJECT_ROOT / "src"

# src 폴더가 sys.path에 없으면 추가 (flux2 모듈 import를 위해)
if str(SRC_DIR) not in sys.path:
    sys.path.append(str(SRC_DIR))

# 모델 경로 설정 (환경변수 또는 기본값)
MODELS_DIR = PROJECT_ROOT / "models"
MODEL_NAME = "flux.2-klein-4b"
DEVICE = "cuda"

os.environ["FLUX_MODEL_PATH"] = os.environ.get("FLUX_MODEL_PATH", str(MODELS_DIR / "flux-2-klein-4b.safetensors"))
os.environ["AE_MODEL_PATH"] = os.environ.get("AE_MODEL_PATH", str(MODELS_DIR / "ae.safetensors"))
DEFAULT_TE_PATH = str(MODELS_DIR / "hub/models--Qwen--Qwen3-4B-FP8/snapshots/96b30dc13593a244a5e59e84687309f53c375cfa")
os.environ["TE_MODEL_PATH"] = os.environ.get("TE_MODEL_PATH", DEFAULT_TE_PATH)

# ============================================================================
# [1] Monkey Patch (로컬 모델 로딩용)
# ============================================================================
def local_download_patch(repo_id, filename, **kwargs):
    """HuggingFace가 아닌 로컬 경로에서 모델을 찾도록 속이는 함수"""
    if "flux-2-klein" in filename or filename.endswith(".safetensors"):
        if filename == "ae.safetensors":
            return os.environ.get("AE_MODEL_PATH")
        elif "flux" in filename or "klein" in filename:
            return os.environ.get("FLUX_MODEL_PATH")
    return filename

huggingface_hub.hf_hub_download = local_download_patch

# ============================================================================
# [2] Flux 모듈 Import
# ============================================================================
from flux2.util import load_ae, load_flow_model, load_text_encoder
from flux2.sampling import get_schedule, denoise, scatter_ids, batched_prc_txt, batched_prc_img, encode_image_refs

# ============================================================================
# [3] Flux 엔진 클래스 (핵심 로직)
# ============================================================================
class AEWrapper:
    def __init__(self, ae): self.ae = ae
    def encode(self, x): return self.ae.encode(x.to(dtype=torch.bfloat16))
    def __getattr__(self, name): return getattr(self.ae, name)

class FluxEngine:
    def __init__(self):
        print(f"🚀 [FluxEngine] 모델 로딩 시작... (DEVICE={DEVICE})")
        self.device = DEVICE
        
        # 1. Flow Model
        self.model = load_flow_model(MODEL_NAME, device=self.device).to(dtype=torch.bfloat16).eval()
        
        # 2. AutoEncoder (VAE)
        self.ae = load_ae(MODEL_NAME, device=self.device).to(dtype=torch.bfloat16).eval()
        
        # 3. Text Encoder
        te_path = os.environ.get("TE_MODEL_PATH")
        try:
            self.text_encoder = load_text_encoder(te_path, device=self.device)
        except:
            print("⚠️ 지정된 경로에서 텍스트 인코더를 못 찾아 기본값으로 로드합니다.")
            self.text_encoder = load_text_encoder(MODEL_NAME, device=self.device)
            
        print("✅ [FluxEngine] 모든 모델 로딩 완료!")

    def preprocess_image(self, pil_img, width, height):
        """PIL 이미지를 Flux 입력 텐서로 변환"""
        img = pil_img.convert("RGB").resize((width, height), Image.LANCZOS)
        img = torch.from_numpy(np.array(img)).to(device=self.device)
        img = (img.to(torch.float32) / 127.5 - 1.0).to(dtype=torch.bfloat16)
        img = rearrange(img, "h w c -> 1 c h w")
        return img

    def _run_diffusion(self, prompt, width, height, num_steps, seed, guidance, init_images, strength):
        """내부용: 실제 확산(Diffusion) 루프를 돌리는 핵심 함수"""
        if seed is None: seed = 42
        generator = torch.Generator(device=self.device).manual_seed(int(seed))

        with torch.no_grad():
            # 텍스트 인코딩
            print(f"🎨 [Flux] 생성 시작: '{prompt[:30]}...' (Ref Imgs: {len(init_images)})")
            txt = self.text_encoder([prompt]).to(self.device)
            txt, txt_ids = batched_prc_txt(txt)

            # 노이즈 생성
            packed_height = height // 16
            packed_width = width // 16
            noise = torch.randn((1, 128, packed_height, packed_width), generator=generator, dtype=torch.bfloat16, device=self.device)
            
            img_cond_seq = None
            img_cond_seq_ids = None
            
            # 초기 이미지(I2I) 또는 레퍼런스 처리
            if len(init_images) > 0:
                # 다중 참조 인코딩 (Step 4용)
                img_cond_seq, img_cond_seq_ids = encode_image_refs(AEWrapper(self.ae), init_images)
                
                # I2I 베이스 설정 (첫 번째 이미지 기준)
                t_start = strength
                base_img = self.preprocess_image(init_images[0], width, height).to(dtype=torch.bfloat16)
                z = self.ae.encode(base_img)
                
                x = t_start * noise + (1.0 - t_start) * z
                x, x_ids = batched_prc_img(x)
                
                # 스케줄링 (strength만큼만 노이즈 제거)
                full_timesteps = get_schedule(num_steps, x.shape[1])
                start_idx = int((1.0 - strength) * num_steps)
                timesteps = full_timesteps[start_idx:]
            else:
                # T2I (순수 생성)
                x, x_ids = batched_prc_img(noise)
                timesteps = get_schedule(num_steps, x.shape[1])

            # Denoising Loop
            x = denoise(
                self.model, x, x_ids, txt, txt_ids, 
                timesteps=timesteps, guidance=guidance, 
                img_cond_seq=img_cond_seq, img_cond_seq_ids=img_cond_seq_ids
            )
            
            # 디코딩 (Latent -> Image)
            x = torch.cat(scatter_ids(x, x_ids)).squeeze(2)
            x = self.ae.decode(x)
            x = x.float().clamp(-1, 1)
            x = rearrange(x[0], "c h w -> h w c")
            return Image.fromarray((127.5 * (x + 1.0)).cpu().byte().numpy())

    # --- 공개 메서드 (Router가 호출할 함수들) ---

    def generate_t2i(self, prompt, width=1024, height=1024, num_steps=4, seed=42):
        """텍스트 -> 이미지 생성"""
        return self._run_diffusion(prompt, width, height, num_steps, seed, 1.0, [], 1.0)

    def generate_i2i(self, prompt, init_image, strength=0.6, num_steps=4, seed=42):
        """이미지 -> 이미지 변환 (업스케일, 리터칭)"""
        w, h = init_image.size
        # 크기 보정 (16배수)
        w, h = (w // 16) * 16, (h // 16) * 16
        return self._run_diffusion(prompt, w, h, num_steps, seed, 1.0, [init_image], strength)

    def generate_composite(self, prompt, background, foreground, strength=1.0, num_steps=4, seed=42):
        """멀티 레퍼런스 합성 (배경 + 전경 참조)"""
        w, h = background.size
        w, h = (w // 16) * 16, (h // 16) * 16
        # init_images 리스트에 [배경, 전경] 순서로 전달
        return self._run_diffusion(prompt, w, h, num_steps, seed, 1.0, [background, foreground], strength)

# 전역 인스턴스 생성 (import 할 때 자동으로 로딩됨)
# 주의: 서버 실행 시 시간이 좀 걸립니다.
engine = FluxEngine()