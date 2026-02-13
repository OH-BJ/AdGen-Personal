import random

# ============================================================================
# 1. 카테고리별 객체 생성용 프롬프트 (T2I용)
# ----------------------------------------------------------------------------
# 사용자가 "커피"를 고르면 -> 이 영어가 Flux에게 전달됩니다.
# (배경은 나중에 합성하기 좋게 '흰 배경'으로 깔끔하게 뽑습니다.)
# ============================================================================
OBJECT_PROMPTS = {
    "커피/음료": "a delicious iced coffee in a clear glass, water droplets, condensation, isolated white background, commercial photography, 8k, high resolution",
    "케이크/디저트": "a piece of strawberry shortcake on a white plate, delicious, food photography, isolated white background, soft lighting, 8k",
    "쿠키/베이커리": "freshly baked chocolate chip cookies, stacked, crumbs, delicious texture, isolated white background, studio lighting",
    "화장품/향수": "a luxury perfume bottle, elegant glass design, reflection, isolated white background, commercial product photography, 8k",
    "신발/의류": "a pair of stylish sneakers, dynamic angle, fashion photography, isolated white background, detailed texture, high quality",
    "기타": "a high quality product photo, isolated white background, 8k, sharp focus"
}

# ============================================================================
# 2. 배경 합성용 랜덤 프롬프트 리스트 (가챠 시스템!)
# ----------------------------------------------------------------------------
# "배경 생성" 버튼을 누를 때마다 이 중에서 하나가 랜덤으로 뽑힙니다.
# ============================================================================
BACKGROUND_PROMPTS = [
    # [자연 / 야외]
    "on a wooden picnic table, blurred forest background, sunlight filtering through trees, nature vibes, cinematic lighting",
    "placed on a mossy rock near a clear stream, refreshing atmosphere, outdoor nature, 4k",
    "on white sand, tropical beach background, blue ocean, bright sunny day, summer vibes",
    "in a flower field, soft bokeh background, spring atmosphere, warm sunlight",

    # [실내 / 카페]
    "on a rustic wooden table, cozy cafe atmosphere, warm lighting, coffee beans scattered around",
    "on a marble countertop, modern kitchen background, soft morning light, clean and minimal",
    "next to a window with rain droplets, emotional vibe, moody lighting, jazz cafe style",
    "on a white tablecloth, brunch cafe setting, bright and airy, natural lighting",

    # [스튜디오 / 럭셔리 / 팝]
    "minimalist studio setting, pastel pink background, soft shadows, product photography style",
    "on a black silk cloth, luxury jewelry store background, dramatic lighting, gold accents",
    "on a geometric podium, neon lighting background, futuristic vibe, cyber style, vibrant colors",
    "floating in the blue sky, fluffy white clouds background, dreamy fantasy style, bright"
]

# ============================================================================
# 3. 데이터 꺼내주는 함수들
# ============================================================================

def get_object_prompt(category):
    """
    카테고리(한글)를 받아서 영어 프롬프트를 돌려줍니다.
    만약 없는 카테고리면 '기타' 프롬프트를 줍니다.
    """
    return OBJECT_PROMPTS.get(category, OBJECT_PROMPTS["기타"])

def get_random_bg_prompt():
    """
    배경 리스트에서 랜덤으로 하나를 뽑아서 돌려줍니다.
    """
    return random.choice(BACKGROUND_PROMPTS)

    # ============================================================================
# 4. 텍스트 스티커 스타일 (GPT & Flux 공용)
# ----------------------------------------------------------------------------
# GPT에게는 "이런 모양으로 그려줘"라고 시키고,
# Flux에게는 "이 질감을 더 리얼하게 살려줘"라고 시키는 용도입니다.
# ============================================================================
TEXT_STYLES = {
    "네온 (Neon)": "bright glowing neon sign text, glass tube, vibrant colors, cyberpunk vibe, isolated on solid white background",
    "금속 (Metal)": "shiny gold metallic 3d typography, reflection, luxury texture, chrome effect, isolated on solid white background",
    "풍선 (Balloon)": "glossy 3d inflated balloon text, plastic texture, helium balloon, vibrant, isolated on solid white background",
    "불꽃 (Fire)": "burning text, fire effect, flames, hot glowing, cinematic lighting, isolated on solid white background",
    "얼음 (Ice)": "frozen ice texture text, frost, cold vibe, crystal clear, blue tint, isolated on solid white background",
    "기본 (Basic)": "clean 3d bold typography, minimalist design, high contrast, studio lighting, isolated on solid white background"
}

# ============================================================================
# 5. 텍스트 업스케일(화질보정)용 공통 프롬프트
# ----------------------------------------------------------------------------
# Flux가 텍스트를 "다시 그릴 때" 뭉개지지 않게 잡아주는 안전장치입니다.
# ============================================================================
TEXT_UPSCALE_PROMPT = "high quality, sharp focus, 8k, detailed texture, photorealistic, clean edges, vector style, no blur"

def get_text_style_prompt(style_name):
    """ 스타일 이름을 받아서 영어 프롬프트를 반환합니다. """
    return TEXT_STYLES.get(style_name, TEXT_STYLES["기본 (Basic)"])

def get_text_refine_prompt(style_name):
    """ 업스케일용 프롬프트 조합 (스타일 + 고화질 보정) """
    style_prompt = get_text_style_prompt(style_name)
    return f"{style_prompt}, {TEXT_UPSCALE_PROMPT}"