import streamlit as st
from streamlit_lottie import st_lottie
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
                speed=speed,
                reverse=False,
                loop=loop_option,
                quality=quality_option,
                height=height,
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
