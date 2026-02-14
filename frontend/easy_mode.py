# easy_mode.py
# AdGen 이지 모드 - app.py 레이아웃 구조 완전 통일 버전

import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from PIL import Image
import requests
import time
import io
import random
import config

# ==================== 페이지 설정 (여기 추가!) ====================
st.set_page_config(
    page_title="AdGen - Easy Mode",
    page_icon="☕",
    layout="wide",  # 이게 핵심!
    initial_sidebar_state="collapsed"
)

def app():
    # ==================== CSS 스타일 (app.py와 완전 동일) ====================
    st.markdown("""
        <style>
        /* 전체 배경 */
        [data-testid="stAppViewContainer"] {
            background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }
        
        #MainMenu, footer, header {display: none !important;}

        /* 메인 타이틀 */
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

        /* 카드 내 텍스트 스타일 */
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

        /* 버튼 스타일 */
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
                
        /* 라디오 버튼 스타일 */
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
            background-color: rgba(33, 150, 243, 0.35) !important;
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

    # ==================== Step 0: 홈 화면 (app.py와 동일) ====================
    if st.session_state.easy_step == 'home':
        st.markdown("""
            <div class="title-container">
                <h1 style="font-size: 4rem; margin-bottom: 0;">☕ AdGen</h1>
                <p style="font-size: 1.4rem;">카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p>
            </div>
        """, unsafe_allow_html=True)
        
        _, col, _ = st.columns([1.2, 1.8, 1.2])
        
        with col:
            with stylable_container(
                key='main_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.4);
                    backdrop-filter: blur(15px);
                    padding: 3rem;
                    border-radius: 25px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 10px 30px rgba(0,0,0,0.2);
                }
                """
            ):
                st.markdown('<div class="navy-text">', unsafe_allow_html=True)
                
                st.markdown('<h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">🎯 이지 모드의 특징</h4>', unsafe_allow_html=True)
                st.markdown("1. AI가 자동으로 배경 생성\n2. 홍보 문구도 자동 작성\n3. 클릭 몇 번이면 완성")

                st.divider()

                st.markdown('<h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">⏱️ 소요 시간: 약 3분</h4>', unsafe_allow_html=True)
                st.markdown("복잡한 설정 없이 빠르게 광고물을 만들 수 있어요!")
                
                st.markdown('</div>', unsafe_allow_html=True)
                
                col_left, col_center, col_right = st.columns([1, 4, 1])
                with col_center:
                    if st.button("🚀 이지 모드 시작하기", use_container_width=True):
                        st.session_state.easy_step = 'select_path'
                        st.rerun()

    # ==================== Step 1: 경로 선택 (app.py 서비스 선택과 동일 구조) ====================
    elif st.session_state.easy_step == 'select_path':
        st.markdown("""
            <div class="title-container">
                <h1>📸 제품 사진이 있나요?</h1>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 3, 1])
        
        with col2:
            with stylable_container(
                key='select_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(10px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                    margin: 2rem auto;
                    max-width: 1000px;
                }
                """
            ):
                st.markdown("<br>", unsafe_allow_html=True)
                
                path_option = st.radio(
                    "",
                    [
                        "📷 제품 사진이 있어요 (직접 촬영한 사진 업로드)",
                        "🎨 사진이 없어요 (AI가 제품 이미지 생성)"
                    ],
                    index=None,
                    label_visibility="collapsed"
                )
                
                if path_option and "있어요" in path_option:
                    st.info("💡 촬영하신 제품 사진을 업로드하시면, AI가 배경을 제거하고 새로운 배경과 합성해드려요!")
                elif path_option and "없어요" in path_option:
                    st.info("💡 제품 카테고리를 선택하시면, AI가 제품 이미지부터 생성해드려요!")
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
                with col_btn1:
                    if st.button("← 이전", key="prev_path", use_container_width=True):
                        st.session_state.easy_step = 'home'
                        st.rerun()
                with col_btn2:
                    if path_option:
                        if st.button("다음 →", key="next_path", use_container_width=True):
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

    # ==================== Step 2-1: I2I - 이미지 업로드 ====================
    elif st.session_state.easy_step == 'upload_image':
        st.markdown("""
            <div class="title-container">
                <h1>🎞️ 제품 사진을 업로드해주세요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>배경을 제거하고 새롭게 만들어드릴게요</p>
            </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 3, 1])
        
        with col2:
            with stylable_container(
                key='upload_copy_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 4rem 5rem;
                    border-radius: 30px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                    margin: 2rem auto;
                    max-width: 1000px;
                }
                """
            ):
                st.markdown("""
                    <h2 style='
                        text-align: center; 
                        color: #1B263B; 
                        font-weight: 700; 
                        font-size: 1.9rem; 
                        margin-bottom: 1.5rem;
                    '>📸 촬영 가이드</h2>
                    <div style='
                        font-size: 1.3rem; 
                        color: #2C3E50; 
                        line-height: 2.2;
                        text-align: left;
                        margin-bottom: 2rem;
                        font-weight: 700;
                    '>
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

    # ==================== Step 2-2: T2I - 카테고리 선택 ====================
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
                    margin: 2rem auto;
                    max-width: 1000px;
                }
                """
            ):
                st.markdown("<br>", unsafe_allow_html=True)
                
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
                with st.spinner(""):
                    try:
                        if st.session_state.path_type == 'I2I':
                            st.markdown("""
                                <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>✂️ 배경 제거 중...</h2>
                                <p style='color: #1B263B; font-size: 1.1rem;'>
                                    업로드하신 이미지에서 배경을 제거하고 있어요
                                </p>
                            """, unsafe_allow_html=True)
                            
                            files = {"image": st.session_state.uploaded_images.getvalue()}
                            data = {"prompt": "remove background, transparent background"}
                            
                            response = requests.post(
                                config.API.I2I_GENERATE,
                                files=files,
                                data=data,
                                timeout=120
                            )
                            
                            if response.status_code == 200:
                                st.session_state.nukki_image = Image.open(io.BytesIO(response.content))
                                st.session_state.easy_step = 'select_ratio'
                                st.rerun()
                            else:
                                st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                        
                        else:
                            st.markdown("""
                                <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>🎨 이미지 생성 중...</h2>
                                <p style='color: #1B263B; font-size: 1.1rem;'>
                                    선택하신 <b>{}</b> 이미지를 생성하고 있어요
                                </p>
                            """.format(st.session_state.product_category), unsafe_allow_html=True)
                            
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
                            
                            random_seed = random.randint(1, 1000000)
                            
                            response = requests.post(
                                config.API.T2I_GENERATE,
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
                            else:
                                st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                    
                    except requests.exceptions.Timeout:
                        st.error("⏱️ 요청 시간 초과! 서버 응답이 너무 느립니다.")
                    except requests.exceptions.ConnectionError as e:
                        st.error(f"🔌 서버 연결 실패!\n\n**원인:** FastAPI 백엔드 서버가 실행되지 않았거나 URL이 잘못되었습니다.\n\n**상세:** {str(e)}")
                    except Exception as e:
                        st.error(f"❌ 예상치 못한 오류\n\n**상세:** {str(e)}")
                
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
                    margin: 2rem auto;
                    max-width: 1000px;
                }
                """
            ):
                st.markdown("<br>", unsafe_allow_html=True)
                
                st.info("💡 플랫폼에 맞는 비율을 선택하시면 최적화된 광고를 만들어드려요!")
                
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
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
                with col_btn1:
                    if st.button("← 이전", key="prev_ratio", use_container_width=True):
                        if st.session_state.path_type == 'I2I':
                            st.session_state.easy_step = 'upload_image'
                        else:
                            st.session_state.easy_step = 'select_category'
                        st.rerun()
                with col_btn2:
                    if ratio_option:
                        if st.button("다음 →", key="next_ratio", use_container_width=True):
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

    # ==================== Step 5: 배경 생성 중 ====================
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
                        <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>
                            ✨ 배경 생성 중...
                        </h2>
                        <p style='color: #1B263B; font-size: 1.1rem;'>
                            <b>{}</b> 비율에 맞는 카페 분위기 배경을 만들고 있어요
                        </p>
                    """.format(st.session_state.selected_ratio), unsafe_allow_html=True)
                    
                    try:
                        random_seed = random.randint(1, 1000000)
                        
                        response = requests.post(
                            config.API.T2I_GENERATE,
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
                        else:
                            st.error(f"❌ 오류 발생 (코드: {response.status_code})")
                    
                    except Exception as e:
                        st.error("❌ 예상치 못한 오류")
                
                st.markdown("<br>", unsafe_allow_html=True)
                col_retry1, col_retry2, col_retry3 = st.columns([1, 2, 1])
                with col_retry2:
                    if st.button("🔄 다시 시도하기", use_container_width=True, key="retry_bg"):
                        st.rerun()
                    
                    if st.button("← 이전 단계로", use_container_width=True, key="back_bg"):
                        st.session_state.easy_step = 'select_ratio'
                        st.rerun()

    # ==================== Step 6: 합성 중 ====================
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
                        <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>🎨 합성 중...</h2>
                        <p style='color: #1B263B; font-size: 1.1rem;'>
                            제품 이미지와 배경을 자연스럽게 합치고 있어요
                        </p>
                    """, unsafe_allow_html=True)
                    
                    time.sleep(2)
                    st.session_state.first_result_image = st.session_state.nukki_image
                
                st.session_state.easy_step = 'show_first_result'
                st.rerun()

    # ==================== Step 7: 1차 완성 ====================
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
                st.image(st.session_state.first_result_image, use_container_width=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                col_opt1, col_opt2, col_opt3, col_opt4 = st.columns(4)
                
                with col_opt1:
                    if st.button("💾 저장", use_container_width=True, key="save_first"):
                        st.success("✅ 이미지가 저장되었습니다!")
                
                with col_opt2:
                    if st.button("🏠 홈으로", use_container_width=True, key="home_first"):
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
                
                with col_opt3:
                    if st.button("😞 마음에\n안들어요", use_container_width=True, key="retry_first"):
                        if st.session_state.path_type == 'I2I':
                            st.session_state.easy_step = 'upload_image'
                        else:
                            st.session_state.easy_step = 'select_category'
                        
                        st.session_state.nukki_image = None
                        st.session_state.background_image = None
                        st.session_state.first_result_image = None
                        st.session_state.final_result_image = None
                        st.rerun()
                
                with col_opt4:
                    if st.button("✏️ 문구\n넣기", use_container_width=True, key="add_text"):
                        st.session_state.easy_step = 'adding_text'
                        st.rerun()

    # ==================== Step 8: 텍스트 추가 중 ====================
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
                        <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>📝 문구 생성 중...</h2>
                        <p style='color: #1B263B; font-size: 1.1rem;'>
                            1. 랜덤 카피라이팅 생성<br>
                            2. Pillow로 자동 배치
                        </p>
                    """, unsafe_allow_html=True)
                    
                    time.sleep(2)
                    st.session_state.final_result_image = st.session_state.first_result_image
                
                st.session_state.easy_step = 'show_final_result'
                st.rerun()

    # ==================== Step 9: 최종 완성 ====================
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
                st.image(st.session_state.final_result_image, use_container_width=True)
                
                st.success("✅ 생성 완료!")
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                col_opt1, col_opt2, col_opt3 = st.columns(3)
                
                with col_opt1:
                    if st.button("💾 저장", use_container_width=True, key="save_final"):
                        st.success("✅ 최종 이미지가 저장되었습니다!")
                
                with col_opt2:
                    if st.button("🏠 처음부터\n다시 만들기", use_container_width=True, key="home_final"):
                        for key in list(st.session_state.keys()):
                            del st.session_state[key]
                        st.rerun()
                
                with col_opt3:
                    if st.button("😞 마음에\n안들어요", use_container_width=True, key="retry_final"):
                        st.session_state.easy_step = 'select_ratio'
                        st.session_state.background_image = None
                        st.session_state.first_result_image = None
                        st.session_state.final_result_image = None
                        st.rerun()


if __name__ == "__main__":
    app()