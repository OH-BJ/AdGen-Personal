import streamlit as st
import requests
import time
import io
from PIL import Image
import random
import config

# ==================== 페이지 설정 ====================
st.set_page_config(
    page_title="AdGen - 전문가 모드",
    page_icon="🎨",
    layout="wide"
)

# ==================== 세션 상태 초기화 ====================
if 'expert_step' not in st.session_state:
    st.session_state.expert_step = 'home'

# 전문가 모드 전용 세션 변수들
if 'expert_mode_type' not in st.session_state:
    st.session_state.expert_mode_type = None  # 'i2i' or 't2i'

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
    st.session_state.text_mode = "AI가 빈 공간 찾아서 자동 배치"

if 'composite_image' not in st.session_state:
    st.session_state.composite_image = None

if 'final_image' not in st.session_state:
    st.session_state.final_image = None

# ==================== CSS 스타일 ====================
st.markdown("""
<style>
    /* 전체 배경 */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* 메인 컨테이너 */
    .main-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 3rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        margin: 2rem auto;
        max-width: 1200px;
    }
    
    /* 제목 스타일 */
    .title {
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    
    .subtitle {
        font-size: 1.3rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    
    /* 카드 스타일 */
    .info-card {
        background: rgba(102, 126, 234, 0.1);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    
    /* 버튼 컨테이너 */
    .button-container {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin-top: 2rem;
    }
    
    /* Step 표시 */
    .step-indicator {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1.5rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        margin-bottom: 1rem;
    }
    
    /* 라디오 버튼 텍스트 */
    div[data-testid="stRadio"] label {
        color: #333 !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }
</style>
""", unsafe_allow_html=True)

# ==================== 페이지 렌더링 함수들 ====================

def render_home():
    """홈 화면 - 전문가 모드 소개"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="title">🎨 AdGen Expert Mode</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">세밀한 조정으로 완벽한 광고를 만드세요</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 전문가 모드 특징 설명
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>🎯 이런 분들께 추천해요</h3>
            <ul>
                <li>디테일한 컨트롤이 필요한 분</li>
                <li>브랜드 아이덴티티가 명확한 분</li>
                <li>특정 스타일을 원하는 분</li>
                <li>다양한 시안을 만들어보고 싶은 분</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>✨ 전문가 모드 특징</h3>
            <ul>
                <li>🎨 배경 스타일 직접 선택</li>
                <li>📍 음식 위치 세밀하게 조정</li>
                <li>✍️ 카피 톤앤매너 커스터마이징</li>
                <li>🔤 폰트 선택 가능</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 시작 버튼
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 전문가 모드 시작하기", use_container_width=True, type="primary"):
            st.session_state.expert_step = 'select_path'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_select_path():
    """Step 2: I2I / T2I 경로 선택"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 1/8</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">📸 제품 사진이 있으신가요?</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    path = st.radio(
        "경로를 선택해주세요",
        ["네, 제품 사진이 있어요 (I2I)", "아니요, AI가 만들어주세요 (T2I)"],
        label_visibility="collapsed"
    )
    
    # 다음 버튼
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'home'
            st.rerun()
    
    with col3:
        if st.button("다음 ➡️", use_container_width=True, type="primary"):
            if "있어요" in path:
                st.session_state.expert_mode_type = 'i2i'
            else:
                st.session_state.expert_mode_type = 't2i'
            st.session_state.expert_step = 'upload_or_category'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_upload_or_category():
    """Step 3: 사진 업로드 또는 카테고리 선택"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 2/8</div>', unsafe_allow_html=True)
    
    if st.session_state.expert_mode_type == 'i2i':
        # I2I 모드: 사진 업로드
        st.markdown('<div class="title">📤 제품 사진을 업로드해주세요</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        uploaded_file = st.file_uploader(
            "이미지를 선택하세요 (JPG, PNG)",
            type=['jpg', 'jpeg', 'png'],
            help="최대 10MB까지 업로드 가능합니다"
        )
        
        if uploaded_file:
            st.session_state.uploaded_image = uploaded_file
            image = Image.open(uploaded_file)
            st.image(image, caption="업로드된 이미지", use_container_width=True)
        
        # 카테고리 선택 (옵션)
        st.markdown("---")
        st.markdown("#### 또는 아래에서 카테고리를 선택하세요 (선택사항)")
        
        categories = ["커피", "디저트", "베이커리", "음료", "브런치"]
        selected_cat = st.selectbox("카테고리", ["선택 안 함"] + categories)
        
        if selected_cat != "선택 안 함":
            st.session_state.selected_category = selected_cat
    
    else:
        # T2I 모드: 카테고리 선택
        st.markdown('<div class="title">☕ 어떤 카테고리의 제품인가요?</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        st.markdown("""
        <div class="info-card">
            💡 <strong>Tip:</strong> 카테고리를 선택하면 AI가 해당 스타일에 맞는 이미지를 생성해드려요!
        </div>
        """, unsafe_allow_html=True)
        
        # 카테고리 이미지 카드 선택 (실제로는 이미지 필요하지만 일단 버튼으로)
        st.markdown("#### 카테고리를 선택하세요")
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        categories = {
            "커피": "☕",
            "디저트": "🍰", 
            "베이커리": "🥐",
            "음료": "🥤",
            "브런치": "🍳"
        }
        
        cols = [col1, col2, col3, col4, col5]
        for idx, (cat, emoji) in enumerate(categories.items()):
            with cols[idx]:
                if st.button(f"{emoji}\n{cat}", use_container_width=True, key=f"cat_{cat}"):
                    st.session_state.selected_category = cat
                    st.success(f"✅ {cat} 선택됨!")
    
    # 네비게이션 버튼
    st.markdown("---")
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'select_path'
            st.rerun()
    
    with col3:
        can_proceed = False
        if st.session_state.expert_mode_type == 'i2i' and st.session_state.uploaded_image:
            can_proceed = True
        elif st.session_state.expert_mode_type == 't2i' and st.session_state.selected_category:
            can_proceed = True
        
        if st.button("다음 ➡️", use_container_width=True, type="primary", disabled=not can_proceed):
            st.session_state.expert_step = 'processing_nukki'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_processing_nukki():
    """Step 4: 누끼 처리 중"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 3/8</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">🎨 제품 이미지 생성 중...</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    with st.spinner("AI가 제품 이미지를 준비하고 있습니다... 잠시만 기다려주세요!"):
        # 백엔드 API 호출 (현재는 준비중)
        st.info("⚠️ 백엔드 API 준비 중입니다. 테스트 모드로 진행합니다.")
        time.sleep(2)
        
        # 임시: 업로드한 이미지를 그대로 사용
        if st.session_state.expert_mode_type == 'i2i' and st.session_state.uploaded_image:
            st.session_state.nukki_image = st.session_state.uploaded_image
        else:
            # T2I 모드는 임시 이미지
            st.session_state.nukki_image = "temp_generated"
    
    st.success("✅ 제품 이미지 준비 완료!")
    
    # 자동으로 다음 단계로
    time.sleep(1)
    st.session_state.expert_step = 'select_ratio'
    st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_select_ratio():
    """Step 5: 비율 선택"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 4/8</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">📐 이미지 비율을 선택하세요</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="info-card">
        💡 <strong>Tip:</strong> 사용하실 플랫폼에 맞는 비율을 선택하세요!
        <ul>
            <li>1:1 - 인스타그램 피드</li>
            <li>4:5 - 인스타그램 세로형</li>
            <li>16:9 - 유튜브, 블로그</li>
            <li>9:16 - 인스타그램 스토리, 릴스</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    ratios = ["1:1", "4:5", "16:9", "9:16"]
    
    col1, col2, col3, col4 = st.columns(4)
    cols = [col1, col2, col3, col4]
    
    for idx, ratio in enumerate(ratios):
        with cols[idx]:
            if st.button(f"📱\n{ratio}", use_container_width=True, key=f"ratio_{ratio}"):
                st.session_state.selected_ratio = ratio
                st.success(f"✅ {ratio} 선택됨!")
    
    # 네비게이션
    st.markdown("---")
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'upload_or_category'
            st.rerun()
    
    with col3:
        if st.button("다음 ➡️", use_container_width=True, type="primary", 
                    disabled=not st.session_state.selected_ratio):
            st.session_state.expert_step = 'select_background_style'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_select_background_style():
    """Step 6: 배경 스타일 선택 (전문가 모드 특징!)"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 5/8 ⭐</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">🎨 배경 스타일을 선택하세요</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="info-card">
        💡 <strong>전문가 모드 기능:</strong> 원하는 배경 스타일을 직접 선택하세요!
    </div>
    """, unsafe_allow_html=True)
    
    # 배경 스타일 옵션
    styles = {
        "카페 감성": "☕ 따뜻하고 아늑한 카페 분위기",
        "미니멀": "⚪ 깔끔하고 심플한 배경",
        "빈티지": "🕰️ 레트로 감성의 따뜻한 색감",
        "모던": "🏢 세련되고 현대적인 느낌",
        "내추럴": "🌿 자연스러운 우드톤"
    }
    
    # 5개 스타일을 2줄로 배치
    row1_cols = st.columns(3)
    row2_cols = st.columns(2)
    
    style_list = list(styles.items())
    
    for idx, (style_name, description) in enumerate(style_list[:3]):
        with row1_cols[idx]:
            if st.button(f"{description}\n**{style_name}**", 
                        use_container_width=True, 
                        key=f"style_{style_name}"):
                st.session_state.background_style = style_name
                st.success(f"✅ {style_name} 선택됨!")
    
    for idx, (style_name, description) in enumerate(style_list[3:]):
        with row2_cols[idx]:
            if st.button(f"{description}\n**{style_name}**", 
                        use_container_width=True, 
                        key=f"style_{style_name}"):
                st.session_state.background_style = style_name
                st.success(f"✅ {style_name} 선택됨!")
    
    # 네비게이션
    st.markdown("---")
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'select_ratio'
            st.rerun()
    
    with col3:
        if st.button("다음 ➡️", use_container_width=True, type="primary",
                    disabled=not st.session_state.background_style):
            st.session_state.expert_step = 'generating_background'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_generating_background():
    """Step 7: 배경 생성 중"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 6/8</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">🎨 배경 생성 중...</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    with st.spinner(f"'{st.session_state.background_style}' 스타일의 배경을 생성하고 있습니다..."):
        st.info("⚠️ 백엔드 API 준비 중입니다. 테스트 모드로 진행합니다.")
        time.sleep(2)
        
        # 임시 배경 이미지
        st.session_state.background_image = "temp_background"
    
    st.success("✅ 배경 생성 완료!")
    
    time.sleep(1)
    st.session_state.expert_step = 'select_position'
    st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_select_position():
    """Step 8: 음식 위치 선택 (전문가 모드 특징!)"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 7/8 ⭐</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">📍 제품을 어디에 배치할까요?</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="info-card">
        💡 <strong>전문가 모드 기능:</strong> 배경 이미지에서 원하는 위치를 클릭하세요!<br>
        (실제 구현 시 streamlit-drawable-canvas 사용 예정)
    </div>
    """, unsafe_allow_html=True)
    
    st.info("🚧 위치 선택 UI는 streamlit-drawable-canvas로 구현 예정입니다.")
    
    # 임시: 3x3 그리드 버튼
    st.markdown("#### 임시 위치 선택 (9분할)")
    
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
                if st.button(position_map[pos], 
                           use_container_width=True, 
                           key=f"pos_{pos}"):
                    st.session_state.food_position = pos
                    st.success(f"✅ {position_map[pos]} 선택됨!")
    
    # 네비게이션
    st.markdown("---")
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'select_background_style'
            st.rerun()
    
    with col3:
        if st.button("다음 ➡️", use_container_width=True, type="primary",
                    disabled=not st.session_state.food_position):
            st.session_state.expert_step = 'copy_options'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_copy_options():
    """Step 9: 카피라이팅 옵션 (전문가 모드 특징!)"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Step 8/8 ⭐</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">✍️ 카피 스타일을 설정하세요</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="info-card">
        💡 <strong>전문가 모드 기능:</strong> 카피의 톤앤매너와 스타일을 직접 설정하세요!
    </div>
    """, unsafe_allow_html=True)
    
    # 톤앤매너
    st.markdown("#### 📢 말투 선택")
    tone = st.selectbox(
        "말투",
        ["친근한 (반말)", "정중한 (존댓말)", "감성적인", "전문적인"],
        label_visibility="collapsed"
    )
    st.session_state.copy_tone = tone
    
    st.markdown("---")
    
    # 키워드 입력
    st.markdown("#### 🔑 강조할 키워드")
    keywords = st.text_input(
        "키워드를 콤마(,)로 구분해서 입력하세요",
        placeholder="예: 신메뉴, 할인, 한정판",
        value=st.session_state.copy_keywords
    )
    st.session_state.copy_keywords = keywords
    
    st.markdown("---")
    
    # 길이 조절
    st.markdown("#### 📏 카피 길이")
    length = st.slider(
        "카피 길이 (단어 수)",
        min_value=10,
        max_value=50,
        value=st.session_state.copy_length,
        step=5
    )
    st.session_state.copy_length = length
    
    # 네비게이션
    st.markdown("---")
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'select_position'
            st.rerun()
    
    with col3:
        if st.button("다음 ➡️", use_container_width=True, type="primary"):
            st.session_state.expert_step = 'font_options'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_font_options():
    """Step 10: 폰트 옵션 (전문가 모드 특징!)"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="step-indicator">Final Step ⭐</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">🔤 텍스트 스타일을 선택하세요</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="info-card">
        💡 <strong>전문가 모드 기능:</strong> 텍스트 배치와 폰트를 설정하세요!
    </div>
    """, unsafe_allow_html=True)
    
    # 텍스트 배치 모드
    st.markdown("#### 🎯 텍스트 배치 방식")
    text_mode = st.radio(
        "배치 방식",
        ["AI가 빈 공간 찾아서 자동 배치", "직접 위치 선택 (수동)"],
        label_visibility="collapsed"
    )
    st.session_state.text_mode = text_mode
    
    if text_mode == "직접 위치 선택 (수동)":
        st.warning("⚠️ 수동 위치 선택 기능은 백엔드 팀과 논의 후 구현 예정입니다.")
    
    st.markdown("---")
    
    # 폰트 선택
    st.markdown("#### 🔤 폰트 선택")
    
    font_options = {
        "나눔고딕": "깔끔하고 읽기 편한 기본 폰트",
        "나눔명조": "고급스럽고 격조있는 명조체",
        "배민주아": "귀엽고 친근한 손글씨체",
        "어그로체": "강렬하고 임팩트있는 폰트"
    }
    
    selected_font = st.radio(
        "폰트",
        list(font_options.keys()),
        format_func=lambda x: f"{x} - {font_options[x]}",
        label_visibility="collapsed"
    )
    st.session_state.selected_font = selected_font
    
    # 네비게이션
    st.markdown("---")
    col1, col2, col3 = st.columns([3, 3, 3])
    
    with col1:
        if st.button("⬅️ 이전", use_container_width=True):
            st.session_state.expert_step = 'copy_options'
            st.rerun()
    
    with col3:
        if st.button("생성하기 🎨", use_container_width=True, type="primary"):
            st.session_state.expert_step = 'generating_final'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_generating_final():
    """Step 11: 최종 이미지 생성 중"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="title">🎨 최종 광고 이미지 생성 중...</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    with st.spinner("AI가 모든 설정을 적용해서 최종 이미지를 생성하고 있습니다..."):
        st.info("⚠️ 백엔드 API 준비 중입니다. 테스트 모드로 진행합니다.")
        
        # 선택한 옵션들 표시
        with st.expander("🔍 선택한 옵션 확인"):
            st.write(f"**모드:** {st.session_state.expert_mode_type}")
            st.write(f"**카테고리:** {st.session_state.selected_category}")
            st.write(f"**비율:** {st.session_state.selected_ratio}")
            st.write(f"**배경 스타일:** {st.session_state.background_style}")
            st.write(f"**제품 위치:** {st.session_state.food_position}")
            st.write(f"**카피 톤:** {st.session_state.copy_tone}")
            st.write(f"**키워드:** {st.session_state.copy_keywords}")
            st.write(f"**카피 길이:** {st.session_state.copy_length}단어")
            st.write(f"**폰트:** {st.session_state.selected_font}")
            st.write(f"**텍스트 배치:** {st.session_state.text_mode}")
        
        time.sleep(3)
        st.session_state.final_image = "temp_final"
    
    st.success("✅ 최종 이미지 생성 완료!")
    
    time.sleep(1)
    st.session_state.expert_step = 'result'
    st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


def render_result():
    """Step 12: 최종 결과 및 옵션"""
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    st.markdown('<div class="title">🎉 완성되었습니다!</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.success("✅ 전문가 모드로 제작한 광고 이미지가 준비되었습니다!")
    
    # 결과 이미지 표시 (실제로는 생성된 이미지)
    st.markdown("#### 📱 최종 결과물")
    st.info("🚧 생성된 이미지가 여기에 표시됩니다.")
    
    st.markdown("---")
    
    # 옵션 버튼 (전문가 모드 특징!)
    st.markdown("#### 다음 단계를 선택하세요")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("✅ 마음에 들어요", use_container_width=True, type="primary"):
            st.success("🎉 광고 제작이 완료되었습니다!")
            st.balloons()
            
            if st.button("🏠 처음으로 돌아가기"):
                # 모든 세션 초기화
                for key in list(st.session_state.keys()):
                    if key.startswith('expert_') or key in ['uploaded_image', 'selected_category', 
                                                              'nukki_image', 'selected_ratio',
                                                              'background_style', 'background_image',
                                                              'food_position', 'copy_tone', 'copy_keywords',
                                                              'copy_length', 'selected_font', 'text_mode',
                                                              'composite_image', 'final_image']:
                        del st.session_state[key]
                st.session_state.expert_step = 'home'
                st.rerun()
    
    with col2:
        if st.button("🔄 같은 설정으로 다시 생성", use_container_width=True):
            st.session_state.expert_step = 'generating_final'
            st.rerun()
    
    with col3:
        if st.button("⚙️ 옵션 변경하기", use_container_width=True):
            # 옵션 변경 선택
            st.markdown("---")
            change_step = st.selectbox(
                "어느 단계로 돌아가시겠어요?",
                [
                    "비율 다시 선택 (Step 4)",
                    "배경 스타일 변경 (Step 5)",
                    "제품 위치 조정 (Step 7)",
                    "카피 스타일 변경 (Step 8)",
                    "폰트 바꾸기 (Step 9)"
                ]
            )
            
            if st.button("이동하기 ➡️"):
                step_map = {
                    "비율 다시 선택 (Step 4)": "select_ratio",
                    "배경 스타일 변경 (Step 5)": "select_background_style",
                    "제품 위치 조정 (Step 7)": "select_position",
                    "카피 스타일 변경 (Step 8)": "copy_options",
                    "폰트 바꾸기 (Step 9)": "font_options"
                }
                st.session_state.expert_step = step_map[change_step]
                st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


# ==================== 메인 라우팅 ====================
def main():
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
    elif step == 'copy_options':
        render_copy_options()
    elif step == 'font_options':
        render_font_options()
    elif step == 'generating_final':
        render_generating_final()
    elif step == 'result':
        render_result()
    else:
        st.error("알 수 없는 단계입니다.")
        if st.button("홈으로 돌아가기"):
            st.session_state.expert_step = 'home'
            st.rerun()


if __name__ == "__main__":
    main()