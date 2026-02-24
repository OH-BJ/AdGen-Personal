import streamlit as st
from streamlit_extras.stylable_container import stylable_container

<<<<<<< HEAD
# ==================== 1. 페이지 설정 ====================
=======
# ==================== 1. 페이지 설정 (가장 먼저 실행) ====================
>>>>>>> feature/sohee
st.set_page_config(
    page_title="AdGen - AI 광고 생성 솔루션",
    page_icon="☕",
    layout="wide",
<<<<<<< HEAD
    initial_sidebar_state="collapsed"
)

# ==================== 2. 공통 CSS 스타일 적용 ====================
=======
    initial_sidebar_state="expanded"  # 사이드바가 보이도록 설정
)

# ==================== 2. 공통 CSS 스타일 적용 ====================
# 제공해주신 app.py의 스타일을 그대로 가져왔습니다.
>>>>>>> feature/sohee
st.markdown("""
    <style>
    /* 전체 배경 */
    [data-testid="stAppViewContainer"] {
        background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
<<<<<<< HEAD
        background-size: cover; background-position: center; background-repeat: no-repeat; background-attachment: fixed;
    }
    /* 헤더, 푸터 숨기기 */
    #MainMenu, footer, header {display: none !important;}
    
    /* 텍스트 컨테이너 */
    .title-container { text-align: center; color: white; text-shadow: 2px 2px 8px rgba(0,0,0,0.5); margin-bottom: 2rem; }
    .title-container h1 { font-size: 3rem !important; font-weight: 800 !important; margin-bottom: 0.5rem !important; }
    .title-container p { font-size: 1.4rem; color: #f8f9fa; }
    
    /* 카드 내부 텍스트 */
    .navy-text h3 { color: #1B263B !important; font-size: 1.8rem !important; font-weight: 800 !important; margin-bottom: 0.5rem !important; }
    .navy-text p { color: #4A5568 !important; font-size: 1.1rem !important; font-weight: 600 !important; line-height: 1.6 !important; }
    
    /* 버튼 스타일 */
    div.stButton { display: flex; justify-content: center; margin-top: 2rem; }
    .stButton>button { background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important; color: white !important; border-radius: 50px !important; padding: 0.6rem 3rem !important; font-size: 1.2rem !important; font-weight: 700 !important; border: none !important; box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important; }
    .stButton>button:hover { background: linear-gradient(135deg, #FF5252, #FF7979) !important; box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important; transform: translateY(-2px); }
    </style>
""", unsafe_allow_html=True)


# ==================== 3. 전체 흐름 제어 변수 (라우터) ====================
if 'global_step' not in st.session_state:
    st.session_state.global_step = 'home'

# ==================== 4. 화면 렌더링 ====================

# [화면 1] 메인 홈 화면
if st.session_state.global_step == 'home':
    st.markdown("<div class='title-container'><h1 style='font-size: 4rem;'>☕ AdGen</h1><p>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>", unsafe_allow_html=True)
    _, col, _ = st.columns([1.2, 1.8, 1.2])
    with col:
        with stylable_container(key='main_card', css_styles="{ background-color: rgba(255, 255, 255, 0.4); backdrop-filter: blur(15px); padding: 3rem; border-radius: 25px; border: 1px solid rgba(255, 255, 255, 0.5); box-shadow: 0 10px 30px rgba(0,0,0,0.2); }"):
            st.markdown("""
                <div class="navy-text" style="text-align: center;">
                    <h4 style="font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">🎯 이런 분들께 추천해요</h4>
                    <p>1. 홍보물 만들 시간이 없으신 분<br>2. 디자인 비용이 부담스러운 분<br>3. SNS 마케팅을 시작하고 싶은 분</p>
                    <hr>
                    <h4 style="font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">✨ 3분이면 완성됩니다</h4>
                    <p>1. 제품 정보 입력<br>2. 원하는 스타일 선택<br>3. AI가 자동으로 홍보물 생성</p>
                </div>
            """, unsafe_allow_html=True)
            if st.button("🚀 서비스 시작하기", use_container_width=True):
                st.session_state.global_step = 'select_mode'
                st.rerun()

# [화면 2] 모드 선택 (2분할 카드)
elif st.session_state.global_step == 'select_mode':
    st.markdown("<div class='title-container'><h1>🥨 어떤 방식으로 만들어볼까요?</h1></div>", unsafe_allow_html=True)
    _, col_main, _ = st.columns([1, 5, 1])
    
    with col_main:
        col_easy, col_space, col_expert = st.columns([1, 0.05, 1])
        
        # 왼쪽 카드: 이지 모드
        with col_easy:
            with stylable_container(key='easy_card', css_styles="{ background-color: rgba(255, 255, 255, 0.85); backdrop-filter: blur(15px); padding: 3.5rem 2rem; border-radius: 25px; border: 2px solid rgba(255, 107, 107, 0.4); text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.15); }"):
                st.markdown("""
                    <h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>✨</h1>
                    <div class='navy-text'><h3>AI 자동 완성</h3></div>
                    <p style='color: #FF6B6B; font-weight: 700; margin-bottom: 1.5rem;'>알아서 예쁘게 해주세요!</p>
                    <div class='navy-text'><p style='height: 60px;'>복잡한 설정은 NO!<br>클릭 몇 번이면 AI가 한 번에 완성해드려요.</p></div>
                """, unsafe_allow_html=True)
                if st.button("🚀 자동 완성 시작하기", use_container_width=True, key="btn_easy"):
                    st.session_state.global_step = 'run_easy'
                    st.rerun()
                    
        # 오른쪽 카드: 전문가 모드
        with col_expert:
            with stylable_container(key='expert_card', css_styles="{ background-color: rgba(255, 255, 255, 0.85); backdrop-filter: blur(15px); padding: 3.5rem 2rem; border-radius: 25px; border: 2px solid rgba(66, 153, 225, 0.4); text-align: center; box-shadow: 0 10px 30px rgba(0,0,0,0.15); }"):
                st.markdown("""
                    <h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>🎛️</h1>
                    <div class='navy-text'><h3>디테일 커스텀</h3></div>
                    <p style='color: #4299E1; font-weight: 700; margin-bottom: 1.5rem;'>내 맘대로 직접 꾸밀래요!</p>
                    <div class='navy-text'><p style='height: 60px;'>텍스트 위치, 합성 비율 등<br>디자인의 모든 것을 직접 컨트롤하세요.</p></div>
                """, unsafe_allow_html=True)
                if st.button("🎛️ 커스텀 시작하기", use_container_width=True, key="btn_expert"):
                    st.session_state.global_step = 'run_expert'
                    st.rerun()
                    
        st.markdown("<br><br>", unsafe_allow_html=True)
        col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
        with col_b2:
            if st.button("← 메인 홈으로 돌아가기", use_container_width=True):
                st.session_state.global_step = 'home'
                st.rerun()

# [화면 3] 이지 모드 파일(easy_mode.py) 호출
elif st.session_state.global_step == 'run_easy':
    try:
        import easy_mode
        easy_mode.app() # 팀원이 만든 easy_mode.py 화면이 쫙 펼쳐집니다!
    except Exception as e:
        st.error(f"이지 모드를 불러오는 중 오류가 발생했습니다: {e}")

# [화면 4] 전문가 모드 파일(expert_mode.py) 호출
elif st.session_state.global_step == 'run_expert':
    try:
        import expert_mode
        expert_mode.app() # 방금 우리가 만든 expert_mode.py 화면이 쫙 펼쳐집니다!
    except Exception as e:
        st.error(f"전문가 모드를 불러오는 중 오류가 발생했습니다: {e}")
=======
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
>>>>>>> feature/sohee
