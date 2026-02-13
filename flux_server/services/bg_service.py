# services/bg_service.py
import torch
import numpy as np
from PIL import Image
from rembg import new_session, remove

print("✂️ [초기화] IS-Net (누끼 모델) 로딩 중...")
# 세션은 전역 변수로 한 번만 로딩 (메모리 절약)
rmbg_session = new_session(model_name="isnet-general-use")

def remove_background(pil_image: Image.Image) -> Image.Image:
    """
    이미지의 배경을 제거합니다 (IS-Net).
    """
    try:
        # alpha_matting: 머리카락 등 미세한 경계선 처리
        return remove(
            pil_image, 
            session=rmbg_session, 
            alpha_matting=True, 
            alpha_matting_foreground_threshold=240
        )
    except Exception as e:
        print(f"💥 [누끼 에러] {e} -> 기본 모드로 재시도")
        # 실패 시 옵션 끄고 재시도
        return remove(pil_image, session=rmbg_session)