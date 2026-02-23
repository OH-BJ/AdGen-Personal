from PIL import Image, ImageDraw, ImageFont
import io
import textwrap
from pathlib import Path

# ==================== 기본 이미지 유틸리티 ====================
def image_to_bytes(pil_image: Image.Image, format="PNG") -> bytes:
    out = io.BytesIO()
    pil_image.save(out, format=format)
    return out.getvalue()

def bytes_to_image(image_bytes: bytes) -> Image.Image:
    return Image.open(io.BytesIO(image_bytes)).convert("RGB")

def get_canvas_size(ratio: str):
    if ratio == "16:9": return 1360, 768
    elif ratio == "9:16": return 768, 1360
    elif ratio == "4:5": return 819, 1024
    else: return 1024, 1024

# ==================== 이미지 합성 유틸리티 ====================
def merge_images_canvas(background: Image.Image, object_img: Image.Image, ratio="1:1", scale="default") -> Image.Image:
    if ratio == "16:9": width, height = 1360, 768
    elif ratio == "9:16": width, height = 768, 1360
    elif ratio == "4:5": width, height = 819, 1024
    else: width, height = 1024, 1024

    bg_resized = background.resize((width, height), Image.LANCZOS)
    scale_factors = {"small": 0.4, "default": 0.6, "large": 0.85}
    factor = scale_factors.get(scale, 0.6)
    target_size = int(min(width, height) * factor) 
    obj_ar = object_img.width / object_img.height
    
    if obj_ar > 1: nw, nh = target_size, int(target_size / obj_ar)
    else: nw, nh = int(target_size * obj_ar), target_size
        
    obj_resized = object_img.resize((nw, nh), Image.LANCZOS).convert("RGBA")
    x = (width - nw) // 2
    y = (height - nh) // 2
    
    final_canvas = bg_resized.convert("RGBA")
    final_canvas.paste(obj_resized, (x, y), mask=obj_resized)
    return final_canvas.convert("RGB")

def place_object_on_canvas(background: Image.Image, object_img: Image.Image, position="center", scale=0.6) -> Image.Image:
    W, H = background.size
    target_size = int(min(W, H) * scale)
    obj_ar = object_img.width / object_img.height
    if obj_ar > 1: nw, nh = target_size, int(target_size / obj_ar)
    else: nw, nh = int(target_size * obj_ar), target_size
        
    obj_resized = object_img.resize((nw, nh), Image.LANCZOS).convert("RGBA")
    
    pad_w, pad_h = int(W * 0.05), int(H * 0.05)
    
    if position == "top-left": x, y = pad_w, pad_h
    elif position == "top": x, y = (W - nw) // 2, pad_h
    elif position == "top-right": x, y = W - nw - pad_w, pad_h
    elif position == "left": x, y = pad_w, (H - nh) // 2
    elif position == "right": x, y = W - nw - pad_w, (H - nh) // 2
    elif position == "bottom-left": x, y = pad_w, H - nh - pad_h
    elif position == "bottom": x, y = (W - nw) // 2, H - nh - pad_h
    elif position == "bottom-right": x, y = W - nw - pad_w, H - nh - pad_h
    else: x, y = (W - nw) // 2, (H - nh) // 2 

    final_canvas = background.convert("RGBA")
    final_canvas.paste(obj_resized, (x, y), mask=obj_resized)
    return final_canvas.convert("RGB")

# ==================== 텍스트 그리기 클래스 (핵심 수정!) ====================
FONTS_DIR = Path(__file__).resolve().parent.parent / "fonts"
FONTS_DIR.mkdir(exist_ok=True)

class TextDrawer:
    def draw_text(self, image: Image.Image, text: str, 
                  font_type: str = "G마켓 산스", font_size: int = 50, 
                  font_color: str = "#FFFFFF", position: str = "자동 (AI 판단)",
                  object_position: str = "center") -> Image.Image: 
        
        draw = ImageDraw.Draw(image)
        W, H = image.size
        
        font_map = {
            "G마켓 산스": "GmarketSansTTFMedium.ttf", "프리텐다드": "PretendardVariable.ttf",
            "나눔고딕": "NanumGothic.ttf", "나눔명조": "NanumMyeongjo.ttf",
            "제주돌담체": "EF_jejudoldam(TTF).ttf", "메모먼트 꾹꾹체": "MemomentKkukkukk.ttf",
            "카페24 슬림맥스": "Cafe24PROSlimMax.ttf", "읏맨-궁서체": "OK GUNG.ttf",
            "정선아리랑체": "정선아리랑체TTF.ttf", "영월체": "YeongwolTTF.ttf",
            "인천교육자람체": "인천교육자람.ttf", "평창평화체": "PyeongChangPeace-Bold.ttf",
            "케리스 케듀체 Line": "KERISKEDU_Line.ttf", "그리운 경찰공평체": "Griun_PolFairness-Rg.ttf",
            "그리운 경찰감성체": "Griun_PolSensibility-Rg.ttf",
            "배달의민족 도현체": "BMDOHYEON_ttf.ttf", "배달의민족 연성체": "BMYEONSUNG_ttf.ttf",
            "배달의민족 주아체": "BMJUA_ttf.ttf", "배달의민족 한나는열한살체": "BMHANNA_11yrs_ttf.ttf",
            "배달의민족 한나체 Air": "BMHANNAAir_ttf.ttf", "배달의민족 한나체 Pro": "BMHANNAPro.ttf",
            "배달의민족 을지로체": "BMEULJIROTTF.ttf", "배달의민족 을지로10년후체": "BMEuljiro10yearslater.ttf",
            "배달의민족 을지로오래오래체": "BMEuljirooraeorae.ttf", "배달의민족 기랑해랑체": "BMKIRANGHAERANG-TTF.ttf",
            "배달의민족 꾸불림체": "BMKkubulimTTF.ttf" 
        }
        font_filename = font_map.get(font_type, "GmarketSansTTFMedium.ttf")
        font_path = FONTS_DIR / font_filename
        
        # 안전 구역 계산
        pad_x = int(W * 0.05)
        safe_w = W - (pad_x * 2) 
        
        if "bottom" in object_position:
            safe_y_start, safe_y_end = int(H * 0.05), int(H * 0.45)
        elif "top" in object_position:
            safe_y_start, safe_y_end = int(H * 0.55), int(H * 0.95)
        else: 
            if "상단" in position: safe_y_start, safe_y_end = int(H * 0.05), int(H * 0.25)
            else: safe_y_start, safe_y_end = int(H * 0.75), int(H * 0.95)
                
        safe_h = safe_y_end - safe_y_start 

        # 💡 [핵심 수정 1] 최소 폰트 크기 하한선을 45로 대폭 올렸습니다! (가독성 보장)
        MIN_FONT_SIZE = 45 
        actual_font_size = max(MIN_FONT_SIZE, int((font_size / 100.0) * (W * 0.15)))
        
        is_default_font = False
        wrapped_lines = []

        # 💡 [핵심 수정 2] 스마트 줄바꿈 알고리즘 적용
        while True:
            try: 
                font = ImageFont.truetype(str(font_path), actual_font_size)
            except IOError: 
                font = ImageFont.load_default()
                is_default_font = True
                wrapped_lines = textwrap.wrap(text, width=int(safe_w / 10))
                break

            bbox = draw.textbbox((0, 0), text, font=font)
            text_total_w = bbox[2] - bbox[0]
            
            # 가로로 안전구역을 벗어날 때
            if text_total_w > safe_w:
                if actual_font_size > MIN_FONT_SIZE:
                    actual_font_size -= 2 # 폰트를 45가 될 때까지만 줄여봄
                else:
                    # 🚨 폰트가 최소치(45)에 도달했는데도 길면? -> 강제로 두 줄로 나눕니다!
                    bbox_ga = draw.textbbox((0, 0), "가", font=font)
                    avg_char_w = max(1, bbox_ga[2] - bbox_ga[0])
                    chars_per_line = max(1, int(safe_w / avg_char_w))
                    wrapped_lines = textwrap.wrap(text, width=chars_per_line)
                    break
            else:
                # 1줄에 예쁘게 다 들어가면 통과!
                wrapped_lines = [text]
                break

        # 전체 높이 계산
        if is_default_font:
            line_h = 20
            line_spacing = 5
        else:
            bbox_ga = draw.textbbox((0, 0), "가", font=font)
            line_h = max(1, bbox_ga[3] - bbox_ga[1])
            line_spacing = int(line_h * 0.3)
            
        total_text_h_final = (line_h * len(wrapped_lines)) + (line_spacing * (len(wrapped_lines) - 1))
        current_y = safe_y_start + (safe_h - total_text_h_final) // 2
        
        # 텍스트 그리기 로직
        hex_color = font_color.lstrip('#')
        rgb_color = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4)) + (255,)
        outline_color = (0, 0, 0, 180) 
        thickness = max(2, int(actual_font_size * 0.04)) if not is_default_font else 1

        for line in wrapped_lines:
            line_bbox = draw.textbbox((0, 0), line, font=font)
            text_w = line_bbox[2] - line_bbox[0]
            x = (W - text_w) // 2 
            
            if not is_default_font:
                for dx in [-thickness, 0, thickness]:
                    for dy in [-thickness, 0, thickness]:
                        draw.text((x + dx, current_y + dy), line, font=font, fill=outline_color)
            
            draw.text((x, current_y), line, font=font, fill=rgb_color)
            current_y += (line_h + line_spacing)
        
        return image

text_drawer = TextDrawer()