# services/image_utils.py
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

def merge_images_canvas(background: Image.Image, object_img: Image.Image, ratio="1:1") -> Image.Image:
    """
    배경 위에 객체를 합성합니다 (중앙 정렬).
    """
    # 1. 캔버스 크기 결정
    if ratio == "16:9": width, height = 1360, 768
    elif ratio == "9:16": width, height = 768, 1360
    else: width, height = 1024, 1024

    # 2. 배경 리사이즈 (꽉 차게)
    bg_resized = background.resize((width, height), Image.LANCZOS)
    
    # 3. 객체 리사이즈 (적당한 크기로)
    target_size = int(min(width, height) * 0.75) # 75% 크기
    obj_ar = object_img.width / object_img.height
    
    if obj_ar > 1: # 가로가 긴 경우
        nw, nh = target_size, int(target_size / obj_ar)
    else: # 세로가 긴 경우
        nw, nh = int(target_size * obj_ar), target_size
        
    obj_resized = object_img.resize((nw, nh), Image.LANCZOS).convert("RGBA")
    
    # 4. 중앙 합성
    x = (width - nw) // 2
    y = (height - nh) // 2
    
    final_canvas = bg_resized.convert("RGBA")
    final_canvas.paste(obj_resized, (x, y), mask=obj_resized)
    
    return final_canvas.convert("RGB")