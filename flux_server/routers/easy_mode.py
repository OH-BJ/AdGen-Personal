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
# text_drawer 추가
from services.image_utils import image_to_bytes, merge_images_canvas, text_drawer

# utils -> prompt 변경 및 AI 카피 생성기 추가
from services.prompt import get_object_prompt, get_random_bg_prompt
from services.openai_service import generate_ad_copy 

router = APIRouter(prefix="/easy", tags=["Easy Mode"])

@router.post("/generate")
async def easy_mode_combined(
    mode: str = Form(...),          
    category: Optional[str] = Form(None),     
    image: Optional[UploadFile] = File(None), 
    ratio: str = Form("1:1"),
    seed: Optional[int] = Form(None),
    
    # 💡 [수정 1] 프론트에서 텍스트가 안 와도 에러 안 나게 기본값을 빈칸("")으로 튼튼하게 변경!
    product_name: Optional[str] = Form(""),
    custom_text: Optional[str] = Form("")
):
    try:
        # 시드 처리 로직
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
            
            # Config.DEFAULT_STEPS 적용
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
            
            # Config.DEFAULT_STRENGTH (0.6) 적용 -> 살살 보정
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
        
        # Config.DEFAULT_STRENGTH (0.95) 적용 -> 배경을 확실하게 그림
        final_img = engine.generate_i2i(
            prompt=final_prompt, 
            init_image=merged_canvas, 
            strength=Config.DEFAULT_STRENGTH, 
            num_steps=Config.DEFAULT_STEPS, 
            seed=seed 
        )

        # ---------------------------------------------------------
        # Phase 3: 텍스트 합성 (이지 모드 자동화)
        # ---------------------------------------------------------
        # 💡 [수정 2] product_name이 없으면 category, 그것도 없으면 "시그니처 커피"로 강제 방어!
        target_name = product_name or category or "시그니처 커피"
        
        if target_name:
            log.info(f"  ↳ 3단계: AI 카피 자동 생성 및 텍스트 합성 (타겟: {target_name})")
            if custom_text:
                ad_copy = custom_text
            else:
                # 이지 모드는 사용자가 고를 필요 없이 기본 감성 톤으로 자동 생성
                strict_tone = "감성적인 (반드시 15자 이내로, 1줄짜리 아주 짧고 강렬한 카피로 작성. 절대 따옴표, 마침표, 쉼표 등 특수기호를 넣지 마세요.)"
                raw_copy = generate_ad_copy(target_name, strict_tone)
                ad_copy = raw_copy.replace('"', '').replace("'", "").replace(".", "").replace(",", "")

            # 💡 투명도(RGBA) 에러를 막기 위한 안전 변환 유지
            final_img = final_img.convert("RGBA")
            
            final_img = text_drawer.draw_text(
                image=final_img, 
                text=ad_copy, 
                font_type="G마켓 산스",  
                font_size=70 if ratio == "16:9" else 60,
                font_color="#FFFFFF", 
                position="자동 (AI 판단)", 
                object_position="center"
            )
            
            final_img = final_img.convert("RGB") # 다시 프론트로 보낼 땐 RGB로 복구

        log.info("✅ [Easy Mode] 최종 완료!")
        return Response(content=image_to_bytes(final_img), media_type="image/png")

    except Exception as e:
        log.error(f"💥 통합 생성 중 에러 발생: {e}")
        import traceback
        traceback.print_exc()
        return Response(content=f"Error: {e}", status_code=500)