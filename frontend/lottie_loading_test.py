import streamlit as st
from streamlit_lottie import st_lottie
<<<<<<< HEAD
import json
import os
import platform

# --- 유틸리티 함수 ---
def load_lottiefile(filepath: str):
    """로컬 파일 경로에서 Lottie JSON 데이터를 가져옵니다."""
    # 윈도우 환경 에러 방지를 위해 encoding="utf-8" 추가
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


# --- 메인 앱 함수 ---
def app():
    # --- CSS 스타일 적용 (가독성 개선) ---
    st.markdown("""
        <style>
        /* 메인 타이틀 및 마크다운 텍스트 스타일 */
        .stApp h1, .stApp .stMarkdown p, .stApp .stMarkdown h2, .stApp .stMarkdown h3 {
            background-color: rgba(255, 255, 255, 0.7); /* 반투명 흰색 배경 */
            padding: 10px;
            border-radius: 10px;
            color: #1B263B; /* 짙은 네이비색 텍스트 */
            text-shadow: 1px 1px 2px rgba(0,0,0,0.1); /* 텍스트 그림자 */
            font-weight: 600;
        }

        /* Expander 스타일 - 배경을 더 반투명하게 수정 */
        .streamlit-expanderHeader {
            background-color: rgba(255, 255, 255, 0.5) !important; /* 투명도 조절 (0.85 -> 0.5) */
            border-radius: 10px 10px 0 0 !important;
            color: #1B263B !important;
            font-weight: 700 !important;
        }
        .streamlit-expanderContent {
            background-color: rgba(255, 255, 255, 0.5) !important; /* 투명도 조절 (0.85 -> 0.5) */
            border-radius: 0 0 10px 10px !important;
            padding: 20px !important;
        }
        .streamlit-expanderContent label, .streamlit-expanderContent p {
            color: #1B263B !important;
            font-weight: 600 !important;
        }

        /* Tabs 스타일 */
        .stTabs [data-baseweb="tab-list"] {
            background-color: rgba(255, 255, 255, 0.85);
            padding: 10px;
            border-radius: 10px 10px 0 0;
        }
        .stTabs [data-baseweb="tab-panel"] {
            background-color: rgba(255, 255, 255, 0.85);
            padding: 20px;
            border-radius: 0 0 10px 10px;
        }
        .stTabs [data-baseweb="tab"] {
            color: #1B263B;
            font-weight: 600;
        }

        /* 입력 필드 라벨 스타일 */
        .stTextInput label, .stFileUploader label, .stSelectbox label, .stSlider label {
            background-color: rgba(255, 255, 255, 0.7);
            padding: 5px 10px;
            border-radius: 5px;
            color: #1B263B !important;
            font-weight: 700 !important;
        }

        /* 입력 필드 내부 스타일 */
        .stTextInput input {
            background-color: #ffffff !important;
            color: #1B263B !important;
        }
        .stSelectbox div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #1B263B !important;
        }

        /* 에러 및 정보 메시지 스타일 */
        .stAlert {
            background-color: rgba(255, 255, 255, 0.9) !important;
        }
        </style>
    """, unsafe_allow_html=True)

    # --- 메인 화면 타이틀 ---
    st.title("✨ Streamlit Lottie Animation")
    st.markdown("로컬 디렉토리나 업로드를 통해 JSON 애니메이션을 띄워보세요!")

    # --- 기존 사이드바 메뉴를 메인 화면의 접이식 패널(Expander)로 이동 ---
    with st.expander("⚙️ 애니메이션 상세 설정", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            loop_option = st.checkbox("무한 반복 (Loop)", True)
            height = st.slider("높이 (Height)", 100, 800, 300)
        with col2:
            quality_option = st.selectbox("품질 (Quality)", ["high", "medium", "low"], index=1)
            speed = st.slider("속도 (Speed)", 0.1, 2.0, 1.0)

    st.markdown("<br>", unsafe_allow_html=True)

    # --- 탭 나누기 ---
    # URL 탭을 로컬 경로 탭으로 이름 변경
    tab1, tab2 = st.tabs(["📁 지정된 경로 로딩", "📂 파일 업로드"])

    with tab1:
        st.subheader("로컬 디렉토리에서 애니메이션 가져오기")

        # 현재 스크립트 파일의 위치를 기준으로 절대 경로 생성
        FRONTEND_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        default_path = os.path.join(FRONTEND_BASE_DIR, "loading", "Dino_Loading.json")

        # 윈도우 OS인지 체크해서 윈도우일 때만 역슬래시(\)를 슬래시(/)로 변환
        if platform.system() == "Windows":
            default_path = default_path.replace("/", "\\")

        # 파일 경로를 입력받음
        lottie_path = st.text_input("Lottie JSON 파일 경로 입력", default_path)

        if lottie_path:
            # 실제 파일이 해당 경로에 존재하는지 먼저 검사
            if os.path.exists(lottie_path):
                try:
                    lottie_json = load_lottiefile(lottie_path)

                    st_lottie(
                        lottie_json,
                        speed=speed,
                        reverse=False,
                        loop=loop_option,
                        quality=quality_option,
                        height=height,
                        key="dir_lottie"
                    )
                except Exception as e:
                    st.error(f"파일을 읽고 렌더링하는 중 오류가 발생했습니다: {e}")
            else:
                st.error(f"경로를 찾을 수 없습니다. 파일이 실제로 존재하는지 확인해주세요: {lottie_path}")

    with tab2:
        st.subheader("로컬 파일 직접 업로드 (.json)")
        uploaded_file = st.file_uploader("Lottie JSON 파일 선택", type="json")

        if uploaded_file is not None:
            # 업로드된 파일을 JSON으로 읽기
            lottie_json_file = json.load(uploaded_file)

            st_lottie(
                lottie_json_file,
=======
import requests
import json

# 페이지 설정
st.set_page_config(page_title="Lottie 애니메이션 예제", page_icon="✨")


# --- 유틸리티 함수 ---
def load_lottieurl(url: str):
    """URL에서 Lottie JSON 데이터를 가져옵니다."""
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception as e:
        st.error(f"URL 로딩 중 오류 발생: {e}")
        return None


def load_lottiefile(filepath: str):
    """로컬 파일 경로에서 Lottie JSON 데이터를 가져옵니다."""
    with open(filepath, "r") as f:
        return json.load(f)


# --- 메인 화면 ---
st.title("✨ Streamlit Lottie Animation")
st.markdown("LottieFiles에서 JSON 애니메이션을 가져와 웹앱을 꾸며보세요!")

# 사이드바 설정
st.sidebar.header("애니메이션 설정")
loop_option = st.sidebar.checkbox("무한 반복 (Loop)", True)
quality_option = st.sidebar.selectbox("품질 (Quality)", ["high", "medium", "low"], index=1)
height = st.sidebar.slider("높이 (Height)", 100, 800, 300)
speed = st.sidebar.slider("속도 (Speed)", 0.1, 2.0, 1.0)

# 탭 나누기
tab1, tab2 = st.tabs(["🌐 URL로 로딩", "📂 파일 업로드"])

with tab1:
    st.subheader("URL에서 애니메이션 가져오기")
    # 기본 예제 URL (귀여운 로딩 애니메이션)
    default_url = "https://lottie.host/642999e0-0c4a-474c-8367-72063344d32f/zXJ8l2Vq0X.json"

    lottie_url = st.text_input("Lottie JSON URL 입력", default_url)

    if lottie_url:
        lottie_json = load_lottieurl(lottie_url)

        if lottie_json:
            st_lottie(
                lottie_json,
>>>>>>> feature/sohee
                speed=speed,
                reverse=False,
                loop=loop_option,
                quality=quality_option,
                height=height,
<<<<<<< HEAD
                key="file_lottie"
            )
        else:
            st.info("파일을 업로드하여 테스트해보세요.")


# --- 단독 실행 처리 ---
if __name__ == "__main__":
    # 단독 실행 시에도 CSS가 적용되도록 설정
    st.set_page_config(page_title="Lottie 애니메이션 예제", page_icon="✨", layout="wide")
    app()
=======
                key="url_lottie"
            )
        else:
            st.error("올바른 Lottie URL이 아닙니다.")

with tab2:
    st.subheader("로컬 파일 업로드 (.json)")
    uploaded_file = st.file_uploader("Lottie JSON 파일 선택", type="json")

    if uploaded_file is not None:
        # 업로드된 파일을 JSON으로 읽기
        lottie_json_file = json.load(uploaded_file)

        st_lottie(
            lottie_json_file,
            speed=speed,
            reverse=False,
            loop=loop_option,
            quality=quality_option,
            height=height,
            key="file_lottie"
        )
    else:
        st.info("좌측 탭이나 [LottieFiles](https://lottiefiles.com/)에서 JSON 파일을 다운로드 받아 업로드해보세요.")
>>>>>>> feature/sohee
