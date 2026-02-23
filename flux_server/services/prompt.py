import random

# ============================================================================
# 1. 카페 메뉴별 객체 생성용 프롬프트 리스트 (T2I용, 랜덤 선택)
# ----------------------------------------------------------------------------
# 수정사항: 모든 음료에서 '물방울(Condensation)' 효과 제거. 
# 깨끗하고 투명한 유리잔 본연의 깔끔한 상태를 강조.
# ============================================================================
OBJECT_PROMPTS_MAP = {
    # ---------------------------------------------------
    # [1] 에스프레소 & 커피류 (Clean Iced)
    # ---------------------------------------------------
    "에스프레소": [
        "product photography of a tiny white ceramic demitasse cup, dark rich espresso, thick golden crema, white background, isolated",
        "product photography of a small clear glass shot cup, dark espresso with thick crema foam layers, white background, isolated"
    ],
    "아메리카노": [
        "product photography of a tall clear glass of iced black americano, large crystal clear ice cubes, perfectly clean and dry glass surface, pure white background, studio lighting, isolated"
    ],
    "카페 라떼": [
        "product photography of a tall clear glass of iced cafe latte, beautiful swirling gradient layers of dark espresso and white milk, smooth clean glass, pure white background, isolated"
    ],
    "바닐라 라떼": [
        "product photography of a tall clear glass of iced vanilla latte, creamy light beige color, smooth milk and coffee blend, clean glass surface, pure white background, isolated"
    ],
    "카라멜 마끼아또": [
        "product photography of a tall clear glass of iced caramel macchiato, beautiful caramel syrup patterns inside the glass walls, thick white milk foam on top with a neat caramel grid, perfectly clean and dry exterior glass surface, no drips on the outside, pure white background, isolated"
    ],
    "카페 모카": [
        "product photography of a tall clear glass of iced cafe mocha, chocolate coffee blend, topped with whipped cream and chocolate syrup, clean glass, pure white background, isolated"
    ],
    
    "콜드브루": [
        "product photography of a tall clear glass of iced cold brew coffee, transparent amber liquid, premium ice cubes, clean and dry glass surface, pure white background, isolated"
    ],
    
    # ---------------------------------------------------
    # [2] 밀크 베버리지 (Clean Iced)
    # ---------------------------------------------------
    "딸기 라떼": [
        "product photography of a tall clear glass of iced strawberry latte, vivid red strawberry puree at the bottom, fresh white milk, clean glass, pure white background, isolated"
    ],
    "녹차 라떼": [
        "product photography of a tall clear glass of iced matcha latte, vibrant green matcha mixing with white milk, smooth clean glass, pure white background, isolated"
    ],
    "초코 라떼": [
        "product photography of a tall clear glass of iced chocolate latte, dark cocoa mixing with milk, clean glass surface, pure white background, isolated"
    ],
    "고구마 라떼": [
        "product photography of a clear glass mug of hot sweet potato latte, smooth pastel yellow color, topped with almond flakes, clean glass, pure white background, isolated"
    ],
    "밀크티": [
        "product photography of a tall clear glass of iced milk tea, light brown tea and milk blend, ice cubes, clean glass surface, pure white background, isolated"
    ],

    # ---------------------------------------------------
    # [3] 에이드 & 스무디 (Clean & Fizzy)
    # ---------------------------------------------------
    "레몬 에이드": [
        "product photography of a tall clear glass of sparkling lemon ade, bright yellow color, plenty of crystal clear ice cubes, fizzy carbonated bubbles inside, fresh lemon slices, mint garnish, perfectly clean and dry glass, white background, isolated"
    ],
    "자몽 에이드": [
        "product photography of a tall clear glass of sparkling grapefruit ade, natural grapefruit-pink and soft orange gradient color, filled with crystal clear ice cubes, fizzy bubbles, fresh grapefruit wedges, perfectly clean and dry glass surface, pure white background, isolated"
    ],
    "청포도 에이드": [
        "product photography of a tall clear glass of sparkling green grape ade, clear vibrant light green liquid color, filled with crystal clear ice cubes, intense fizzy bubbles, a single mint leaf garnish on top, perfectly clean and dry glass surface, pure white background, isolated"
    ],
    "블루레몬 에이드": [ 
        "product photography of a tall clear glass of sparkling blue lemon ade, vibrant tropical blue color, plenty of ice cubes, fizzy bubbles, lemon slices, clean glass, white background, isolated"
    ],
    "요거트 스무디": [
        "product photography of a tall clear glass of thick plain yogurt smoothie, creamy white frozen slush texture piled high in a swirling mound shape on top, decorated with a single small fresh mint leaf garnish, clean glass, white background, isolated"
    ],
    "딸기 스무디": [
        "product photography of a tall clear glass of blended strawberry smoothie, vibrant pink frozen slush texture piled high in a swirling mound shape on top, decorated with a fresh strawberry slice and a small mint leaf garnish, clean glass surface, white background, isolated"
    ],
    "망고 스무디": [
        "product photography of a tall clear glass of blended mango smoothie, bright yellow-orange frozen slush texture piled high in a swirling mound shape on top, decorated with a small mango cube and a fresh mint leaf garnish, clean glass, white background, isolated"
    ],
    "초코 스무디": [
        "product photography of a tall clear glass of blended chocolate frappe, coarse icy slush texture with visible crushed ice crystals, piled high above the rim in a conical mound shape, decorated with dark chocolate shavings, clean glass surface, white background, isolated"
    ],

    # ---------------------------------------------------
    # [4] 디저트 - 케이크 (쇼케이스 필수품)
    # ---------------------------------------------------
    "치즈 케이크": [
        # 핵심 변경 1: 형태 고정. 'a perfectly cut triangular slice' (완벽하게 잘린 삼각형 조각)으로 명시하여 뭉그러진 형태 방지.
        # 핵심 변경 2: 구조 명시. 'dense, smooth cream cheese layer' (밀도 높고 매끈한 크림치즈 층)과 'distinct graham cracker crust base' (뚜렷한 크래커 바닥면)을 구분.
        # 핵심 변경 3: 표면 질감. 'smooth, evenly baked golden top surface' (매끄럽고 고르게 구워진 황금빛 윗면) 강조.
        # 핵심 변경 4: 깔끔함 강조. 'sharp, clean edges' (날카롭고 깨끗한 모서리) 추가.
        "product photography of a perfectly cut triangular slice of classic baked New York style cheesecake. The top surface is smooth and evenly golden brown. The side profile shows a very thick, dense, smooth pale yellow cream cheese layer sitting on a distinct, thinner, crunchy golden graham cracker crust base. Sharp, clean edges with no crumbling. Minimalist and clean presentation, pure white background, studio lighting, isolated"
    ],
    "티라미수": [
        # 핵심 변경 1: 시트 질감 구체화. 'espresso sponge' -> 'dense, moist espresso-soaked sponge cake layers with a tight crumb structure (no visible holes)' (에스프레소에 적셔 촘촘하고 구멍 없이 촉촉한 시트)로 변경.
        # 핵심 변경 2: 가니쉬 추가. 코코아 파우더 위에 'decorated with a few curled dark chocolate shavings' (말려있는 다크 초콜릿 셰이빙 장식) 추가.
        "product photography of a square slice of classic tiramisu cake, featuring thick layers of smooth rich mascarpone cream alternating with dense, moist espresso-soaked sponge cake layers with a tight crumb structure (no visible holes). The top is generously dusted with deep dark cocoa powder and decorated with a few curled dark chocolate shavings for garnish. Clean cut edges, pure white background, isolated"
    ],
    "딸기 생크림 케이크": [
        "product photography of a slice of fresh strawberry shortcake, fluffy white whipped cream, visible layers of soft sponge cake and sliced red strawberries, topped with a whole fresh strawberry, pure white background, isolated"
    ],
    "초코 케이크": [
        # 핵심 변경 1: 구멍 뚫린 'sponge' 느낌 대신 'dense chocolate cake with a tight crumb structure (no visible holes)' (구멍 없이 촘촘하고 밀도 높은 초코 케이크 시트)로 변경.
        # 핵심 변경 2: 단면 구조 명시. 'alternating layers of dense cake and smooth chocolate cream' (밀도 높은 시트와 부드러운 초코 크림이 교차하는 층)을 추가하여 두 번째 사진과 같은 층을 구현.
        # 핵심 변경 3: 가니쉬 추가. 윗면에 'a small chocolate bar garnish' (작은 초콜릿 바 장식) 추가.
        # 핵심 변경 4: 깔끔한 형태. 치즈케이크처럼 'perfectly cut triangular slice', 'sharp clean edges'를 적용하여 깔끔한 조각 형태 유지.
        "product photography of a perfectly cut triangular slice of rich dark chocolate layer cake, featuring alternating layers of dense chocolate cake with a tight crumb structure (no visible holes) and smooth chocolate cream. Topped with a thick glossy chocolate ganache frosting and a small chocolate bar garnish, sharp clean edges, pure white background, studio lighting, isolated"
    ],

    # ---------------------------------------------------
    # [5] 디저트 - 베이커리 (오븐 조리/브런치 대용)
    # ---------------------------------------------------
    "허니 브레드": [
        "product photography of a thick square slice of toasted honey butter bread scored into a grid, topped with a massive mountain of fluffy white whipped cream, drizzled with sweet caramel syrup and cinnamon powder, pure white background, isolated"
    ],
    "크로플": [
        # 포인트 1: 'croffle' 단어 대신 'waffle made from pressed croissant dough'로 풀어서 설명.
        # 포인트 2: 'irregularly shaped', 'uneven edges'를 강조하여 완벽한 원형을 탈피.
        # 포인트 3: 옆면 결 묘사를 줄이고, 위에서 눌린(flattened) 투박한 전체 형태에 집중.
        "product photography of a rustic, irregularly shaped waffle made from flattened croissant dough, golden brown with crispy uneven edges, deep waffle iron grid pattern, topped with a scoop of vanilla ice cream and chocolate syrup drizzle, pure white background, isolated"
    ],
    "소금빵": [
        # 핵심 변경 1: 'shiny' (번들거리는) 삭제 -> 'baked golden brown crust with a natural satin sheen' (자연스러운 은은한 광택의 구운 껍질)로 변경하여 인위적인 느낌 제거.
        # 핵심 변경 2: 'distinct diagonal rolled texture' (뚜렷한 사선 질감) -> 'showing subtle spiraled dough seams' (은은하게 보이는 나선형 반죽 이음매)로 변경하여 깊은 칼집 대신 부드러운 결을 표현.
        # 형태 유지: 'plump spindle-shaped' (통통한 방추형/럭비공 모양) 유지.
        "product photography of a single plump, spindle-shaped salt butter roll bread (shio pan), baked golden brown crust with a natural satin sheen (not overly glossy), showing subtle spiraled dough seams, topped with a small concentrated pinch of coarse pearl salt in the very center, pure white background, isolated"
    ],
    "베이글": [
        # 핵심 변경: 크림치즈, 반으로 가른 표현 모두 삭제.
        # 포인트: 'whole fresh plain bagel' (신선한 플레인 통 베이글) 강조.
        # 포인트: 'classic round ring shape' (고전적인 둥근 링/도넛 모양) 명시.
        # 포인트: 'baked golden brown crust with a subtle sheen' (은은한 광택이 도는 노릇하게 구운 껍질)로 먹음직스러운 질감 표현.
        "product photography of a single whole fresh plain bagel, classic round ring shape with a hole in the center, baked golden brown crust with a subtle sheen, chewy texture appearance, pure white background, isolated"
    ],

    # ---------------------------------------------------
    # [6] 디저트 - 쿠키 & 구움과자 (카운터 옆 효자템)
    # ---------------------------------------------------
    "마카롱": [
        # 1. 알록달록 믹스 (보여주신 이미지 느낌)
        "product photography of a stack of three thick Korean-style fat macarons (ttungcaron) in different pastel colors like pink, yellow, and mint green, smooth crisp shells, thick generous buttercream filling, pure white background, isolated",
        # 2. 핑크 & 베리 (딸기/베리류 느낌)
        "product photography of two thick Korean-style fat macarons (ttungcaron) placed together, vibrant pastel pink shells, thick rich strawberry cream filling, pure white background, isolated",
        # 3. 초코 & 바닐라 (기본적이고 달콤한 느낌)
        "product photography of two thick Korean-style fat macarons (ttungcaron), one with rich brown chocolate shells and one with ivory vanilla shells, thick generous cream filling, pure white background, isolated"
    ],
    "초코칩 쿠키": [
        # 포인트: 쿠키 하나가 아니라 3개가 겹쳐져 있는(a stack of three) 풍성한 모습으로 변경
        "product photography of a stack of three thick chunky New York style chocolate chip cookies, rustic uneven baked texture, generously loaded with large melted dark chocolate chunks and walnuts, pure white background, isolated"
    ]
}

def get_object_prompt(category: str) -> str:
    """ 카테고리에 맞는 프롬프트 리스트에서 하나를 랜덤으로 뽑아 반환합니다. """
    
    # 1. 사용자가 "라떼"라고만 쳐도 "카페 라떼"를 찾을 수 있게 매핑
    if category == "라떼":
        category = "카페 라떼"
    
    # 2. 딕셔너리에서 찾고, 없으면 기본값으로 "카페 라떼" 리스트를 반환 (Key 이름 일치 필수!)
    prompt_list = OBJECT_PROMPTS_MAP.get(category, OBJECT_PROMPTS_MAP["카페 라떼"])
    
    return random.choice(prompt_list)


# ============================================================================
# 2. 배경 합성용 랜덤 프롬프트 리스트 (구도 자유도 상향 & 토큰 최적화)
# ============================================================================
BACKGROUND_PROMPTS = [
    # ---------------------------------------------------------------------
    # [1. 단색 맛집 (Monochrome) - 강렬한 컬러 & 하드 쉐도우]
    # ---------------------------------------------------------------------
    # [0] 🔵 비브란트 블루
    "professional food magazine layout, solid vibrant blue background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    # [1] 🟡 젠지 옐로우
    "professional food magazine layout, solid vibrant yellow background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    # [2] 🌸 밀레니얼 핑크
    "professional food magazine layout, solid soft rose pink background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    # [3] 🌿 네오 민트
    "professional food magazine layout, solid fresh mint green background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    # [4] 🔴 파이어리 레드
    "professional food magazine layout, solid bold fiery red background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    # [5] 🟣 울트라 바이올렛
    "professional food magazine layout, solid deep ultra violet background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    
    # 무채색 (Achruomatic)
    # [6] ⚪ 퓨어 화이트
    "professional food magazine layout, solid pure white background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",
    # [7] ⚫ 매트 블랙
    "professional food magazine layout, solid matte black background, high-contrast lighting with a sharp light gray drop shadow, minimalist commercial photography, ample negative space",
    # [8] 🔘 쿨 그레이
    "professional food magazine layout, solid neutral cool gray background, high-contrast lighting with a sharp dark drop shadow, minimalist commercial photography, ample negative space",

    # ---------------------------------------------------------------------
    # [2. 듀얼 컬러 믹스 (Dual Color Mix) - 트렌디한 색 조합]
    # ---------------------------------------------------------------------
    # [9] 🟢🟡 민트 & 연노랑
    "professional food magazine layout, background with a soft ombre gradient transitioning from fresh mint green to pale pastel yellow, high-contrast lighting with a sharp drop shadow, minimalist commercial photography, ample negative space",
    # [10] 🟠🔵 주황 & 스카이블루
    "professional food magazine layout, background featuring a bold color block design with vibrant orange on one side and clear sky blue on the other, sharp dividing line, high-contrast lighting with a sharp drop shadow, minimalist commercial photography, ample negative space",
    # [11] 🔴🟡 진한 빨강 & 노랑
    "professional food magazine layout, rich background combining deep royal red and opulent gold-yellow, luxurious color blend, high-contrast lighting with a sharp drop shadow, minimalist commercial photography, ample negative space",
    # [12] 🟣🟢 바이올렛 & 연두
    "professional food magazine layout, vibrant background blending vivid violet and bright lime green, playful color clash, high-contrast lighting with a sharp drop shadow, minimalist commercial photography, ample negative space",
    # [13] 🎨 파스텔 믹스
    "professional food magazine layout, dreamy pastel background with a soft blend of baby blue, blush pink, and lavender, gentle gradient, high-contrast lighting with a sharp drop shadow, minimalist commercial photography, ample negative space",
    
    # ---------------------------------------------------------------------
    # [3. 4계절 테마 (Four Seasons) - 시즌별 프로모션용]
    # ---------------------------------------------------------------------
    # [14] 🌸 봄 (Spring Bloom)
    "professional food magazine layout, beautiful spring aesthetic, soft pastel pink background with delicate cherry blossom petals gently scattered around the product, soft diffused warm sunlight, minimalist commercial photography, ample negative space",
    # [15] 🌊 여름 (Summer Wave)
    "professional food magazine layout, refreshing summer beach aesthetic, wet coastal sand with a gentle crystal-clear ocean wave retreating, leaving delicate white sea foam directly under and around the product, sparkling turquoise water edge, bright sunny high-contrast lighting, cool atmosphere, minimalist commercial photography, ample negative space",
    # [16] 🍁 가을 (Autumn Leaves)
    "professional food magazine layout, cozy autumn aesthetic, warm rich red and burnt orange background, scattered dry maple and autumn leaves naturally placed around the product, soft warm golden hour lighting casting long elegant shadows, minimalist commercial photography, ample negative space",
    # [17] ❄️ 겨울 (Winter Snow)
    "professional food magazine layout, crisp winter wonderland aesthetic, frosty snowy white and icy blue background, delicate ice crystals and sparkling snowflakes falling, a small cute blurred snowman in the distant background, soft cool studio lighting, minimalist commercial photography, ample negative space",

    # ---------------------------------------------------------------------
    # [4. 특별한 시즌/기념일 (Special Holidays) - 소품 강조 & 선명한 분위기]
    # ---------------------------------------------------------------------
    # [18] 🎃 할로윈 (Halloween)
    "professional food magazine layout, playful spooky Halloween aesthetic, dark moody purple and burnt orange background. A glowing carved jack-o'-lantern and several flickering candles are placed right beside the product on a dark rustic surface, sharp focus on the props and product, cinematic dramatic lighting with deep shadows, minimalist commercial photography, ample negative space",
    # [19] 🎄 크리스마스 (Christmas - 단색 빨강 Ver.)
    "professional food magazine layout, festive cozy Christmas aesthetic, solid rich holiday red background. A decorated mini Christmas tree with distinct ornaments, pinecones, and small wrapped gift boxes are arranged around the product. Clear focus on the festive elements, warm golden studio lighting, minimalist commercial photography, ample negative space",
    # [20] 💝 발렌타인/화이트데이
    "professional food magazine layout, romantic Valentine's Day aesthetic, soft blush pink and romantic deep red background, elegant heart-shaped gift boxes with luxurious silk ribbons gently placed around the product, soft diffused romantic lighting, minimalist commercial photography, ample negative space",
    
    # ---------------------------------------------------------------------
    # [5. 카페 감성 & 텍스처 (Cafe Vibe & Texture)]
    # ---------------------------------------------------------------------
    # [21] 🧱 빈티지 카페 외관 (Vintage Cafe Exterior) 
    "aesthetic lifestyle photography, rustic vintage cafe exterior with weathered white plaster walls and an old wooden door, warm light spilling from a window, potted plants on a wooden bench, cozy inviting atmosphere, natural daylight, editorial layout, clean negative space",
    # [22] 🕰️ 감성 (Shadow Play)
    "aesthetic lifestyle photography, soft warm beige plaster wall background, artistic shadow play of a window frame and a plant leaf, soft morning sunlight, editorial layout, clean negative space",
    # [23] 🌿 자연주의 (Green & Organic)
    "high-end product photography, background of lush green tea leaves with water droplets, fresh organic atmosphere, professional food editorial style, clear area for product placement",
    # [24] ☕ 모던 카페 (Marble & Bokeh)
    "luxury cafe interior aesthetic, blurred high-end espresso machine in the background, polished white marble countertop, cinematic soft bokeh, bright airy atmosphere, editorial space",
]
def get_random_bg_prompt():
    return random.choice(BACKGROUND_PROMPTS)


# ============================================================================
# 3. 텍스트 스티커 스타일 (GPT & Flux 공용)
# ============================================================================
TEXT_STYLES = {
    "네온 (Neon)": "bright glowing neon sign text, glass tube, vibrant colors, cyberpunk vibe, isolated on solid white background",
    "금속 (Metal)": "shiny gold metallic 3d typography, reflection, luxury texture, chrome effect, isolated on solid white background",
    "풍선 (Balloon)": "glossy 3d inflated balloon text, plastic texture, helium balloon, vibrant, isolated on solid white background",
    "불꽃 (Fire)": "burning text, fire effect, flames, hot glowing, cinematic lighting, isolated on solid white background",
    "얼음 (Ice)": "frozen ice texture text, frost, cold vibe, crystal clear, blue tint, isolated on solid white background",
    "기본 (Basic)": "clean 3d bold typography, minimalist design, high contrast, studio lighting, isolated on solid white background"
}

TEXT_UPSCALE_PROMPT = "high quality, sharp focus, 8k, detailed texture, photorealistic, clean edges, vector style, no blur"

def get_text_style_prompt(style_name):
    return TEXT_STYLES.get(style_name, TEXT_STYLES["기본 (Basic)"])

def get_text_refine_prompt(style_name):
    style_prompt = get_text_style_prompt(style_name)
    return f"{style_prompt}, {TEXT_UPSCALE_PROMPT}"


# ============================================================================
# 4. 위치 프롬프트 매핑 (9분할)
# ============================================================================
POSITION_MAP = {
    "top-left": "placed in the upper left corner",
    "top": "placed at the top edge",
    "top-right": "placed in the upper right corner",
    "left": "placed on the left side",
    "center": "placed in the exact center",
    "right": "placed on the right side",
    "bottom-left": "placed in the lower left corner",
    "bottom": "placed at the bottom edge",
    "bottom-right": "placed in the lower right corner"
}

def get_position_prompt(position: str) -> str:
    return POSITION_MAP.get(position, "placed in the exact center")