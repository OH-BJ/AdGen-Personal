# easy_mode.py
# AdGen 이지 모드만 구현한 ver입니다.

import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from PIL import Image
import requests
import time
import io
import random
import config  # <--- config.py가 같은 폴더에 있어야 합니다.


def app():
    # ==================== CSS 스타일 (app.py와 동일) ====================
    st.markdown("""
        <style>
        /* 전체 배경 - 카페 이미지 */
        [data-testid="stAppViewContainer"] {
            background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }

        /* 헤더, 푸터 숨기기 */
        #MainMenu, footer, header {display: none !important;}

        /* 메인 타이틀 스타일 */
        .title-container {
            text-align: center;
            color: white;
            text-shadow: 2px 2px 8px rgba(0,0,0,0.5);
            margin-bottom: 2rem;
        }

        .title-container h1 {
            font-size: 3rem !important;
            font-weight: 800 !important;
            margin-bottom: 1rem !important;
        }

        /* 카드 내 네이비 텍스트 스타일 */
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

        /* 빨간 그라데이션 버튼 스타일 */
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

        /* 라디오 버튼 텍스트 스타일 */
        div[data-testid="stRadio"] label p,
        div[data-testid="stRadio"] label span,
        div[data-testid="stRadio"] label div,
        div[data-testid="stRadio"] p {
            color: #1B263B !important;
            font-size: 1.3rem !important;
            font-weight: 600 !important;
        }

        /* info 박스 스타일 */
        div[data-testid="stAlert"] {
            background-color: rgba(33, 150, 243, 0.2) !important;
            backdrop-filter: blur(5px) !important;
            border-radius: 15px !important;
            border: none !important;
        }

        div[data-testid="stAlert"] > div {
            background-color: transparent !important;
        }

        div[data-testid="stAlert"] p {
            color: #0D47A1 !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
        }
        </style>
    """, unsafe_allow_html=True)

    # ==================== Session State 초기화 ====================
    # 현재 어느 단계에 있는지 추적하는 변수
    if 'easy_step' not in st.session_state:
        st.session_state.easy_step = 'home'

    # 사용자가 선택한 경로 (I2I: 이미지 있음 / T2I: 이미지 없음)
    if 'path_type' not in st.session_state:
        st.session_state.path_type = None

    # I2I 경로: 업로드한 이미지 파일들
    if 'uploaded_images' not in st.session_state:
        st.session_state.uploaded_images = []

    # T2I 경로: 선택한 제품 카테고리
    if 'product_category' not in st.session_state:
        st.session_state.product_category = None

    # 백엔드에서 받은 누끼 처리된 이미지 URL
    if 'nukki_image' not in st.session_state:
        st.session_state.nukki_image = None

    # 사용자가 선택한 비율 (1:1, 16:9, 4:5)
    if 'selected_ratio' not in st.session_state:
        st.session_state.selected_ratio = None

    # 백엔드에서 생성한 랜덤 배경 이미지 URL
    if 'background_image' not in st.session_state:
        st.session_state.background_image = None

    # 배경 + 누끼 합성한 1차 완성 이미지 URL
    if 'first_result_image' not in st.session_state:
        st.session_state.first_result_image = None

    # 텍스트까지 추가한 최종 완성 이미지 URL
    if 'final_result_image' not in st.session_state:
        st.session_state.final_result_image = None

    # ==================== Step 0: 홈 화면 (이지 모드 소개) ====================
    if st.session_state.easy_step == 'home':
        st.markdown("""
            <div class="title-container">
                <h1>✨ 이지 모드</h1>
                <p style='font-size: 1.3rem; color: #ddd;'>간단하게, 빠르게 광고를 만들어드려요</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2.5, 1])

        with col2:
            with stylable_container(
                    key='home_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown('<div class="navy-text">', unsafe_allow_html=True)

                st.markdown('<h4>🎯 이지 모드의 특징</h4>', unsafe_allow_html=True)
                st.markdown("""
                1. **자동 배경 생성** - AI가 알아서 예쁜 배경을 만들어요
                2. **자동 문구 생성** - 홍보 카피라이팅도 자동으로!
                3. **빠른 완성** - 클릭 몇 번이면 광고 완성!
                """)

                st.divider()

                st.markdown('<h4>⏱️ 소요 시간: 약 3분</h4>', unsafe_allow_html=True)
                st.markdown("복잡한 설정 없이 빠르게 광고물을 만들고 싶을 때 추천해요!")

                st.markdown('</div>', unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)

                # 시작하기 버튼
                col_left, col_center, col_right = st.columns([1, 3, 1])
                with col_center:
                    if st.button("🚀 이지 모드 시작하기", use_container_width=True):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()

    # ==================== Step 1: 경로 선택 (I2I vs T2I) ====================
    elif st.session_state.easy_step == 'select_path':
        st.markdown("""
            <div class="title-container">
                <h1>📸 제품 사진이 있나요?</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>상황에 맞는 경로를 선택해주세요</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            with stylable_container(
                    key='path_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown('<div class="navy-text">', unsafe_allow_html=True)

                # 경로 선택 라디오 버튼
                path_option = st.radio(
                    "",
                    [
                        "📷 제품 사진이 있어요 (직접 촬영한 사진 업로드)",
                        "🎨 사진이 없어요 (AI가 제품 이미지 생성)"
                    ],
                    index=None,
                    label_visibility="collapsed"
                )

                # 선택에 따른 설명 표시
                if path_option and "있어요" in path_option:
                    st.info("💡 촬영하신 제품 사진을 업로드하시면, AI가 배경을 제거하고 새로운 배경과 합성해드려요!")
                elif path_option and "없어요" in path_option:
                    st.info("💡 제품 카테고리를 선택하시면, AI가 제품 이미지부터 생성해드려요!")

                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])

                with col_btn1:
                    if st.button("← 이전", key="prev_path", use_container_width=True):
                        st.session_state.easy_step = 'home'
                        st.rerun()

                with col_btn2:
                    if path_option:
                        if st.button("다음 →", key="next_path", use_container_width=True):
                            # 경로 저장
                            if "있어요" in path_option:
                                st.session_state.path_type = 'I2I'
                                st.session_state.easy_step = 'upload_image'
                            else:
                                st.session_state.path_type = 'T2I'
                                st.session_state.easy_step = 'select_category'
                            st.rerun()
                    else:
                        st.button("다음 →", disabled=True, use_container_width=True)
                        if not path_option:
                            st.warning("⚠️ 경로를 선택해주세요")

    # ==================== Step 2-1: I2I 경로 - 이미지 업로드 ====================
    elif st.session_state.easy_step == 'upload_image':
        st.markdown("""
            <div class="title-container">
                <h1>📸 제품 사진을 업로드해주세요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>배경을 제거하고 새롭게 만들어드릴게요</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            with stylable_container(
                    key='upload_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown('<div class="navy-text">', unsafe_allow_html=True)

                # 촬영 가이드
                st.markdown('<h4>📸 촬영 가이드</h4>', unsafe_allow_html=True)
                st.markdown("""
                • 밝은 조명에서 촬영해주세요
                • 제품이 화면 중앙에 오도록 해주세요
                • 배경은 단순할수록 좋아요
                """)

                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

                # 파일 업로드
                uploaded_files = st.file_uploader(
                    "이미지 선택 (1장만 업로드)",
                    type=['png', 'jpg', 'jpeg'],
                    accept_multiple_files=False  # 이지 모드는 1장만
                )

                # 업로드된 이미지 미리보기
                if uploaded_files:
                    st.markdown("#### 📋 업로드된 이미지")
                    st.image(Image.open(uploaded_files), use_container_width=True)

                st.markdown("<br>", unsafe_allow_html=True)

                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])

                with col_btn1:
                    if st.button("← 이전", key="prev_upload", use_container_width=True):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()

                with col_btn2:
                    if uploaded_files:
                        if st.button("다음 →", key="next_upload", use_container_width=True):
                            st.session_state.uploaded_images = uploaded_files
                            st.session_state.easy_step = 'processing_nukki'
                            st.rerun()
                    else:
                        st.button("다음 →", disabled=True, use_container_width=True)
                        if not uploaded_files:
                            st.warning("⚠️ 이미지를 업로드해주세요")

    # ==================== Step 2-2: T2I 경로 - 제품 카테고리 선택 ====================
    elif st.session_state.easy_step == 'select_category':
        st.markdown("""
            <div class="title-container">
                <h1>🥐 어떤 제품을 홍보하시나요?</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>카테고리를 선택하시면 AI가 이미지를 생성해드려요</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            with stylable_container(
                    key='category_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown('<div class="navy-text">', unsafe_allow_html=True)

                # 카테고리 선택
                category = st.radio(
                    "",
                    [
                        "☕ 커피/음료",
                        "🥐 베이커리",
                        "🍰 케이크/디저트",
                        "🍝 브런치/식사"
                    ],
                    index=None,
                    label_visibility="collapsed"
                )

                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])

                with col_btn1:
                    if st.button("← 이전", key="prev_category", use_container_width=True):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()

                with col_btn2:
                    if category:
                        if st.button("다음 →", key="next_category", use_container_width=True):
                            st.session_state.product_category = category
                            st.session_state.easy_step = 'processing_nukki'
                            st.rerun()
                    else:
                        st.button("다음 →", disabled=True, use_container_width=True)
                        if not category:
                            st.warning("⚠️ 카테고리를 선택해주세요")

    # ==================== Step 3: 누끼 처리 중 ====================

    elif st.session_state.easy_step == 'processing_nukki':
        st.markdown("""
            <div class="title-container">
                <h1>✂️ AI가 이미지를 처리하고 있어요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>잠시만 기다려주세요...</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            with stylable_container(
                    key='nukki_loading_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.6);
                    backdrop-filter: blur(20px);
                    padding: 4rem;
                    border-radius: 25px;
                    text-align: center;
                }
                """
            ):
                # 백엔드 API 주소
                API_URL = "http://35.226.245.91:8000"

                with st.spinner(""):
                    try:
                        # I2I: 누끼 처리 (업로드한 이미지에서 배경 제거)
                        if st.session_state.path_type == 'I2I':
                            st.markdown("""
                                <div style='text-align: center;'>
                                    <h2 style='color: #1B263B; font-size: 1.8rem;'>✂️ 배경 제거 중...</h2>
                                    <p style='color: #1B263B; font-size: 1.1rem; margin-top: 1rem;'>
                                        업로드하신 이미지에서 배경을 제거하고 있어요
                                    </p>
                                </div>
                            """, unsafe_allow_html=True)

                            # I2I API 호출
                            files = {"image": st.session_state.uploaded_images.getvalue()}
                            data = {"prompt": "remove background, transparent background"}

                            response = requests.post(
                                config.API.I2I_GENERATE,  # 변경됨
                                files=files,
                                data=data,
                                timeout=120
                            )

                            if response.status_code == 200:
                                st.session_state.nukki_image = Image.open(io.BytesIO(response.content))
                                st.session_state.easy_step = 'select_ratio'
                                st.rerun()
                            elif response.status_code == 422:
                                st.error("❌ 이미지 형식 오류")
                                st.warning("업로드하신 이미지 파일이 올바르지 않아요. PNG, JPG 파일인지 확인해주세요.")
                            elif response.status_code == 500:
                                st.error("❌ 서버 처리 오류")
                                st.warning("서버에서 이미지를 처리하는 중 문제가 발생했어요. 잠시 후 다시 시도해주세요.")
                            else:
                                st.error(f"❌ 알 수 없는 오류 (코드: {response.status_code})")
                                with st.expander("🔍 상세 정보 (개발자용)"):
                                    st.code(response.text)

                        # T2I: 이미지 생성
                        else:
                            st.markdown("""
                                <div style='text-align: center;'>
                                    <h2 style='color: #1B263B; font-size: 1.8rem;'>🎨 이미지 생성 중...</h2>
                                    <p style='color: #1B263B; font-size: 1.1rem; margin-top: 1rem;'>
                                        선택하신 <b>{}</b> 이미지를 생성하고<br>
                                        배경을 제거하고 있어요
                                    </p>
                                </div>
                            """.format(st.session_state.product_category), unsafe_allow_html=True)

                            # 카테고리별 프롬프트
                            category_prompts = {
                                "☕ 커피/음료": "professional coffee drink product photo, white background, high quality, 8k",
                                "🥐 베이커리": "professional bakery product photo, white background, high quality, 8k",
                                "🍰 케이크/디저트": "professional dessert product photo, white background, high quality, 8k",
                                "🍝 브런치/식사": "professional brunch food photo, white background, high quality, 8k"
                            }

                            prompt = category_prompts.get(
                                st.session_state.product_category,
                                "professional product photo, white background, high quality"
                            )

                            # 랜덤 seed 생성
                            random_seed = random.randint(1, 1000000)

                            # T2I API 호출
                            response = requests.post(
                                config.API.T2I_GENERATE,  # 변경됨
                                data={
                                    "prompt": prompt,
                                    "width": 1024,
                                    "height": 1024,
                                    "seed": random_seed
                                },
                                timeout=120
                            )

                            if response.status_code == 200:
                                st.session_state.nukki_image = Image.open(io.BytesIO(response.content))
                                st.session_state.easy_step = 'select_ratio'
                                st.rerun()
                            elif response.status_code == 422:
                                st.error("❌ 요청 형식 오류")
                                st.warning("서버가 요청을 이해하지 못했어요. 개발팀에 문의해주세요.")
                            elif response.status_code == 500:
                                st.error("❌ 서버 처리 오류")
                                st.warning("AI 이미지 생성 중 문제가 발생했어요. 다른 카테고리를 선택해보시거나 잠시 후 다시 시도해주세요.")
                            else:
                                st.error(f"❌ 알 수 없는 오류 (코드: {response.status_code})")
                                with st.expander("🔍 상세 정보 (개발자용)"):
                                    st.code(response.text)

                    except requests.exceptions.Timeout:
                        st.error("⏱️ 요청 시간 초과!")
                        st.warning("""
                            AI가 이미지를 생성하는 데 시간이 너무 오래 걸렸어요.  
                            서버가 바쁠 수 있으니 잠시 후 다시 시도해주세요.
                        """)

                    except requests.exceptions.ConnectionError:
                        st.error("🔌 서버 연결 실패!")
                        st.warning("""
                            백엔드 서버에 연결할 수 없어요.  
                            - 서버가 실행 중인지 확인해주세요  
                            - 인터넷 연결을 확인해주세요
                        """)

                    except Exception as e:
                        st.error("❌ 예상치 못한 오류 발생")
                        st.warning("알 수 없는 문제가 발생했어요. 잠시 후 다시 시도해주세요.")
                        with st.expander("🔍 상세 정보 (개발자용)"):
                            st.code(str(e))

                # 에러 발생 시에만 재시도 버튼 표시
                st.markdown("<br>", unsafe_allow_html=True)
                col_retry1, col_retry2, col_retry3 = st.columns([1, 2, 1])
                with col_retry2:
                    if st.button("🔄 다시 시도하기", use_container_width=True, key="retry_nukki"):
                        st.rerun()

                    if st.button("← 이전 단계로", use_container_width=True, key="back_nukki"):
                        if st.session_state.path_type == 'I2I':
                            st.session_state.easy_step = 'upload_image'
                        else:
                            st.session_state.easy_step = 'select_category'
                        st.rerun()

    # ==================== Step 4: 비율 선택 ====================
    elif st.session_state.easy_step == 'select_ratio':
        st.markdown("""
            <div class="title-container">
                <h1>📐 광고 비율을 선택해주세요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>어디에 사용할 광고인가요?</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            with stylable_container(
                    key='ratio_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown('<div class="navy-text">', unsafe_allow_html=True)

                st.info("💡 플랫폼에 맞는 비율을 선택하시면 최적화된 광고를 만들어드려요!")

                # 비율 선택 라디오 버튼
                ratio_option = st.radio(
                    "",
                    [
                        "📱 인스타그램 (1:1 정사각형)",
                        "📊 블로그 배너 (16:9 가로형)",
                        "📋 페이스북 피드 (4:5 세로형)"
                    ],
                    index=None,
                    label_visibility="collapsed"
                )

                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])

                with col_btn1:
                    if st.button("← 이전", key="prev_ratio", use_container_width=True):
                        # 경로에 따라 이전 단계가 다름
                        if st.session_state.path_type == 'I2I':
                            st.session_state.easy_step = 'upload_image'
                        else:
                            st.session_state.easy_step = 'select_category'
                        st.rerun()

                with col_btn2:
                    if ratio_option:
                        if st.button("다음 →", key="next_ratio", use_container_width=True):
                            # 비율 저장
                            if "1:1" in ratio_option:
                                st.session_state.selected_ratio = "1:1"
                            elif "16:9" in ratio_option:
                                st.session_state.selected_ratio = "16:9"
                            elif "4:5" in ratio_option:
                                st.session_state.selected_ratio = "4:5"

                            st.session_state.easy_step = 'generating_background'
                            st.rerun()
                    else:
                        st.button("다음 →", disabled=True, use_container_width=True)
                        if not ratio_option:
                            st.warning("⚠️ 비율을 선택해주세요")

    # ==================== Step 5: 랜덤 배경 생성 중 ====================
    elif st.session_state.easy_step == 'generating_background':
        st.markdown("""
            <div class="title-container">
                <h1>🎨 AI가 배경을 만들고 있어요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>잠시만 기다려주세요...</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            with stylable_container(
                    key='bg_loading_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.6);
                    backdrop-filter: blur(20px);
                    padding: 4rem;
                    border-radius: 25px;
                    text-align: center;
                }
                """
            ):
                with st.spinner(""):
                    st.markdown("""
                        <div style='text-align: center;'>
                            <h2 style='color: #1B263B; font-size: 1.8rem;'>✨ 배경 생성 중...</h2>
                            <p style='color: #1B263B; font-size: 1.1rem; margin-top: 1rem;'>
                                <b>{}</b> 비율에 맞는<br>
                                카페 분위기 배경을 만들고 있어요
                            </p>
                        </div>
                    """.format(st.session_state.selected_ratio), unsafe_allow_html=True)

                    try:
                        # 랜덤 seed 생성
                        random_seed = random.randint(1, 1000000)

                        # 배경 생성 API 호출
                        response = requests.post(
                            config.API.T2I_GENERATE,  # 변경됨
                            data={
                                "prompt": "modern cafe interior background, minimalist, aesthetic, warm lighting, professional",
                                "width": 1360 if st.session_state.selected_ratio == "16:9" else 1080,
                                "height": 768 if st.session_state.selected_ratio == "16:9" else 1080,
                                "seed": random_seed
                            },
                            timeout=120
                        )

                        if response.status_code == 200:
                            st.session_state.background_image = Image.open(io.BytesIO(response.content))
                            st.session_state.easy_step = 'compositing'
                            st.rerun()
                        elif response.status_code == 422:
                            st.error("❌ 요청 형식 오류")
                            st.warning("서버가 요청을 이해하지 못했어요. 개발팀에 문의해주세요.")
                        elif response.status_code == 500:
                            st.error("❌ 배경 생성 실패")
                            st.warning("AI가 배경을 만드는 중 문제가 발생했어요. 잠시 후 다시 시도해주세요.")
                        else:
                            st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                            with st.expander("🔍 상세 정보 (개발자용)"):
                                st.code(response.text)

                    except requests.exceptions.Timeout:
                        st.error("⏱️ 요청 시간 초과!")
                        st.warning("배경 생성에 시간이 너무 오래 걸렸어요. 다시 시도해주세요.")

                    except requests.exceptions.ConnectionError:
                        st.error("🔌 서버 연결 실패!")
                        st.warning("백엔드 서버에 연결할 수 없어요.")

                    except Exception as e:
                        st.error("❌ 예상치 못한 오류")
                        st.warning("알 수 없는 문제가 발생했어요. 잠시 후 다시 시도해주세요.")
                        with st.expander("🔍 상세 정보 (개발자용)"):
                            st.code(str(e))

                # 에러 시 재시도 버튼
                st.markdown("<br>", unsafe_allow_html=True)
                col_retry1, col_retry2, col_retry3 = st.columns([1, 2, 1])
                with col_retry2:
                    if st.button("🔄 다시 시도하기", use_container_width=True, key="retry_bg"):
                        st.rerun()

                    if st.button("← 이전 단계로", use_container_width=True, key="back_bg"):
                        st.session_state.easy_step = 'select_ratio'
                        st.rerun()

    # ==================== Step 6: 이미지 합성 중 (누끼 + 배경) ====================
    elif st.session_state.easy_step == 'compositing':
        st.markdown("""
            <div class="title-container">
                <h1>🖼️ 이미지를 합성하고 있어요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>거의 다 됐어요!</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            with stylable_container(
                    key='composite_loading_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.6);
                    backdrop-filter: blur(20px);
                    padding: 4rem;
                    border-radius: 25px;
                    text-align: center;
                }
                """
            ):
                with st.spinner(""):
                    st.markdown("""
                        <div style='text-align: center;'>
                            <h2 style='color: #1B263B; font-size: 1.8rem;'>🎨 합성 중...</h2>
                            <p style='color: #1B263B; font-size: 1.1rem; margin-top: 1rem;'>
                                제품 이미지와 배경을<br>
                                자연스럽게 합치고 있어요
                            </p>
                        </div>
                    """, unsafe_allow_html=True)

                    # 임시: 합성 API가 없으면 누끼 이미지 그대로 사용
                    time.sleep(2)
                    st.session_state.first_result_image = st.session_state.nukki_image

                    # TODO: 나중에 합성 API 생기면 이렇게!
                    # response = requests.post(
                    #     f"{API_URL}/generate/composite",
                    #     data={
                    #         "nukki_image": ...,
                    #         "background_image": ...,
                    #         "ratio": st.session_state.selected_ratio
                    #     }
                    # )

                st.session_state.easy_step = 'show_first_result'
                st.rerun()

    # ==================== Step 7: 1차 완성 이미지 보여주기 ====================
    elif st.session_state.easy_step == 'show_first_result':
        st.markdown("""
            <div class="title-container">
                <h1>✅ 광고 이미지가 완성되었어요!</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>마음에 드시나요?</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            with stylable_container(
                    key='first_result_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.6);
                    backdrop-filter: blur(20px);
                    padding: 4rem;
                    border-radius: 25px;
                    border: 2px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                }
                """
            ):
                # 1차 완성 이미지 표시
                st.image(st.session_state.first_result_image, use_container_width=True)

                st.markdown("<br>", unsafe_allow_html=True)

                # 4개 버튼 (저장 / 홈으로 / 마음에 안들어요 / 문구 넣기)
                col_opt1, col_opt2, col_opt3, col_opt4 = st.columns(4)

                with col_opt1:
                    if st.button("💾 저장", use_container_width=True, key="save_first"):
                        st.success("✅ 이미지가 저장되었습니다!")
                        # TODO: 다운로드 기능 구현
                        # - st.download_button 사용
                        # - 이미지 URL을 로컬로 다운로드 후 제공

                with col_opt2:
                    if st.button("🏠 홈으로", use_container_width=True, key="home_first"):
                        # 모든 상태 초기화하고 처음으로
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()

                with col_opt3:
                    if st.button("😞 마음에\n안들어요", use_container_width=True, key="retry_first"):
                        # 처음부터 다시 (제품 이미지도 재생성)
                        if st.session_state.path_type == 'I2I':
                            st.session_state.easy_step = 'upload_image'
                        else:
                            st.session_state.easy_step = 'select_category'

                        # 모든 생성 이미지 초기화
                        st.session_state.nukki_image = None
                        st.session_state.background_image = None
                        st.session_state.first_result_image = None
                        st.session_state.final_result_image = None
                        st.rerun()

                with col_opt4:
                    if st.button("✏️ 문구\n넣기", use_container_width=True, key="add_text"):
                        st.session_state.easy_step = 'adding_text'
                        st.rerun()

    # ==================== Step 8: 텍스트 추가 중 (랜덤 카피 생성 + Pillow 배치) ====================
    elif st.session_state.easy_step == 'adding_text':
        st.markdown("""
            <div class="title-container">
                <h1>✏️ 문구를 추가하고 있어요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>AI가 홍보 문구를 작성하고 배치 중이에요</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            with stylable_container(
                    key='text_loading_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.6);
                    backdrop-filter: blur(20px);
                    padding: 4rem;
                    border-radius: 25px;
                    text-align: center;
                }
                """
            ):
                with st.spinner(""):
                    st.markdown("""
                        <div style='text-align: center;'>
                            <h2 style='color: #1B263B; font-size: 1.8rem;'>📝 문구 생성 중...</h2>
                            <p style='color: #1B263B; font-size: 1.1rem; margin-top: 1rem;'>
                                1. 랜덤 카피라이팅 생성<br>
                                2. Pillow로 자동 배치
                            </p>
                        </div>
                    """, unsafe_allow_html=True)

                    # 임시: 텍스트 API가 없으면 1차 이미지 그대로 사용
                    time.sleep(2)
                    st.session_state.final_result_image = st.session_state.first_result_image

                    # TODO: 나중에 텍스트 API 생기면 이렇게!
                    # response = requests.post(
                    #     f"{API_URL}/generate/add-text",
                    #     data={
                    #         "image": ...,
                    #         "mode": "random",
                    #         "category": st.session_state.product_category
                    #     }
                    # )

                st.session_state.easy_step = 'show_final_result'
                st.rerun()

    # ==================== Step 9: 최종 완성 이미지 보여주기 ====================
    elif st.session_state.easy_step == 'show_final_result':
        st.markdown("""
            <div class="title-container">
                <h1>🎉 최종 광고 이미지가 완성되었어요!</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>문구까지 완벽하게 추가됐어요</p>
            </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 3, 1])

        with col2:
            with stylable_container(
                    key='final_result_card',
                    css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.6);
                    backdrop-filter: blur(20px);
                    padding: 4rem;
                    border-radius: 25px;
                    border: 2px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                }
                """
            ):
                # 최종 완성 이미지 표시
                st.image(st.session_state.final_result_image, use_container_width=True)

                st.markdown("<br>", unsafe_allow_html=True)

                # 3개 버튼 (저장 / 홈으로 / 마음에 안들어요)
                col_opt1, col_opt2, col_opt3 = st.columns(3)

                with col_opt1:
                    if st.button("💾 저장", use_container_width=True, key="save_final"):
                        st.success("✅ 최종 이미지가 저장되었습니다!")
                        # TODO: 다운로드 기능 구현

                with col_opt2:
                    if st.button("🏠 처음부터\n다시 만들기", use_container_width=True, key="home_final"):
                        # 모든 상태 초기화
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()

                with col_opt3:
                    if st.button("😞 마음에\n안들어요", use_container_width=True, key="retry_final"):
                        # 비율 선택 단계로 돌아가기 (처음부터 다시)
                        st.session_state.easy_step = 'select_ratio'
                        st.session_state.background_image = None
                        st.session_state.first_result_image = None
                        st.session_state.final_result_image = None
                        st.rerun()


# 이지 모드 단독 실행을 위해 필요하다면 아래 코드를 추가할 수 있습니다.
if __name__ == "__main__":
    app()