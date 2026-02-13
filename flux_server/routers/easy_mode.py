# routers/easy_mode.py
import io
import random
from typing import Optional
from fastapi import APIRouter, Form, UploadFile, File, Response
from PIL import Image

# 🛠️ 로거 & 설정 가져오기
from services.logger import log 
from config import Config

# 주방 도구들
from services.flux_service import engine
from services.bg_service import remove_background
from services.image_utils import image_to_bytes, merge_images_canvas

# ✅ [수정 완료] flux_server 제거 & utils -> prompt 변경
from services.prompt import get_object_prompt, get_random_bg_prompt

router = APIRouter(prefix="/easy", tags=["Easy Mode"])

@router.post("/generate")
async def easy_mode_combined(
    mode: str = Form(...),          
    category: str = Form(None),     
    image: UploadFile = File(None), 
    ratio: str = Form("1:1"),
    seed: Optional[int] = Form(None)
):
    try:
        # ✅ 시드 처리 로직
        # 값이 없거나(None), 0이거나(Swagger 기본값), 음수면 -> 랜덤으로!
        if seed is None or seed <= 0:
            seed = random.randint(0, 2**32 - 1)
        
        log.info(f"🚀 [Easy Mode] 통합 생성 요청 시작 (Mode: {mode}, Seed: {seed})")

        # ---------------------------------------------------------
        # Phase 1: 객체 확보
        # ---------------------------------------------------------
        object_img = None
        
        if mode == 't2i':
            prompt = get_object_prompt(category)
            log.info(f"  ↳ 1단계: 객체 생성 ({category})")
            
            # ✅ Config.DEFAULT_STEPS 적용
            generated = engine.generate_t2i(
                prompt, 
                width=1024, 
                height=1024, 
                num_steps=Config.DEFAULT_STEPS, 
                seed=seed
            )
            object_img = remove_background(generated)
            
        elif mode == 'i2i':
            if image is None:
                raise ValueError("i2i 모드인데 이미지가 없습니다!")
                
            log.info(f"  ↳ 1단계: 이미지 업스케일")
            contents = await image.read()
            origin_pil = Image.open(io.BytesIO(contents)).convert("RGB")
            
            # ✅ Config.DEFAULT_STRENGTH (0.6) 적용 -> 살살 보정
            upscaled = engine.generate_i2i(
                "high quality upscale", 
                init_image=origin_pil, 
                strength=Config.DEFAULT_STRENGTH, 
                seed=seed
            )
            object_img = remove_background(upscaled)
            
        else:
            raise ValueError(f"지원하지 않는 모드입니다: {mode}")

        # ---------------------------------------------------------
        # Phase 2: 배경 합성
        # ---------------------------------------------------------
        log.info(f"  ↳ 2단계: 배경 합성")
        
        bg_prompt = get_random_bg_prompt()
        bg_dummy = Image.new("RGB", (1024, 1024), (255, 255, 255))
        merged_canvas = merge_images_canvas(bg_dummy, object_img, ratio)
        
        if ratio == "16:9": w, h = 1360, 768
        elif ratio == "9:16": w, h = 768, 1360
        else: w, h = 1024, 1024
        
        final_prompt = f"product photography, {bg_prompt}, high quality, cinematic lighting"
        
        # ✅ Config.DEFAULT_STRENGTH (0.95) 적용 -> 배경을 확실하게 그림
        final_img = engine.generate_i2i(
            prompt=final_prompt, 
            init_image=merged_canvas, 
            strength=Config.DEFAULT_STRENGTH, 
            num_steps=Config.DEFAULT_STEPS, 
            seed=seed 
        )

        log.info("✅ [Easy Mode] 최종 완료!")
        return Response(content=image_to_bytes(final_img), media_type="image/png")

    except Exception as e:
        log.error(f"💥 통합 생성 중 에러 발생: {e}")
        import traceback
        traceback.print_exc()
        return Response(content=f"Error: {e}", status_code=500)