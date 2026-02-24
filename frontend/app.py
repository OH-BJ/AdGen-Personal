import streamlit as st
from streamlit_extras.stylable_container import stylable_container
<<<<<<< HEAD
from streamlit_image_select import image_select  # 👈 전문가 모드 이미지 선택용
from PIL import Image
import requests
import io
import time

import config
=======
from streamlit_image_select import image_select
from PIL import Image
>>>>>>> feature/sohee

# ==================== Step 이름 상수 정의 ====================
STEP_HOME = "home"
STEP_SERVICE_SELECT = "service_select"
<<<<<<< HEAD
STEP_PHOTO_CHECK = "photo_check"
STEP_UPLOAD = "upload"
STEP_CATEGORY = "category"
STEP_DETAILS = "details"
STEP_LOADING = "loading"  # 👈 확실하게 독립된 로딩 단계
STEP_RESULT = "result"  # 👈 확실하게 독립된 결과 단계

# ==================== 페이지 설정 ====================
st.set_page_config(page_title="AdGen", page_icon="☕", layout="wide", initial_sidebar_state="collapsed")
=======

# T2I 경로 (한 번에 모두 맡기기)
STEP_T2I_PRODUCT_INFO = "t2i_product_info"
STEP_T2I_BG_GENERATE = "t2i_bg_generate"
STEP_T2I_PRODUCT_GENERATE = "t2i_product_generate"
STEP_T2I_LAYOUT = "t2i_layout"
STEP_T2I_RESULT = "t2i_result"

# I2I 경로 - 카피라이팅만
STEP_I2I_COPY_UPLOAD = "i2i_copy_upload"
STEP_I2I_COPY_RESULT = "i2i_copy_result"

# I2I 경로 - 세부조절
STEP_I2I_DETAIL_UPLOAD = "i2i_detail_upload"
STEP_I2I_DETAIL_OPTIONS = "i2i_detail_options"
STEP_I2I_DETAIL_LAYOUT = "i2i_detail_layout"
STEP_I2I_DETAIL_RESULT = "i2i_detail_result"

# ==================== 페이지 설정 ====================
st.set_page_config(
    page_title="AdGen",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="collapsed"
)
>>>>>>> feature/sohee

# ==================== CSS 스타일 ====================
st.markdown("""
    <style>
<<<<<<< HEAD
    [data-testid="stAppViewContainer"] {
        background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
        background-size: cover; background-position: center; background-repeat: no-repeat; background-attachment: fixed;
    }
    #MainMenu, footer, header {display: none !important;}
    .title-container { text-align: center; color: white; text-shadow: 2px 2px 8px rgba(0,0,0,0.5); margin-bottom: 2rem; }
    .title-container h1 { font-size: 3rem !important; font-weight: 800 !important; margin-bottom: 0.5rem !important; }
    .title-container p { font-size: 1.4rem; color: #f8f9fa; }
    .navy-text h4 { color: #1B263B !important; font-size: 1.5rem !important; font-weight: 800 !important; text-align: center !important; margin-bottom: 1.5rem !important; }
    .navy-text p, .navy-text li { color: #1B263B !important; font-size: 1.1rem !important; font-weight: 600 !important; line-height: 1.6 !important; }
    div.stButton { display: flex; justify-content: center; margin-top: 2rem; }
    .stButton>button { background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important; color: white !important; border-radius: 50px !important; padding: 0.6rem 3rem !important; font-size: 1.2rem !important; font-weight: 700 !important; border: none !important; box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important; }
    .stButton>button:hover { background: linear-gradient(135deg, #FF5252, #FF7979) !important; box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important; transform: translateY(-2px); }
=======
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
    
    /* 9분할 그리드 버튼 - 선택 상태 표시 */
    .stButton > button[data-selected="true"] {
        background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
        border: 3px solid #FF6B6B !important;
        transform: scale(1.1);
    }
>>>>>>> feature/sohee
    </style>
""", unsafe_allow_html=True)

# ==================== Session State 초기화 ====================
<<<<<<< HEAD
if 'step' not in st.session_state: st.session_state.step = STEP_HOME
if 'app_mode' not in st.session_state: st.session_state.app_mode = None
if 'has_photo' not in st.session_state: st.session_state.has_photo = None
if 'uploaded_file' not in st.session_state: st.session_state.uploaded_file = None
if 'product_category' not in st.session_state: st.session_state.product_category = None
if 'final_result_img' not in st.session_state: st.session_state.final_result_img = None
if 'start_api_call' not in st.session_state: st.session_state.start_api_call = False  # API 통신 제어용 플래그

# ==================== Step 0: 메인 홈 화면 ====================
if st.session_state.step == STEP_HOME:
    st.markdown(
        "<div class='title-container'><h1 style='font-size: 4rem; margin-bottom: 0;'>☕ AdGen</h1><p style='font-size: 1.4rem;'>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>",
        unsafe_allow_html=True)
    _, col, _ = st.columns([1.2, 1.8, 1.2])
    with col:
        with stylable_container(key='main_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.4); backdrop-filter: blur(15px); padding: 3rem; border-radius: 25px; border: 1px solid rgba(255, 255, 255, 0.5); box-shadow: 0 10px 30px rgba(0,0,0,0.2); }"):
            st.markdown(
                '<div class="navy-text"><h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">🎯 이런 분들께 추천해요</h4><p>1. 홍보물 만들 시간이 없으신 분<br>2. 디자인 비용이 부담스러운 분<br>3. SNS 마케팅을 시작하고 싶은 분</p><hr><h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">✨ 3분이면 완성됩니다</h4><p>1. 제품 정보 입력<br>2. 원하는 스타일 선택<br>3. AI가 자동으로 홍보물 생성</p></div>',
                unsafe_allow_html=True)
            if st.button("🚀 서비스 시작하기", use_container_width=True):
                st.session_state.step = STEP_SERVICE_SELECT
                st.rerun()

# ==================== Step 1: 모드 선택 (2분할 카드) ====================
elif st.session_state.step == STEP_SERVICE_SELECT:
    st.markdown("<div class='title-container'><h1>🥨 어떤 방식으로 만들어볼까요?</h1></div>", unsafe_allow_html=True)
    _, col_main, _ = st.columns([1, 5, 1])
    with col_main:
        col_easy, col_space, col_expert = st.columns([1, 0.05, 1])
        with col_easy:
            with stylable_container(key='easy_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.8); backdrop-filter: blur(15px); padding: 3.5rem 2rem; border-radius: 25px; border: 2px solid rgba(255, 107, 107, 0.4); text-align: center; }"):
                st.markdown(
                    "<h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>✨</h1><h3 style='color: #1B263B; font-weight: 800;'>AI 자동 완성</h3><p style='color: #FF6B6B; font-weight: 700; margin-bottom: 1.5rem;'>알아서 예쁘게 해주세요!</p><p style='color: #4A5568; height: 60px;'>복잡한 설정은 NO!<br>클릭 몇 번이면 AI가 한 번에 완성해드려요.</p>",
                    unsafe_allow_html=True)
                if st.button("🚀 자동 완성 시작하기", use_container_width=True):
                    st.session_state.app_mode = 'easy'
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
        with col_expert:
            with stylable_container(key='expert_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.8); backdrop-filter: blur(15px); padding: 3.5rem 2rem; border-radius: 25px; border: 2px solid rgba(66, 153, 225, 0.4); text-align: center; }"):
                st.markdown(
                    "<h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>🎛️</h1><h3 style='color: #1B263B; font-weight: 800;'>디테일 커스텀</h3><p style='color: #4299E1; font-weight: 700; margin-bottom: 1.5rem;'>내 맘대로 직접 꾸밀래요!</p><p style='color: #4A5568; height: 60px;'>텍스트 위치, 합성 비율 등<br>디자인의 모든 것을 직접 컨트롤하세요.</p>",
                    unsafe_allow_html=True)
                if st.button("🎛️ 커스텀 시작하기", use_container_width=True):
                    st.session_state.app_mode = 'expert'
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
        st.markdown("<br><br>", unsafe_allow_html=True)
        col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
        with col_b2:
            if st.button("← 메인 홈으로 돌아가기", use_container_width=True):
                st.session_state.step = STEP_HOME
                st.rerun()

# ==================== Step 2: 사진 유무 확인 ====================
elif st.session_state.step == STEP_PHOTO_CHECK:
    st.markdown("<div class='title-container'><h1>📸 제품 사진이 준비되어 있나요?</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='photo_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
            has_photo_radio = st.radio("",
                                       ["📷 네, 제가 찍은 제품 사진이 있어요 (배경 제거 후 합성)", "🎨 아니요, AI가 제품부터 새로 그려주세요 (100% AI 생성)"],
                                       label_visibility="collapsed")
            col_b1, _, col_b2 = st.columns([3, 1, 3])
            with col_b1:
                if st.button("← 이전", use_container_width=True):
                    st.session_state.step = STEP_SERVICE_SELECT
                    st.rerun()
            with col_b2:
                if st.button("다음 →", use_container_width=True):
                    if "네" in has_photo_radio:
                        st.session_state.has_photo = True
                        st.session_state.step = STEP_UPLOAD
                    else:
                        st.session_state.has_photo = False
                        st.session_state.step = STEP_CATEGORY
                    st.rerun()

# ==================== Step 3-A: 사진 업로드 ====================
elif st.session_state.step == STEP_UPLOAD:
    st.markdown("<div class='title-container'><h1>🎞️ 제품 사진을 업로드해주세요</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='upload_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
            uploaded_file = st.file_uploader("이미지 선택 (1장)", type=['png', 'jpg', 'jpeg'])
            if uploaded_file: st.image(Image.open(uploaded_file), use_container_width=True)
            col_b1, _, col_b2 = st.columns([3, 1, 3])
            with col_b1:
                if st.button("← 이전", use_container_width=True):
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
            with col_b2:
                if uploaded_file and st.button("다음 →", use_container_width=True):
                    st.session_state.uploaded_file = uploaded_file
                    st.session_state.step = STEP_DETAILS
                    st.rerun()

# ==================== Step 3-B: 카테고리 선택 ====================
elif st.session_state.step == STEP_CATEGORY:
    st.markdown("<div class='title-container'><h1>🥐 어떤 제품을 홍보하시나요?</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='cat_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
            category = st.radio("", ["☕ 커피/음료", "🍰 베이커리/디저트", "🍝 식사류", "🎁 기타"], label_visibility="collapsed")
            col_b1, _, col_b2 = st.columns([3, 1, 3])
            with col_b1:
                if st.button("← 이전", use_container_width=True):
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
            with col_b2:
                if st.button("다음 →", use_container_width=True):
                    st.session_state.product_category = category
                    st.session_state.step = STEP_DETAILS
                    st.rerun()

# ==================== 🛠️ Step 4: 상세 설정 (입력 폼 화면) ====================
elif st.session_state.step == STEP_DETAILS:

    # 🚨 [핵심 1] 입력 폼 전체를 담을 빈 껍데기(컨테이너)를 만듭니다.
    details_container = st.empty()

    # 모든 입력 폼 요소를 이 컨테이너 안에 집어넣습니다.
    with details_container.container():
        st.markdown("<div class='title-container'><h1>⚙️ 광고 설정 마무리</h1></div>", unsafe_allow_html=True)
        _, col2, _ = st.columns([0.5, 4, 0.5])
        with col2:
            with stylable_container(key='detail_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
                st.markdown("<h3 style='color: #1B263B;'>📝 기본 정보</h3>", unsafe_allow_html=True)
                product_name = st.text_input("제품명 (예: 시그니처 아메리카노)")
                platform = st.selectbox("광고 비율", ["인스타그램 (1:1)", "블로그 (16:9)", "페이스북 (4:5)"])

                vibe_display = None;
                theme_eng_selected = None;
                text_position = None;
                font_type = None;
                font_size = None;
                font_color = None;
                copy_tone = None;
                product_scale = None;
                custom_prompt = None;
                text_gen_mode = None;
                custom_text = None

                if st.session_state.app_mode == 'expert':
                    st.markdown("<br><h3 style='color: #1B263B;'>🖼️ 1. 배경 테마 선택</h3>", unsafe_allow_html=True)
                    img_options = ["https://images.unsplash.com/photo-1554118811-1e0d58224f24?w=500&q=80",
                                   "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=500&q=80",
                                   "https://images.unsplash.com/photo-1559925393-8be0ec4767c8?w=500&q=80",
                                   "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?w=500&q=80",
                                   "https://images.unsplash.com/photo-1497935586351-b67a49e012bf?w=500&q=80"]
                    captions = ["우드톤의 따뜻한 배경", "모던하고 세련된 배경", "밝고 경쾌한 배경", "고급스럽고 우아한 배경", "자연 친화적인 배경"]
                    expert_theme_keywords = ["vintage", "modern cafe", "nature", "luxury", "nature"]
                    selected_index = image_select(label="", images=img_options, captions=captions,
                                                  use_container_width=True, return_value="index")
                    theme_eng_selected = expert_theme_keywords[selected_index]
                    vibe_display = captions[selected_index]

                    st.markdown("<br><h3 style='color: #1B263B;'>🪄 2. AI 배경 & 제품 디테일</h3>",
                                unsafe_allow_html=True)
                    col_d1, col_d2 = st.columns(2)
                    with col_d1:
                        product_scale = st.select_slider("제품 크기 조절", options=["작게 (20%)", "보통 (50%)", "크게 (80%)"],
                                                         value="보통 (50%)")
                    with col_d2:
                        custom_prompt = st.text_input("추가 요청사항 (선택)", placeholder="예: 햇살이 들어오게 해주세요, 옆에 꽃병 추가")

                    st.markdown("<br><h3 style='color: #1B263B;'>✍️ 3. 텍스트 및 디자인 커스텀</h3>",
                                unsafe_allow_html=True)
                    text_gen_mode = st.radio("문구 작성 방식", ["🤖 AI 자동 생성 (추천)", "✍️ 직접 문구 입력하기"], horizontal=True)
                    if "AI 자동 생성" in text_gen_mode:
                        copy_tone = st.selectbox("AI 문구 톤앤매너",
                                                 ["감성적인 (인스타 감성)", "친근한 (단골 유도)", "위트있는 (B급 감성)", "전문적인 (신뢰감)"])
                    else:
                        custom_text = st.text_area("광고에 들어갈 문구를 적어주세요",
                                                   placeholder="예: 봄맞이 신상 딸기 라떼 출시! 지금 방문하시면 10% 할인해 드립니다.")
                    st.markdown("<br>", unsafe_allow_html=True)
                    col_opt1, col_opt2 = st.columns(2)
                    
                    with col_opt1:
                        # 🔥 [변경 1] 우리가 만든 26종 폰트 리스트 적용!
                        font_list = [
                            "G마켓 산스", "프리텐다드", "나눔고딕", "나눔명조",
                            "제주돌담체", "메모먼트 꾹꾹체", "카페24 슬림맥스",
                            "읏맨-궁서체", "정선아리랑체", "영월체",
                            "인천교육자람체", "평창평화체", "케리스 케듀체 Line",
                            "그리운 경찰공평체", "그리운 경찰감성체",
                            "배달의민족 도현체", "배달의민족 연성체", "배달의민족 주아체", 
                            "배달의민족 한나는열한살체", "배달의민족 한나체 Air", "배달의민족 한나체 Pro", 
                            "배달의민족 을지로체", "배달의민족 을지로10년후체", "배달의민족 을지로오래오래체", 
                            "배달의민족 기랑해랑체", "배달의민족 꾸불림체"
                        ]
                        font_type = st.selectbox("폰트 선택", font_list)
                        font_size = st.slider("글씨 크기", min_value=10, max_value=100, value=50, step=5)
                    with col_opt2:
                        text_position = st.selectbox("텍스트 위치", ["자동 (AI 판단)", "상단 배치", "중앙 배치", "하단 배치"])
                        font_color = st.color_picker("글씨 색상", "#FFFFFF")
                else:
                    st.markdown("<br><h3 style='color: #1B263B;'>🎨 배경 테마</h3>", unsafe_allow_html=True)
                    vibe_display = st.selectbox("분위기 선택", ["ai가 알아서 해 (AI)", "모던하고 세련된 (Modern)", "따뜻하고 아늑한 (Vintage)",
                                                             "밝고 경쾌한 (Nature)", "고급스럽고 우아한 (Luxury)"])

                col_b1, _, col_b2 = st.columns([3, 1, 3])
                with col_b1:
                    if st.button("← 이전", use_container_width=True):
                        st.session_state.step = STEP_UPLOAD if st.session_state.has_photo else STEP_CATEGORY
                        st.rerun()
                with col_b2:
                    if product_name and st.button("✨ 최종 생성하기", use_container_width=True):
                        scale_map = {"작게 (20%)": "small", "보통 (50%)": "default", "크게 (80%)": "large"}
                        st.session_state.details = {
                            'name': product_name, 'platform': platform, 'vibe_display': vibe_display,
                            'theme_eng': theme_eng_selected, 'text_position': text_position, 'font_type': font_type,
                            'font_size': font_size, 'font_color': font_color, 'copy_tone': copy_tone,
                            'product_scale': scale_map.get(product_scale, "default"), 'custom_prompt': custom_prompt,
                            'text_gen_mode': text_gen_mode, 'custom_text': custom_text
                        }

                        # 상태를 로딩으로 넘김
                        st.session_state.step = STEP_LOADING
                        st.session_state.start_api_call = False

                        # 🚨 [핵심 2] 버튼을 누르는 순간 위에서 만든 details_container 껍데기를 날려버립니다.
                        details_container.empty()

                        # 그 후 화면 새로고침
                        st.rerun()


# ==================== ⏳ Step 5: 로딩 애니메이션 및 통신 전용 화면 ====================
elif st.session_state.step == STEP_LOADING:
    st.markdown("<div class='title-container'><h1>⏳ 광고물 생성중...</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='loading_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):

            import json, os
            from streamlit_lottie import st_lottie

            try:
                lottie_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loading", "Dino_Loading.json")
                with open(lottie_path, "r", encoding="utf-8") as f:
                    lottie_json = json.load(f)
                st_lottie(lottie_json, height=400, key="generating_lottie")
            except Exception:
                pass

            st.info("🎨 AI가 마법을 부리는 중입니다... (약 30초 소요)")

    # 🔥 [스트림릿 블로킹 해결 핵심 코드]
    if not st.session_state.start_api_call:
        st.session_state.start_api_call = True
        st.rerun()

    # 여기서부터 실제 통신 (브라우저에는 이미 폼이 사라지고 완벽하게 로딩창만 떠 있음)
    else:
        try:
            ratio_raw = st.session_state.details['platform']
            ratio = "1:1" if "1:1" in ratio_raw else "16:9" if "16:9" in ratio_raw else "4:5"
            
            # 🔥 [변경 2] 모드에 따라 주소와 Payload를 똑똑하게 나눕니다!
            if st.session_state.app_mode == 'expert':
                theme_eng = st.session_state.details['theme_eng']
                # config에 EXPERT_GENERATE가 없을 수 있으므로 EASY_GENERATE 주소를 재활용해서 치환합니다.
                target_url = config.API.EXPERT_GENERATE
                
                payload = {
                    "mode": "i2i" if st.session_state.has_photo else "t2i",
                    "ratio": ratio,
                    "product_name": st.session_state.details['name'],
                    "theme": theme_eng,
                    "product_scale": st.session_state.details.get('product_scale', 'default'),
                    "custom_prompt": st.session_state.details.get('custom_prompt', ''),
                    "text_gen_mode": st.session_state.details.get('text_gen_mode', ''),
                    "copy_tone": st.session_state.details.get('copy_tone', ''),
                    "custom_text": st.session_state.details.get('custom_text', ''),
                    "font_type": st.session_state.details.get('font_type', 'G마켓 산스'),
                    "font_size": st.session_state.details.get('font_size', 50),
                    "font_color": st.session_state.details.get('font_color', '#FFFFFF'),
                    "text_position": st.session_state.details.get('text_position', '자동 (AI 판단)')
                }
            else:
                vibe_map = {"모던하고 세련된 (Modern)": "modern cafe", "따뜻하고 아늑한 (Vintage)": "vintage",
                            "밝고 경쾌한 (Nature)": "nature", "고급스럽고 우아한 (Luxury)": "luxury"}
                theme_eng = vibe_map.get(st.session_state.details['vibe_display'], "modern cafe")
                target_url = config.API.EASY_GENERATE
                
                payload = {
                    "mode": "i2i" if st.session_state.has_photo else "t2i",
                    "ratio": ratio,
                    "product_name": st.session_state.details['name'],
                    "theme": theme_eng
                }

            if not st.session_state.has_photo: 
                payload["category"] = st.session_state.product_category.split(' ')[-1]
                
            files = {"image": st.session_state.uploaded_file.getvalue()} if (
                        st.session_state.has_photo and st.session_state.uploaded_file) else None

            # 결정된 target_url로 쏩니다!
            response = requests.post(target_url, data=payload, files=files, timeout=180)

            if response.status_code == 200:
                st.session_state.final_result_img = Image.open(io.BytesIO(response.content))
                st.session_state.step = STEP_RESULT  # 완료 시 결과 화면으로 넘어감
                st.rerun()
            else:
                st.error(f"서버 에러 발생: {response.status_code}")
                if st.button("홈으로 가기"): st.session_state.step = STEP_HOME; st.rerun()

        except Exception as e:
            st.error(f"연결 실패: 백엔드 서버가 켜져 있는지 확인하세요. ({e})")
            if st.button("홈으로 가기"): st.session_state.step = STEP_HOME; st.rerun()


# ==================== 🎉 Step 6: 최종 결과 화면 ====================
elif st.session_state.step == STEP_RESULT:
    st.markdown("<div class='title-container'><h1>🎉 광고물이 완성되었어요!</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='result_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):

            # 최종 이미지 및 알림 출력
            st.image(st.session_state.final_result_img, use_container_width=True)
            st.success(f"✅ [{st.session_state.app_mode.upper()} 모드] AI 합성 이미지 생성 완료!")

            col_r1, col_r2 = st.columns(2)
            with col_r1:
                if st.button("🏠 처음부터 새로 만들기", use_container_width=True):
                    st.session_state.clear()
                    st.rerun()
            with col_r2:
                if st.button("🔄 다시 생성하기", use_container_width=True):
                    st.session_state.final_result_img = None
                    st.session_state.start_api_call = False
                    st.session_state.step = STEP_LOADING  # 다시 생성 시 로딩 단계로 복귀
=======
if 'step' not in st.session_state:
    st.session_state.step = STEP_HOME
if 'user_type' not in st.session_state:
    st.session_state.user_type = None
if 'bg_generated' not in st.session_state:
    st.session_state.bg_generated = False
if 'product_generated' not in st.session_state:
    st.session_state.product_generated = False
if 'selected_bg' not in st.session_state:
    st.session_state.selected_bg = None
if 'selected_product' not in st.session_state:
    st.session_state.selected_product = None
if 'grid_position' not in st.session_state:
    st.session_state.grid_position = 4  # 기본값: 정중앙
if 'product_info' not in st.session_state:
    st.session_state.product_info = {}
if 'uploaded_images' not in st.session_state:
    st.session_state.uploaded_images = []
if 'i2i_info' not in st.session_state:
    st.session_state.i2i_info = {}
if 'layout_options' not in st.session_state:
    st.session_state.layout_options = {}

# ==================== Step 0: 홈 화면 ====================
if st.session_state.step == STEP_HOME:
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
            
            st.markdown('<h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">🎯 이런 분들께 추천해요</h4>', unsafe_allow_html=True)
            st.markdown("1. 홍보물 만들 시간이 없으신 분\n2. 디자인 비용이 부담스러운 분\n3. SNS 마케팅을 시작하고 싶은 분")

            st.divider()

            st.markdown('<h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">✨ 3분이면 완성됩니다</h4>', unsafe_allow_html=True)
            st.markdown("1. 제품 정보 입력\n2. 원하는 스타일 선택\n3. AI가 자동으로 홍보물 생성")
            st.markdown('</div>', unsafe_allow_html=True)
            
            col_left, col_center, col_right = st.columns([1, 4, 1])
            with col_center:
                if st.button("🚀 서비스 시작하기", use_container_width=True):
                    st.session_state.step = STEP_SERVICE_SELECT
                    st.rerun()

# ==================== Step 1: 서비스 타입 선택 ====================
elif st.session_state.step == STEP_SERVICE_SELECT:
    st.markdown("""
        <div class="title-container">
            <h1>🥨 어떤 서비스가 필요하세요?</h1>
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

            # 기본 선택값 설정
            default_index = 0
            if st.session_state.user_type:
                options = [
                    "🎯 한 번에 모두 맡기기",
                    "✍️ 카피라이팅만 필요해요",
                    "🎨 세부사항을 직접 조절하고 싶어요"
                ]
                if st.session_state.user_type in options:
                    default_index = options.index(st.session_state.user_type)

            user_type = st.radio(
                "",
                [
                    "🎯 한 번에 모두 맡기기",
                    "✍️ 카피라이팅만 필요해요",
                    "🎨 세부사항을 직접 조절하고 싶어요"
                ],
                index=default_index,
                label_visibility="collapsed"
            )
            
            # 설명 항상 표시
            if user_type == "🎯 한 번에 모두 맡기기":
                st.info("📌 사진이 없어도 AI가 제품 이미지, 배경, 텍스트, 레이아웃까지 모두 자동으로 만들어드려요!")
            elif user_type == "✍️ 카피라이팅만 필요해요":
                st.info("📌 이미 좋은 사진이 있으시군요! 사진을 업로드하시면 제품에 딱 맞는 홍보 문구를 작성해드릴게요.")
            else:
                st.info("📌 사진을 업로드하시면 배경 스타일, 텍스트 위치, 색상 등을 직접 선택하실 수 있어요.")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
            with col_btn1:
                if st.button("← 이전", key="prev_step1", use_container_width=True):
                    st.session_state.step = STEP_HOME
                    st.rerun()
            with col_btn2:
                if st.button("다음 →", key="next_step1", use_container_width=True):
                    st.session_state.user_type = user_type
                    
                    # 경로 분기
                    if user_type == "🎯 한 번에 모두 맡기기":
                        st.session_state.step = STEP_T2I_PRODUCT_INFO
                    elif user_type == "✍️ 카피라이팅만 필요해요":
                        st.session_state.step = STEP_I2I_COPY_UPLOAD
                    else:  # 세부사항 조절
                        st.session_state.step = STEP_I2I_DETAIL_UPLOAD
                    
                    st.rerun()

# ==================== T2I: 제품 정보 입력 ====================
elif st.session_state.step == STEP_T2I_PRODUCT_INFO:
    st.markdown("""
        <div class="title-container">
            <h1>🥐 제품 정보를 입력해주세요</h1>
            <p style='font-size: 1.1rem; color: #ddd;'>AI가 이 정보를 바탕으로 광고를 만들어드려요</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        with stylable_container(
            key='info_input_card',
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
            st.markdown("<h3 style='color: #1B263B;'>📝 기본 정보</h3>", unsafe_allow_html=True)
            product_name = st.text_input("제품명", placeholder="예: 시그니처 아메리카노")
            product_category = st.selectbox("제품 카테고리", ["☕ 커피/음료", "🍰 베이커리", "🍝 디저트", "🥗 식사류", "🎁 기타"])
            product_desc = st.text_area("제품 설명", placeholder="예: 에티오피아 원두를 사용한 깊고 풍부한 맛의 아메리카노", height=100)
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<h3 style='color: #1B263B;'>🎨 원하는 스타일</h3>", unsafe_allow_html=True)
            
            vibe = st.selectbox("분위기", [
                "모던하고 세련된",
                "따뜻하고 아늑한", 
                "밝고 경쾌한",
                "고급스럽고 우아한",
                "자연친화적인"
            ])
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
            with col_btn1:
                if st.button("← 이전", key="prev_t2i_info", use_container_width=True):
                    st.session_state.step = STEP_SERVICE_SELECT
                    st.rerun()
            with col_btn2:
                if product_name and product_desc:
                    if st.button("다음 →", key="next_t2i_info", use_container_width=True):
                        st.session_state.product_info = {
                            'name': product_name,
                            'category': product_category,
                            'desc': product_desc,
                            'vibe': vibe
                        }
                        st.session_state.step = STEP_T2I_BG_GENERATE
                        st.rerun()
                else:
                    st.button("다음 →", disabled=True, use_container_width=True)
                    if not (product_name and product_desc):
                        st.warning("⚠️ 제품명과 설명을 입력해주세요")

# ==================== T2I: 배경 생성 및 선택 ====================
elif st.session_state.step == STEP_T2I_BG_GENERATE:
    # 타이틀
    if not st.session_state.bg_generated:
        st.markdown("""
            <div class="title-container">
                <h1>🎨 버튼을 누르시면 배경이 생성돼요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>선택하신 '{}' 스타일로 3가지 배경을 만들어드릴게요</p>
            </div>
        """.format(st.session_state.product_info['vibe']), unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="title-container">
                <h1>🎨 배경을 선택해주세요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>마음에 드는 배경을 클릭하세요</p>
            </div>
        """, unsafe_allow_html=True)
    
    # 배경 생성 버튼 (처음 진입 시)
    if not st.session_state.bg_generated:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with stylable_container(
                key='generate_bg_card',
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
                st.markdown("""
                    <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>
                        ✨ AI가 배경을 준비하고 있어요
                    </h2>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                if st.button("🎨 배경 생성하기", key="generate_bg", use_container_width=True):
                    with st.spinner("배경을 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.session_state.bg_generated = True
                        st.rerun()
    
    # 배경 선택 화면
    else:
        col1, col2, col3 = st.columns([0.5, 4, 0.5])
        with col2:
            # 임시 이미지 URL들
            bg_images = [
                "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=400",
                "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=400",
                "https://images.unsplash.com/photo-1442512595331-e89e73853f31?w=400"
            ]
            
            selected_image = image_select(
                label="",
                images=bg_images,
                captions=["배경 옵션 1", "배경 옵션 2", "배경 옵션 3"],
                use_container_width=False
            )
            
            selected_idx = bg_images.index(selected_image) if selected_image in bg_images else 0
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # 다시 생성 버튼을 이미지 바로 아래로 이동
            col_regen1, col_regen2, col_regen3 = st.columns([2, 2, 2])
            with col_regen2:
                if st.button("🔄 다시 생성", key="regenerate_bg", use_container_width=True):
                    with st.spinner("새로운 배경을 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.success("✅ 새로운 배경이 생성되었습니다!")
                        st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # 하단 네비게이션 버튼
            col_btn1, col_btn2 = st.columns([2, 2])
            with col_btn1:
                if st.button("← 이전", key="prev_bg", use_container_width=True):
                    # 뒤로가기 시 생성 상태 초기화
                    st.session_state.step = STEP_T2I_PRODUCT_INFO
                    st.session_state.bg_generated = False
                    st.session_state.selected_bg = None
                    st.rerun()
            with col_btn2:
                if st.button("다음 →", key="next_bg", use_container_width=True):
                    st.session_state.selected_bg = {"id": selected_idx, "name": f"배경 옵션 {selected_idx+1}"}
                    st.session_state.step = STEP_T2I_PRODUCT_GENERATE
                    st.rerun()

# ==================== T2I: 제품 이미지 생성 및 선택 ====================
elif st.session_state.step == STEP_T2I_PRODUCT_GENERATE:
    # 타이틀
    if not st.session_state.product_generated:
        st.markdown("""
            <div class="title-container">
                <h1>📸 버튼을 누르시면 이미지가 생성돼요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>'{}' 이미지를 3가지 버전으로 만들어드릴게요</p>
            </div>
        """.format(st.session_state.product_info['name']), unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="title-container">
                <h1>📸 제품 이미지를 선택해주세요</h1>
                <p style='font-size: 1.1rem; color: #ddd;'>마음에 드는 이미지를 클릭하세요</p>
            </div>
        """, unsafe_allow_html=True)
    
    # 제품 이미지 생성 버튼
    if not st.session_state.product_generated:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            with stylable_container(
                key='generate_product_card',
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
                st.markdown("""
                    <h2 style='color: #1B263B; margin-bottom: 1.5rem;'>
                        ✨ AI가 제품 이미지를 준비하고 있어요
                    </h2>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                if st.button("📸 제품 생성하기", key="generate_product", use_container_width=True):
                    with st.spinner("제품 이미지를 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.session_state.product_generated = True
                        st.rerun()
    
    # 제품 선택 화면
    else:
        col1, col2, col3 = st.columns([0.5, 4, 0.5])
        with col2:
            product_images = [
                "https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=400",
                "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400",
                "https://images.unsplash.com/photo-1497935586351-b67a49e012bf?w=400"
            ]
            
            selected_image = image_select(
                label="",
                images=product_images,
                captions=["스타일 A", "스타일 B", "스타일 C"],
                use_container_width=False
            )
            
            selected_idx = product_images.index(selected_image) if selected_image in product_images else 0
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # 다시 생성 버튼을 이미지 바로 아래로
            col_regen1, col_regen2, col_regen3 = st.columns([2, 2, 2])
            with col_regen2:
                if st.button("🔄 다시 생성", key="regenerate_product", use_container_width=True):
                    with st.spinner("새로운 제품 이미지를 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.success("✅ 새로운 제품 이미지가 생성되었습니다!")
                        st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # 하단 네비게이션
            col_btn1, col_btn2 = st.columns([2, 2])
            with col_btn1:
                if st.button("← 이전", key="prev_product", use_container_width=True):
                    # 뒤로가기 시 상태 초기화
                    st.session_state.step = STEP_T2I_BG_GENERATE
                    st.session_state.product_generated = False
                    st.session_state.selected_product = None
                    st.rerun()
            with col_btn2:
                if st.button("다음 →", key="next_product", use_container_width=True):
                    st.session_state.selected_product = {"id": selected_idx, "name": f"스타일 {chr(65+selected_idx)}"}
                    st.session_state.step = STEP_T2I_LAYOUT
                    st.rerun()

# ==================== T2I: 레이아웃 옵션 ====================
elif st.session_state.step == STEP_T2I_LAYOUT:
    st.markdown("""
        <div class="title-container">
            <h1>⚙️ 레이아웃 옵션을 선택해주세요</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with stylable_container(
            key='layout_card',
            css_styles="""
            {
                background-color: rgba(255, 255, 255, 0.6);
                backdrop-filter: blur(20px);
                padding: 3rem;
                border-radius: 25px;
                border: 2px solid rgba(255, 255, 255, 0.5);
                box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                margin: 1rem;
            }
            """
        ):
            st.markdown("<h3 style='color: #1B263B;'>📐 제품 배치</h3>", unsafe_allow_html=True)
            
            st.markdown("""
                <p style='color: #1B263B; margin-bottom: 1rem; font-weight: 700; font-size: 1.1rem;'>
                    제품을 어디에 배치할까요?
                </p>
            """, unsafe_allow_html=True)
            
            # 9분할 그리드 버튼 - 선택 상태 시각적 표시
            grid_cols = st.columns(3)
            positions = [
                ('↖️', 0), ('⬆️', 1), ('↗️', 2),
                ('⬅️', 3), ('🎯', 4), ('➡️', 5),
                ('↙️', 6), ('⬇️', 7), ('↘️', 8)
            ]
            
            for idx, (emoji, pos) in enumerate(positions):
                col_idx = idx % 3
                with grid_cols[col_idx]:
                    # 현재 선택된 위치면 primary 스타일
                    is_selected = st.session_state.grid_position == pos
                    button_type = "primary" if is_selected else "secondary"
                    
                    if st.button(
                        emoji, 
                        key=f"grid_{pos}", 
                        use_container_width=True,
                        type=button_type
                    ):
                        st.session_state.grid_position = pos
                        st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<h3 style='color: #1B263B;'>📏 크기 조정</h3>", unsafe_allow_html=True)
            size = st.slider("제품 크기", 50, 150, 100, 10, format="%d%%")
    
    with col2:
        with stylable_container(
            key='design_option_card',
            css_styles="""
            {
                background-color: rgba(255, 255, 255, 0.6);
                backdrop-filter: blur(20px);
                padding: 3rem;
                border-radius: 25px;
                border: 2px solid rgba(255, 255, 255, 0.5);
                box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                margin: 1rem;
            }
            """
        ):
            st.markdown("<h3 style='color: #1B263B;'>🎨 추가 옵션</h3>", unsafe_allow_html=True)
            
            st.markdown("""
                <p style='color: #1B263B; margin-bottom: 0.5rem; font-weight: 700; font-size: 1.1rem;'>
                    플랫폼
                </p>
            """, unsafe_allow_html=True)
            platform = st.selectbox("플랫폼", ["인스타그램 (1:1)", "블로그 (16:9)", "페이스북 (4:5)"], label_visibility="collapsed")
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<h3 style='color: #1B263B;'>✍️ 문구 추가</h3>", unsafe_allow_html=True)
            
            add_text = st.radio(
                "문구 옵션",
                ["✅ 직접 작성하기", "🤖 AI 자동 생성", "❌ 문구 없이"],
                label_visibility="collapsed"
            )
            
            user_caption = None
            tone = None
            
            if add_text == "✅ 직접 작성하기":
                user_caption = st.text_area("문구 입력", placeholder="예: 새로 출시한 시그니처 메뉴를 소개합니다!", height=100)
            elif add_text == "🤖 AI 자동 생성":
                tone = st.selectbox("톤앤매너", ["친근하게 😊", "전문가답게 💼", "2030 친화적으로 🎉", "감성적으로 🌙"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
    with col_btn1:
        if st.button("← 이전", key="prev_t2i_layout", use_container_width=True):
            st.session_state.step = STEP_T2I_PRODUCT_GENERATE
            st.rerun()
    with col_btn2:
        if st.button("최종 생성 →", key="next_t2i_layout", use_container_width=True):
            # 모든 옵션 저장 (문구 내용 포함)
            st.session_state.layout_options = {
                'position': st.session_state.grid_position,
                'size': size,
                'platform': platform,
                'add_text': add_text,
                'user_caption': user_caption,  # 직접 작성한 문구 저장
                'tone': tone  # AI 생성 톤 저장
            }
            st.session_state.step = STEP_T2I_RESULT
            st.rerun()

# ==================== T2I: 최종 결과 ====================
elif st.session_state.step == STEP_T2I_RESULT:
    st.markdown("""
        <div class="title-container">
            <h1>🎉 광고물이 완성되었어요!</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        with stylable_container(
            key='result_card',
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
            # 최종 결과 미리보기
            st.markdown("""
                <div style='
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    height: 500px;
                    border-radius: 15px;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    justify-content: center;
                    color: white;
                    margin-bottom: 2rem;
                '>
                    <h2 style='font-size: 2rem; margin-bottom: 1rem;'>최종 광고 이미지</h2>
                    <p style='font-size: 1.2rem;'>배경 + 제품 + 문구 합성 완료</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.success("✅ 생성 완료!")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # 다운로드 & 옵션 버튼
            col_opt1, col_opt2, col_opt3 = st.columns(3)
            with col_opt1:
                st.button("💾 이미지 다운로드", use_container_width=True)
            with col_opt2:
                if st.button("🔄 재생성", key="regenerate_final", use_container_width=True):
                    with st.spinner("다시 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.success("✅ 새로운 버전이 생성되었습니다!")
                        st.rerun()
            with col_opt3:
                st.button("📱 SNS 홍보글 보기", use_container_width=True)
            
            st.markdown("<br><br>", unsafe_allow_html=True)
            
            # 처음부터 다시
            col_restart1, col_restart2, col_restart3 = st.columns([1, 2, 1])
            with col_restart2:
                if st.button("🏠 처음부터 새로 만들기", use_container_width=True):
                    # 모든 상태 초기화
                    st.session_state.step = STEP_HOME
                    st.session_state.user_type = None
                    st.session_state.selected_bg = None
                    st.session_state.selected_product = None
                    st.session_state.bg_generated = False
                    st.session_state.product_generated = False
                    st.session_state.grid_position = 4
                    st.session_state.product_info = {}
                    st.session_state.layout_options = {}
                    st.rerun()

# ==================== I2I - 카피라이팅: 이미지 업로드 ====================
elif st.session_state.step == STEP_I2I_COPY_UPLOAD:
    st.markdown("""
        <div class="title-container">
            <h1>🎞️ 제품 사진을 업로드해주세요</h1>
            <p style='font-size: 1.1rem; color: #ddd;'>홍보 문구를 작성해드릴게요</p>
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
                "이미지 선택 (최대 5장)",
                type=['png', 'jpg', 'jpeg'],
                accept_multiple_files=True
            )
            
            if uploaded_files:
                st.markdown("#### 📋 업로드된 이미지")
                cols = st.columns(min(len(uploaded_files), 3))
                for idx, file in enumerate(uploaded_files[:5]):
                    with cols[idx % 3]:
                        st.image(Image.open(file), caption=file.name, use_container_width=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
            with col_btn1:
                if st.button("← 이전", key="prev_copy_upload", use_container_width=True):
                    st.session_state.step = STEP_SERVICE_SELECT
                    st.rerun()
            with col_btn2:
                if uploaded_files:
                    if st.button("다음 →", key="next_copy_upload", use_container_width=True):
                        st.session_state.uploaded_images = uploaded_files
                        st.session_state.step = STEP_I2I_COPY_RESULT
                        st.rerun()
                else:
                    st.button("다음 →", disabled=True, use_container_width=True)
                    if not uploaded_files:
                        st.warning("⚠️ 최소 1장 이상 업로드해주세요")

# ==================== I2I - 카피라이팅: 결과 ====================
elif st.session_state.step == STEP_I2I_COPY_RESULT:
    st.markdown("""
        <div class="title-container">
            <h1>✍️ 홍보 문구가 완성되었어요!</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        with stylable_container(
            key='copy_result_card',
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
            st.markdown("""
                <div style='
                    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                    padding: 3rem;
                    border-radius: 15px;
                    color: white;
                    margin-bottom: 2rem;
                '>
                    <h3 style='font-size: 1.5rem; margin-bottom: 1rem;'>📝 생성된 홍보 문구</h3>
                    <p style='font-size: 1.1rem; line-height: 1.8;'>
                        [여기에 AI가 생성한 카피라이팅 텍스트가 표시됩니다]<br><br>
                        예시: "따뜻한 오후, 한 잔의 여유. 시그니처 아메리카노와 함께하는 특별한 순간 ☕✨"
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            st.success("✅ 생성 완료!")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_opt1, col_opt2 = st.columns(2)
            with col_opt1:
                st.button("📋 문구 복사", use_container_width=True)
            with col_opt2:
                if st.button("🔄 다시 생성", key="regen_copy", use_container_width=True):
                    with st.spinner("새로운 문구를 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.success("✅ 새로운 문구가 생성되었습니다!")
                        st.rerun()
            
            st.markdown("<br><br>", unsafe_allow_html=True)
            
            col_restart1, col_restart2, col_restart3 = st.columns([1, 2, 1])
            with col_restart2:
                if st.button("🏠 처음부터 새로 만들기", use_container_width=True, key="restart_copy"):
                    st.session_state.step = STEP_HOME
                    st.session_state.user_type = None
                    st.session_state.uploaded_images = []
                    st.rerun()

# ==================== I2I - 세부조절: 이미지 업로드 ====================
elif st.session_state.step == STEP_I2I_DETAIL_UPLOAD:
    st.markdown("""
        <div class="title-container">
            <h1>🎞️ 제품 사진을 업로드해주세요</h1>
            <p style='font-size: 1.1rem; color: #ddd;'>세부사항을 조절하실 수 있어요</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        with stylable_container(
            key='upload_detail_card',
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
                "이미지 선택 (최대 5장)",
                type=['png', 'jpg', 'jpeg'],
                accept_multiple_files=True,
                key="detail_uploader"
            )
            
            if uploaded_files:
                st.markdown("#### 📋 업로드된 이미지")
                cols = st.columns(min(len(uploaded_files), 3))
                for idx, file in enumerate(uploaded_files[:5]):
                    with cols[idx % 3]:
                        st.image(Image.open(file), caption=file.name, use_container_width=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
            with col_btn1:
                if st.button("← 이전", key="prev_detail_upload", use_container_width=True):
                    st.session_state.step = STEP_SERVICE_SELECT
                    st.rerun()
            with col_btn2:
                if uploaded_files:
                    if st.button("다음 →", key="next_detail_upload", use_container_width=True):
                        st.session_state.uploaded_images = uploaded_files
                        st.session_state.step = STEP_I2I_DETAIL_OPTIONS
                        st.rerun()
                else:
                    st.button("다음 →", disabled=True, use_container_width=True)
                    if not uploaded_files:
                        st.warning("⚠️ 최소 1장 이상 업로드해주세요")

# ==================== I2I - 세부조절: 옵션 설정 ====================
elif st.session_state.step == STEP_I2I_DETAIL_OPTIONS:
    st.markdown("""
        <div class="title-container">
            <h1>⚙️ 상세 설정</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col_main = st.columns([0.5, 4, 0.5])[1]
    
    with col_main:
        col1, col2 = st.columns(2)
        
        with col1:
            with stylable_container(
                key='info_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 3.5rem;
                    border-radius: 25px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown("<h3 style='color: #1B263B;'>📝 제품 정보</h3>", unsafe_allow_html=True)
                product_name = st.text_input("제품명", placeholder="예: 시그니처 아메리카노")
                product_price = st.text_input("가격", placeholder="예: 4,500원")
                product_feature = st.text_area("특장점", placeholder="예: 에티오피아 원두 사용", height=100)
        
        with col2:
            with stylable_container(
                key='style_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.55);
                    backdrop-filter: blur(25px);
                    padding: 3.5rem;
                    border-radius: 25px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 25px 70px rgba(0,0,0,0.4);
                }
                """
            ):
                st.markdown("<h3 style='color: #1B263B;'>🎨 디자인 설정</h3>", unsafe_allow_html=True)
                platform = st.selectbox("플랫폼", ["인스타그램 (1:1)", "블로그 (16:9)", "페이스북 (4:5)"])
                tone = st.selectbox("톤앤매너", ["친근하게 😊", "전문가답게 💼", "2030 친화적으로 🎉", "감성적으로 🌙"])
                background_style = st.selectbox("배경 스타일", ["우드톤 카페", "모던 화이트", "심플 미니멀"])
        
        # success 메시지 제거 (불필요한 중간 피드백)
        
        col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
        with col_btn1:
            if st.button("← 이전", key="prev_detail_options", use_container_width=True):
                st.session_state.step = STEP_I2I_DETAIL_UPLOAD
                st.rerun()
        with col_btn2:
            if product_name and product_price:
                if st.button("다음 →", key="next_detail_options", use_container_width=True):
                    st.session_state.i2i_info = {
                        'name': product_name,
                        'price': product_price,
                        'feature': product_feature,
                        'platform': platform,
                        'tone': tone,
                        'bg_style': background_style
                    }
                    st.session_state.step = STEP_I2I_DETAIL_LAYOUT
                    st.rerun()
            else:
                st.button("다음 →", disabled=True, use_container_width=True)
                st.warning("⚠️ 제품명과 가격을 입력해주세요")

# ==================== I2I - 세부조절: 레이아웃 옵션 ====================
elif st.session_state.step == STEP_I2I_DETAIL_LAYOUT:
    st.markdown("""
        <div class="title-container">
            <h1>⚙️ 레이아웃 옵션을 선택해주세요</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        with stylable_container(
            key='layout_card_i2i',
            css_styles="""
            {
                background-color: rgba(255, 255, 255, 0.6);
                backdrop-filter: blur(20px);
                padding: 3rem;
                border-radius: 25px;
                border: 2px solid rgba(255, 255, 255, 0.5);
                box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                margin: 1rem;
            }
            """
        ):
            st.markdown("<h3 style='color: #1B263B;'>📐 제품 배치</h3>", unsafe_allow_html=True)
            
            st.markdown("""
                <p style='color: #1B263B; margin-bottom: 1rem; font-weight: 700; font-size: 1.1rem;'>
                    제품을 어디에 배치할까요?
                </p>
            """, unsafe_allow_html=True)
            
            # 9분할 그리드
            grid_cols = st.columns(3)
            positions = [
                ('↖️', 0), ('⬆️', 1), ('↗️', 2),
                ('⬅️', 3), ('🎯', 4), ('➡️', 5),
                ('↙️', 6), ('⬇️', 7), ('↘️', 8)
            ]
            
            for idx, (emoji, pos) in enumerate(positions):
                col_idx = idx % 3
                with grid_cols[col_idx]:
                    is_selected = st.session_state.grid_position == pos
                    button_type = "primary" if is_selected else "secondary"
                    
                    if st.button(
                        emoji, 
                        key=f"grid_i2i_{pos}", 
                        use_container_width=True,
                        type=button_type
                    ):
                        st.session_state.grid_position = pos
                        st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<h3 style='color: #1B263B;'>📏 크기 조정</h3>", unsafe_allow_html=True)
            size = st.slider("제품 크기", 50, 150, 100, 10, format="%d%%", key="size_i2i")
    
    with col2:
        with stylable_container(
            key='design_option_card_i2i',
            css_styles="""
            {
                background-color: rgba(255, 255, 255, 0.6);
                backdrop-filter: blur(20px);
                padding: 3rem;
                border-radius: 25px;
                border: 2px solid rgba(255, 255, 255, 0.5);
                box-shadow: 0 15px 40px rgba(0,0,0,0.3);
                margin: 1rem;
            }
            """
        ):
            st.markdown("<h3 style='color: #1B263B;'>🎨 배경 & 텍스트</h3>", unsafe_allow_html=True)
            
            st.markdown("""
                <p style='color: #1B263B; margin-bottom: 0.5rem; font-weight: 700; font-size: 1.1rem;'>
                    배경 수정
                </p>
            """, unsafe_allow_html=True)
            bg_modify = st.radio("배경 옵션", ["원본 유지", "AI가 배경 변경"], label_visibility="collapsed", key="bg_modify")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            st.markdown("""
                <p style='color: #1B263B; margin-bottom: 0.5rem; font-weight: 700; font-size: 1.1rem;'>
                    텍스트 위치
                </p>
            """, unsafe_allow_html=True)
            text_position = st.selectbox("텍스트 배치", ["상단", "중앙", "하단"], label_visibility="collapsed")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_btn1, col_space, col_btn2 = st.columns([3, 3, 3])
    with col_btn1:
        if st.button("← 이전", key="prev_detail_layout", use_container_width=True):
            st.session_state.step = STEP_I2I_DETAIL_OPTIONS
            st.rerun()
    with col_btn2:
        if st.button("최종 생성 →", key="next_detail_layout", use_container_width=True):
            st.session_state.layout_options = {
                'position': st.session_state.grid_position,
                'size': size,
                'bg_modify': bg_modify,
                'text_position': text_position
            }
            st.session_state.step = STEP_I2I_DETAIL_RESULT
            st.rerun()

# ==================== I2I - 세부조절: 최종 결과 ====================
elif st.session_state.step == STEP_I2I_DETAIL_RESULT:
    st.markdown("""
        <div class="title-container">
            <h1>🎉 광고물이 완성되었어요!</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        with stylable_container(
            key='result_card_i2i',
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
            # 최종 결과 미리보기
            st.markdown("""
                <div style='
                    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                    height: 500px;
                    border-radius: 15px;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    justify-content: center;
                    color: white;
                    margin-bottom: 2rem;
                '>
                    <h2 style='font-size: 2rem; margin-bottom: 1rem;'>최종 광고 이미지</h2>
                    <p style='font-size: 1.2rem;'>업로드 이미지 + 배경 + 문구 합성 완료</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.success("✅ 생성 완료!")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # 다운로드 & 옵션 버튼
            col_opt1, col_opt2, col_opt3 = st.columns(3)
            with col_opt1:
                st.button("💾 이미지 다운로드", use_container_width=True, key="download_i2i")
            with col_opt2:
                if st.button("🔄 재생성", key="regenerate_final_i2i", use_container_width=True):
                    with st.spinner("다시 생성하는 중입니다..."):
                        import time
                        time.sleep(2)
                        st.success("✅ 새로운 버전이 생성되었습니다!")
                        st.rerun()
            with col_opt3:
                st.button("📱 SNS 홍보글 보기", use_container_width=True, key="sns_i2i")
            
            st.markdown("<br><br>", unsafe_allow_html=True)
            
            # 처음부터 다시
            col_restart1, col_restart2, col_restart3 = st.columns([1, 2, 1])
            with col_restart2:
                if st.button("🏠 처음부터 새로 만들기", use_container_width=True, key="restart_i2i"):
                    # 모든 상태 초기화
                    st.session_state.step = STEP_HOME
                    st.session_state.user_type = None
                    st.session_state.uploaded_images = []
                    st.session_state.i2i_info = {}
                    st.session_state.layout_options = {}
                    st.session_state.grid_position = 4
>>>>>>> feature/sohee
                    st.rerun()