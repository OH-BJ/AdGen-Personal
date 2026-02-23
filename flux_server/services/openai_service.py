# services/openai_service.py
import os
import base64
import requests
from io import BytesIO
from PIL import Image
from openai import OpenAI

# 환경변수에서 키를 가져오거나, 없으면 빈 값 (보안 강화)
API_KEY = os.environ.get("OPENAI_API_KEY", "")
client = OpenAI(api_key=API_KEY)

def generate_gpt_image(prompt: str, size="1024x1024"):
    """
    DALL-E 3 (또는 GPT-4o Image)를 사용하여 이미지를 생성합니다.
    """
    try:
        print(f"🤖 [GPT] 이미지 생성 요청: {prompt[:30]}...")
        response = client.images.generate(
            model="gpt-5", # 또는 gpt-image-1-mini
            prompt=prompt,
            size=size,
            quality="standard",
            n=1
        )
        
        item = response.data[0]
        
        # 1. Base64 JSON으로 왔을 때
        if hasattr(item, 'b64_json') and item.b64_json:
            return Image.open(BytesIO(base64.b64decode(item.b64_json)))
            
        # 2. URL로 왔을 때
        elif hasattr(item, 'url') and item.url:
            return Image.open(BytesIO(requests.get(item.url).content))
            
        return None
    except Exception as e:
        print(f"💥 [GPT 에러] {e}")
        raise e

# ==========================================================
# AI 문구 자동 생성 (카피라이팅)
# ==========================================================
def generate_ad_copy(product_name: str, tone: str) -> str:
    """제품명과 톤앤매너를 바탕으로 광고 카피를 생성합니다."""
    try:
        print(f"✍️ [GPT] 카피라이팅 시작... (제품: {product_name}, 톤: {tone})")
        response = client.chat.completions.create(
            model="gpt-5-mini", # 가볍고 빠른 모델 사용
            messages=[
                {"role": "system", "content": "당신은 카페 전문 카피라이터입니다. 제품명과 분위기를 보고 딱 1줄짜리 짧고 매력적인 한국어 광고 문구를 작성하세요. 따옴표 없이 텍스트만 출력하세요."},
                {"role": "user", "content": f"제품: {product_name}, 분위기: {tone}"}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"💥 [GPT 카피 에러] {e}")
        return product_name # 에러 나면 그냥 제품명으로 글씨 박기