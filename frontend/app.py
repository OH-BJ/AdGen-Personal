import streamlit as st
from streamlit_extras.stylable_container import stylable_container
import base64
import os

# ==================== 페이지 설정 ====================
st.set_page_config(
    page_title="AdGen",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== 세션 상태 초기화 ====================
if 'global_step' not in st.session_state:
    st.session_state.global_step = 'home'

# ==================== 라우터 ====================
if st.session_state.global_step == 'easy':
    from easy_mode import app
    app()

elif st.session_state.global_step == 'expert':
    from expert_mode import app as expert_app
    expert_app()

else:
    # ==================== app.py 전용 CSS ====================
    # 로컬 배경 이미지를 base64로 변환해서 CSS에 주입
    # → Streamlit은 로컬 파일 경로를 CSS에서 직접 읽을 수 없어서 이 방식 사용
    base_dir = os.path.dirname(os.path.abspath(__file__))
    bg_path = os.path.join(base_dir, "assets", "카페감성 배경 이미지.jpg")
    with open(bg_path, "rb") as f:
        bg_base64 = base64.b64encode(f.read()).decode()
    bg_url = f"data:image/png;base64,{bg_base64}"

    # f-string으로 변경해야 bg_url 변수를 CSS 안에 삽입 가능
    # CSS 중괄호는 {{ }} 로 이스케이프 처리 필수
    st.markdown(f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            background-image: url('{bg_url}');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        #MainMenu, footer, header {{ display: none !important; }}
        .hero-title {{
            text-align: center;
            color: white;
            text-shadow: 2px 2px 8px rgba(0,0,0,0.6);
        }}
        .hero-title h1 {{
            font-size: 4.5rem !important;
            font-weight: 900 !important;
            margin-bottom: 0.5rem !important;
        }}
        .hero-title p {{
            font-size: 1.4rem !important;
            color: rgba(255,255,255,0.9) !important;
        }}
        </style>
    """, unsafe_allow_html=True)

    # ==================== 홈 화면 ====================
    if st.session_state.global_step == 'home':

        # 히어로 섹션
        st.markdown("""
            <div class="hero-title" style="margin: 3rem 0 2.5rem 0;">
                <h1>☕ AdGen</h1>
                <p>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p>
            </div>
        """, unsafe_allow_html=True)

        # 서비스 소개 카드 2개
        _, col, _ = st.columns([1.5, 2, 1.5])
        with col:
            with stylable_container(
                key='intro_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.45);
                    backdrop-filter: blur(15px);
                    padding: 2.5rem 3rem;
                    border-radius: 25px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
                    margin-bottom: 1rem;
                }
                """
            ):
                st.markdown("""
                    <h3 style='text-align:center; color:#1B263B; font-weight:800; margin-bottom:1.2rem;'>
                        🤔 이런 고민, 있으신가요?
                    </h3>
                        <div style='color:#1B263B; font-size:1.05rem; font-weight:600; line-height:2.2; text-align:center; margin-bottom:1rem;'>
                        😓 &nbsp; 홍보물 만들 시간이 없어요<br>
                        💸 &nbsp; 디자인 외주비가 너무 비싸요<br>
                        📱 &nbsp; SNS에 올릴 광고 이미지가 필요해요<br>
                        🎨 &nbsp; 디자인 감각이 없어서 걱정이에요
                    </div>
                """, unsafe_allow_html=True)

            with stylable_container(
                key='solution_card',
                css_styles="""
                {
                    background-color: rgba(255, 255, 255, 0.45);
                    backdrop-filter: blur(15px);
                    padding: 2.5rem 3rem;
                    border-radius: 25px;
                    border: 1px solid rgba(255, 255, 255, 0.5);
                    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
                    margin-bottom: 1rem;
                }
                """
            ):
                st.markdown("""
                    <h3 style='text-align:center; color:#1B263B; font-weight:800; margin-bottom:1.2rem;'>
                        ✨ AdGen이 해결해드려요!
                    </h3>
                    <div style='color:#1B263B; font-size:1.05rem; font-weight:600; line-height:2.2; text-align:center; margin-bottom:1rem;'>
                        🤖 &nbsp; AI가 자동으로 배경 이미지를 생성해요<br>
                        ✍️ &nbsp; 홍보 카피라이팅도 자동으로 작성해요<br>
                        ⏱️ &nbsp; 단 3분이면 광고 이미지 완성!<br>
                        💰 &nbsp; 디자이너 없이 전문가 수준의 결과물
                    </div>
                """, unsafe_allow_html=True)

        # 모드 비교 섹션
        st.markdown("<p style='text-align:center; color:white; font-size:2rem; font-weight:800; text-shadow:1px 1px 6px rgba(0,0,0,0.5); margin: 1.5rem 0 1rem 0;'>🍪 두 가지 모드를 설명드릴게요!</p>", unsafe_allow_html=True)

        _, col1, col2, _ = st.columns([1.5, 2, 2, 1.5])
        with col1:
            with stylable_container(
                key='easy_info_card',
                css_styles="""
                {
                    background-color: rgba(255, 235, 235, 0.75);
                    backdrop-filter: blur(15px);
                    padding: 2.5rem 3rem 2.5rem 3rem;
                    border-radius: 25px;
                    border: 2px solid rgba(255, 107, 107, 0.4);
                    box-shadow: 0 10px 30px rgba(255,107,107,0.2);
                }
                """
            ):
                st.markdown("""
                    <h3 style='text-align:center; color:#FF6B6B; font-weight:800; margin-bottom:1rem;'>
                        ✨ 이지 모드
                    </h3>
                    <div style='color:#1B263B; font-size:1rem; font-weight:600; line-height:2.2; text-align:center;'>
                        ⏱️ &nbsp; 소요시간: 약 3분<br>
                        🎨 &nbsp; AI가 배경 자동 생성<br>
                        🎰 &nbsp; 부담 없이 뽑기처럼!<br>
                        👆 &nbsp; 클릭 몇 번이면 완성!
                    </div>
                    <p style='text-align:center; color:#888; font-size:0.9rem; margin-top:1.2rem; margin-bottom:0;'>
                        처음 사용하시는 분께 추천
                    </p>
                """, unsafe_allow_html=True)

        with col2:
            with stylable_container(
                key='expert_info_card',
                css_styles="""
                {
                    background-color: rgba(230, 230, 255, 0.75);
                    backdrop-filter: blur(15px);
                    padding: 2.5rem 3rem 2.5rem 3rem;
                    border-radius: 25px;
                    border: 2px solid rgba(102, 126, 234, 0.4);
                    box-shadow: 0 10px 30px rgba(102,126,234,0.2);
                }
                """
            ):
                st.markdown("""
                    <h3 style='text-align:center; color:#667eea; font-weight:800; margin-bottom:1rem;'>
                        🎨 전문가 모드
                    </h3>
                    <div style='color:#1B263B; font-size:1rem; font-weight:600; line-height:2.2; text-align:center;'>
                        ⏱️ &nbsp; 소요시간: 약 5분<br>
                        🖼️ &nbsp; 배경 스타일 직접 선택<br>
                        📍 &nbsp; 제품 위치/크기 세밀 조정<br>
                        🔤 &nbsp; 24종 폰트 직접 선택
                    </div>
                    <p style='text-align:center; color:#888; font-size:0.9rem; margin-top:1.2rem; margin-bottom:0;'>
                        디테일한 조정이 필요한 분께 추천
                    </p>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        _, col_btn, _ = st.columns([1.5, 2, 1.5])
        with col_btn:
            with stylable_container(
                key="start_btn",
                css_styles="""button {
                    background: linear-gradient(135deg, #667eea, #764ba2) !important;
                    border-radius: 12px !important;
                    font-size: 1.2rem !important;
                    font-weight: 800 !important;
                    border: none !important;
                    height: 60px !important;
                    box-shadow: 0 4px 20px rgba(102, 126, 234, 0.5) !important;
                }"""
            ):
                if st.button("🚀 지금 바로 시작하기", use_container_width=True):
                    st.session_state.global_step = 'select_mode'
                    st.rerun()

# ==================== 모드 선택 화면 ====================
    elif st.session_state.global_step == 'select_mode':
        st.markdown("""
            <div class="hero-title" style="margin: 3rem 0 2rem 0;">
                <h1 style="font-size:3rem !important;">✨ 모드를 선택해주세요</h1>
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
                            background: linear-gradient(135deg, #FF6B35, #FF9A3C) !important;
                            color: white !important;
                            border-radius: 12px !important;
                            font-size: 1.1rem !important;
                            font-weight: 700 !important;
                            border: none !important;
                            height: 100px !important;
                            box-shadow: 0 4px 15px rgba(255, 107, 53, 0.4) !important;
                            white-space: pre-wrap !important;
                            line-height: 1.6 !important;
                        }"""
                    ):
                        if st.button("✨ 이지 모드\n간편하게 빠르게!", use_container_width=True):
                            st.session_state.global_step = 'easy'
                            st.rerun()
                with col2:
                    with stylable_container(
                        key="btn_expert",
                        css_styles="""button {
                            background: linear-gradient(135deg, #0077B6, #00B4D8) !important;
                            color: white !important;
                            border-radius: 12px !important;
                            font-size: 1.1rem !important;
                            font-weight: 700 !important;
                            border: none !important;
                            height: 100px !important;
                            box-shadow: 0 4px 15px rgba(0, 119, 182, 0.4) !important;
                            white-space: pre-wrap !important;
                            line-height: 1.6 !important;
                        }"""
                    ):
                        if st.button("🎨 전문가 모드\n세밀하게 조정!", use_container_width=True):
                            st.session_state.global_step = 'expert'
                            st.rerun()

                st.markdown("<br>", unsafe_allow_html=True)
                _, col_btn, _ = st.columns([1, 4, 1])
                with col_btn:
                    with stylable_container(
                        key="btn_home",
                        css_styles="""button {
                            background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
                            color: white !important;
                            border-radius: 50px !important;
                            font-size: 1.1rem !important;
                            font-weight: 700 !important;
                            border: none !important;
                            height: 50px !important;
                            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important;
                        }"""
                    ):
                        if st.button("⬅️ 홈으로", use_container_width=True):
                            st.session_state.global_step = 'home'
                            st.rerun()