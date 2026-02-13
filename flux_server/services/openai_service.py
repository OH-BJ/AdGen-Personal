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
            model="dall-e-3", # 또는 gpt-image-1-mini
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