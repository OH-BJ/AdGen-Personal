# config.py

# 백엔드 기본 IP 및 포트 설정
BASE_URL = "http://35.226.245.91:8000"

# API 엔드포인트 관리 클래스
class API:
    # 1. 누끼 제거 (I2I)
    #POST
    I2I_GENERATE = f"{BASE_URL}/generate/i2i"

    # 2. 이미지 생성 및 배경 생성 (T2I)
    # POST
    T2I_GENERATE = f"{BASE_URL}/generate/t2i"

    # 3. 이미지 합성 (구현 예정)
    # POST
    ## 이건 나중에 지우자.
    #COMPOSITE = f"{BASE_URL}/generate/composite"

    # 4. 텍스트 추가 (구현 예정)
    # POST
    ADD_TEXT = f"{BASE_URL}/generate/add-text"

    #POST
    GENERATE_OBJECT = f"{BASE_URL}/easy/step1_generate_object"

    #POST
    GACHA_BACKGROUND = f"{BASE_URL}/easy/step2_gacha_background"

    #POST
    TEXT_STICKER = f"{BASE_URL}/easy/step3_text_sticker"

    #POST
    COMPOSITE = f"{BASE_URL}/easy/step4_composite"