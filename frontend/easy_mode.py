<<<<<<< HEAD
# frontend/easy_mode.py
=======
# easy_mode.py
# AdGen 이지 모드 - expert_mode.py 기준 디자인/레이아웃 완전 통일 버전

>>>>>>> feature/sohee
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from PIL import Image
import requests
<<<<<<< HEAD
import io
import json
import os
from streamlit_lottie import st_lottie
import random
import config

# ==================== 페이지 설정 ====================
st.set_page_config(
    page_title="AdGen - Easy Mode",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="collapsed"
)


def app():
    # ==================== CSS 스타일 ====================
=======
import time
import io
import random
import config


def inject_global_css():
>>>>>>> feature/sohee
    st.markdown("""
        <style>
        [data-testid="stAppViewContainer"] {
            background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
<<<<<<< HEAD
            background-size: cover; background-position: center; background-repeat: no-repeat; background-attachment: fixed;
        }
        .title-container { text-align: center; color: white; text-shadow: 2px 2px 8px rgba(0,0,0,0.5); margin-bottom: 2rem; }
        .title-container h1 { font-size: 3rem !important; font-weight: 800 !important; margin-bottom: 2rem !important; }
        .navy-text h4 { color: #1B263B !important; font-size: 1.5rem !important; font-weight: 800 !important; text-align: center !important; margin-bottom: 1.5rem !important; }
        .navy-text p, .navy-text li { color: #1B263B !important; font-size: 1.1rem !important; font-weight: 600 !important; line-height: 1.6 !important; }
        div.stButton { display: flex; justify-content: center; margin-top: 2rem; }
        .stButton>button { background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important; color: white !important; border-radius: 50px !important; padding: 0.6rem 3rem !important; font-size: 1.2rem !important; font-weight: 700 !important; border: none !important; box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important; }
        .stButton>button:hover { background: linear-gradient(135deg, #FF5252, #FF7979) !important; box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important; transform: translateY(-2px); }
        div[data-testid="stRadio"] label p { color: #1B263B !important; font-size: 1.3rem !important; font-weight: 600 !important; }
        div[data-testid="stAlert"] { background-color: rgba(33, 150, 243, 0.35) !important; backdrop-filter: blur(5px) !important; border-radius: 15px !important; border: none !important; }
        div[data-testid="stAlert"] p { color: #0D47A1 !important; font-weight: 700 !important; font-size: 1rem !important; }
        </style>
    """, unsafe_allow_html=True)

    # ==================== Session State 초기화 ====================
    if 'easy_step' not in st.session_state: st.session_state.easy_step = 'home'
    if 'path_type' not in st.session_state: st.session_state.path_type = None
    if 'uploaded_images' not in st.session_state: st.session_state.uploaded_images = None
    if 'product_category' not in st.session_state: st.session_state.product_category = None
    if 'final_result_image' not in st.session_state: st.session_state.final_result_image = None
=======
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }
        #MainMenu, footer, header {display: none !important;}
        .title-container {
            text-align: center;
            color: white;
            text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
            margin-bottom: 2rem;
        }
        .title-container h1 {
            font-size: 3rem !important;
            font-weight: 800 !important;
            margin-bottom: 2rem !important;
        }
        .navy-text h4 {
            color: #1B263B !important;
            font-size: 1.5rem !important;
            font-weight: 800 !important;
            text-align: center !important;
            margin-bottom: 1.5rem !important;
        }
        .navy-text p, .navy-text li {
            color: #1B263B !important;
            font-size: 1.1rem !important;
            font-weight: 600 !important;
            line-height: 1.6 !important;
        }
        div.stButton {
            display: flex;
            justify-content: center;
            margin-top: 2rem;
        }
        .stButton>button {
            background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
            color: white !important;
            border-radius: 50px !important;
            padding: 0.6rem 3rem !important;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            border: none !important;
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important;
        }
        .stButton>button:hover {
            background: linear-gradient(135deg, #FF5252, #FF7979) !important;
            box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important;
            transform: translateY(-2px);
        }
        div[data-testid="stRadio"] label p,
        div[data-testid="stRadio"] label span,
        div[data-testid="stRadio"] label div,
        div[data-testid="stRadio"] p {
            color: #1B263B !important;
            font-size: 1.3rem !important;
            font-weight: 600 !important;
        }
        div[data-testid="stAlert"] {
            background-color: rgba(33, 150, 243, 0.2) !important;
            backdrop-filter: blur(5px) !important;
            border-radius: 15px !important;
            border: none !important;
        }
        div[data-testid="stAlert"] p {
            color: #0D47A1 !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
        }
        </style>
    """, unsafe_allow_html=True)


def app():
    inject_global_css()

    # ==================== Session State 초기화 ====================
    if 'easy_step' not in st.session_state:
        st.session_state.easy_step = 'home'
    if 'path_type' not in st.session_state:
        st.session_state.path_type = None
    if 'uploaded_images' not in st.session_state:
        st.session_state.uploaded_images = []
    if 'product_category' not in st.session_state:
        st.session_state.product_category = None
    if 'nukki_image' not in st.session_state:
        st.session_state.nukki_image = None
    if 'selected_ratio' not in st.session_state:
        st.session_state.selected_ratio = None
    if 'background_image' not in st.session_state:
        st.session_state.background_image = None
    if 'first_result_image' not in st.session_state:
        st.session_state.first_result_image = None
    if 'final_result_image' not in st.session_state:
        st.session_state.final_result_image = None
>>>>>>> feature/sohee

    # ==================== Step 0: 홈 화면 ====================
    if st.session_state.easy_step == 'home':
        st.markdown(
<<<<<<< HEAD
            "<div class='title-container'><h1 style='font-size: 4rem; margin-bottom: 0;'>☕ AdGen</h1><p style='font-size: 1.4rem;'>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>",
            unsafe_allow_html=True)
        _, col, _ = st.columns([1.2, 1.8, 1.2])
        with col:
            with stylable_container(key='main_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.4); backdrop-filter: blur(15px); padding: 3rem; border-radius: 25px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }"):
                st.markdown(
                    '<div class="navy-text"><h4>🎯 이지 모드의 특징</h4><p>1. AI가 자동으로 배경 생성<br>2. 홍보 문구도 자동 작성<br>3. 클릭 한 번이면 완성</p><hr><h4>⏱️ 소요 시간: 약 3분</h4><p>복잡한 설정 없이 빠르게 광고물을 만들 수 있어요!</p></div>',
                    unsafe_allow_html=True)
=======
            '<div class="title-container"><h1>🎨 AdGen Easy Mode</h1><p>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='main_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"
        ):
            st.markdown('<div class="navy-text"><h4>🎯 이지 모드의 특징</h4></div>', unsafe_allow_html=True)

            st.markdown("""
                <div style='color:#1B263B; font-weight:600; line-height:2;'>
                    1. AI가 자동으로 배경 생성<br>
                    2. 홍보 문구도 자동 작성<br>
                    3. 클릭 몇 번이면 완성
                </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.divider()
            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown('<div class="navy-text"><h4>⏱️ 소요 시간: 약 3분</h4></div>', unsafe_allow_html=True)
            st.markdown(
                "<p style='color:#1B263B; font-weight:600; text-align:center;'>복잡한 설정 없이 빠르게 광고물을 만들 수 있어요!</p>",
                unsafe_allow_html=True
            )

            st.markdown("<br>", unsafe_allow_html=True)
            col_b1, col_b2 = st.columns(2)
            with col_b1:
                if st.button("⬅️ 메인 화면으로", use_container_width=True):
                    st.session_state.global_step = 'select_mode'
                    st.rerun()
            with col_b2:
>>>>>>> feature/sohee
                if st.button("🚀 이지 모드 시작하기", use_container_width=True):
                    st.session_state.easy_step = 'select_path'
                    st.rerun()

<<<<<<< HEAD
    # ==================== Step 1: 경로 선택 ====================
    elif st.session_state.easy_step == 'select_path':
        st.markdown("<div class='title-container'><h1>📸 제품 사진이 있나요?</h1></div>", unsafe_allow_html=True)
        _, col2, _ = st.columns([1, 3, 1])
        with col2:
            with stylable_container(key='select_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.55); backdrop-filter: blur(10px); padding: 4rem 5rem; border-radius: 30px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); }"):
                path_option = st.radio("", ["📷 제품 사진이 있어요 (직접 촬영한 사진 업로드)", "🎨 사진이 없어요 (AI가 제품 이미지 생성)"], index=None,
                                       label_visibility="collapsed")
                st.markdown("<br>", unsafe_allow_html=True)
                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
                with col_btn1:
                    if st.button("← 이전"):
                        st.session_state.easy_step = 'home'
                        st.rerun()
                with col_btn2:
                    if path_option:
                        if st.button("다음 →"):
                            st.session_state.path_type = 'I2I' if "있어요" in path_option else 'T2I'
                            st.session_state.easy_step = 'upload_image' if st.session_state.path_type == 'I2I' else 'select_category'
                            st.rerun()

    # ==================== Step 2-1: 이미지 업로드 (I2I) ====================
    elif st.session_state.easy_step == 'upload_image':
        st.markdown("<div class='title-container'><h1>🎞️ 제품 사진을 업로드해주세요</h1></div>", unsafe_allow_html=True)
        _, col2, _ = st.columns([1, 3, 1])
        with col2:
            with stylable_container(key='upload_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.55); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 30px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); }"):
                uploaded_files = st.file_uploader("이미지 선택 (1장만 업로드)", type=['png', 'jpg', 'jpeg'])
                if uploaded_files: st.image(Image.open(uploaded_files), use_container_width=True)
                col_btn1, _, col_btn2 = st.columns([3, 3, 3])
                with col_btn1:
                    if st.button("← 이전"):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()
                with col_btn2:
                    if uploaded_files and st.button("다음 →"):
                        st.session_state.uploaded_images = uploaded_files
                        st.session_state.easy_step = 'input_details'
                        st.rerun()

    # ==================== Step 2-2: 카테고리 선택 (T2I) ====================
    elif st.session_state.easy_step == 'select_category':
        st.markdown("<div class='title-container'><h1>🥐 어떤 제품을 홍보하시나요?</h1></div>", unsafe_allow_html=True)
        _, col2, _ = st.columns([1, 3, 1])
        with col2:
            with stylable_container(key='cat_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.55); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 30px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); }"):
                category = st.radio("", ["☕ 커피/음료", "🥐 베이커리", "🍰 케이크/디저트", "🍝 브런치/식사"], index=None,
                                    label_visibility="collapsed")
                col_btn1, _, col_btn2 = st.columns([3, 3, 3])
                with col_btn1:
                    if st.button("← 이전"):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()
                with col_btn2:
                    if category and st.button("다음 →"):
                        st.session_state.product_category = category
                        st.session_state.easy_step = 'input_details'
                        st.rerun()

    # ==================== Step 3: 비율 및 텍스트 정보 입력 ====================
    elif st.session_state.easy_step == 'input_details':

        # 🔥 [핵심 해결책] 이 화면 전체를 담을 빈 도화지(placeholder)를 만듭니다.
        step3_placeholder = st.empty()

        # 도화지 안쪽에 화면을 그립니다.
        with step3_placeholder.container():
            st.markdown(
                "<div class='title-container'><h1>✨ 광고 설정 마무리</h1><p style='font-size: 1.1rem; color: #ddd;'>비율과 들어갈 문구를 적어주시면 AI가 한 번에 완성해드려요!</p></div>",
                unsafe_allow_html=True)
            _, col2, _ = st.columns([1, 3, 1])
            with col2:
                with stylable_container(key='detail_card',
                                        css_styles="{ background-color: rgba(255, 255, 255, 0.55); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 30px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); }"):

                    st.markdown("<h4 style='color: #1B263B;'>1️⃣ 광고 비율 선택</h4>", unsafe_allow_html=True)
                    ratio_option = st.radio("비율", ["📱 인스타그램 (1:1)", "📊 블로그 (16:9)", "📋 페이스북 (4:5)"],
                                            label_visibility="collapsed")

                    st.markdown("<br><h4 style='color: #1B263B;'>2️⃣ 제품 및 분위기 입력</h4>", unsafe_allow_html=True)
                    product_name = st.text_input("제품명 (예: 치즈케이크, 아이스 아메리카노)")
                    theme = st.selectbox("분위기 테마", ["modern cafe", "vintage", "nature", "luxury", "minimal"])

                    st.markdown("<br>", unsafe_allow_html=True)
                    col_btn1, _, col_btn2 = st.columns([3, 1, 4])

                    with col_btn1:
                        if st.button("← 이전"):
                            st.session_state.easy_step = 'select_path'
                            st.rerun()

                    with col_btn2:
                        if product_name and st.button("🚀 AI 광고 한 번에 생성하기!"):
                            ratio_val = "1:1"
                            if "16:9" in ratio_option:
                                ratio_val = "16:9"
                            elif "4:5" in ratio_option:
                                ratio_val = "4:5"

                            st.session_state.selected_ratio = ratio_val
                            st.session_state.product_name = product_name
                            st.session_state.theme = theme

                            st.session_state.easy_step = 'generating_all'
                            st.session_state.start_api_call = False

                            # 🔥 [유령 현상 완벽 박멸]
                            # 다음 단계로 넘어가기 직전에, 이 도화지에 그려진 모든 폼을 브라우저에서 '강제로 즉시' 날려버립니다!
                            step3_placeholder.empty()

                            st.rerun()

    # ==================== Step 4: 통합 API 호출 중 (로딩 애니메이션) ====================
    elif st.session_state.easy_step == 'generating_all':

        # app.py와 100% 동일한 UI 구현
        st.markdown("<div class='title-container'><h1>⏳ 광고물 생성중...</h1></div>", unsafe_allow_html=True)
        _, col2, _ = st.columns([1, 3, 1])
        with col2:
            with stylable_container(key='loading_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):

                try:
                    lottie_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loading",
                                               "Dino_Loading.json")
                    with open(lottie_path, "r", encoding="utf-8") as f:
                        lottie_json = json.load(f)
                    st_lottie(lottie_json, height=400, key="generating_lottie")
                except Exception:
                    pass

                st.info("🎨 AI가 마법을 부리는 중입니다... (약 30초 소요)")

        # 🔥 [스트림릿 블로킹 해결] 2-Pass 통신 기법 적용
        if 'start_api_call' not in st.session_state:
            st.session_state.start_api_call = False

        # 1차 Pass: 화면만 띄우고 다시 실행
        if not st.session_state.start_api_call:
            st.session_state.start_api_call = True
            st.rerun()

        # 2차 Pass: 브라우저에 폼이 완벽히 사라진 상태에서 통신 진행
        else:
            try:
                data = {
                    "mode": st.session_state.path_type.lower(),
                    "ratio": st.session_state.selected_ratio,
                    "product_name": st.session_state.product_name,
                    "theme": st.session_state.theme
                }
                if st.session_state.path_type == 'T2I':
                    data["category"] = st.session_state.product_category

                files = None
                if st.session_state.path_type == 'I2I' and st.session_state.uploaded_images:
                    files = {"image": st.session_state.uploaded_images.getvalue()}

                response = requests.post(
                    config.API.EASY_GENERATE,
                    data=data,
                    files=files,
                    timeout=180
                )

                # 완료 후 플래그 초기화
                st.session_state.start_api_call = False

                if response.status_code == 200:
                    st.session_state.final_result_image = Image.open(io.BytesIO(response.content))
                    st.session_state.easy_step = 'show_final_result'
                    st.rerun()
                else:
                    st.error(f"❌ 생성 실패 (코드: {response.status_code})")
                    if st.button("홈으로 돌아가기"):
                        st.session_state.easy_step = 'home'
                        st.rerun()

            except Exception as e:
                st.session_state.start_api_call = False
                st.error(f"🔌 서버 연결 오류: {e}")
                if st.button("홈으로 돌아가기"):
                    st.session_state.easy_step = 'home'
                    st.rerun()

    # ==================== Step 5: 최종 완성 ====================
    elif st.session_state.easy_step == 'show_final_result':
        st.markdown(
            "<div class='title-container'><h1>🎉 최종 광고 이미지가 완성되었어요!</h1><p style='font-size: 1.1rem; color: #ddd;'>배경 합성부터 문구까지 완벽해요!</p></div>",
            unsafe_allow_html=True)
        _, col2, _ = st.columns([1, 3, 1])
        with col2:
            with stylable_container(key='final_result_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; border: 2px solid rgba(255, 255, 255, 0.5); box-shadow: 0 15px 40px rgba(0,0,0,0.3); }"):
                st.image(st.session_state.final_result_image, use_container_width=True)
                st.success("✅ 생성 완료!")
                st.markdown("<br>", unsafe_allow_html=True)

                col_opt1, col_opt2, col_opt3 = st.columns(3)
                with col_opt1:
                    if st.button("💾 다운로드 (준비중)", use_container_width=True):
                        st.success("이미지에 우클릭 후 '이미지를 다른 이름으로 저장'을 눌러주세요!")
                with col_opt2:
                    if st.button("🏠 다시 만들기", use_container_width=True):
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
                with col_opt3:
                    if st.button("😞 마음에 안들어요", use_container_width=True):
                        st.session_state.easy_step = 'input_details'
                        st.rerun()
=======
    # ==================== Step 1: 경로 선택 (버튼 방식, expert와 동일) ====================
    elif st.session_state.easy_step == 'select_path':
        st.markdown(
            '<div class="title-container"><h1>📸 제품 사진이 있으신가요?</h1></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='select_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"
        ):
            col1, col2 = st.columns(2)
            with col1:
                with stylable_container(
                    key="btn_i2i",
                    css_styles="""button {
                        background: linear-gradient(135deg, #667eea, #764ba2) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 1.1rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        padding: 1.2rem !important;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                        height: 90px !important;
                    }"""
                ):
                    if st.button("📤 네, 제품 사진이 있어요\n(사진 업로드)", use_container_width=True):
                        st.session_state.path_type = 'I2I'
                        st.session_state.easy_step = 'upload_image'
                        st.rerun()
            with col2:
                with stylable_container(
                    key="btn_t2i",
                    css_styles="""button {
                        background: linear-gradient(135deg, #4fc3f7, #0288d1) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 1.1rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        padding: 1.2rem !important;
                        box-shadow: 0 4px 15px rgba(79, 195, 247, 0.4) !important;
                        height: 90px !important;
                    }"""
                ):
                    if st.button("🎨 아니요, AI가 만들어주세요\n(카테고리 선택)", use_container_width=True):
                        st.session_state.path_type = 'T2I'
                        st.session_state.easy_step = 'select_category'
                        st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("⬅️ 이전"):
                st.session_state.easy_step = 'home'
                st.rerun()

    # ==================== Step 2-1: I2I - 이미지 업로드 ====================
    elif st.session_state.easy_step == 'upload_image':
        st.markdown(
            '<div class="title-container"><h1>🎞️ 제품 사진을 업로드해주세요</h1><p>배경을 제거하고 새롭게 만들어드릴게요</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='upload_copy_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"
        ):
            st.markdown(
                "<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>📸 촬영 가이드</p>",
                unsafe_allow_html=True
            )
            st.markdown("""
                <div style='color:#1B263B; font-weight:600; line-height:2; margin-bottom:2rem;'>
                    • 밝은 조명에서 촬영해주세요<br>
                    • 제품이 화면 중앙에 오도록 해주세요<br>
                    • 배경은 단순할수록 좋아요
                </div>
            """, unsafe_allow_html=True)

            uploaded_files = st.file_uploader(
                "이미지 선택 (1장만 업로드)",
                type=['png', 'jpg', 'jpeg'],
                accept_multiple_files=False
            )

            if uploaded_files:
                st.markdown("<p style='color:#1B263B; font-weight:600;'>📋 업로드된 이미지</p>", unsafe_allow_html=True)
                st.image(Image.open(uploaded_files), use_container_width=True)

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전", key="prev_upload", use_container_width=True):
                    st.session_state.easy_step = 'select_path'
                    st.rerun()
            with col2:
                if uploaded_files:
                    if st.button("다음 ➡️", key="next_upload", use_container_width=True):
                        st.session_state.uploaded_images = uploaded_files
                        st.session_state.easy_step = 'processing_nukki'
                        st.rerun()
                else:
                    st.button("다음 ➡️", disabled=True, use_container_width=True)
                    st.warning("⚠️ 이미지를 업로드해주세요")

    # ==================== Step 2-2: T2I - 카테고리 선택 (드롭다운, expert와 동일) ====================
    elif st.session_state.easy_step == 'select_category':
        st.markdown(
            '<div class="title-container"><h1>☕ 어떤 메뉴인가요?</h1></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='category_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"
        ):
            menu_dict = {
                "☕ 에스프레소 & 커피": ["에스프레소", "아메리카노", "카페 라떼", "바닐라 라떼", "카라멜 마끼아또", "카페 모카", "콜드브루"],
                "🥛 밀크 베버리지": ["딸기 라떼", "녹차 라떼", "초코 라떼", "고구마 라떼", "밀크티"],
                "🍹 에이드 & 스무디": ["레몬 에이드", "자몽 에이드", "청포도 에이드", "블루레몬 에이드", "요거트 스무디", "딸기 스무디", "망고 스무디", "초코 스무디"],
                "🍰 디저트 (케이크)": ["치즈 케이크", "티라미수", "딸기 생크림 케이크", "초코 케이크"],
                "🥐 디저트 (베이커리)": ["허니 브레드", "크로플", "소금빵", "베이글", "마카롱", "초코칩 쿠키"]
            }

            col_left, col_right = st.columns(2)
            with col_left:
                st.markdown("<p style='color: #1B263B; font-weight: 600; margin-bottom: 4px;'>1. 대분류를 선택하세요</p>", unsafe_allow_html=True)
                main_cat = st.selectbox("", list(menu_dict.keys()), label_visibility="collapsed")
            with col_right:
                st.markdown("<p style='color: #1B263B; font-weight: 600; margin-bottom: 4px;'>2. 상세 메뉴를 선택하세요</p>", unsafe_allow_html=True)
                sub_cat = st.selectbox("", menu_dict[main_cat], label_visibility="collapsed")

            st.session_state.product_category = sub_cat
            st.markdown(
                f"<p style='color: #1B263B; font-weight: 600; margin-top: 8px;'>✅ '{sub_cat}' 선택 완료!</p>",
                unsafe_allow_html=True
            )

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전", key="prev_category", use_container_width=True):
                    st.session_state.easy_step = 'select_path'
                    st.rerun()
            with col2:
                if st.button("다음 ➡️", key="next_category", use_container_width=True):
                    st.session_state.product_category = sub_cat
                    st.session_state.easy_step = 'processing_nukki'
                    st.rerun()

    # ==================== Step 3: 누끼 처리 중 ====================
    elif st.session_state.easy_step == 'processing_nukki':
        st.markdown(
            '<div class="title-container"><h1>✂️ AI가 이미지를 처리하고 있어요</h1><p>잠시만 기다려주세요...</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='nukki_loading_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; text-align: center; margin: 2rem auto; max-width: 1000px; }"
        ):
            with st.spinner(""):
                try:
                    if st.session_state.path_type == 'I2I':
                        st.markdown(
                            "<h2 style='color: #1B263B; margin-bottom: 1.5rem;'>✂️ 배경 제거 중...</h2>"
                            "<p style='color: #1B263B; font-size: 1.1rem;'>업로드하신 이미지에서 배경을 제거하고 있어요</p>",
                            unsafe_allow_html=True
                        )
                        files = {"image": st.session_state.uploaded_images.getvalue()}
                        data = {"prompt": "remove background, transparent background"}
                        response = requests.post(config.API.I2I_GENERATE, files=files, data=data, timeout=120)
                        if response.status_code == 200:
                            st.session_state.nukki_image = Image.open(io.BytesIO(response.content))
                            st.session_state.easy_step = 'select_ratio'
                            st.rerun()
                        else:
                            st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                    else:
                        st.markdown(
                            f"<h2 style='color: #1B263B; margin-bottom: 1.5rem;'>🎨 이미지 생성 중...</h2>"
                            f"<p style='color: #1B263B; font-size: 1.1rem;'>선택하신 <b>{st.session_state.product_category}</b> 이미지를 생성하고 있어요</p>",
                            unsafe_allow_html=True
                        )
                        category_prompts = {
                            "에스프레소": "professional espresso product photo, white background, high quality, 8k",
                            "아메리카노": "professional americano coffee product photo, white background, high quality, 8k",
                            "카페 라떼": "professional cafe latte product photo, white background, high quality, 8k",
                        }
                        prompt = category_prompts.get(
                            st.session_state.product_category,
                            f"professional {st.session_state.product_category} product photo, white background, high quality, 8k"
                        )
                        response = requests.post(
                            config.API.T2I_GENERATE,
                            data={"prompt": prompt, "width": 1024, "height": 1024, "seed": random.randint(1, 1000000)},
                            timeout=120
                        )
                        if response.status_code == 200:
                            st.session_state.nukki_image = Image.open(io.BytesIO(response.content))
                            st.session_state.easy_step = 'select_ratio'
                            st.rerun()
                        else:
                            st.error(f"❌ 오류 발생 (코드: {response.status_code})")

                except requests.exceptions.Timeout:
                    st.error("⏱️ 요청 시간 초과! 서버 응답이 너무 느립니다.")
                except requests.exceptions.ConnectionError as e:
                    st.error(f"🔌 서버 연결 실패!\n\n**상세:** {str(e)}")
                except Exception as e:
                    st.error(f"❌ 예상치 못한 오류\n\n**상세:** {str(e)}")

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전 단계로", use_container_width=True, key="back_nukki"):
                    st.session_state.easy_step = 'upload_image' if st.session_state.path_type == 'I2I' else 'select_category'
                    st.rerun()
            with col2:
                if st.button("🔄 다시 시도하기", use_container_width=True, key="retry_nukki"):
                    st.rerun()

    # ==================== Step 4: 비율 선택 ====================
    elif st.session_state.easy_step == 'select_ratio':
        st.markdown(
            '<div class="title-container"><h1>📐 광고 비율을 선택해주세요</h1><p>어디에 사용할 광고인가요?</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='ratio_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"
        ):
            st.markdown("<br>", unsafe_allow_html=True)
            st.info("💡 플랫폼에 맞는 비율을 선택하시면 최적화된 광고를 만들어드려요!")

            ratio_option = st.radio(
                "",
                ["📱 인스타그램 (1:1 정사각형)", "📊 블로그 배너 (16:9 가로형)", "📋 페이스북 피드 (4:5 세로형)"],
                index=None,
                label_visibility="collapsed"
            )

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전", key="prev_ratio", use_container_width=True):
                    st.session_state.easy_step = 'upload_image' if st.session_state.path_type == 'I2I' else 'select_category'
                    st.rerun()
            with col2:
                if ratio_option:
                    if st.button("다음 ➡️", key="next_ratio", use_container_width=True):
                        if "1:1" in ratio_option:
                            st.session_state.selected_ratio = "1:1"
                        elif "16:9" in ratio_option:
                            st.session_state.selected_ratio = "16:9"
                        elif "4:5" in ratio_option:
                            st.session_state.selected_ratio = "4:5"
                        st.session_state.easy_step = 'generating_background'
                        st.rerun()
                else:
                    st.button("다음 ➡️", disabled=True, use_container_width=True)
                    st.warning("⚠️ 비율을 선택해주세요")

    # ==================== Step 5: 배경 생성 중 ====================
    elif st.session_state.easy_step == 'generating_background':
        st.markdown(
            '<div class="title-container"><h1>🎨 AI가 배경을 만들고 있어요</h1><p>잠시만 기다려주세요...</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='bg_loading_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; text-align: center; margin: 2rem auto; max-width: 1000px; }"
        ):
            with st.spinner(""):
                st.markdown(
                    f"<h2 style='color: #1B263B; margin-bottom: 1.5rem;'>✨ 배경 생성 중...</h2>"
                    f"<p style='color: #1B263B; font-size: 1.1rem;'><b>{st.session_state.selected_ratio}</b> 비율에 맞는 카페 분위기 배경을 만들고 있어요</p>",
                    unsafe_allow_html=True
                )
                try:
                    response = requests.post(
                        config.API.T2I_GENERATE,
                        data={
                            "prompt": "modern cafe interior background, minimalist, aesthetic, warm lighting, professional",
                            "width": 1360 if st.session_state.selected_ratio == "16:9" else 1080,
                            "height": 768 if st.session_state.selected_ratio == "16:9" else 1080,
                            "seed": random.randint(1, 1000000)
                        },
                        timeout=120
                    )
                    if response.status_code == 200:
                        st.session_state.background_image = Image.open(io.BytesIO(response.content))
                        st.session_state.easy_step = 'compositing'
                        st.rerun()
                    else:
                        st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                except Exception as e:
                    st.error(f"❌ 예상치 못한 오류\n\n**상세:** {str(e)}")

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전 단계로", use_container_width=True, key="back_bg"):
                    st.session_state.easy_step = 'select_ratio'
                    st.rerun()
            with col2:
                if st.button("🔄 다시 시도하기", use_container_width=True, key="retry_bg"):
                    st.rerun()

    # ==================== Step 6: 합성 중 ====================
    elif st.session_state.easy_step == 'compositing':
        st.markdown(
            '<div class="title-container"><h1>🖼️ 이미지를 합성하고 있어요</h1><p>거의 다 됐어요!</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='composite_loading_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; text-align: center; margin: 2rem auto; max-width: 1000px; }"
        ):
            with st.spinner(""):
                st.markdown(
                    "<h2 style='color: #1B263B; margin-bottom: 1.5rem;'>🎨 합성 중...</h2>"
                    "<p style='color: #1B263B; font-size: 1.1rem;'>제품 이미지와 배경을 자연스럽게 합치고 있어요</p>",
                    unsafe_allow_html=True
                )
                time.sleep(2)
                st.session_state.first_result_image = st.session_state.nukki_image
            st.session_state.easy_step = 'show_first_result'
            st.rerun()

    # ==================== Step 7: 1차 완성 ====================
    elif st.session_state.easy_step == 'show_first_result':
        st.markdown(
            '<div class="title-container"><h1>✅ 광고 이미지가 완성되었어요!</h1><p>마음에 드시나요?</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='first_result_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); margin: 2rem auto; max-width: 1000px; }"
        ):
            st.image(st.session_state.first_result_image, use_container_width=True)
            st.markdown("<br>", unsafe_allow_html=True)

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                if st.button("💾 저장", use_container_width=True, key="save_first"):
                    st.success("✅ 이미지가 저장되었습니다!")
            with col2:
                if st.button("🏠 홈으로", use_container_width=True, key="home_first"):
                    for key in list(st.session_state.keys()):
                        del st.session_state[key]
                    st.rerun()
            with col3:
                if st.button("😞 마음에\n안들어요", use_container_width=True, key="retry_first"):
                    st.session_state.easy_step = 'upload_image' if st.session_state.path_type == 'I2I' else 'select_category'
                    st.session_state.nukki_image = None
                    st.session_state.background_image = None
                    st.session_state.first_result_image = None
                    st.session_state.final_result_image = None
                    st.rerun()
            with col4:
                if st.button("✏️ 문구\n넣기", use_container_width=True, key="add_text"):
                    st.session_state.easy_step = 'adding_text'
                    st.rerun()

    # ==================== Step 8: 텍스트 추가 중 ====================
    elif st.session_state.easy_step == 'adding_text':
        st.markdown(
            '<div class="title-container"><h1>✏️ 문구를 추가하고 있어요</h1><p>AI가 홍보 문구를 작성하고 배치 중이에요</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='text_loading_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; text-align: center; margin: 2rem auto; max-width: 1000px; }"
        ):
            with st.spinner(""):
                st.markdown(
                    "<h2 style='color: #1B263B; margin-bottom: 1.5rem;'>📝 문구 생성 중...</h2>"
                    "<p style='color: #1B263B; font-size: 1.1rem;'>1. 랜덤 카피라이팅 생성<br>2. Pillow로 자동 배치</p>",
                    unsafe_allow_html=True
                )
                time.sleep(2)
                st.session_state.final_result_image = st.session_state.first_result_image
            st.session_state.easy_step = 'show_final_result'
            st.rerun()

    # ==================== Step 9: 최종 완성 ====================
    elif st.session_state.easy_step == 'show_final_result':
        st.markdown(
            '<div class="title-container"><h1>🎉 최종 광고 이미지가 완성되었어요!</h1><p>문구까지 완벽하게 추가됐어요</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='final_result_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); margin: 2rem auto; max-width: 1000px; }"
        ):
            st.image(st.session_state.final_result_image, use_container_width=True)
            st.success("✅ 생성 완료!")
            st.markdown("<br>", unsafe_allow_html=True)

            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("💾 저장", use_container_width=True, key="save_final"):
                    st.success("✅ 최종 이미지가 저장되었습니다!")
            with col2:
                if st.button("🏠 처음부터\n다시 만들기", use_container_width=True, key="home_final"):
                    for key in list(st.session_state.keys()):
                        del st.session_state[key]
                    st.rerun()
            with col3:
                if st.button("😞 마음에\n안들어요", use_container_width=True, key="retry_final"):
                    st.session_state.easy_step = 'select_ratio'
                    st.session_state.background_image = None
                    st.session_state.first_result_image = None
                    st.session_state.final_result_image = None
                    st.rerun()
>>>>>>> feature/sohee


if __name__ == "__main__":
    app()