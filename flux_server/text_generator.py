import os
import base64
from io import BytesIO
from openai import OpenAI
from PIL import Image

# ============================================================================
# [설정] API 키 입력
# ============================================================================
OPENAI_API_KEY = "sk-proj-..."  # 👈 준영님의 키를 넣어주세요!
client = OpenAI(api_key=OPENAI_API_KEY)

def generate_text_sticker(text: str, style: str = "neon"):
    """
    GPT 모델을 이용해 텍스트 스티커(Base64)를 생성하고 PIL 이미지로 변환합니다.
    """
    # 배경을 확실하게 단색으로 밀어버리는 프롬프트
    prompt = (
        f"A typography design of the word '{text}'. "
        f"Style: {style}. "
        "Isolated on a pure solid white background. "
        "High quality, vector illustration style, no shadow, high contrast, clean edges."
    )
    
    print(f"🎨 [GPT] 텍스트 생성 요청: '{text}' ({style})...")

    try:
        # 1. 이미지 생성 요청 (옵션 최소화: quality='high'만 유지)
        response = client.images.generate(
            model="gpt-image-1-mini",
            prompt=prompt,
            size="1024x1024",
            quality="high", 
            n=1
        )

        item = response.data[0]

        # 2. 데이터 꺼내기 (Base64 우선 확인)
        if hasattr(item, 'b64_json') and item.b64_json:
            print(f"📦 이미지 데이터(Base64) 수신 완료! 변환 중...")
            # 암호문(Base64)을 해독해서 이미지로 변환
            img_bytes = base64.b64decode(item.b64_json)
            img = Image.open(BytesIO(img_bytes))
            return img
            
        elif hasattr(item, 'url') and item.url:
            print(f"🔗 URL 수신 완료! 다운로드 중...")
            import requests
            img_response = requests.get(item.url)
            img = Image.open(BytesIO(img_response.content))
            return img
            
        else:
            print("❌ 응답에 이미지 데이터가 없습니다.")
            return None

    except Exception as e:
        print(f"💥 오류 발생: {e}")
        return None

# ============================================================================
# [테스트 실행]
# ============================================================================
if __name__ == "__main__":
    # 테스트 단어
    test_word = "코드잇 3팀"
    test_style = "Red Neon Sign" 

    sticker_img = generate_text_sticker(test_word, test_style)

    if sticker_img:
        save_path = "success_sticker.png"
        sticker_img.save(save_path)
        print(f"✅ 성공! 이미지가 저장되었습니다: {save_path}")
        # sticker_img.show() # 로컬 환경이면 창 띄우기