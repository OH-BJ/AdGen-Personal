import io
import random
import re
from typing import Optional
from fastapi import APIRouter, Form, UploadFile, File, Response
from PIL import Image

from services.logger import log 
from config import Config
from services.flux_service import engine
from services.bg_service import remove_background

from services.image_utils import image_to_bytes, place_object_on_canvas, get_canvas_size, text_drawer
from services.prompt import get_object_prompt, get_random_bg_prompt, get_position_prompt
from services.vision_prompt import enhance_prompt_with_vision
from services.openai_service import generate_ad_copy

router = APIRouter(prefix="/expert", tags=["Expert Mode"])

@router.post("/generate")
async def expert_mode_combined(
    mode: str = Form(...),          
    ratio: str = Form("1:1"),
    product_name: str = Form(...),  
    user_prompt: str = Form("modern cafe"), 
    category: Optional[str] = Form(None),   
    image: Optional[UploadFile] = File(None), 
    seed: Optional[int] = Form(None),
    
    position: str = Form("center"), 
    object_size: str = Form("default"), 
    
    # 텍스트 관련 폼 데이터들
    text_gen_mode: str = Form(""),         
    copy_tone: Optional[str] = Form(""),  
    custom_text: Optional[str] = Form(""),
    font_type: str = Form("G마켓 산스"),      
    font_size: int = Form(50),             
    font_color: str = Form("#FFFFFF"),      
    text_position: str = Form("자동 (AI 판단)")
):
    try:
        if seed is None or seed <= 0: 
            seed = random.randint(0, 2**32 - 1)
        
        log.info(f"🚀 [Expert Mode] 시작 (Mode: {mode}, Ratio: {ratio}, Scale: {object_size}, Pos: {position})")

        # ---------------------------------------------------------
        # 1. 객체 확보 (누끼 따기)
        # ---------------------------------------------------------
        object_img = None
        if mode == 't2i':
            prompt = get_object_prompt(category)
            generated = engine.generate_t2i(prompt, width=1024, height=1024, num_steps=Config.DEFAULT_STEPS, seed=seed)
            object_img = remove_background(generated)
        elif mode == 'i2i':
            if not image: 
                raise ValueError("i2i 모드인데 이미지가 없습니다!")
            contents = await image.read()
            origin_pil = Image.open(io.BytesIO(contents)).convert("RGB")
            upscaled = engine.generate_i2i("high quality upscale", init_image=origin_pil, strength=Config.DEFAULT_STRENGTH, seed=seed)
            object_img = remove_background(upscaled)
        else:
            raise ValueError(f"지원하지 않는 모드입니다: {mode}")

        # ---------------------------------------------------------
        # 2. GPT Vision 프롬프트 증강 (특징 추출 + 환각 방어)
        # ---------------------------------------------------------
        log.info(f"  ↳ GPT-5-mini가 피사체를 분석 중입니다... (목표 위치: {position})")
        augmented_subject_pos = await enhance_prompt_with_vision(object_img, position) 
        
        # 🛡️ GPT가 몰래 적어보내는 허공 로고 묘사를 싹둑 자릅니다!
        forbidden_words = [r"logo", r"text", r"watermark", r"typography", r"Cafe Adagio", r"Café Adagio"]
        for word in forbidden_words:
            augmented_subject_pos = re.sub(word, "", augmented_subject_pos, flags=re.IGNORECASE)

        # ---------------------------------------------------------
        # 3. 해상도 및 캔버스 준비 (I2I 밑바탕)
        # ---------------------------------------------------------
        w, h = get_canvas_size(ratio)
        if object_size == "small": scale = 0.4
        elif object_size == "large": scale = 0.85
        else: scale = 0.6

        # 하얀 도화지에 누끼를 물리적으로 붙여 100% 형태 보존
        bg_dummy = Image.new("RGB", (w, h), (255, 255, 255))
        merged_canvas = place_object_on_canvas(bg_dummy, object_img, position=position, scale=scale) 

        # ---------------------------------------------------------
        # 4. 최종 렌더링 (빛/그림자 융합 + 로고 사수)
        # ---------------------------------------------------------
        exact_position_text = get_position_prompt(position)
        
        # 테마 분기 로직
        if user_prompt in ["studio", "스튜디오", "깔끔한 스튜디오"]:
            bg_prompt = get_random_bg_prompt() 
            final_prompt = f"product photography, {augmented_subject_pos}, {exact_position_text}, {bg_prompt}, high quality, cinematic lighting, preserve logo on the cup, keep original text details, NO text, NO watermarks"
        else:
            theme_bg_map = {
                "vintage": "warm vintage cafe aesthetic, rustic wooden table, softly blurred cafe background",
                "modern cafe": "minimalist modern cafe aesthetic, clean sleek table, softly blurred background",
                "nature": "fresh natural aesthetic, warm sunlight, subtle green plant shadows, softly blurred outdoor background",
                "luxury": "elegant luxury aesthetic, dark marble surface, cinematic moody lighting, softly blurred background"
            }
            theme_bg = theme_bg_map.get(user_prompt, f"aesthetic {user_prompt} vibe, softly blurred background")
            final_prompt = f"product photography, {augmented_subject_pos}, {exact_position_text}, placed on {theme_bg}, high quality, masterpiece, cinematic lighting, preserve logo on the cup, keep original text details, NO text, NO watermarks"
        
        final_img = engine.generate_i2i(
            prompt=final_prompt, init_image=merged_canvas, strength=0.95, num_steps=Config.DEFAULT_STEPS, seed=seed 
        )

        # ---------------------------------------------------------
        # 5. 지능형 텍스트 합성 (스마트 리사이징 + 줄바꿈)
        # ---------------------------------------------------------
        if product_name:
            log.info(f"  ↳ 텍스트 합성 (모드: {text_gen_mode})")
            if "AI 자동 생성" in text_gen_mode:
                tone = copy_tone if copy_tone else user_prompt
                strict_tone = f"{tone} (반드시 15자 이내로, 1줄짜리 아주 짧고 강렬한 카피로 작성. 절대 따옴표, 마침표, 쉼표 등 특수기호를 넣지 마세요.)"
                raw_copy = generate_ad_copy(product_name, strict_tone)
                
                ad_copy = raw_copy.replace('"', '').replace("'", "").replace(".", "").replace(",", "")
            else:
                ad_copy = custom_text if custom_text else product_name

            log.info(f"    - 적용 폰트: {font_type}, 크기: {font_size}")
            # 글씨 크기 45 방어선과 빈 공간 자동 추적 로직 적용!
            final_img = text_drawer.draw_text(
                image=final_img, text=ad_copy, font_type=font_type, font_size=font_size,
                font_color=font_color, position=text_position, object_position=position
            )

        log.info("✅ [Expert Mode] 완전체 최종 완료!")
        return Response(content=image_to_bytes(final_img), media_type="image/png")

    except Exception as e:
        log.error(f"💥 통합 생성 중 에러 발생: {e}")
        import traceback
        traceback.print_exc()
        return Response(content=f"Error: {e}", status_code=500)