# easy_mode.py
# AdGen 이지 모드 - expert_mode.py 기준 디자인/레이아웃 완전 통일 버전

import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from PIL import Image
import requests
import time
import io
import random
import config


def inject_global_css():
    st.markdown("""
        <style>
        [data-testid="stAppViewContainer"] {
            background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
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
    if 'easy_product_name' not in st.session_state:
        st.session_state.easy_product_name = ""
    if 'easy_copy_tone' not in st.session_state:
        st.session_state.easy_copy_tone = "감성적인 (인스타 감성)"

    # ==================== Step 0: 홈 화면 ====================
    if st.session_state.easy_step == 'home':
        st.markdown(
            '<div class="title-container"><h1>🎨 AdGen Easy Mode</h1><p>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>',
            unsafe_allow_html=True
        )

        _, col, _ = st.columns([1, 2, 1])
        with col:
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
                    if st.button("🚀 이지 모드 시작하기", use_container_width=True):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()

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
                        font-size: 1.0rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        padding: 1.2rem !important;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                        height: 110px !important;
                        line-height: 1.8 !important;
                        white-space: pre-wrap !important;
                    }"""
                ):
                    if st.button("📤 네, 제품 사진이 있어요\n(사진 업로드)", use_container_width=True, key="path_i2i"):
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
                        font-size: 1.0rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        padding: 1.2rem !important;
                        box-shadow: 0 4px 15px rgba(79, 195, 247, 0.4) !important;
                        height: 110px !important;
                        line-height: 1.8 !important;
                        white-space: pre-wrap !important;
                    }"""
                ):
                    if st.button("🎨 아니요, AI가 만들어주세요\n(AI한테 맡기기)", use_container_width=True, key="path_t2i"):
                        st.session_state.path_type = 'T2I'
                        st.session_state.easy_step = 'select_category'
                        st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("⬅️ 이전", key="prev_select_path"):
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
                        st.session_state.easy_step = 'select_copy'
                        st.rerun()
                else:
                    st.button("다음 ➡️", disabled=True, use_container_width=True)
                    st.warning("⚠️ 이미지를 업로드해주세요")

    # ==================== Step 2-2: T2I - 카테고리 선택 ====================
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
                    st.session_state.easy_step = 'select_ratio'
                    st.rerun()

    # ==================== Step I2I 전용: 문구 설정 ====================
    elif st.session_state.easy_step == 'select_copy':
        st.markdown(
            '<div class="title-container"><h1>✍️ 홍보 문구를 설정해요</h1><p>간단히 입력하면 AI가 나머지를 완성해요!</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='easy_copy_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"
        ):
            _, col, _ = st.columns([0.2, 2, 0.2])
            with col:
                st.markdown("<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>📦 제품명</p>", unsafe_allow_html=True)
                st.session_state.easy_product_name = st.text_input(
                    "", placeholder="예: 시그니처 아메리카노",
                    value=st.session_state.easy_product_name,
                    label_visibility="collapsed"
                )

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("<p style='color:#1B263B; font-weight:700; font-size:1.1rem;'>🎨 홍보 문구 톤앤매너</p>", unsafe_allow_html=True)

                tones = ["감성적인 (인스타 감성)", "친근한 (단골 유도)", "위트있는 (B급 감성)", "전문적인 (신뢰감)"]
                tone_cols = st.columns(2)
                for idx, tone in enumerate(tones):
                    with tone_cols[idx % 2]:
                        is_selected = st.session_state.easy_copy_tone == tone
                        with stylable_container(
                            key=f"tone_btn_{idx}",
                            css_styles=f"""button {{
                                background: {'linear-gradient(135deg, #FF6B35, #FF9A3C)' if is_selected else 'rgba(200,200,200,0.5)'} !important;
                                color: {'white' if is_selected else '#1B263B'} !important;
                                border-radius: 12px !important;
                                font-weight: 700 !important;
                                border: none !important;
                                height: 55px !important;
                                font-size: 0.95rem !important;
                                box-shadow: {'0 4px 15px rgba(255, 107, 53, 0.4)' if is_selected else 'none'} !important;
                            }}"""
                        ):
                            if st.button(tone, key=f"tone_{idx}", use_container_width=True):
                                st.session_state.easy_copy_tone = tone
                                st.rerun()

                st.markdown("<br>", unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("⬅️ 이전", key="prev_copy", use_container_width=True):
                        st.session_state.easy_step = 'upload_image'
                        st.rerun()
                with col2:
                    if st.session_state.easy_product_name:
                        if st.button("다음 ➡️", key="next_copy", use_container_width=True):
                            st.session_state.easy_step = 'select_ratio'
                            st.rerun()
                    else:
                        st.button("다음 ➡️", disabled=True, use_container_width=True)
                        st.warning("⚠️ 제품명을 입력해주세요")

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
            '<div class="title-container"><h1>📐 이미지 비율을 선택하세요</h1></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='ratio_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(25px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"
        ):
            ratios = {
                "1:1":  {"desc": "인스타그램 피드",   "width": 80,  "height": 80},
                "4:5":  {"desc": "인스타그램 세로형",  "width": 72,  "height": 90},
                "16:9": {"desc": "유튜브, 블로그",     "width": 120, "height": 68},
            }

            cols = st.columns(3)
            for idx, (ratio, info) in enumerate(ratios.items()):
                with cols[idx]:
                    is_selected = st.session_state.selected_ratio == ratio
                    border_color = "#4A90D9" if is_selected else "#AAAAAA"
                    st.markdown(
                        f"""
                        <div style="display:flex; justify-content:center; align-items:center; margin-bottom:12px; height:110px;">
                            <div style="
                                width:{info['width']}px; height:{info['height']}px;
                                border: 3px solid {border_color};
                                border-radius: 6px;
                                background-color: {'#D6E8FA' if is_selected else '#E8E8E8'};
                                display:flex; align-items:center; justify-content:center;
                                color: {'#1B263B' if is_selected else '#888'};
                                font-weight: 700; font-size: 14px;
                            ">{ratio}</div>
                        </div>
                        <p style="text-align:center; color:#1B263B; font-weight:600; margin:0 0 8px 0;">{info['desc']}</p>
                        """,
                        unsafe_allow_html=True
                    )
                    with stylable_container(
                        key=f"btn_ratio_{ratio}",
                        css_styles="""button {
                            background: linear-gradient(135deg, #667eea, #764ba2) !important;
                            color: white !important;
                            border-radius: 16px !important;
                            font-size: 1.0rem !important;
                            font-weight: 700 !important;
                            border: none !important;
                            height: 50px !important;
                            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                        }"""
                    ):
                        if st.button(ratio, key=f"ratio_{ratio}", use_container_width=True):
                            st.session_state.selected_ratio = ratio
                            st.rerun()

            if st.session_state.selected_ratio:
                st.markdown(
                    f"<p style='color:#1B263B; font-weight:600; text-align:center; margin-top:20px;'>✅ {st.session_state.selected_ratio} 선택됨!</p>",
                    unsafe_allow_html=True
                )

            st.markdown("<br>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전", key="prev_ratio", use_container_width=True):
                    st.session_state.easy_step = 'upload_image' if st.session_state.path_type == 'I2I' else 'select_category'
                    st.rerun()
            with col2:
                if st.button("다음 ➡️", key="next_ratio", use_container_width=True, disabled=not st.session_state.selected_ratio):
                    st.session_state.easy_step = 'generating_background'
                    st.rerun()

    # ==================== Step 5: 배경 생성 중 ====================
    elif st.session_state.easy_step == 'generating_background':
        st.markdown(
            '<div class="title-container"><h1>🎨 AI가 광고를 만들고 있어요</h1><p>잠시만 기다려주세요...</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='bg_loading_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; text-align: center; margin: 2rem auto; max-width: 1000px; }"
        ):
            with st.spinner(""):
                st.markdown(
                    f"<h2 style='color: #1B263B; margin-bottom: 1.5rem;'>✨ 생성 중...</h2>"
                    f"<p style='color: #1B263B; font-size: 1.1rem;'><b>{st.session_state.selected_ratio}</b> 비율로 광고 이미지를 만들고 있어요</p>",
                    unsafe_allow_html=True
                )
                try:
                    data = {
                        "mode": st.session_state.path_type.lower(),
                        "ratio": st.session_state.selected_ratio,
                        "seed": random.randint(1, 1000000)
                    }

                    if st.session_state.path_type == 'T2I':
                        data["category"] = st.session_state.product_category
                        response = requests.post(
                            config.API.EASY_GENERATE,
                            data=data,
                            timeout=180
                        )
                    else:
                        files = {"image": st.session_state.uploaded_images.getvalue()}
                        response = requests.post(
                            config.API.EASY_GENERATE,
                            data=data,
                            files=files,
                            timeout=180
                        )

                    if response.status_code == 200:
                        st.session_state.first_result_image = Image.open(io.BytesIO(response.content))
                        st.session_state.easy_step = 'show_first_result'
                        st.rerun()
                    else:
                        st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                        st.error(f"요청 URL: {config.API.EASY_GENERATE}")
                        st.error(f"응답 내용: {response.text}")

                except requests.exceptions.Timeout:
                    st.error("⏱️ 요청 시간 초과! 서버 응답이 너무 느립니다.")
                except requests.exceptions.ConnectionError as e:
                    st.error(f"🔌 서버 연결 실패!\n\n**상세:** {str(e)}")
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

    # ==================== Step 7: 결과 화면 ====================
    elif st.session_state.easy_step == 'show_first_result':
        st.markdown(
            '<div class="title-container"><h1>🎉 완성되었습니다!</h1><p>마음에 드시나요?</p></div>',
            unsafe_allow_html=True
        )

        with stylable_container(
            key='first_result_card',
            css_styles="{ background-color: rgba(255, 255, 255, 0.7); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; box-shadow: 0 15px 40px rgba(0,0,0,0.3); margin: 2rem auto; max-width: 1000px; }"
        ):
            st.image(st.session_state.first_result_image, use_container_width=True)
            st.success("✅ 이지 모드로 제작한 광고 이미지가 준비되었습니다!")
            st.markdown("---")

            col1, col2, col3 = st.columns(3)
            with col1:
                with stylable_container(
                    key="btn_result_save",
                    css_styles="""button {
                        background: linear-gradient(135deg, #667eea, #764ba2) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 0.85rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        height: 60px !important;
                        white-space: nowrap !important;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                    }"""
                ):
                    if st.button("💾 저장", use_container_width=True, key="save_result"):
                        st.success("✅ 이미지가 저장되었습니다!")
            with col2:
                with stylable_container(
                    key="btn_result_home",
                    css_styles="""button {
                        background: linear-gradient(135deg, #667eea, #764ba2) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 0.85rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        height: 60px !important;
                        white-space: nowrap !important;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                    }"""
                ):
                    if st.button("🏠 홈으로", use_container_width=True, key="home_result"):
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
            with col3:
                with stylable_container(
                    key="btn_result_retry",
                    css_styles="""button {
                        background: linear-gradient(135deg, #667eea, #764ba2) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 0.85rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        height: 60px !important;
                        white-space: nowrap !important;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                    }"""
                ):
                    if st.button("🎰 다시 뽑기", use_container_width=True, key="retry_result"):
                        st.session_state.first_result_image = None
                        st.session_state.easy_step = 'generating_background'
                        st.rerun()


if __name__ == "__main__":
    app()