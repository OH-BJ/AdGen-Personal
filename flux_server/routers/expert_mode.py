# routers/expert_mode.py
import io
import random
from typing import Optional
from fastapi import APIRouter, Form, UploadFile, File, Response
from PIL import Image

from services.logger import log 
from config import Config
from services.flux_service import engine
from services.bg_service import remove_background

# ✨ 비즈니스 로직(모듈) 수입
from services.image_utils import image_to_bytes, place_object_on_canvas, get_canvas_size
from services.prompt import get_object_prompt, get_random_bg_prompt
from services.vision_prompt import enhance_prompt_with_vision

router = APIRouter(prefix="/expert", tags=["Expert Mode"])

@router.post("/generate")
async def expert_mode_combined(
    mode: str = Form(...),          
    category: str = Form(None),     
    image: UploadFile = File(None), 
    ratio: str = Form("1:1"),
    seed: Optional[int] = Form(None),
    user_prompt: str = Form(...),
    position: str = Form("center"),
    object_size: str = Form("default") 
):
    try:
        if seed is None or seed <= 0:
            seed = random.randint(0, 2**32 - 1)
        
        log.info(f"🚀 [Expert Mode] 시작 (Mode: {mode}, Ratio: {ratio}, Seed: {seed})")

        # ---------------------------------------------------------
        # 1. 객체 확보 (누끼)
        # ---------------------------------------------------------
        object_img = None
        if mode == 't2i':
            prompt = get_object_prompt(category)
            generated = engine.generate_t2i(prompt, width=1024, height=1024, num_steps=Config.DEFAULT_STEPS, seed=seed)
            object_img = remove_background(generated)
        elif mode == 'i2i':
            contents = await image.read()
            origin_pil = Image.open(io.BytesIO(contents)).convert("RGB")
            upscaled = engine.generate_i2i("high quality upscale", init_image=origin_pil, strength=Config.DEFAULT_STRENGTH, seed=seed)
            object_img = remove_background(upscaled)
        else:
            raise ValueError(f"지원하지 않는 모드입니다: {mode}")

        # ---------------------------------------------------------
        # 2. GPT Vision 프롬프트 증강
        # ---------------------------------------------------------
        # ✨ [핵심 부활] 터미널에서 GPT가 제대로 일하는지 감시합니다!
        log.info(f"  ↳ GPT-5-mini가 피사체를 분석 중입니다... (목표 위치: {position})")
        augmented_subject_pos = await enhance_prompt_with_vision(object_img, position)
        log.info(f"  ↳ 🤖 GPT 프롬프트: {augmented_subject_pos}")

        # ---------------------------------------------------------
        # 3. 해상도 및 캔버스 준비
        # ---------------------------------------------------------
        w, h = get_canvas_size(ratio)
        
        if object_size == "small": scale = 0.2
        elif object_size == "large": scale = 0.8
        else: scale = 0.5

        bg_dummy = Image.new("RGB", (w, h), (255, 255, 255))
        merged_canvas = place_object_on_canvas(bg_dummy, object_img, position=position, scale=scale)

        # ---------------------------------------------------------
        # 4. 최종 렌더링
        # ---------------------------------------------------------
        bg_prompt = get_random_bg_prompt()
        final_prompt = f"product photography, {augmented_subject_pos}, {bg_prompt}, {user_prompt}, high quality, cinematic lighting"
        
        final_img = engine.generate_i2i(
            prompt=final_prompt, 
            init_image=merged_canvas, 
            strength=0.95, 
            num_steps=Config.DEFAULT_STEPS, 
            seed=seed 
        )

        log.info("✅ [Expert Mode] 최종 완료!")
        return Response(content=image_to_bytes(final_img), media_type="image/png")

    # ✨ 바로 이 부분이 누락되어 있었습니다! try 블록을 닫아주는 except 추가 완료.
    except Exception as e:
        log.error(f"💥 통합 생성 중 에러 발생: {e}")
        import traceback
        traceback.print_exc()
        return Response(content=f"Error: {e}", status_code=500)


@router.post("/test-raw")
async def test_raw_generation(
    mode: str = Form("t2i"),
    category: str = Form("아메리카노"),
    image: UploadFile = File(None),
    strength: float = Form(0.7),
    seed: Optional[int] = Form(None)
):
    """
    [테스트 전용] 프롬프트가 Flux 모델에서 어떻게 그려지는지 
    누끼 없이(흰 배경 포함) 순수하게 확인하는 엔드포인트입니다.
    """
    try:
        if seed is None or seed <= 0:
            seed = random.randint(0, 2**32 - 1)
            
        log.info(f"🧪 [Test Mode] 순수 렌더링 테스트 (Mode: {mode}, Category: {category}, Strength: {strength})")

        # ✨ 방금 기획한 카페 메뉴 프롬프트를 가져옵니다
        from services.prompt import get_object_prompt 
        prompt = get_object_prompt(category)
        
        # t2i 모드: 프롬프트만으로 생성
        if mode == 't2i':
            final_img = engine.generate_t2i(
                prompt=prompt, 
                width=1024, 
                height=1024, 
                num_steps=Config.DEFAULT_STEPS, 
                seed=seed
            )
            
        # i2i 모드: 원본 이미지 스케치 + 프롬프트 묘사 결합
        elif mode == 'i2i':
            if not image:
                raise ValueError("i2i 모드에서는 image 파일이 필수입니다.")
            contents = await image.read()
            origin_pil = Image.open(io.BytesIO(contents)).convert("RGB")
            
            # ✨ 하드코딩했던 0.7 대신 파라미터로 받은 strength 변수를 쏙 넣어줍니다!
            final_img = engine.generate_i2i(
                prompt=prompt, 
                init_image=origin_pil, 
                strength=strength, 
                num_steps=Config.DEFAULT_STEPS, 
                seed=seed
            )
        else:
            raise ValueError("지원하지 않는 모드입니다.")

        log.info("✅ [Test Mode] 렌더링 완료!")
        return Response(content=image_to_bytes(final_img), media_type="image/png")

    except Exception as e:
        log.error(f"💥 테스트 생성 중 에러 발생: {e}")
        return Response(content=f"Error: {e}", status_code=500)