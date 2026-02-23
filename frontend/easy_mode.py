# frontend/easy_mode.py
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from PIL import Image
import requests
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
    st.markdown("""
        <style>
        [data-testid="stAppViewContainer"] {
            background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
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

    # ==================== Step 0: 홈 화면 ====================
    if st.session_state.easy_step == 'home':
        st.markdown(
            "<div class='title-container'><h1 style='font-size: 4rem; margin-bottom: 0;'>☕ AdGen</h1><p style='font-size: 1.4rem;'>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>",
            unsafe_allow_html=True)
        _, col, _ = st.columns([1.2, 1.8, 1.2])
        with col:
            with stylable_container(key='main_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.4); backdrop-filter: blur(15px); padding: 3rem; border-radius: 25px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); }"):
                st.markdown(
                    '<div class="navy-text"><h4>🎯 이지 모드의 특징</h4><p>1. AI가 자동으로 배경 생성<br>2. 홍보 문구도 자동 작성<br>3. 클릭 한 번이면 완성</p><hr><h4>⏱️ 소요 시간: 약 3분</h4><p>복잡한 설정 없이 빠르게 광고물을 만들 수 있어요!</p></div>',
                    unsafe_allow_html=True)
                if st.button("🚀 이지 모드 시작하기", use_container_width=True):
                    st.session_state.easy_step = 'select_path'
                    st.rerun()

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


if __name__ == "__main__":
    app()