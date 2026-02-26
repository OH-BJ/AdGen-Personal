import streamlit as st
from streamlit_extras.stylable_container import stylable_container

# ==================== 1. 페이지 설정 (가장 먼저 실행) ====================
st.set_page_config(
    page_title="AdGen - AI 광고 생성 솔루션",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"  # 사이드바가 보이도록 설정
)

# ==================== 2. 공통 CSS 스타일 적용 ====================
# 제공해주신 app.py의 스타일을 그대로 가져왔습니다.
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

    /* 헤더, 푸터 숨기기 */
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

    /* 네이비 텍스트 스타일 (카드 내부) */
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

    /* 공통 버튼 스타일 */
    div.stButton > button {
        background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
        color: white !important;
        border-radius: 50px !important;
        padding: 0.6rem 3rem !important;
        font-size: 1.2rem !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important;
    }

    div.stButton > button:hover {
        background: linear-gradient(135deg, #FF5252, #FF7979) !important;
        box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important;
        transform: translateY(-2px);
    }
    </style>
""", unsafe_allow_html=True)

# ==================== 3. 사이드바 메뉴 (콤보박스) ====================
with st.sidebar:
    st.title("🎛️ AdGen 메뉴")
    st.markdown("---")

    # 콤보박스로 모드 선택
    selected_mode = st.selectbox(
        "작업 모드를 선택하세요",
        ["🏠 홈 (Home)", "✨ 이지 모드 (Easy Mode)", "🛠️ 고급 모드 (Expert Mode)"],
        index=0
    )

    st.markdown("---")
    st.info(
        """
        **AdGen v1.0**

        * **이지 모드**: 빠르고 간편하게
        * **고급 모드**: 섬세하고 정교하게
        """
    )

# ==================== 4. 페이지 라우팅 ====================

# [화면 1] 홈 화면 (app.py의 메인 화면 디자인)
if selected_mode == "🏠 홈 (Home)":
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

            st.markdown(
                '<h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">🎯 서비스 모드 안내</h4>',
                unsafe_allow_html=True)

            col_info1, col_info2 = st.columns(2)
            with col_info1:
                st.markdown("""
                **✨ 이지 모드**
                * 복잡한 설정 없이 클릭 몇 번으로 완성
                * AI가 알아서 추천해주는 스타일
                * 3분 완성 퀵 모드
                """)
            with col_info2:
                st.markdown("""
                **🛠️ 고급 모드**
                * 프롬프트 직접 입력 가능
                * 배경, 조명, 구도 정밀 제어
                * 전문가 수준의 디테일 설정
                """)

            st.divider()
            st.markdown('<p style="text-align:center;">👈 왼쪽 사이드바에서 모드를 선택해주세요!</p>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

# [화면 2] 이지 모드
elif selected_mode == "✨ 이지 모드 (Easy Mode)":
    try:
        import easy_mode

        # easy_mode.py 파일 안에 'def app():' 함수가 있어야 합니다.
        easy_mode.app()
    except ImportError:
        st.error("⚠️ 'easy_mode.py' 파일을 찾을 수 없습니다. 파일이 같은 폴더에 있는지 확인해주세요.")
    except AttributeError:
        st.error("⚠️ 'easy_mode.py' 내부에 'app()' 함수가 없습니다. 코드를 함수로 감싸주세요.")

# [화면 3] 고급 모드
elif selected_mode == "🛠️ 고급 모드 (Expert Mode)":
    try:
        import expert_mode

        # expert_mode.py 파일 안에 'def app():' 함수가 있어야 합니다.
        expert_mode.app()
    except ImportError:
        st.warning("🚧 고급 모드 파일('expert_mode.py')이 아직 준비되지 않았습니다.")
        st
