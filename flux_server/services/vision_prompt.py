# services/vision_prompt.py
import io
import base64
from PIL import Image
from openai import AsyncOpenAI
from config import Config

client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)

async def enhance_prompt_with_vision(object_img: Image.Image, position: str, bg_prompt: str = "") -> str:
    """
    최신 GPT-5-mini(Vision)를 사용하여 누끼 이미지를 분석하고, 
    최소한의 토큰으로 빠르고 간결하게 위치와 객체만 묘사합니다.
    """
    buffered = io.BytesIO()
    temp_img = object_img.copy()
    temp_img.thumbnail((512, 512)) 
    temp_img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
    
    # ✨ 확 가벼워진 시스템 프롬프트 (토큰 수 대폭 감소, 잔소리 제거)
    system_prompt = (
        "You are an expert prompt engineer. Keep your response EXTREMELY short (under 15 words).\n"
        "Describe the isolated product in the image and state its exact position.\n\n"
        "[RULES]\n"
        "1. Beverage = standing upright in a cup/glass. Food = on a plate.\n"
        f"2. Explicitly state the position: '{position}'.\n"
        "3. DO NOT describe shadows, reflections, or background grounding. Just the object and its location.\n"
        "4. Output ONLY the raw phrase without any conversational filler.\n\n"
        f"Example: 'A tall glass of iced Americano, strictly placed at the {position}'"
    )

    try:
        response = await client.chat.completions.create(
            model="gpt-5-mini", 
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "Describe the object and its exact position briefly."},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{img_str}"}
                        }
                    ]
                }
            ]
        )
        
        augmented_prompt = response.choices[0].message.content.strip()
        return augmented_prompt
        
    except Exception as e:
        print(f"🚨 GPT Vision API 에러 발생: {e}")
        from services.prompt import POSITION_MAP
        base_pos = POSITION_MAP.get(position, f"the main product is placed in the {position}")
        return base_pos