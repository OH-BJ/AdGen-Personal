# routers/easy_mode.py
import io
import random
import json
import base64
import asyncio  # 👈 비동기 대기를 위해 추가
from typing import Optional
from fastapi import APIRouter, Form, UploadFile, File, Response
from fastapi.responses import StreamingResponse  # 👈 스트리밍 응답을 위해 추가
from PIL import Image

# 🛠️ 로거 & 설정 가져오기
from services.logger import log
from config import Config

# 주방 도구들
from services.flux_service import engine
from services.bg_service import remove_background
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
        # 💡 에러 방지를 위해 기댓값을 빈칸("")으로 변경했습니다.
        product_name: Optional[str] = Form(""),
        custom_text: Optional[str] = Form("")
):
    # 스트리밍 중에 파일 객체가 닫히는 것을 방지하기 위해, 메모리에 미리 읽어둡니다.
    image_bytes = await image.read() if image else None

    if seed is None or seed <= 0:
        seed = random.randint(0, 2 ** 32 - 1)

    log.info(f"🚀 [Easy Mode] 통합 생성 요청 시작 (Mode: {mode}, Seed: {seed})")

    # 🔥 제너레이터 함수: 프론트엔드에 한 줄씩(JSON) 데이터를 쏴줍니다.
    async def event_generator():
        try:
            # ---------------------------------------------------------
            # 진행률 10%: 객체 확보 시작
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 10, "message": "AI가 피사체를 분석/생성 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)  # 버퍼 비우기(즉시 전송)

            object_img = None

            if mode == 't2i':
                prompt = get_object_prompt(category)
                log.info(f"  ↳ 1단계: 객체 생성 ({category})")

                generated = engine.generate_t2i(
                    prompt,
                    width=1024,
                    height=1024,
                    num_steps=Config.DEFAULT_STEPS,
                    seed=seed
                )

                yield json.dumps({"status": "processing", "progress": 25, "message": "피사체 배경을 깔끔하게 제거 중입니다..."}) + "\n"
                await asyncio.sleep(0.1)

                object_img = remove_background(generated)

            elif mode == 'i2i':
                if image_bytes is None:
                    raise ValueError("i2i 모드인데 이미지가 없습니다!")

                log.info(f"  ↳ 1단계: 이미지 업스케일")
                origin_pil = Image.open(io.BytesIO(image_bytes)).convert("RGB")

                upscaled = engine.generate_i2i(
                    "high quality upscale",
                    init_image=origin_pil,
                    strength=Config.DEFAULT_STRENGTH,
                    seed=seed
                )

                yield json.dumps({"status": "processing", "progress": 25, "message": "피사체 배경을 깔끔하게 제거 중입니다..."}) + "\n"
                await asyncio.sleep(0.1)

                object_img = remove_background(upscaled)

            else:
                raise ValueError(f"지원하지 않는 모드입니다: {mode}")

            # ---------------------------------------------------------
            # 진행률 40%: 배경 구상 및 합성 시작
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 40, "message": "제품에 어울리는 배경을 구상 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            log.info(f"  ↳ 2단계: 배경 합성")

            bg_prompt = get_random_bg_prompt()
            bg_dummy = Image.new("RGB", (1024, 1024), (255, 255, 255))
            merged_canvas = merge_images_canvas(bg_dummy, object_img, ratio)

            if ratio == "16:9":
                w, h = 1360, 768
            elif ratio == "9:16":
                w, h = 768, 1360
            else:
                w, h = 1024, 1024

            final_prompt = f"product photography, {bg_prompt}, high quality, cinematic lighting"

            yield json.dumps({"status": "processing", "progress": 55, "message": "제품과 배경을 자연스럽게 합성 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            final_img = engine.generate_i2i(
                prompt=final_prompt,
                init_image=merged_canvas,
                strength=Config.DEFAULT_STRENGTH,
                num_steps=Config.DEFAULT_STEPS,
                seed=seed
            )

            # ---------------------------------------------------------
            # 진행률 75%: AI 카피라이팅 및 텍스트 합성
            # ---------------------------------------------------------
            target_name = product_name if product_name else category

            if target_name:
                yield json.dumps({"status": "processing", "progress": 75, "message": "찰떡같은 광고 문구를 작성 중입니다..."}) + "\n"
                await asyncio.sleep(0.1)

                log.info("  ↳ 3단계: AI 카피 자동 생성 및 텍스트 합성")
                if custom_text:
                    ad_copy = custom_text
                else:
                    strict_tone = "감성적인 (반드시 15자 이내로, 1줄짜리 아주 짧고 강렬한 카피로 작성. 절대 따옴표, 마침표, 쉼표 등 특수기호를 넣지 마세요.)"
                    raw_copy = generate_ad_copy(target_name, strict_tone)
                    ad_copy = raw_copy.replace('"', '').replace("'", "").replace(".", "").replace(",", "")

                yield json.dumps({"status": "processing", "progress": 90, "message": "이미지에 텍스트를 입히고 있습니다..."}) + "\n"
                await asyncio.sleep(0.1)

                final_img = text_drawer.draw_text(
                    image=final_img,
                    text=ad_copy,
                    font_type="G마켓 산스",
                    font_size=70 if ratio == "16:9" else 60,
                    font_color="#FFFFFF",
                    position="자동 (AI 판단)",
                    object_position="center"
                )

            # ---------------------------------------------------------
            # 진행률 100%: 완료 및 최종 이미지(Base64) 전송
            # ---------------------------------------------------------
            yield json.dumps({"status": "processing", "progress": 99, "message": "최종 마무리 중입니다..."}) + "\n"
            await asyncio.sleep(0.1)

            log.info("✅ [Easy Mode] 최종 완료!")

            # 최종 이미지를 Base64 문자열로 변환 (JSON으로 보내기 위함)
            img_bytes = image_to_bytes(final_img)
            img_base64 = base64.b64encode(img_bytes).decode("utf-8")

            # 마지막 응답에 Base64 이미지를 담아 보냅니다.
            yield json.dumps({
                "status": "complete",
                "progress": 100,
                "message": "완성되었습니다!",
                "image_data": img_base64
            }) + "\n"

        except Exception as e:
            log.error(f"💥 통합 생성 중 에러 발생: {e}")
            import traceback
            traceback.print_exc()
            yield json.dumps({"status": "error", "message": f"서버 에러: {str(e)}"}) + "\n"

    # StreamingResponse로 감싸서 리턴하면, 프론트에서 실시간으로 받습니다.
    return StreamingResponse(event_generator(), media_type="text/event-stream")