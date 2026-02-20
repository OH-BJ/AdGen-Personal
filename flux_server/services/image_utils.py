from config import Config
from PIL import Image
import io

def image_to_bytes(pil_image: Image.Image, format="PNG") -> bytes:
    """PIL 이미지를 바이트(전송용)로 변환"""
    out = io.BytesIO()
    pil_image.save(out, format=format)
    return out.getvalue()

def bytes_to_image(image_bytes: bytes) -> Image.Image:
    """바이트를 PIL 이미지로 변환"""
    return Image.open(io.BytesIO(image_bytes)).convert("RGB")

def place_object_on_canvas(bg_dummy, fg_img, position="center", scale=0.5):
    """
    크기를 조절하고 3x3 분할 그리드의 각 섹터 정중앙(빨간 점)에 이미지를 배치합니다.
    """
    w, h = bg_dummy.size
    
    # 1. 크기 조절
    target_w, target_h = int(w * scale), int(h * scale)
    fg_img.thumbnail((target_w, target_h))
    fg_w, fg_h = fg_img.size

    # ✨ 2. 9분할 그리드의 '빨간 점' 좌표 계산
    # 가로 3등분의 중앙 (1/6, 1/2, 5/6 지점)
    dot_x_left = w // 6
    dot_x_center = w // 2
    dot_x_right = w * 5 // 6

    # 세로 3등분의 중앙 (1/6, 1/2, 5/6 지점)
    dot_y_top = h // 6
    dot_y_center = h // 2
    dot_y_bottom = h * 5 // 6

    # ✨ 3. 누끼 이미지의 '중심'이 빨간 점에 오도록 붙여넣기용 좌상단(x, y) 좌표 계산
    def get_top_left(dot_x, dot_y):
        return dot_x - (fg_w // 2), dot_y - (fg_h // 2)

    if position == "top-left": x, y = get_top_left(dot_x_left, dot_y_top)
    elif position == "top": x, y = get_top_left(dot_x_center, dot_y_top)
    elif position == "top-right": x, y = get_top_left(dot_x_right, dot_y_top)
    elif position == "left": x, y = get_top_left(dot_x_left, dot_y_center)
    elif position == "right": x, y = get_top_left(dot_x_right, dot_y_center)
    elif position == "bottom-left": x, y = get_top_left(dot_x_left, dot_y_bottom)
    elif position == "bottom": x, y = get_top_left(dot_x_center, dot_y_bottom)
    elif position == "bottom-right": x, y = get_top_left(dot_x_right, dot_y_bottom)
    else: # center
        x, y = get_top_left(dot_x_center, dot_y_center)

    # 4. 캔버스에 안착!
    bg_dummy.paste(fg_img, (x, y), fg_img)
    return bg_dummy

def merge_images_canvas(bg_img, fg_img, ratio="1:1", position="center"):
    """
    [호환성 유지용] easy_mode.py가 찾는 함수 이름을 그대로 두되,
    내부 로직은 준영님이 설계한 최신 '9분할 그리드' 함수를 타게 합니다.
    """
    # easy_mode는 기본적으로 중앙 배치를 많이 쓰므로 scale은 0.5(기본값)로 넘깁니다.
    return place_object_on_canvas(bg_img, fg_img, position=position, scale=0.5)


def get_canvas_size(ratio: str) -> tuple[int, int]:
    """
    사용자가 선택한 비율(ratio)에 따라 Config에 정의된 최적 해상도를 반환합니다.
    """
    if ratio == "16:9": 
        return Config.SIZE_16_9
    elif ratio == "9:16": 
        return Config.SIZE_9_16
    elif ratio == "4:5": 
        return Config.SIZE_4_5  # ✨ Config에서 4:5 값(832, 1024)을 가져옵니다!
    else: 
        return Config.SIZE_1_1  # 1:1 기본값