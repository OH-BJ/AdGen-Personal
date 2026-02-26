import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from streamlit_image_select import image_select
from streamlit_lottie import st_lottie
from streamlit_drawable_canvas import st_canvas
import numpy as np
import base64
import requests
import time
from PIL import Image
import io
import os
import json
import config


# ----------------------------------------
def image_to_base64(image):
    buffered = io.BytesIO()
    if image.mode != "RGBA":
        image = image.convert("RGBA")
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"


def inject_global_css():
    # 로컬 배경 이미지를 base64로 변환해서 CSS에 주입
    # → Streamlit은 로컬 파일 경로를 CSS에서 직접 읽을 수 없어서 이 방식 사용
    import base64
    base_dir = os.path.dirname(os.path.abspath(__file__))
    bg_path = os.path.join(base_dir, "assets", "카페감성 배경 이미지.jpg")
    with open(bg_path, "rb") as f:
        bg_base64 = base64.b64encode(f.read()).decode()
    bg_url = f"data:image/png;base64,{bg_base64}"

    # f-string으로 변경해야 bg_url 변수를 CSS 안에 삽입 가능
    # CSS 중괄호는 {{ }} 로 이스케이프 처리 필수
    st.markdown(f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            background-image: url('{bg_url}');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        #MainMenu, footer, header {{display: none !important;}}
        .title-container {{
            text-align: center;
            color: white;
            text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
            margin-bottom: 2rem;
        }}
        .title-container h1 {{
            font-size: 3rem !important;
            font-weight: 800 !important;
            margin-bottom: 2rem !important;
        }}
        .navy-text h4 {{
            color: #1B263B !important;
            font-size: 1.5rem !important;
            font-weight: 800 !important;
            text-align: center !important;
            margin-bottom: 1.5rem !important;
        }}
        .navy-text p, .navy-text li {{
            color: #1B263B !important;
            font-size: 1.1rem !important;
            font-weight: 600 !important;
            line-height: 1.6 !important;
        }}
        div.stButton {{
            display: flex;
            justify-content: center;
            margin-top: 2rem;
        }}
        .stButton>button {{
            background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
            color: white !important;
            border-radius: 50px !important;
            padding: 0.6rem 3rem !important;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            border: none !important;
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important;
        }}
        .stButton>button:hover {{
            background: linear-gradient(135deg, #FF5252, #FF7979) !important;
            box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important;
            transform: translateY(-2px);
        }}
        div[data-testid="stRadio"] label p,
        div[data-testid="stRadio"] label span,
        div[data-testid="stRadio"] label div,
        div[data-testid="stRadio"] p {{
            color: #1B263B !important;
            font-size: 1.3rem !important;
            font-weight: 600 !important;
        }}
        div[data-testid="stAlert"] {{
            background-color: rgba(33, 150, 243, 0.2) !important;
            backdrop-filter: blur(5px) !important;
            border-radius: 15px !important;
            border: none !important;
        }}
        div[data-testid="stAlert"] p {{
            color: #0D47A1 !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
        }}
        /* 프로그레스 바 커스텀 */
        .stProgress > div > div > div > div {{
            background-color: #FF6B6B;
        }}
        </style>
    """, unsafe_allow_html=True)


# ==================== 세션 상태 초기화 ====================
def init_expert_session():
    if 'expert_step' not in st.session_state: st.session_state.expert_step = 'home'
    if 'expert_mode_type' not in st.session_state: st.session_state.expert_mode_type = None
    if 'uploaded_image' not in st.session_state: st.session_state.uploaded_image = None
    if 'selected_main_cat' not in st.session_state: st.session_state.selected_main_cat = None
    if 'selected_category' not in st.session_state: st.session_state.selected_category = None
    if 'selected_ratio' not in st.session_state: st.session_state.selected_ratio = None
    if 'background_style' not in st.session_state: st.session_state.background_style = None
    # 배경 세부 선택에 필요한 세션 변수
    if 'background_category' not in st.session_state: st.session_state.background_category = None  # 자세히 보기로 진입한 대분류
    if 'background_image_path' not in st.session_state: st.session_state.background_image_path = None  # 최종 선택된 이미지 경로
    if 'food_position' not in st.session_state: st.session_state.food_position = None
    if 'product_scale' not in st.session_state: st.session_state.product_scale = "default"
    if 'product_name' not in st.session_state: st.session_state.product_name = ""
    if 'text_gen_mode' not in st.session_state: st.session_state.text_gen_mode = None
    if 'text_gen_mode_tag' not in st.session_state: st.session_state.text_gen_mode_tag = "AI 자동 생성"
    if 'copy_tone' not in st.session_state: st.session_state.copy_tone = None
    if 'custom_text' not in st.session_state: st.session_state.custom_text = ""
    if 'selected_font' not in st.session_state: st.session_state.selected_font = "G마켓 산스"
    if 'font_size' not in st.session_state: st.session_state.font_size = 50
    if 'font_color' not in st.session_state: st.session_state.font_color = "#FFFFFF"
    if 'text_position' not in st.session_state: st.session_state.text_position = "자동 (AI 판단)"
    if 'final_image' not in st.session_state: st.session_state.final_image = None
    if 'start_expert_api' not in st.session_state: st.session_state.start_expert_api = False
    if 'update_counter' not in st.session_state: st.session_state.update_counter = 0


def render_home():
    st.markdown('<div class="title-container"><h1>🎨 AdGen Expert Mode</h1><p>세밀한 조정으로 완벽한 광고를 만드세요</p></div>',
                unsafe_allow_html=True)

    _, col, _ = st.columns([1, 2, 1])
    with col:
        with stylable_container(key='expert_home_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"):
            st.markdown('<div class="navy-text"><h4>🎯 전문가 모드만의 특별한 기능</h4></div>', unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("""
                    <div style='color:#1B263B; font-weight:600; line-height:2;'>
                        <b>✨ 세밀한 컨트롤</b><br>
                        • 🎨 배경 스타일 시안 선택<br>
                        • 📍 제품 위치/크기 조절<br>
                        • ✍️ 카피 톤앤매너 설정<br>
                        • 🔤 24종 폰트 선택
                    </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown("""
                    <div style='color:#1B263B; font-weight:600; line-height:2;'>
                        <b>🎯 이런 분들께 추천</b><br>
                        • 디테일한 조정이 필요한 분<br>
                        • 브랜드 정체성이 명확한 분<br>
                        • 다양한 시안을 만들어보고 싶은 분<br>
                        • 완벽한 퀄리티를 원하는 분
                    </div>
                """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            col_b1, col_b2 = st.columns(2)
            with col_b1:
                if st.button("⬅️ 메인 화면으로", use_container_width=True):
                    st.session_state.global_step = 'select_mode'
                    st.rerun()
            with col_b2:
                if st.button("🚀 전문가 모드 시작하기", use_container_width=True):
                    st.session_state.expert_step = 'select_path'
                    st.rerun()


def render_select_path():
    st.markdown('<div class="title-container"><h1>📸 제품 사진이 있으신가요?</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_path_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        col1, col2 = st.columns(2)
        with col1:
            with stylable_container(
                    key="btn_i2i",
                    css_styles="""button { background: linear-gradient(135deg, #667eea, #764ba2) !important; color: white !important; border-radius: 16px !important; font-size: 1.1rem !important; font-weight: 700 !important; border: none !important; padding: 1.2rem !important; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important; height: 90px !important; }"""
            ):
                if st.button("📤 네, 제품 사진이 있어요\n(I2I)", use_container_width=True):
                    st.session_state.expert_mode_type = 'i2i'
                    st.session_state.expert_step = 'upload_or_category'
                    st.rerun()
        with col2:
            with stylable_container(
                    key="btn_t2i",
                    css_styles="""button { background: linear-gradient(135deg, #4fc3f7, #0288d1) !important; color: white !important; border-radius: 16px !important; font-size: 1.1rem !important; font-weight: 700 !important; border: none !important; padding: 1.2rem !important; box-shadow: 0 4px 15px rgba(79, 195, 247, 0.4) !important; height: 90px !important; }"""
            ):
                if st.button("🎨 아니요, AI가 만들어주세요\n(T2I)", use_container_width=True):
                    st.session_state.expert_mode_type = 't2i'
                    st.session_state.expert_step = 'upload_or_category'
                    st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("⬅️ 이전"):
            st.session_state.expert_step = 'home'
            st.rerun()


def render_upload_or_category():
    title = "📤 제품 사진을 업로드해주세요" if st.session_state.expert_mode_type == 'i2i' else "☕ 어떤 메뉴인가요?"
    st.markdown(f'<div class="title-container"><h1>{title}</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_upload_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        can_proceed = False
        if st.session_state.expert_mode_type == 'i2i':
            uploaded_file = st.file_uploader("이미지를 선택하세요 (JPG, PNG)", type=['jpg', 'jpeg', 'png'])
            if uploaded_file:
                st.session_state.uploaded_image = uploaded_file
                st.image(Image.open(uploaded_file), caption="업로드된 이미지", use_container_width=True)
                can_proceed = True
        else:
            menu_dict = {
                "☕ 에스프레소 & 커피": ["에스프레소", "아메리카노", "카페 라떼", "바닐라 라떼", "카라멜 마끼아또", "카페 모카", "콜드브루"],
                "🥛 밀크 베버리지": ["딸기 라떼", "녹차 라떼", "초코 라떼", "고구마 라떼", "밀크티"],
                "🍹 에이드 & 스무디": ["레몬 에이드", "자몽 에이드", "청포도 에이드", "블루레몬 에이드", "요거트 스무디", "딸기 스무디", "망고 스무디", "초코 스무디"],
                "🍰 디저트 (케이크)": ["치즈 케이크", "티라미수", "딸기 생크림 케이크", "초코 케이크"],
                "🥐 디저트 (베이커리)": ["허니 브레드", "크로플", "소금빵", "베이글", "마카롱", "초코칩 쿠키"]
            }
            col_left, col_right = st.columns(2)
            with col_left:
                st.markdown("<p style='color: #1B263B; font-weight: 600; margin-bottom: 4px;'>1. 대분류를 선택하세요</p>",
                            unsafe_allow_html=True)
                main_cat = st.selectbox("", list(menu_dict.keys()), label_visibility="collapsed")
            with col_right:
                st.markdown("<p style='color: #1B263B; font-weight: 600; margin-bottom: 4px;'>2. 상세 메뉴를 선택하세요</p>",
                            unsafe_allow_html=True)
                sub_cat = st.selectbox("", menu_dict[main_cat], label_visibility="collapsed")

            st.session_state.selected_category = sub_cat
            st.markdown(f"<p style='color: #1B263B; font-weight: 600; margin-top: 8px;'>✅ '{sub_cat}' 선택 완료!</p>",
                        unsafe_allow_html=True)
            can_proceed = True

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", use_container_width=True):
                st.session_state.expert_step = 'select_path'
                st.rerun()
        with col2:
            if st.button("다음 ➡️", use_container_width=True, disabled=not can_proceed):
                st.session_state.expert_step = 'processing_nukki'
                st.rerun()


def render_processing_nukki():
    st.markdown('<div class="title-container"><h1>🎨 제품 이미지 분석 중...</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_processing_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; text-align: center; }"):
        with st.spinner("AI가 피사체를 분석하고 추출하고 있습니다..."):
            time.sleep(1.5)
    st.session_state.expert_step = 'select_ratio'
    st.rerun()


def render_select_ratio():
    st.markdown('<div class="title-container"><h1>📐 이미지 비율을 선택하세요</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_ratio_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        ratios = {
            "1:1": {"desc": "인스타그램 피드", "width": 80, "height": 80},
            "4:5": {"desc": "인스타그램 세로형", "width": 72, "height": 90},
            "16:9": {"desc": "유튜브, 블로그", "width": 120, "height": 68},
        }
        cols = st.columns(3)
        for idx, (ratio, info) in enumerate(ratios.items()):
            with cols[idx]:
                is_selected = st.session_state.selected_ratio == ratio
                border_color = "#4A90D9" if is_selected else "#AAAAAA"
                st.markdown(
                    f"""
                    <div style="display:flex; justify-content:center; align-items:center; margin-bottom:12px; height:110px;">
                        <div style="width:{info['width']}px; height:{info['height']}px; border: 3px solid {border_color}; border-radius: 6px; background-color: {'#D6E8FA' if is_selected else '#E8E8E8'}; display:flex; align-items:center; justify-content:center; color: {'#1B263B' if is_selected else '#888'}; font-weight: 700; font-size: 14px;">{ratio}</div>
                    </div>
                    <p style="text-align:center; color:#1B263B; font-weight:600; margin:0 0 8px 0;">{info['desc']}</p>
                    """,
                    unsafe_allow_html=True
                )
                with stylable_container(key=f"btn_ratio_{ratio}",
                                        css_styles="""button { background: linear-gradient(135deg, #667eea, #764ba2) !important; color: white !important; border-radius: 16px !important; font-size: 1.0rem !important; font-weight: 700 !important; border: none !important; height: 50px !important; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important; }"""):
                    if st.button(ratio, key=f"ratio_{ratio}", use_container_width=True):
                        st.session_state.selected_ratio = ratio
                        st.rerun()

        if st.session_state.selected_ratio:
            st.markdown(
                f"<p style='color:#1B263B; font-weight:600; text-align:center; margin-top:20px; margin-bottom:4px;'>✅ {st.session_state.selected_ratio} 선택됨!</p>",
                unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", use_container_width=True):
                st.session_state.expert_step = 'upload_or_category'
                st.rerun()
        with col2:
            if st.button("다음 ➡️", use_container_width=True, disabled=not st.session_state.selected_ratio):
                st.session_state.expert_step = 'select_background_style'
                st.rerun()


def render_select_background_style():
    st.markdown(
        """<style>div[data-testid="column"] { padding-left: 4px !important; padding-right: 4px !important; }</style>""",
        unsafe_allow_html=True)
    st.markdown('<div class="title-container"><h1>🎨 배경 스타일을 선택하세요</h1></div>', unsafe_allow_html=True)
    st.markdown("<br><h4 style='text-align:center; color:white; margin-bottom:1.5rem;'>원하는 분위기를 클릭하세요</h4>",
                unsafe_allow_html=True)

    base_dir = os.path.dirname(os.path.abspath(__file__))

    # 대분류별 대표 이미지 - 하위 폴더 경로로 수정
    image_files = [
        os.path.join(base_dir, "assets", "1. 단색", "[0] 블루.png"),
        os.path.join(base_dir, "assets", "2. 듀얼 컬러 믹스", "[10] 주황 & 스카이블루.png"),
        os.path.join(base_dir, "assets", "3. 4계절 테마", "[17] 겨울.png"),
        os.path.join(base_dir, "assets", "4. 기념일", "[20] 발렌타인or화이트데이.png"),
        os.path.join(base_dir, "assets", "5. 카페 감성 & 텍스처", "[24] 모던 카페.png"),
    ]
    captions = ["단색", "듀얼 컬러 믹스", "4계절 테마", "기념일", "카페 감성 & 텍스쳐"]
    theme_keys = ["solid", "dual_color", "seasonal", "anniversary", "cafe"]

    img_options = []
    for path in image_files:
        try:
            img = Image.open(path)
            img_options.append(image_to_base64(img))
        except:
            fallback = Image.fromarray(np.full((160, 160, 3), 200, dtype=np.uint8))
            img_options.append(image_to_base64(fallback))

    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            # 세부 페이지에서 이 카테고리 소속 이미지를 선택했으면 테두리 강조
            is_selected = st.session_state.background_category == theme_keys[idx]
            border = "3px solid #4A90D9" if is_selected else "3px solid transparent"
            st.markdown(
                f"""
                <div style="border: {border}; border-radius: 10px; overflow: hidden; cursor: pointer; aspect-ratio: 4/5;">
                    <img src="{img_options[idx]}" style="width:100%; height:100%; object-fit:cover; display:block;">
                </div>
                <div style="height:50px; display:flex; align-items:center; justify-content:center;">
                    <p style="text-align:center; color:white; font-size:0.72rem; font-weight:{'700' if is_selected else '400'}; margin:0;">{captions[idx]}</p>
                </div>
                """, unsafe_allow_html=True
            )
            with stylable_container(
                key=f"btn_bg_{idx}",
                css_styles="""button {
                    background: linear-gradient(135deg, #667eea, #764ba2) !important;
                    color: white !important;
                    border-radius: 16px !important;
                    font-weight: 700 !important;
                    border: none !important;
                    height: 50px !important;
                    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                }"""
            ):
                if st.button("자세히 보기", key=f"bg_{idx}", use_container_width=True):
                    st.session_state.background_category = theme_keys[idx]
                    st.session_state.expert_step = 'select_background_detail'
                    st.rerun()

    # 세부 페이지에서 이미지를 선택했으면 선택 내용 표시
    if st.session_state.background_image_path:
        img_name = os.path.splitext(os.path.basename(st.session_state.background_image_path))[0]
        img_label = img_name.split("] ")[-1] if "] " in img_name else img_name
        selected_caption = captions[theme_keys.index(st.session_state.background_category)] if st.session_state.background_category in theme_keys else ""
        st.markdown(
            f"<p style='text-align:center; color:white; font-weight:600; margin-top:1rem;'>✅ {selected_caption} > '{img_label}' 선택됨!</p>",
            unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'select_ratio'
            st.rerun()
    with col2:
        # 세부 이미지까지 선택해야 다음 활성화
        if st.button("다음 ➡️", use_container_width=True, disabled=not st.session_state.background_image_path):
            st.session_state.expert_step = 'generating_background'
            st.rerun()


def render_select_background_detail():
    """배경 대분류 선택 후 세부 이미지 고르는 페이지"""

    base_dir = os.path.dirname(os.path.abspath(__file__))

    category_info = {
        "solid": {
            "name": "단색",
            "folder": "1. 단색",
            "files": [
                "[0] 블루.png", "[1] 옐로우.png", "[2] 핑크.png",
                "[3] 민트.png", "[4] 레드.png", "[5] 바이올렛.png",
                "[6] 화이트.png", "[7] 블랙.png", "[8] 그레이.png",
            ]
        },
        "dual_color": {
            "name": "듀얼 컬러 믹스",
            "folder": "2. 듀얼 컬러 믹스",
            "files": [
                "[9] 민트 & 연노랑.png", "[10] 주황 & 스카이블루.png",
                "[11] 빨강 & 노랑.png", "[12] 바이올렛 & 연두.png",
                "[13] 파스텔 믹스.png",
            ]
        },
        "seasonal": {
            "name": "4계절 테마",
            "folder": "3. 4계절 테마",
            "files": [
                "[14] 봄.png", "[15] 여름.png", "[16] 가을.png", "[17] 겨울.png",
            ]
        },
        "anniversary": {
            "name": "기념일",
            "folder": "4. 기념일",
            "files": [
                "[18] 할로윈.png", "[19] 크리스마스.png", "[20] 발렌타인or화이트데이.png",
            ]
        },
        "cafe": {
            "name": "카페 감성 & 텍스처",
            "folder": "5. 카페 감성 & 텍스처",
            "files": [
                "[21] 빈티지 카페.png", "[22] 감성.png",
                "[23] 자연주의.png", "[24] 모던 카페.png",
            ]
        },
    }

    current_key = st.session_state.background_category
    info = category_info.get(current_key, {})
    category_name = info.get("name", "")
    folder = info.get("folder", "")
    files = info.get("files", [])

    st.markdown(f'<div class="title-container"><h1>🖼️ {category_name}</h1></div>', unsafe_allow_html=True)
    st.markdown("<h4 style='text-align:center; color:white; margin-bottom:2rem;'>원하는 배경을 선택하세요</h4>",
                unsafe_allow_html=True)

    # 이미지를 한 줄에 최대 5개씩 나눠서 표시
    chunk_size = 5
    for row_start in range(0, len(files), chunk_size):
        row_files = files[row_start:row_start + chunk_size]
        cols = st.columns(chunk_size)

        for col_idx in range(chunk_size):
            with cols[col_idx]:
                if col_idx >= len(row_files):
                    # 이미지 없는 빈 자리는 아무것도 렌더링하지 않음
                    continue

                fname = row_files[col_idx]
                fpath = os.path.join(base_dir, "assets", folder, fname)
                label = fname.split("] ")[-1].replace(".png", "") if "] " in fname else fname.replace(".png", "")

                is_selected = st.session_state.background_image_path == fpath
                border = "3px solid #FF6B9D" if is_selected else "3px solid transparent"

                try:
                    img = Image.open(fpath)
                    b64 = image_to_base64(img)
                except:
                    fallback = Image.fromarray(np.full((160, 160, 3), 200, dtype=np.uint8))
                    b64 = image_to_base64(fallback)

                st.markdown(
                    f"""
                    <div style="
                        border: {border};
                        border-radius: 12px;
                        overflow: hidden;
                        aspect-ratio: 4/5;
                        box-shadow: {'0 4px 16px rgba(255, 107, 157, 0.5)' if is_selected else '0 2px 8px rgba(0,0,0,0.15)'};
                    ">
                        <img src="{b64}" style="width:100%; height:100%; object-fit:cover; display:block;">
                    </div>
                    <div style="height:36px; display:flex; align-items:center; justify-content:center; margin-top:4px;">
                        <p style="
                            text-align:center;
                            color:white;
                            font-size:0.78rem;
                            font-weight:{'800' if is_selected else '400'};
                            margin:0;
                            text-shadow: {'0 0 8px rgba(255,107,157,0.9)' if is_selected else 'none'};
                        ">{label}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                # 선택된 항목은 코랄 핑크, 미선택은 보라 그라데이션
                btn_css = (
                    """button {
                        background: linear-gradient(135deg, #FF6B9D, #FF8E53) !important;
                        color: white !important;
                        border-radius: 14px !important;
                        font-weight: 800 !important;
                        border: 2px solid white !important;
                        height: 42px !important;
                        font-size: 0.85rem !important;
                        box-shadow: 0 4px 15px rgba(255, 107, 157, 0.6) !important;
                    }"""
                    if is_selected else
                    """button {
                        background: linear-gradient(135deg, #667eea, #764ba2) !important;
                        color: white !important;
                        border-radius: 14px !important;
                        font-weight: 700 !important;
                        border: none !important;
                        height: 42px !important;
                        font-size: 0.85rem !important;
                        box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3) !important;
                    }"""
                )
                with stylable_container(key=f"detail_btn_{row_start}_{col_idx}", css_styles=btn_css):
                    btn_label = "✓ 선택됨" if is_selected else "선택"
                    if st.button(btn_label, key=f"detail_{row_start}_{col_idx}", use_container_width=True):
                        # 선택된 이미지 경로 저장 후 대분류 페이지로 복귀
                        st.session_state.background_image_path = fpath
                        st.session_state.background_style = current_key
                        st.session_state.expert_step = 'select_background_style'
                        st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    with stylable_container(
        key="detail_back_btn",
        css_styles="""button {
            background: linear-gradient(135deg, #667eea, #764ba2) !important;
            color: white !important;
            border-radius: 16px !important;
            font-weight: 700 !important;
            border: none !important;
            height: 50px !important;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
        }"""
    ):
        if st.button("⬅️ 대분류로 돌아가기", use_container_width=False):
            st.session_state.expert_step = 'select_background_style'
            st.rerun()


def render_generating_background():
    st.markdown('<div class="title-container"><h1>🎨 배경 구상 중...</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_gen_bg_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; text-align: center; }"):
        with st.spinner("스타일에 맞는 가상 스튜디오를 세팅 중입니다..."):
            time.sleep(1.5)
    st.session_state.expert_step = 'select_position'
    st.rerun()


def render_select_position():
    pos_placeholder = st.empty()
    with pos_placeholder.container():
        st.markdown('<div class="title-container"><h1>📍 제품 배치 및 크기 조절</h1></div>', unsafe_allow_html=True)
        with stylable_container(key='expert_position_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
            st.markdown("<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>📏 1. 제품 크기 (Scale)</p>",
                        unsafe_allow_html=True)
            scale_label = st.select_slider("", options=["작게 (20%)", "보통 (50%)", "크게 (80%)"], value="보통 (50%)")
            scale_map = {"작게 (20%)": "small", "보통 (50%)": "default", "크게 (80%)": "large"}
            st.session_state.product_scale = scale_map[scale_label]
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>📍 2. 제품 위치 선택 (9분할 터치)</p>",
                        unsafe_allow_html=True)
            st.markdown(
                "<p style='color: #555; font-size: 0.95rem; margin-top: -10px;'>이미지 위를 클릭하여 제품이 놓일 위치를 선택해주세요.</p>",
                unsafe_allow_html=True)

            CANVAS_WIDTH = 300
            CANVAS_HEIGHT = 300
            cell_w = CANVAS_WIDTH / 3
            cell_h = CANVAS_HEIGHT / 3

            if st.session_state.expert_mode_type == 'i2i' and st.session_state.uploaded_image:
                pil_image = Image.open(st.session_state.uploaded_image)
            else:
                base_dir = os.path.dirname(os.path.abspath(__file__))
                # 세부 선택된 이미지가 있으면 그걸 캔버스 배경으로 사용, 없으면 대분류 대표 이미지 사용
                if st.session_state.background_image_path and os.path.exists(st.session_state.background_image_path):
                    try:
                        pil_image = Image.open(st.session_state.background_image_path)
                    except:
                        pil_image = Image.fromarray(np.full((CANVAS_HEIGHT, CANVAS_WIDTH, 3), 255, dtype=np.uint8))
                else:
                    style_to_file = {
                        "solid": os.path.join("1. 단색", "[0] 블루.png"),
                        "dual_color": os.path.join("2. 듀얼 컬러 믹스", "[10] 주황 & 스카이블루.png"),
                        "seasonal": os.path.join("3. 4계절 테마", "[17] 겨울.png"),
                        "anniversary": os.path.join("4. 기념일", "[20] 발렌타인or화이트데이.png"),
                        "cafe": os.path.join("5. 카페 감성 & 텍스처", "[24] 모던 카페.png"),
                    }
                    bg_file = style_to_file.get(st.session_state.background_style, None)
                    if bg_file:
                        try:
                            pil_image = Image.open(os.path.join(base_dir, "assets", bg_file))
                        except:
                            pil_image = Image.fromarray(np.full((CANVAS_HEIGHT, CANVAS_WIDTH, 3), 255, dtype=np.uint8))
                    else:
                        pil_image = Image.fromarray(np.full((CANVAS_HEIGHT, CANVAS_WIDTH, 3), 255, dtype=np.uint8))

            pil_image = pil_image.resize((int(CANVAS_WIDTH), int(CANVAS_HEIGHT)))
            bg_base64 = image_to_base64(pil_image)

            initial_objects = [
                {"type": "image", "src": bg_base64, "left": 0, "top": 0, "width": CANVAS_WIDTH, "height": CANVAS_HEIGHT,
                 "selectable": False, "evented": False}]

            if st.session_state.food_position:
                pos = st.session_state.food_position
                row = (pos - 1) // 3
                col = (pos - 1) % 3
                initial_objects.append(
                    {"type": "rect", "left": col * cell_w, "top": row * cell_h, "width": cell_w, "height": cell_h,
                     "fill": "rgba(255, 99, 71, 0.5)", "stroke": "red", "strokeWidth": 2, "selectable": False,
                     "evented": False})

            for i in range(1, 3):
                initial_objects.append(
                    {"type": "line", "x1": i * cell_w, "y1": 0, "x2": i * cell_w, "y2": CANVAS_HEIGHT,
                     "stroke": "black", "strokeWidth": 2, "selectable": False, "evented": False})
                initial_objects.append(
                    {"type": "line", "x1": 0, "y1": i * cell_h, "x2": CANVAS_WIDTH, "y2": i * cell_h, "stroke": "black",
                     "strokeWidth": 2, "selectable": False, "evented": False})

            st.markdown(
                f"""<style>iframe[title*="streamlit_drawable_canvas"] {{ width: {CANVAS_WIDTH}px !important; max-width: {CANVAS_WIDTH}px !important; height: {CANVAS_HEIGHT}px !important; margin: 0 auto !important; display: block !important; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }}</style>""",
                unsafe_allow_html=True)

            dynamic_key = f"grid_canvas_{st.session_state.update_counter}"
            canvas_result = st_canvas(fill_color="rgba(0,0,0,0)", stroke_width=2, background_color="#ffffff",
                                      background_image=None,
                                      initial_drawing={"version": "4.4.0", "objects": initial_objects},
                                      update_streamlit=True, height=CANVAS_HEIGHT, width=CANVAS_WIDTH,
                                      drawing_mode="point", point_display_radius=0, display_toolbar=False,
                                      key=dynamic_key)

            if canvas_result.json_data:
                objects = canvas_result.json_data["objects"]
                new_points = [obj for obj in objects if obj.get("type") == "circle"]
                if new_points:
                    last = new_points[-1]
                    col_idx, row_idx = int(last["left"] // cell_w), int(last["top"] // cell_h)
                    if 0 <= col_idx < 3 and 0 <= row_idx < 3:
                        clicked_pos = row_idx * 3 + col_idx + 1
                        st.session_state.food_position = None if st.session_state.food_position == clicked_pos else clicked_pos
                        st.session_state.update_counter += 1
                        st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            position_map = {1: "↖️ 좌상단", 2: "⬆️ 상단", 3: "↗️ 우상단", 4: "⬅️ 좌측", 5: "⏺️ 중앙", 6: "➡️ 우측",
                            7: "↙️ 좌하단", 8: "⬇️ 하단", 9: "↘️ 우하단"}
            if st.session_state.food_position:
                st.success(f"✅ 선택된 위치: {position_map[st.session_state.food_position]}")
            else:
                st.info("👆 위 이미지의 원하는 영역을 클릭해주세요.")

            st.markdown("<hr>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                # [버그수정] generating_background는 자동 전환 페이지 → 이전 누르면 무한루프 발생
                # select_background_style 로 직접 이동하도록 수정
                if st.button("⬅️ 이전", use_container_width=True):
                    st.session_state.expert_step = 'select_background_style'
                    st.rerun()
            with col2:
                if st.button("다음 ➡️", use_container_width=True, disabled=not st.session_state.food_position):
                    st.session_state.expert_step = 'copy_and_font'
                    pos_placeholder.empty()
                    st.rerun()


def render_copy_and_font():
    st.markdown(
        """<style>@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css'); @font-face { font-family: 'NanumGothic'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_two@1.0/NanumGothic.woff') format('woff'); font-display: swap; } @font-face { font-family: 'NanumMyeongjo'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_two@1.0/NanumMyeongjo.woff') format('woff'); font-display: swap; } @font-face { font-family: 'GMarketSans'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/GmarketSansMedium.woff') format('woff'); font-weight: 500; font-display: swap; } @font-face { font-family: 'KkuBulLim'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/2410-1@1.0/BMkkubulimTTF-Regular.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Juache'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_one@1.0/BMJUA.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Dohyun'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_one@1.0/BMDOHYEON.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Yeonseong'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_one@1.0/BMYEONSUNG.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'HannaAir'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_four@1.0/BMHANNAAir.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'HannaPro'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_seven@1.0/BMHANNAPro.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Euljiro'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_twelve@1.0/BMEULJIRO.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Euljiro10YearsLater'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_20-10-21@1.0/BMEuljiro10yearslater.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'EuljiroOraeoRae'; src: url('https://gcore.jsdelivr.net/gh/projectnoonnu/noonfonts_2110@1.0/BMEuljirooraeorae.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Giranghaerang'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_one@1.0/BMKIRANGHAERANG.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'JejuStoneWall'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2210-EF@1.0/EF_jejudoldam.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Cafe24ProSlim'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/2511-1@1.0/Cafe24PROSlim-Regular.woff2') format('woff2'); font-weight: 400; font-display: swap; } @font-face { font-family: 'EutmanGungseo'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2206-02@1.0/OKGUNG.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'JeongseonArirang'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/JSArirang-RegularA1.woff') format('woff'); font-weight: normal; font-display: swap; } @font-face { font-family: 'Yeongwol'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/2507-2@1.0/YeongwolTTF-Regular.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'IncheonEducation'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2307-2@1.0/iceJaram-Rg.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'PyeongchangPeace'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2206-02@1.0/PyeongChangPeace-Bold.woff2') format('woff2'); font-weight: 700; font-display: swap; } @font-face { font-family: 'KerisKeduLine'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/2601-3@1.0/KERISKEDU_Line.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'NostalgicPoliceVibe'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/2601-6@1.0/Griun_PolSensibility-Rg.woff2') format('woff2'); font-weight: normal; font-display: swap; } @font-face { font-family: 'NostalgicPoliceFairness'; src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/2601-6@1.0/Griun_PolFairness-Rg.woff2') format('woff2'); font-weight: normal; font-display: swap; }</style>""",
        unsafe_allow_html=True)
    font_css_map = {"G마켓 산스": "GMarketSans, sans-serif", "프리텐다드": "Pretendard, sans-serif",
                    "나눔고딕": "NanumGothic, sans-serif", "나눔명조": "NanumMyeongjo, serif",
                    "제주돌담체": "JejuStoneWall, sans-serif", "카페24 슬림맥스": "Cafe24ProSlim, sans-serif",
                    "읏맨-궁서체": "EutmanGungseo, serif", "정선아리랑체": "JeongseonArirang, sans-serif",
                    "영월체": "Yeongwol, sans-serif", "인천교육자람체": "IncheonEducation, sans-serif",
                    "평창평화체": "PyeongchangPeace, sans-serif", "케리스 케듀체 Line": "KerisKeduLine, sans-serif",
                    "그리운 경찰감성체": "NostalgicPoliceVibe, sans-serif", "그리운 경찰공평체": "NostalgicPoliceFairness, sans-serif",
                    "배달의민족 도현체": "Dohyun, sans-serif", "배달의민족 연성체": "Yeonseong, sans-serif",
                    "배달의민족 주아체": "Juache, sans-serif", "배달의민족 한나체 Air": "HannaAir, sans-serif",
                    "배달의민족 한나체 Pro": "HannaPro, sans-serif", "배달의민족 을지로체": "Euljiro, sans-serif",
                    "배달의민족 을지로10년후체": "Euljiro10YearsLater, sans-serif",
                    "배달의민족 을지로오래오래체": "EuljiroOraeoRae, sans-serif", "배달의민족 기랑해랑체": "Giranghaerang, sans-serif",
                    "배달의민족 꾸불림체": "KkuBulLim, sans-serif"}

    st.markdown('<div class="title-container"><h1>✍️ 텍스트 옵션을 설정하세요</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_copy_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        st.markdown("<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>📣 기본 정보 및 문구 설정</p>",
                    unsafe_allow_html=True)
        st.markdown("<p style='color:#1B263B; font-weight:600; margin-bottom:4px;'>제품명</p>", unsafe_allow_html=True)
        default_name = st.session_state.selected_category if st.session_state.selected_category else ""
        st.session_state.product_name = st.text_input("", value=default_name, label_visibility="collapsed")

        st.markdown("<p style='color:#1B263B; font-weight:600; margin:16px 0 8px 0;'>문구 작성 방식</p>",
                    unsafe_allow_html=True)
        tag_col1, tag_col2 = st.columns(2)

        ai_selected = st.session_state.get("text_gen_mode_tag") == "AI 자동 생성"
        manual_selected = st.session_state.get("text_gen_mode_tag") == "직접 입력"

        selected_css = """button {
            background: linear-gradient(135deg, #667eea, #764ba2) !important;
            color: white !important;
            border-radius: 16px !important;
            font-weight: 800 !important;
            border: 2.5px solid white !important;
            height: 60px !important;
            font-size: 1rem !important;
            box-shadow: 0 4px 20px rgba(102, 126, 234, 0.8) !important;
            opacity: 1 !important;
        }"""

        unselected_css = """button {
            background: linear-gradient(135deg, #9ca3d4, #a08bbf) !important;
            color: rgba(255,255,255,0.6) !important;
            border-radius: 16px !important;
            font-weight: 700 !important;
            border: none !important;
            height: 60px !important;
            font-size: 1rem !important;
            box-shadow: 0 2px 8px rgba(102, 126, 234, 0.2) !important;
            opacity: 0.6 !important;
        }"""

        default_css = """button {
            background: linear-gradient(135deg, #667eea, #764ba2) !important;
            color: white !important;
            border-radius: 16px !important;
            font-weight: 700 !important;
            border: none !important;
            height: 60px !important;
            font-size: 1rem !important;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
        }"""

        with tag_col1:
            ai_css = selected_css if ai_selected else (unselected_css if manual_selected else default_css)
            with stylable_container(key="tag_ai", css_styles=ai_css):
                if st.button("🤖 AI 자동 생성 (추천)", use_container_width=True):
                    st.session_state.text_gen_mode_tag = "AI 자동 생성"
                    st.rerun()

        with tag_col2:
            manual_css = selected_css if manual_selected else (unselected_css if ai_selected else default_css)
            with stylable_container(key="tag_manual", css_styles=manual_css):
                if st.button("✍️ 직접 입력하기", use_container_width=True):
                    st.session_state.text_gen_mode_tag = "직접 입력"
                    st.rerun()

        st.session_state.text_gen_mode = st.session_state.text_gen_mode_tag

        if st.session_state.text_gen_mode_tag == "AI 자동 생성":
            st.markdown("<p style='color:#1B263B; font-weight:600; margin:12px 0 4px 0;'>AI 문구 톤앤매너</p>",
                        unsafe_allow_html=True)
            st.session_state.copy_tone = st.selectbox("",
                                                      ["감성적인 (인스타 감성)", "친근한 (단골 유도)", "위트있는 (B급 감성)", "전문적인 (신뢰감)"],
                                                      label_visibility="collapsed")
        else:
            st.markdown("<p style='color:#1B263B; font-weight:600; margin:12px 0 4px 0;'>광고에 들어갈 문구를 적어주세요</p>",
                        unsafe_allow_html=True)
            st.session_state.custom_text = st.text_area("", label_visibility="collapsed")

        st.markdown("---")
        st.markdown("<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>🔤 폰트 및 디자인 설정</p>",
                    unsafe_allow_html=True)
        font_list = ["G마켓 산스", "프리텐다드", "나눔고딕", "나눔명조", "제주돌담체", "카페24 슬림맥스", "읏맨-궁서체", "정선아리랑체", "영월체",
                     "인천교육자람체", "평창평화체", "케리스 케듀체 Line", "그리운 경찰공평체", "그리운 경찰감성체", "배달의민족 도현체", "배달의민족 연성체",
                     "배달의민족 주아체", "배달의민족 한나체 Air", "배달의민족 한나체 Pro", "배달의민족 을지로체", "배달의민족 을지로10년후체",
                     "배달의민족 을지로오래오래체", "배달의민족 기랑해랑체", "배달의민족 꾸불림체"]
        st.markdown("<p style='color:#1B263B; font-weight:600; margin-bottom:4px;'>폰트 선택</p>", unsafe_allow_html=True)
        st.session_state.selected_font = st.selectbox("", font_list, label_visibility="collapsed")

        preview_text = st.session_state.product_name if st.session_state.product_name else "미리보기 텍스트"
        selected_css_font = font_css_map.get(st.session_state.selected_font, None)
        font_family = selected_css_font if selected_css_font else "sans-serif"
        if selected_css_font:
            st.markdown(
                f"<div style='background:white; border:1px solid #ddd; border-radius:8px; padding:14px; text-align:center; margin-top:4px;'><span style='font-family:{selected_css_font}; font-size:1.4rem; color:#1B263B;'>{preview_text}</span></div><p style='color:#888; font-size:0.72rem; text-align:center; margin-top:4px;'>선택된 폰트: {st.session_state.selected_font}</p>",
                unsafe_allow_html=True)
        else:
            st.markdown(
                f"<div style='background:white; border:1px solid #ddd; border-radius:8px; padding:14px; text-align:center; margin-top:4px;'><span style='font-size:0.85rem; color:#888;'>선택된 폰트: <b style='color:#1B263B;'>{st.session_state.selected_font}</b><br><span style='font-size:0.72rem;'>※ 이 폰트는 생성 이미지에서 확인 가능합니다</span></span></div>",
                unsafe_allow_html=True)

        st.markdown("<p style='color:#1B263B; font-weight:600; margin:16px 0 4px 0;'>글씨 크기</p>", unsafe_allow_html=True)
        st.session_state.font_size = st.slider("", min_value=45, max_value=100, value=70, step=5,
                                               label_visibility="collapsed")
        st.markdown(
            f"<div style='background:white; border:1px solid #ddd; border-radius:8px; padding:14px; text-align:center; margin-top:4px; min-height:70px; display:flex; align-items:center; justify-content:center;'><span style='font-size:{st.session_state.font_size * 0.38}px; color:#1B263B; font-weight:700; font-family:{font_family};'>{preview_text}</span></div><p style='color:#888; font-size:0.72rem; text-align:center; margin-top:4px;'>크기 {st.session_state.font_size}px 기준 미리보기</p>",
            unsafe_allow_html=True)

        st.markdown("<p style='color:#1B263B; font-weight:600; margin:16px 0 4px 0;'>글씨 색상</p>", unsafe_allow_html=True)
        st.session_state.text_position = "자동 (AI 판단)"
        st.session_state.font_color = st.color_picker("", "#FFFFFF", label_visibility="collapsed")
        st.markdown("<br>", unsafe_allow_html=True)

        col_b1, col_b2 = st.columns(2)
        with col_b1:
            if st.button("⬅️ 이전", use_container_width=True):
                st.session_state.expert_step = 'select_position'
                st.rerun()
        with col_b2:
            # [버그수정] 제품명 미입력 시 버튼 자체가 사라지는 문제
            # → 비활성화 버튼 + 안내 메시지로 변경
            if st.session_state.product_name:
                with stylable_container(key="generate_btn",
                                        css_styles="""button { background: linear-gradient(135deg, #a855f7, #6366f1, #667eea) !important; color: white !important; font-size: 1.1rem !important; font-weight: 800 !important; border: none !important; border-radius: 12px !important; box-shadow: 0 4px 25px rgba(168, 85, 247, 0.6) !important; letter-spacing: 0.03em !important; white-space: nowrap !important; } button:hover { background: linear-gradient(135deg, #9333ea, #4f46e5, #5a67d8) !important; box-shadow: 0 6px 30px rgba(168, 85, 247, 0.8) !important; transform: translateY(-2px) !important; }"""):
                    if st.button("✨ 최종 이미지 생성하기!", use_container_width=True):
                        st.session_state.expert_step = 'generating_final'
                        st.session_state.start_expert_api = False
                        st.rerun()
            else:
                st.button("✨ 최종 이미지 생성하기!", use_container_width=True, disabled=True)
                st.markdown(
                    "<p style='color:#FF6B6B; font-size:0.8rem; text-align:center; margin-top:4px;'>제품명을 입력해야 생성할 수 있어요!</p>",
                    unsafe_allow_html=True)


# =========================================================
# 전문가 모드 실시간 진행률(SSE) & 로띠 렌더링
# =========================================================
def render_generating_final():
    st.markdown('<div class="title-container"><h1>🎨 최종 광고 이미지 생성 중...</h1><p>완벽한 디테일을 위해 꼼꼼히 작업하고 있어요</p></div>',
                unsafe_allow_html=True)

    with stylable_container(key='expert_final_gen_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.85); backdrop-filter: blur(25px); padding: 5rem; border-radius: 30px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; display: flex; flex-direction: column; align-items: center; justify-content: center; min-height: 400px; }"):

        try:
            lottie_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loading", "Coffee_Love.json")
            with open(lottie_path, "r", encoding="utf-8") as f:
                st_lottie(json.load(f), height=250, key="expert_lottie")
        except:
            pass

        progress_text = st.empty()
        progress_bar = st.empty()
        progress_text.markdown("<h3 style='color: #1B263B; text-align: center; margin-top: 1rem;'>준비 중... (0%)</h3>",
                               unsafe_allow_html=True)
        progress_bar.progress(0)

    if not st.session_state.start_expert_api:
        st.session_state.start_expert_api = True
        st.rerun()
    else:
        try:
            style_to_index = {"solid": 0, "dual_color": 10, "seasonal": 17, "anniversary": 20, "cafe": 24}
            bg_index = style_to_index.get(st.session_state.background_style, 0)

            pos_eng_map = {1: "top-left", 2: "top", 3: "top-right", 4: "left", 5: "center", 6: "right",
                           7: "bottom-left", 8: "bottom", 9: "bottom-right"}
            target_pos = pos_eng_map.get(st.session_state.food_position, "center")

            payload = {
                "mode": st.session_state.expert_mode_type,
                "ratio": st.session_state.selected_ratio,
                "user_prompt": st.session_state.background_style,
                "position": target_pos,
                "object_size": st.session_state.product_scale,
                "bg_index": bg_index,
                "product_name": st.session_state.product_name,
                "text_gen_mode": st.session_state.text_gen_mode,
                "copy_tone": st.session_state.copy_tone if st.session_state.copy_tone else "",
                "custom_text": st.session_state.custom_text if st.session_state.custom_text else "",
                "font_type": st.session_state.selected_font,
                "font_size": st.session_state.font_size,
                "font_color": st.session_state.font_color,
                "text_position": st.session_state.text_position,
            }

            if st.session_state.expert_mode_type == 't2i':
                payload["category"] = st.session_state.selected_category
                files = None
            else:
                payload["category"] = ""
                files = {"image": st.session_state.uploaded_image.getvalue()} if st.session_state.uploaded_image else None

            with requests.post(config.API.EXPERT_GENERATE, data=payload, files=files, stream=True,
                               timeout=180) as response:

                if response.status_code == 200:
                    content_type = response.headers.get('Content-Type', '')

                    if 'text/event-stream' in content_type or 'application/json' in content_type or 'text/html' in content_type:
                        for line in response.iter_lines():
                            if line:
                                decoded_line = line.decode('utf-8')
                                try:
                                    status_data = json.loads(decoded_line)
                                    if "progress" in status_data:
                                        pct = status_data["progress"]
                                        msg = status_data.get("message", "생성 중...")
                                        progress_bar.progress(pct)
                                        progress_text.markdown(
                                            f"<h3 style='color: #1B263B; text-align: center; margin-top: 1rem;'>{msg} ({pct}%)</h3>",
                                            unsafe_allow_html=True)
                                    if status_data.get("status") == "complete" and "image_data" in status_data:
                                        img_bytes = base64.b64decode(status_data["image_data"])
                                        st.session_state.final_image = Image.open(io.BytesIO(img_bytes))
                                        st.session_state.start_expert_api = False
                                        st.session_state.expert_step = 'result'
                                        st.rerun()
                                except json.JSONDecodeError:
                                    pass

                    elif 'image/' in content_type:
                        progress_bar.progress(100)
                        progress_text.markdown(
                            "<h3 style='color: #1B263B; text-align: center; margin-top: 1rem;'>생성 완료!</h3>",
                            unsafe_allow_html=True)
                        st.session_state.final_image = Image.open(io.BytesIO(response.content))
                        st.session_state.start_expert_api = False
                        st.session_state.expert_step = 'result'
                        st.rerun()

                    else:
                        st.session_state.start_expert_api = False
                        st.error(f"❌ 알 수 없는 데이터 형식 응답: {content_type}")

                else:
                    st.session_state.start_expert_api = False
                    st.error(f"서버 에러 발생: {response.status_code} - {response.text}")
                    # [버그수정] 에러 시 홈으로만 가는 버튼 → 옵션 재설정 버튼 추가
                    col_e1, col_e2 = st.columns(2)
                    with col_e1:
                        if st.button("⬅️ 옵션으로 돌아가기", use_container_width=True):
                            st.session_state.expert_step = 'copy_and_font'
                            st.rerun()
                    with col_e2:
                        if st.button("🏠 홈으로 가기", use_container_width=True):
                            st.session_state.global_step = 'select_mode'
                            st.rerun()

        except Exception as e:
            st.session_state.start_expert_api = False
            st.error(f"연결 실패: 백엔드 서버 확인 필요 ({e})")
            # [버그수정] 에러 시 홈으로만 가는 버튼 → 옵션 재설정 버튼 추가
            col_e1, col_e2 = st.columns(2)
            with col_e1:
                if st.button("⬅️ 옵션으로 돌아가기", use_container_width=True):
                    st.session_state.expert_step = 'copy_and_font'
                    st.rerun()
            with col_e2:
                if st.button("🏠 홈으로 가기", use_container_width=True):
                    st.session_state.global_step = 'select_mode'
                    st.rerun()


def render_result():
    st.markdown('<div class="title-container"><h1>🎉 완성되었습니다!</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_result_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        st.image(st.session_state.final_image, use_container_width=True)
        st.success("✅ 전문가 모드로 제작한 광고 이미지가 준비되었습니다!")
        st.balloons()
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            with stylable_container(key="btn_result_home",
                                    css_styles="""button { background: linear-gradient(135deg, #667eea, #764ba2) !important; color: white !important; border-radius: 16px !important; font-size: 1rem !important; font-weight: 700 !important; border: none !important; height: 60px !important; white-space: nowrap !important; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important; }"""):
                if st.button("🏠 메인 화면으로 돌아가기", use_container_width=True):
                    for key in list(st.session_state.keys()):
                        if 'expert' in key or key in ['uploaded_image', 'selected_main_cat', 'selected_category',
                                                      'selected_ratio', 'background_style', 'background_category',
                                                      'background_image_path', 'product_name', 'final_image',
                                                      'food_position', 'product_scale']:
                            del st.session_state[key]
                    st.session_state.global_step = 'select_mode'
                    st.rerun()
        with col2:
            with stylable_container(key="btn_result_retry",
                                    css_styles="""button { background: linear-gradient(135deg, #667eea, #764ba2) !important; color: white !important; border-radius: 16px !important; font-size: 1rem !important; font-weight: 700 !important; border: none !important; height: 60px !important; white-space: nowrap !important; box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important; }"""):
                if st.button("🔄 옵션 바꿔서 다시 생성", use_container_width=True):
                    st.session_state.expert_step = 'copy_and_font'
                    st.rerun()


def app():
    init_expert_session()
    inject_global_css()
    step = st.session_state.expert_step
    if step == 'home':
        render_home()
    elif step == 'select_path':
        render_select_path()
    elif step == 'upload_or_category':
        render_upload_or_category()
    elif step == 'processing_nukki':
        render_processing_nukki()
    elif step == 'select_ratio':
        render_select_ratio()
    elif step == 'select_background_style':
        render_select_background_style()
    elif step == 'select_background_detail':
        render_select_background_detail()
    elif step == 'generating_background':
        render_generating_background()
    elif step == 'select_position':
        render_select_position()
    elif step == 'copy_and_font':
        render_copy_and_font()
    elif step == 'generating_final':
        render_generating_final()
    elif step == 'result':
        render_result()


if __name__ == "__main__": app()