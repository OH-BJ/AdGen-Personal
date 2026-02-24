# config.py

# 백엔드 기본 IP 및 포트 설정
<<<<<<< HEAD
#BASE_URL  = "http://35.226.245.91:8000"
#LOCAL TEST일 경우
BASE_URL = "http://127.0.0.1:8000"
#BASE_URL = "http://localhost:8000"

# API 엔드포인트 관리 클래스
class API:
    I2I_GENERATE = f"{BASE_URL}/generate/i2i" # 1. 누끼 제거 (I2I)
    T2I_GENERATE = f"{BASE_URL}/generate/t2i" # 2. 이미지 생성 및 배경 생성 (T2I)

    # 3. 이미지 합성
    ADD_TEXT = f"{BASE_URL}/generate/add-text"
    GENERATE_OBJECT = f"{BASE_URL}/easy/step1_generate_object"
    GACHA_BACKGROUND = f"{BASE_URL}/easy/step2_gacha_background"
    TEXT_STICKER = f"{BASE_URL}/easy/step3_text_sticker"
    COMPOSITE = f"{BASE_URL}/easy/step4_composite"


    EASY_GENERATE   = f"{BASE_URL}/easy/generate"
    EXPERT_GENERATE = f"{BASE_URL}/expert/generate"

=======
BASE_URL  = "http://35.226.245.91:8000"
#LOCAL TEST일 경우
#BASE_URL = "http://127.0.0.1:8000"

# API 엔드포인트 관리 클래스
class API:
    # 1. 누끼 제거 (I2I)
    #POST
    I2I_GENERATE = f"{BASE_URL}/generate/i2i"

    # 2. 이미지 생성 및 배경 생성 (T2I)
    # POST
    T2I_GENERATE = f"{BASE_URL}/generate/t2i"

    # 3. 이미지 합성
    ADD_TEXT = f"{BASE_URL}/generate/add-text"

    GENERATE_OBJECT = f"{BASE_URL}/easy/step1_generate_object"

    GACHA_BACKGROUND = f"{BASE_URL}/easy/step2_gacha_background"

    TEXT_STICKER = f"{BASE_URL}/easy/step3_text_sticker"

    COMPOSITE = f"{BASE_URL}/easy/step4_composite"

    EASY_GENERATE = f"{BASE_URL}/easy/generate"
>>>>>>> feature/sohee
