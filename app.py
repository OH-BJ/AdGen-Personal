import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from streamlit_image_select import image_select
from PIL import Image

# ==================== Step 이름 상수 정의 ====================
STEP_HOME = "home"
STEP_SERVICE_SELECT = "service_select"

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

# ==================== CSS 스타일 ====================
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
    </style>
""", unsafe_allow_html=True)

# ==================== Session State 초기화 ====================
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
                    st.rerun()