import streamlit as st
from streamlit_extras.stylable_container import stylable_container

st.set_page_config(page_title="키워드 태그 예시", layout="wide")

# 귀여운 키워드 태그 CSS
st.markdown("""
    <style>
    /* 다크 배경 */
    [data-testid="stAppViewContainer"] {
        background-color: #1a1a1a;
    }
    
    /* 섹션 제목 스타일 */
    .section-title {
        color: white;
        font-size: 1.4rem;
        font-weight: 700;
        margin: 2rem 0 1rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    /* 버튼 기본 스타일 - 더 둥글게! */
    .stButton > button {
        border-radius: 50px !important;  /* 완전 둥근 알약 */
        padding: 0.8rem 2rem !important;
        font-size: 1.05rem !important;
        font-weight: 600 !important;
        border: 2px solid #444 !important;
        background-color: #2a2a2a !important;
        color: #e0e0e0 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 2px 8px rgba(0,0,0,0.2) !important;
    }
    
    /* 호버 효과 - 통통 튀는 느낌 */
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.05) !important;
        box-shadow: 0 6px 20px rgba(255, 107, 107, 0.4) !important;
        border-color: #FF8E8E !important;
    }
    
    /* 선택된 버튼 - 귀여운 핑크 */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important;
        border-color: #FF6B6B !important;
        color: white !important;
        box-shadow: 0 4px 15px rgba(255, 107, 107, 0.5) !important;
    }
    
    /* 선택된 버튼 호버 */
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #FF5252, #FF7979) !important;
        transform: translateY(-3px) scale(1.08) !important;
        box-shadow: 0 8px 25px rgba(255, 107, 107, 0.6) !important;
    }
    
    /* 선택된 키워드 박스 */
    .selected-box {
        background: linear-gradient(135deg, rgba(34, 139, 34, 0.3), rgba(50, 205, 50, 0.3));
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 1.5rem;
        margin-top: 2rem;
        border: 2px solid rgba(50, 205, 50, 0.5);
    }
    
    .selected-text {
        color: #90EE90;
        font-size: 1.2rem;
        font-weight: 600;
    }
    
    /* JSON 코드 박스 */
    .stCodeBlock {
        border-radius: 15px !important;
    }
    </style>
""", unsafe_allow_html=True)

# Session State 초기화
if 'selected_keywords' not in st.session_state:
    st.session_state.selected_keywords = []

# 키워드 목록
background_keywords = ["우드톤 카페", "모던 화이트", "심플 미니멀", "따뜻한 조명", "자연 친화적"]
vibe_keywords = ["밝은", "차분한", "고급스러운", "캐주얼한", "감성적인"]
color_keywords = ["따뜻한 톤", "차가운 톤", "파스텔", "비비드", "모노톤"]

# 타이틀
st.markdown("""
    <h1 style='color: white; text-align: center; margin-bottom: 3rem; font-size: 2.5rem;'>
        🏷️ 키워드 태그 선택 예시
    </h1>
""", unsafe_allow_html=True)

# ===== 배경 스타일 =====
st.markdown("<div class='section-title'>🎨 배경 스타일</div>", unsafe_allow_html=True)

cols = st.columns(5)
for idx, keyword in enumerate(background_keywords):
    with cols[idx]:
        is_selected = keyword in st.session_state.selected_keywords
        
        if st.button(
            keyword,
            key=f"bg_{idx}",
            type="primary" if is_selected else "secondary",
            use_container_width=True
        ):
            if is_selected:
                st.session_state.selected_keywords.remove(keyword)
            else:
                st.session_state.selected_keywords.append(keyword)
            st.rerun()

# ===== 분위기 =====
st.markdown("<div class='section-title'>✨ 분위기</div>", unsafe_allow_html=True)

cols = st.columns(5)
for idx, keyword in enumerate(vibe_keywords):
    with cols[idx]:
        is_selected = keyword in st.session_state.selected_keywords
        
        if st.button(
            keyword,
            key=f"vibe_{idx}",
            type="primary" if is_selected else "secondary",
            use_container_width=True
        ):
            if is_selected:
                st.session_state.selected_keywords.remove(keyword)
            else:
                st.session_state.selected_keywords.append(keyword)
            st.rerun()

# ===== 색상 톤 =====
st.markdown("<div class='section-title'>🎨 색상 톤</div>", unsafe_allow_html=True)

cols = st.columns(5)
for idx, keyword in enumerate(color_keywords):
    with cols[idx]:
        is_selected = keyword in st.session_state.selected_keywords
        
        if st.button(
            keyword,
            key=f"color_{idx}",
            type="primary" if is_selected else "secondary",
            use_container_width=True
        ):
            if is_selected:
                st.session_state.selected_keywords.remove(keyword)
            else:
                st.session_state.selected_keywords.append(keyword)
            st.rerun()

# ===== 선택된 키워드 표시 =====
st.markdown("<br><br>", unsafe_allow_html=True)

if st.session_state.selected_keywords:
    st.markdown(f"""
        <div class='selected-box'>
            <div class='selected-text'>
                ✅ 선택된 키워드: {', '.join(st.session_state.selected_keywords)}
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # 백엔드에 전송할 JSON 미리보기
    st.markdown("<div class='section-title'>📋 백엔드 전송 데이터</div>", unsafe_allow_html=True)
    st.code(f"""{{
    "keywords": {st.session_state.selected_keywords}
}}""", language="json")
else:
    st.markdown("""
        <div class='selected-box' style='border-color: rgba(100, 100, 100, 0.5); background: rgba(50, 50, 50, 0.3);'>
            <div class='selected-text' style='color: #999;'>
                💡 키워드를 선택해보세요!
            </div>
        </div>
    """, unsafe_allow_html=True)