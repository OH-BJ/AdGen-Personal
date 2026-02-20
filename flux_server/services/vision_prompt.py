# services/vision_prompt.py
import io
import base64
from PIL import Image
from openai import AsyncOpenAI
from config import Config

# OpenAI 비동기 클라이언트 초기화
client = AsyncOpenAI(api_key=Config.OPENAI_API_KEY)

async def enhance_prompt_with_vision(object_img: Image.Image, position: str) -> str:
    """
    최신 GPT-5-mini(Vision)를 사용하여 누끼 이미지를 분석하고, 
    해당 객체와 위치가 포함된 완벽한 Flux용 프롬프트를 생성합니다.
    """
    # 1. PIL 이미지를 Base64 문자열로 변환 (API 전송용)
    buffered = io.BytesIO()
    # 이미지가 너무 크면 API 비용/시간이 낭비되니 사이즈를 살짝 줄여서 보냅니다
    temp_img = object_img.copy()
    temp_img.thumbnail((512, 512)) 
    temp_img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
    
    # 2. GPT에게 내릴 강력한 시스템 지시문
    system_prompt = (
        "You are an expert prompt engineer for the Flux diffusion model. "
        "I will show you an image of an isolated product (with transparent/white background), "
        f"and I need to place this EXACT product in the '{position}' of a promotional poster.\n\n"
        "Task: Write a short, highly descriptive phrase about the object and explicitly state its strict placement. "
        "Example format: 'A glass of iced Americano with condensation, strictly placed in the upper left corner of the composition'. "
        "Do not describe any background. Only describe the object and its precise location."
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
                        {"type": "text", "text": f"Target position: {position}. Generate the prompt phrase."},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{img_str}"}
                        }
                    ]
                }
            ]
            # ❌ max_completion_tokens=50  <--- 이 줄도 쉼표 포함해서 시원하게 지워주세요!
        )
        
        # 결과물 반환 (예: "A strawberry shortcake piece, strictly placed at the bottom edge")
        augmented_prompt = response.choices[0].message.content.strip()
        return augmented_prompt
        
    except Exception as e:
        print(f"🚨 GPT Vision API 에러 발생: {e}")
        # API 실패 시 안전망 (Fallback)
        from services.prompt import POSITION_MAP
        return POSITION_MAP.get(position, "the main product is placed in the center")