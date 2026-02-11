# config.py

# 백엔드 기본 IP 및 포트 설정
BASE_URL = "http://35.226.245.91:8000"

# API 엔드포인트 관리 클래스
class API:
    # 1. 누끼 제거 (I2I)
    I2I_GENERATE = f"{BASE_URL}/generate/i2i"

    # 2. 이미지 생성 및 배경 생성 (T2I)
    T2I_GENERATE = f"{BASE_URL}/generate/t2i"

    # 3. 이미지 합성 (구현 예정)
    COMPOSITE = f"{BASE_URL}/generate/composite"

    # 4. 텍스트 추가 (구현 예정)
    ADD_TEXT = f"{BASE_URL}/generate/add-text"