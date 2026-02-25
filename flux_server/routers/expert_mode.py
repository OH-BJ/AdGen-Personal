# routers/expert_mode.py
import time
import io
import random
import re
import json
import base64
import asyncio
from typing import Optional
from fastapi import APIRouter, Form, UploadFile, File, Response
from fastapi.responses import StreamingResponse
from PIL import Image

from services.logger import log
from config import Config
from services.flux_service import engine
from services.bg_service import remove_background

from services.image_utils import image_to_bytes, place_object_on_canvas, get_canvas_size, text_drawer
from services.prompt import get_object_prompt, get_random_bg_prompt, BACKGROUND_PROMPTS
from services.vision_prompt import enhance_prompt_with_vision
from services.openai_service import generate_ad_copy

router = APIRouter(prefix="/expert", tags=["Expert Mode"])


@router.post("/generate")
async def expert_mode_combined(
        mode: str = Form(...),
        category: str = Form(None),
        image: UploadFile = File(None),
        ratio: str = Form("1:1"),
        seed: Optional[int] = Form(None),
        user_prompt: Optional[str] = Form(None),
        position: str = Form("center"),
        object_size: str = Form("default"),
        bg_index: Optional[int] = Form(None),
        product_name: Optional[str] = Form(""),
        text_gen_mode: str = Form(""),
        copy_tone: Optional[str] = Form(""),
        custom_text: Optional[str] = Form(""),
        font_type: str = Form("G마켓 산스"),
        font_size: int = Form(50),
        font_color: str = Form("#FFFFFF"),
        text_position: str = Form("자동 (AI 판단)")
):
    # 스트리밍 시 파일 객체가 닫히는 것을 방지하기 위해 메모리에 미리 읽어둡니다.
    image_bytes = await image.read() if image else None

    if seed is None or seed <= 0:
        seed = random.randint(0, 2 ** 32 - 1)

    actual_user_prompt = user_prompt if user_prompt else "premium commercial photography"
    log.info(f"🚀 [Expert Mode] 시작 (Mode: {mode}, Ratio: {ratio}, Seed: {seed})")

    async def event_generator():
        try:
            start_time = time.time()

            # ---------------------------------------------------------
            # 진행률 10%: 객체 확보
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 10, "message": "피사체를 분석하고 준비하는 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            object_img = None
            if mode == 't2i':
                prompt = get_object_prompt(category)
                generated = engine.generate_t2i(prompt, width=1024, height=1024, num_steps=4, seed=seed)
                object_img = remove_background(generated)
            elif mode == 'i2i':
                origin_pil = Image.open(io.BytesIO(image_bytes)).convert("RGB")
                upscaled = engine.generate_i2i("high quality upscale", init_image=origin_pil,
                                               strength=Config.DEFAULT_STRENGTH, num_steps=4, seed=seed)
                object_img = remove_background(upscaled)
            else:
                raise ValueError(f"지원하지 않는 모드입니다: {mode}")

            # ---------------------------------------------------------
            # 진행률 30%: 배경 선택 및 캔버스 준비
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 30, "message": "선택하신 옵션에 맞게 캔버스를 구성 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            if bg_index is not None and 0 <= bg_index < len(BACKGROUND_PROMPTS):
                bg_prompt = BACKGROUND_PROMPTS[bg_index]
                log.info(f"  ↳ 🎨 선택된 배경 [{bg_index}번]")
            else:
                bg_prompt = get_random_bg_prompt()

            w, h = get_canvas_size(ratio)
            if object_size == "small":
                scale = 0.2
            elif object_size == "large":
                scale = 0.8
            else:
                scale = 0.5

            bg_dummy = Image.new("RGB", (w, h), (128, 128, 128))
            merged_canvas = place_object_on_canvas(bg_dummy, object_img, position=position, scale=scale)

            # ---------------------------------------------------------
            # 진행률 50%: GPT Vision 프롬프트 증강
            # ---------------------------------------------------------
            yield json.dumps(
                {"status": "processing", "progress": 50, "message": "AI가 피사체와 배경의 조화를 정밀 분석 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            log.info(f"  ↳ GPT-5-mini가 피사체와 배경의 조화를 분석 중입니다... (목표 위치: {position})")
            augmented_subject_pos = await enhance_prompt_with_vision(object_img, position, bg_prompt)

            forbidden_words = [r"logo", r"text", r"watermark", r"typography"]
            for word in forbidden_words:
                augmented_subject_pos = re.sub(word, "", augmented_subject_pos, flags=re.IGNORECASE)

            # ---------------------------------------------------------
            # 진행률 70%: 최종 렌더링
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 70, "message": "고해상도 이미지로 최종 렌더링 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            final_prompt = f"product photography, {augmented_subject_pos}, {bg_prompt}, {actual_user_prompt}, high quality, cinematic lighting"

            final_img = engine.generate_i2i(
                prompt=final_prompt,
                init_image=merged_canvas,
                strength=0.98,
                num_steps=4,
                seed=seed
            )

            # ---------------------------------------------------------
            # 진행률 90%: 텍스트 합성
            # ---------------------------------------------------------
            if product_name:
                yield json.dumps(
                    {"status": "processing", "progress": 90, "message": "설정하신 옵션으로 텍스트를 입히는 중입니다..."}) + "\n"
                await asyncio.sleep(0.1)

                log.info(f"  ↳ 텍스트 합성 (모드: {text_gen_mode})")
                if "AI 자동 생성" in text_gen_mode:
                    tone = copy_tone if copy_tone else actual_user_prompt
                    strict_tone = f"{tone} (반드시 15자 이내로, 1줄짜리 아주 짧고 강렬한 카피로 작성. 절대 따옴표, 마침표, 쉼표 등 특수기호를 넣지 마세요.)"
                    raw_copy = generate_ad_copy(product_name, strict_tone)
                    ad_copy = raw_copy.replace('"', '').replace("'", "").replace(".", "").replace(",", "")
                else:
                    ad_copy = custom_text if custom_text else product_name

                log.info(f"    - 적용 폰트: {font_type}, 크기: {font_size}")
                final_img = text_drawer.draw_text(
                    image=final_img, text=ad_copy, font_type=font_type, font_size=font_size,
                    font_color=font_color, position=text_position, object_position=position
                )

            # ---------------------------------------------------------
            # 진행률 100%: 완료 및 전송
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 99, "message": "거의 다 되었습니다!"}) + "\n"
            await asyncio.sleep(0.1)

            log.info(f"✅ [Expert Mode] 최종 완료! (소요시간: {time.time() - start_time:.2f}초)")

            # 이미지를 Base64로 인코딩하여 JSON 안에 담아 전송
            img_bytes = image_to_bytes(final_img)
            img_base64 = base64.b64encode(img_bytes).decode("utf-8")

            yield json.dumps({
                "status": "complete",
                "progress": 100,
                "message": "생성 완료!",
                "image_data": img_base64
            }) + "\n"

        except Exception as e:
            log.error(f"💥 통합 생성 중 에러 발생: {e}")
            import traceback
            traceback.print_exc()
            yield json.dumps({"status": "error", "message": f"서버 에러: {str(e)}"}) + "\n"

    # StreamingResponse로 반환
    return StreamingResponse(event_generator(), media_type="text/event-stream")