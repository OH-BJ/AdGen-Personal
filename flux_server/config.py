import os
from pathlib import Path
from dotenv import load_dotenv

# .env 파일 로드 (환경변수 덮어쓰기)
load_dotenv()

class Config:
    # ==========================================
    # 1. 시스템 설정
    # ==========================================
    PROJECT_ROOT = Path(__file__).resolve().parent
    MODELS_DIR = PROJECT_ROOT / "models"
    DEVICE = "cuda"

    # ==========================================
    # 2. 모델 경로 설정 (.env 우선, 없으면 기본값)
    # ==========================================
    FLUX_PATH = os.getenv("FLUX_MODEL_PATH", str(MODELS_DIR / "flux-2-klein-4b.safetensors"))
    AE_PATH = os.getenv("AE_MODEL_PATH", str(MODELS_DIR / "ae.safetensors"))
    # 텍스트 인코더 기본값은 좀 길어서 변수로 처리
    _DEFAULT_TE = str(MODELS_DIR / "hub/models--Qwen--Qwen3-4B-FP8/snapshots/96b30dc13593a244a5e59e84687309f53c375cfa")
    TE_PATH = os.getenv("TE_MODEL_PATH", _DEFAULT_TE)

    # ==========================================
    # 3. 비밀 키
    # ==========================================
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

    # ==========================================
    # 4. 하이퍼파라미터 (여기를 수정하면 됩니다!)
    # ==========================================
    # [생성 품질 관련]
    DEFAULT_STEPS = 4           # 준영님 요청: 기본 스텝 수
    DEFAULT_STRENGTH = 1.0      # 준영님 요청: 기본 강도 (I2I/합성 시)
    DEFAULT_GUIDANCE = 3.5      # Flux 권장 가이던스 스케일
    
    # [이미지 크기 관련]
    SIZE_16_9 = (1360, 768)
    SIZE_9_16 = (768, 1360)
    SIZE_4_5 = (832, 1024)   
    SIZE_1_1 = (1024, 1024)

    # [누끼 관련]
    RMBG_MODEL = "isnet-general-use"