import streamlit as st
from streamlit_extras.stylable_container import stylable_container

# ==================== 페이지 설정 ====================
st.set_page_config(
    page_title="AdGen",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== 글로벌 CSS ====================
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
    div.stButton { display: flex; justify-content: center; margin-top: 2rem; }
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
    </style>
""", unsafe_allow_html=True)

# ==================== 세션 상태 초기화 ====================
if 'global_step' not in st.session_state:
    st.session_state.global_step = 'home'

# ==================== 라우터 ====================
if st.session_state.global_step == 'home':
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
                    st.session_state.global_step = 'select_mode'
                    st.rerun()

elif st.session_state.global_step == 'select_mode':
    st.markdown("""
        <div class="title-container">
            <h1>✨ 모드를 선택해주세요</h1>
        </div>
    """, unsafe_allow_html=True)

    _, col, _ = st.columns([1.2, 1.8, 1.2])
    with col:
        with stylable_container(
            key='mode_select_card',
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
            col1, col2 = st.columns(2)
            with col1:
                with stylable_container(
                    key="btn_easy",
                    css_styles="""button {
                        background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 1.1rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        height: 120px !important;
                        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4) !important;
                    }"""
                ):
                    if st.button("✨ 이지 모드\n간편하게 빠르게!", use_container_width=True):
                        st.session_state.global_step = 'easy'
                        st.rerun()
            with col2:
                with stylable_container(
                    key="btn_expert",
                    css_styles="""button {
                        background: linear-gradient(135deg, #667eea, #764ba2) !important;
                        color: white !important;
                        border-radius: 16px !important;
                        font-size: 1.1rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        height: 120px !important;
                        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4) !important;
                    }"""
                ):
                    if st.button("🎨 전문가 모드\n세밀하게 조정!", use_container_width=True):
                        st.session_state.global_step = 'expert'
                        st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            _, col_btn, _ = st.columns([1, 4, 1])
            with col_btn:
                if st.button("⬅️ 홈으로", use_container_width=True):
                    st.session_state.global_step = 'home'
                    st.rerun()

elif st.session_state.global_step == 'easy':
    # 이지 모드 실행
    from easy_mode import app
    app()

elif st.session_state.global_step == 'expert':
    # 전문가 모드 실행
    from expert_mode import app as expert_app
    expert_app()