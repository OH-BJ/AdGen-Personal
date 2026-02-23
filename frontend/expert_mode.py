import streamlit as st
from streamlit_extras.stylable_container import stylable_container
import requests
import time
from PIL import Image
import random
import config

# [수정 1] st.set_page_config 부분 삭제
# index.py에서 이미 설정했으므로 중복되면 에러가 발생합니다.

# ==================== 세션 상태 초기화 ====================
# (기존 코드와 동일)
if 'expert_step' not in st.session_state:
    st.session_state.expert_step = 'home'

# 전문가 모드 전용 변수들
if 'expert_mode_type' not in st.session_state:
    st.session_state.expert_mode_type = None
if 'uploaded_image' not in st.session_state:
    st.session_state.uploaded_image = None
if 'selected_category' not in st.session_state:
    st.session_state.selected_category = None
if 'nukki_image' not in st.session_state:
    st.session_state.nukki_image = None
if 'selected_ratio' not in st.session_state:
    st.session_state.selected_ratio = None
if 'background_style' not in st.session_state:
    st.session_state.background_style = None
if 'background_image' not in st.session_state:
    st.session_state.background_image = None
if 'food_position' not in st.session_state:
    st.session_state.food_position = None
if 'copy_tone' not in st.session_state:
    st.session_state.copy_tone = None
if 'copy_keywords' not in st.session_state:
    st.session_state.copy_keywords = ""
if 'copy_length' not in st.session_state:
    st.session_state.copy_length = 20
if 'selected_font' not in st.session_state:
    st.session_state.selected_font = None
if 'text_mode' not in st.session_state:
    st.session_state.text_mode = "자동 배치"
if 'final_image' not in st.session_state:
    st.session_state.final_image = None

# ==================== CSS 스타일 ====================
# 함수 밖에서도 실행되도록 유지하거나 app() 함수 안에 넣어도 됨 (현재는 유지)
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

    /* 배경 위 흰색 타이틀 */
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

    .title-container p {
        font-size: 1.3rem !important;
        font-weight: 500 !important;
    }

    /* 카드 내부 네이비 텍스트 */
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

    /* 빨간 그라데이션 버튼 */
    div.stButton > button {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a6f 100%);
        color: white;
        font-size: 1.3rem;
        font-weight: 700;
        padding: 1.2rem 3rem;
        border: none;
        border-radius: 50px;
        box-shadow: 0 10px 30px rgba(255, 107, 107, 0.4);
        transition: all 0.3s ease;
    }

    div.stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 40px rgba(255, 107, 107, 0.5);
    }
    </style>
""", unsafe_allow_html=True)


# ==================== 페이지 렌더링 함수들 ====================

def render_home():
    """Step 1: 홈 화면 - 전문가 모드 소개"""
    # 배경 위 흰색 제목
    st.markdown("""
        <div class="title-container">
            <h1>🎨 AdGen Expert Mode</h1>
            <p>세밀한 조정으로 완벽한 광고를 만드세요</p>
        </div>
    """, unsafe_allow_html=True)

    # glassmorphism 카드
    with stylable_container(
            key='expert_home_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        st.markdown("#### 🎯 전문가 모드만의 특별한 기능")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            **✨ 세밀한 컨트롤**
            - 🎨 배경 스타일 5가지 선택
            - 📍 제품 위치 9분할 선택
            - ✍️ 카피 톤앤매너 설정
            - 🔤 폰트 4가지 선택
            """)

        with col2:
            st.markdown("""
            **🎯 이런 분들께 추천**
            - 디테일한 조정이 필요한 분
            - 브랜드 정체성이 명확한 분
            - 다양한 시안을 만들어보고 싶은 분
            - 완벽한 퀄리티를 원하는 분
            """)

        st.markdown('</div>', unsafe_allow_html=True)

        # 시작 버튼
        if st.button("🚀 전문가 모드 시작하기", use_container_width=True):
            st.session_state.expert_step = 'select_path'
            st.rerun()


def render_select_path():
    """Step 2: I2I / T2I 경로 선택"""
    st.markdown("""
        <div class="title-container">
            <h1>📸 제품 사진이 있으신가요?</h1>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_path_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        st.markdown("#### 경로를 선택해주세요")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("📤 네, 제품 사진이 있어요\n(I2I)", use_container_width=True, key="path_i2i"):
                st.session_state.expert_mode_type = 'i2i'
                st.session_state.expert_step = 'upload_or_category'
                st.rerun()

        with col2:
            if st.button("🎨 아니요, AI가 만들어주세요\n(T2I)", use_container_width=True, key="path_t2i"):
                st.session_state.expert_mode_type = 't2i'
                st.session_state.expert_step = 'upload_or_category'
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

        # 이전 버튼
        if st.button("⬅️ 이전", key="back_path"):
            st.session_state.expert_step = 'home'
            st.rerun()


def render_upload_or_category():
    """Step 3: 사진 업로드 또는 카테고리 선택"""
    if st.session_state.expert_mode_type == 'i2i':
        st.markdown("""
            <div class="title-container">
                <h1>📤 제품 사진을 업로드해주세요</h1>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="title-container">
                <h1>☕ 어떤 카테고리의 제품인가요?</h1>
            </div>
        """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_upload_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        if st.session_state.expert_mode_type == 'i2i':
            # I2I: 이미지 업로드
            uploaded_file = st.file_uploader(
                "이미지를 선택하세요 (JPG, PNG)",
                type=['jpg', 'jpeg', 'png']
            )

            if uploaded_file:
                st.session_state.uploaded_image = uploaded_file
                image = Image.open(uploaded_file)
                st.image(image, caption="업로드된 이미지", use_container_width=True)
                can_proceed = True
            else:
                can_proceed = False

        else:
            # T2I: 카테고리 선택
            st.markdown("#### 카테고리를 선택하세요")

            categories = ["커피", "디저트", "베이커리", "음료", "브런치"]
            cols = st.columns(5)

            for idx, cat in enumerate(categories):
                with cols[idx]:
                    if st.button(f"{cat}", use_container_width=True, key=f"cat_{cat}"):
                        st.session_state.selected_category = cat
                        st.success(f"✅ {cat} 선택됨!")

            can_proceed = st.session_state.selected_category is not None

        st.markdown('</div>', unsafe_allow_html=True)

        # 네비게이션 버튼
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", key="back_upload"):
                st.session_state.expert_step = 'select_path'
                st.rerun()

        with col2:
            if st.button("다음 ➡️", key="next_upload", disabled=not can_proceed):
                st.session_state.expert_step = 'processing_nukki'
                st.rerun()


        
def render_processing_nukki():
    """Step 4: 누끼 처리 중"""
    st.markdown("""
        <div class="title-container">
            <h1>🎨 제품 이미지 생성 중...</h1>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_processing_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        with st.spinner("AI가 제품 이미지를 준비하고 있습니다..."):
            st.info("⚠️ 백엔드 API 준비 중입니다. 테스트 모드로 진행합니다.")
            time.sleep(2)

            if st.session_state.expert_mode_type == 'i2i' and st.session_state.uploaded_image:
                st.session_state.nukki_image = st.session_state.uploaded_image
            else:
                st.session_state.nukki_image = "temp_generated"

    st.success("✅ 제품 이미지 준비 완료!")
    time.sleep(1)
    st.session_state.expert_step = 'select_ratio'
    st.rerun()


def render_select_ratio():
    """Step 5: 비율 선택"""
    st.markdown("""
        <div class="title-container">
            <h1>📐 이미지 비율을 선택하세요</h1>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_ratio_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        st.markdown("#### 플랫폼에 맞는 비율을 선택하세요")

        ratios = {
            "1:1": "인스타그램 피드",
            "4:5": "인스타그램 세로형",
            "16:9": "유튜브, 블로그",
            "9:16": "인스타그램 스토리, 릴스"
        }

        cols = st.columns(4)
        for idx, (ratio, desc) in enumerate(ratios.items()):
            with cols[idx]:
                if st.button(f"📱 {ratio}\n{desc}", use_container_width=True, key=f"ratio_{ratio}"):
                    st.session_state.selected_ratio = ratio
                    st.success(f"✅ {ratio} 선택됨!")

        st.markdown('</div>', unsafe_allow_html=True)

        # 네비게이션
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", key="back_ratio"):
                st.session_state.expert_step = 'upload_or_category'
                st.rerun()

        with col2:
            can_proceed = st.session_state.selected_ratio is not None
            if st.button("다음 ➡️", key="next_ratio", disabled=not can_proceed):
                st.session_state.expert_step = 'select_background_style'
                st.rerun()


def render_select_background_style():
    """Step 6: 배경 스타일 선택 ⭐전문가 모드 특징"""
    st.markdown("""
        <div class="title-container">
            <h1>🎨 배경 스타일을 선택하세요</h1>
            <p>⭐ 전문가 모드 전용 기능</p>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_style_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        st.markdown("#### 원하는 배경 스타일을 선택하세요")

        styles = {
            "카페 감성": "☕ 따뜻하고 아늑한 카페 분위기",
            "미니멀": "⚪ 깔끔하고 심플한 배경",
            "빈티지": "🕰️ 레트로 감성의 따뜻한 색감",
            "모던": "🏢 세련되고 현대적인 느낌",
            "내추럴": "🌿 자연스러운 우드톤"
        }

        # 3개 + 2개 줄로 배치
        row1_cols = st.columns(3)
        for idx, (name, desc) in enumerate(list(styles.items())[:3]):
            with row1_cols[idx]:
                if st.button(f"{desc}", use_container_width=True, key=f"style_{name}"):
                    st.session_state.background_style = name
                    st.success(f"✅ {name} 선택됨!")

        row2_cols = st.columns(2)
        for idx, (name, desc) in enumerate(list(styles.items())[3:]):
            with row2_cols[idx]:
                if st.button(f"{desc}", use_container_width=True, key=f"style_{name}"):
                    st.session_state.background_style = name
                    st.success(f"✅ {name} 선택됨!")

        st.markdown('</div>', unsafe_allow_html=True)

        # 네비게이션
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", key="back_style"):
                st.session_state.expert_step = 'select_ratio'
                st.rerun()

        with col2:
            can_proceed = st.session_state.background_style is not None
            if st.button("다음 ➡️", key="next_style", disabled=not can_proceed):
                st.session_state.expert_step = 'generating_background'
                st.rerun()


def render_generating_background():
    """Step 7: 배경 생성 중"""
    st.markdown("""
        <div class="title-container">
            <h1>🎨 배경 생성 중...</h1>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_gen_bg_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        with st.spinner(f"'{st.session_state.background_style}' 스타일의 배경을 생성하고 있습니다..."):
            st.info("⚠️ 백엔드 API 준비 중입니다.")
            time.sleep(2)
            st.session_state.background_image = "temp_background"

    st.success("✅ 배경 생성 완료!")
    time.sleep(1)
    st.session_state.expert_step = 'select_position'
    st.rerun()


def render_select_position():
    """Step 8: 제품 위치 선택 ⭐전문가 모드 특징"""
    st.markdown("""
        <div class="title-container">
            <h1>📍 제품을 어디에 배치할까요?</h1>
            <p>⭐ 전문가 모드 전용 기능</p>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_position_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        st.markdown("#### 9분할 영역에서 위치를 선택하세요")
        st.info("🚧 실제 구현 시 streamlit-drawable-canvas로 클릭 가능한 이미지 제공 예정")

        # 3x3 그리드
        position_map = {
            1: "↖️ 좌상단", 2: "⬆️ 상단", 3: "↗️ 우상단",
            4: "⬅️ 좌측", 5: "⏺️ 중앙", 6: "➡️ 우측",
            7: "↙️ 좌하단", 8: "⬇️ 하단", 9: "↘️ 우하단"
        }

        for row in range(3):
            cols = st.columns(3)
            for col_idx in range(3):
                pos = row * 3 + col_idx + 1
                with cols[col_idx]:
                    if st.button(position_map[pos], use_container_width=True, key=f"pos_{pos}"):
                        st.session_state.food_position = pos
                        st.success(f"✅ {position_map[pos]} 선택됨!")

        st.markdown('</div>', unsafe_allow_html=True)

        # 네비게이션
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", key="back_position"):
                st.session_state.expert_step = 'select_background_style'
                st.rerun()
        with col_b2:
            if st.session_state.product_name:
                with stylable_container(
                    key="generate_btn",
                    css_styles="""button {
                        background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%) !important;
                        color: white !important;
                        font-size: 1.05rem !important;
                        font-weight: 700 !important;
                        border: none !important;
                        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.45) !important;
                        border-radius: 12px !important;
                    }"""
                ):
                    if st.button("✨ 최종 이미지 생성하기!", use_container_width=True):
                        st.session_state.expert_step = 'generating_final'
                        st.session_state.start_expert_api = False
                        st.session_state.api_called_already = False
                        st.rerun()

        with col2:
            can_proceed = st.session_state.food_position is not None
            if st.button("다음 ➡️", key="next_position", disabled=not can_proceed):
                st.session_state.expert_step = 'copy_and_font'
                st.rerun()


def render_copy_and_font():
    """Step 9: 카피 & 폰트 옵션 ⭐전문가 모드 특징"""
    st.markdown("""
        <div class="title-container">
            <h1>✍️ 텍스트 옵션을 설정하세요</h1>
            <p>⭐ 전문가 모드 전용 기능</p>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_copy_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        # 카피 옵션
        st.markdown("#### 📢 카피 스타일")

        tone = st.selectbox(
            "말투",
            ["친근한 (반말)", "정중한 (존댓말)", "감성적인", "전문적인"]
        )
        st.session_state.copy_tone = tone

        keywords = st.text_input(
            "강조할 키워드 (콤마로 구분)",
            placeholder="예: 신메뉴, 할인, 한정판",
            value=st.session_state.copy_keywords
        )
        st.session_state.copy_keywords = keywords

        length = st.slider("카피 길이 (단어 수)", 10, 50, st.session_state.copy_length, 5)
        st.session_state.copy_length = length

        st.markdown("---")

        # 폰트 & 배치 옵션
        st.markdown("#### 🔤 폰트 & 배치")

        text_mode = st.radio(
            "텍스트 배치 방식",
            ["AI가 빈 공간 찾아서 자동 배치", "직접 위치 선택 (수동)"]
        )
        st.session_state.text_mode = text_mode

        if text_mode == "직접 위치 선택 (수동)":
            st.warning("⚠️ 수동 위치 선택 기능은 백엔드 팀과 논의 후 구현 예정입니다.")

        font_options = {
            "나눔고딕": "깔끔하고 읽기 편한",
            "나눔명조": "고급스럽고 격조있는",
            "배민주아": "귀엽고 친근한",
            "어그로체": "강렬하고 임팩트있는"
        }

        selected_font = st.radio(
            "폰트",
            list(font_options.keys()),
            format_func=lambda x: f"{x} - {font_options[x]}"
        )
        st.session_state.selected_font = selected_font

        st.markdown('</div>', unsafe_allow_html=True)

        # 네비게이션
        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전", key="back_copy"):
                st.session_state.expert_step = 'select_position'
                st.rerun()

        with col2:
            if st.button("생성하기 🎨", key="generate_final"):
                st.session_state.expert_step = 'generating_final'
                st.rerun()


def render_generating_final():
    """Step 10: 최종 이미지 생성 중"""
    st.markdown("""
        <div class="title-container">
            <h1>🎨 최종 광고 이미지 생성 중...</h1>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_final_gen_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        with st.spinner("AI가 모든 설정을 적용해서 최종 이미지를 생성하고 있습니다..."):
            st.info("⚠️ 백엔드 API 준비 중입니다.")

            with st.expander("🔍 선택한 옵션 확인"):
                st.write(f"**모드:** {st.session_state.expert_mode_type}")
                st.write(f"**카테고리:** {st.session_state.selected_category}")
                st.write(f"**비율:** {st.session_state.selected_ratio}")
                st.write(f"**배경 스타일:** {st.session_state.background_style}")
                st.write(f"**제품 위치:** {st.session_state.food_position}")
                st.write(f"**카피 톤:** {st.session_state.copy_tone}")
                st.write(f"**키워드:** {st.session_state.copy_keywords}")
                st.write(f"**폰트:** {st.session_state.selected_font}")

            time.sleep(3)
            st.session_state.final_image = "temp_final"

    st.success("✅ 최종 이미지 생성 완료!")
    time.sleep(1)
    st.session_state.expert_step = 'result'
    st.rerun()


def render_result():
    """Step 11: 최종 결과 및 옵션"""
    st.markdown("""
        <div class="title-container">
            <h1>🎉 완성되었습니다!</h1>
        </div>
    """, unsafe_allow_html=True)

    with stylable_container(
            key='expert_result_card',
            css_styles="""
        {
            background-color: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(20px);
            padding: 4rem 5rem;
            border-radius: 25px;
            border: 1px solid rgba(255, 255, 255, 0.5);
            box-shadow: 0 25px 70px rgba(0,0,0,0.4);
            margin: 2rem auto;
            max-width: 1000px;
        }
        """
    ):
        st.markdown('<div class="navy-text">', unsafe_allow_html=True)

        st.markdown("#### 📱 최종 결과물")
        st.success("✅ 전문가 모드로 제작한 광고 이미지가 준비되었습니다!")
        st.info("🚧 생성된 이미지가 여기에 표시됩니다.")

        st.markdown("---")
        st.markdown("#### 다음 단계를 선택하세요")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("✅ 마음에 들어요", use_container_width=True, key="result_ok"):
                st.success("🎉 광고 제작이 완료되었습니다!")
                st.balloons()

                if st.button("🏠 처음으로 돌아가기", key="go_home"):
                    # 모든 세션 초기화
                    for key in list(st.session_state.keys()):
                        if 'expert' in key or key in ['uploaded_image', 'selected_category',
                                                      'nukki_image', 'selected_ratio',
                                                      'background_style', 'background_image',
                                                      'food_position', 'copy_tone', 'copy_keywords',
                                                      'copy_length', 'selected_font', 'text_mode',
                                                      'final_image']:
                            del st.session_state[key]
                    st.session_state.expert_step = 'home'
                    st.rerun()

        with col2:
            if st.button("🔄 같은 설정으로 다시 생성", use_container_width=True, key="result_retry"):
                st.session_state.expert_step = 'generating_final'
                st.rerun()

        with col3:
            if st.button("⚙️ 옵션 변경하기", use_container_width=True, key="result_change"):
                st.session_state.expert_step = 'select_ratio'
                st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)


# ==================== 메인 라우팅 (수정됨) ====================
# [수정 2] main() 함수를 app() 함수로 이름 변경
def app():
    """메인 함수 - 현재 step에 따라 페이지 렌더링"""

    step = st.session_state.expert_step

    if step == 'home':
        render_home()
    elif step == 'select_path':
        render_select_path()
    elif step == 'upload_or_category':
        render_upload_or_category()
    elif step == 'processing_nukki':
        render_processing_nukki()
    elif step == 'select_ratio':
        render_select_ratio()
    elif step == 'select_background_style':
        render_select_background_style()
    elif step == 'generating_background':
        render_generating_background()
    elif step == 'select_position':
        render_select_position()
    elif step == 'copy_and_font':
        render_copy_and_font()
    elif step == 'generating_final':
        render_generating_final()
    elif step == 'result':
        render_result()
    else:
        st.error("알 수 없는 단계입니다.")
        if st.button("홈으로 돌아가기"):
            st.session_state.expert_step = 'home'
            st.rerun()

# [수정 3] 직접 실행 시에도 app()을 호출하도록 변경
if __name__ == "__main__":
    app()