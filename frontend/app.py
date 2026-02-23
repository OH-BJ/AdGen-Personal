import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from streamlit_image_select import image_select  # 👈 전문가 모드 이미지 선택용
from PIL import Image
import requests
import io
import time

import config

# ==================== Step 이름 상수 정의 ====================
STEP_HOME = "home"
STEP_SERVICE_SELECT = "service_select"
STEP_PHOTO_CHECK = "photo_check"
STEP_UPLOAD = "upload"
STEP_CATEGORY = "category"
STEP_DETAILS = "details"
STEP_LOADING = "loading"  # 👈 확실하게 독립된 로딩 단계
STEP_RESULT = "result"  # 👈 확실하게 독립된 결과 단계

# ==================== 페이지 설정 ====================
st.set_page_config(page_title="AdGen", page_icon="☕", layout="wide", initial_sidebar_state="collapsed")

# ==================== CSS 스타일 ====================
st.markdown("""
    <style>
    [data-testid="stAppViewContainer"] {
        background-image: url('https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?w=1920&q=80');
        background-size: cover; background-position: center; background-repeat: no-repeat; background-attachment: fixed;
    }
    #MainMenu, footer, header {display: none !important;}
    .title-container { text-align: center; color: white; text-shadow: 2px 2px 8px rgba(0,0,0,0.5); margin-bottom: 2rem; }
    .title-container h1 { font-size: 3rem !important; font-weight: 800 !important; margin-bottom: 0.5rem !important; }
    .title-container p { font-size: 1.4rem; color: #f8f9fa; }
    .navy-text h4 { color: #1B263B !important; font-size: 1.5rem !important; font-weight: 800 !important; text-align: center !important; margin-bottom: 1.5rem !important; }
    .navy-text p, .navy-text li { color: #1B263B !important; font-size: 1.1rem !important; font-weight: 600 !important; line-height: 1.6 !important; }
    div.stButton { display: flex; justify-content: center; margin-top: 2rem; }
    .stButton>button { background: linear-gradient(135deg, #FF6B6B, #FF8E8E) !important; color: white !important; border-radius: 50px !important; padding: 0.6rem 3rem !important; font-size: 1.2rem !important; font-weight: 700 !important; border: none !important; box-shadow: 0 4px 15px rgba(255, 107, 107, 0.3) !important; }
    .stButton>button:hover { background: linear-gradient(135deg, #FF5252, #FF7979) !important; box-shadow: 0 6px 20px rgba(255, 107, 107, 0.5) !important; transform: translateY(-2px); }
    </style>
""", unsafe_allow_html=True)

# ==================== Session State 초기화 ====================
if 'step' not in st.session_state: st.session_state.step = STEP_HOME
if 'app_mode' not in st.session_state: st.session_state.app_mode = None
if 'has_photo' not in st.session_state: st.session_state.has_photo = None
if 'uploaded_file' not in st.session_state: st.session_state.uploaded_file = None
if 'product_category' not in st.session_state: st.session_state.product_category = None
if 'final_result_img' not in st.session_state: st.session_state.final_result_img = None
if 'start_api_call' not in st.session_state: st.session_state.start_api_call = False  # API 통신 제어용 플래그

# ==================== Step 0: 메인 홈 화면 ====================
if st.session_state.step == STEP_HOME:
    st.markdown(
        "<div class='title-container'><h1 style='font-size: 4rem; margin-bottom: 0;'>☕ AdGen</h1><p style='font-size: 1.4rem;'>카페 사장님을 위한 AI 광고 콘텐츠 자동 생성 서비스</p></div>",
        unsafe_allow_html=True)
    _, col, _ = st.columns([1.2, 1.8, 1.2])
    with col:
        with stylable_container(key='main_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.4); backdrop-filter: blur(15px); padding: 3rem; border-radius: 25px; border: 1px solid rgba(255, 255, 255, 0.5); box-shadow: 0 10px 30px rgba(0,0,0,0.2); }"):
            st.markdown(
                '<div class="navy-text"><h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">🎯 이런 분들께 추천해요</h4><p>1. 홍보물 만들 시간이 없으신 분<br>2. 디자인 비용이 부담스러운 분<br>3. SNS 마케팅을 시작하고 싶은 분</p><hr><h4 style="text-align: center; color: #1B263B; font-size: 1.5rem; font-weight: 800; margin-bottom: 1.5rem;">✨ 3분이면 완성됩니다</h4><p>1. 제품 정보 입력<br>2. 원하는 스타일 선택<br>3. AI가 자동으로 홍보물 생성</p></div>',
                unsafe_allow_html=True)
            if st.button("🚀 서비스 시작하기", use_container_width=True):
                st.session_state.step = STEP_SERVICE_SELECT
                st.rerun()

# ==================== Step 1: 모드 선택 (2분할 카드) ====================
elif st.session_state.step == STEP_SERVICE_SELECT:
    st.markdown("<div class='title-container'><h1>🥨 어떤 방식으로 만들어볼까요?</h1></div>", unsafe_allow_html=True)
    _, col_main, _ = st.columns([1, 5, 1])
    with col_main:
        col_easy, col_space, col_expert = st.columns([1, 0.05, 1])
        with col_easy:
            with stylable_container(key='easy_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.8); backdrop-filter: blur(15px); padding: 3.5rem 2rem; border-radius: 25px; border: 2px solid rgba(255, 107, 107, 0.4); text-align: center; }"):
                st.markdown(
                    "<h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>✨</h1><h3 style='color: #1B263B; font-weight: 800;'>AI 자동 완성</h3><p style='color: #FF6B6B; font-weight: 700; margin-bottom: 1.5rem;'>알아서 예쁘게 해주세요!</p><p style='color: #4A5568; height: 60px;'>복잡한 설정은 NO!<br>클릭 몇 번이면 AI가 한 번에 완성해드려요.</p>",
                    unsafe_allow_html=True)
                if st.button("🚀 자동 완성 시작하기", use_container_width=True):
                    st.session_state.app_mode = 'easy'
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
        with col_expert:
            with stylable_container(key='expert_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.8); backdrop-filter: blur(15px); padding: 3.5rem 2rem; border-radius: 25px; border: 2px solid rgba(66, 153, 225, 0.4); text-align: center; }"):
                st.markdown(
                    "<h1 style='font-size: 3.5rem; margin-bottom: 0.5rem;'>🎛️</h1><h3 style='color: #1B263B; font-weight: 800;'>디테일 커스텀</h3><p style='color: #4299E1; font-weight: 700; margin-bottom: 1.5rem;'>내 맘대로 직접 꾸밀래요!</p><p style='color: #4A5568; height: 60px;'>텍스트 위치, 합성 비율 등<br>디자인의 모든 것을 직접 컨트롤하세요.</p>",
                    unsafe_allow_html=True)
                if st.button("🎛️ 커스텀 시작하기", use_container_width=True):
                    st.session_state.app_mode = 'expert'
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
        st.markdown("<br><br>", unsafe_allow_html=True)
        col_b1, col_b2, col_b3 = st.columns([1, 2, 1])
        with col_b2:
            if st.button("← 메인 홈으로 돌아가기", use_container_width=True):
                st.session_state.step = STEP_HOME
                st.rerun()

# ==================== Step 2: 사진 유무 확인 ====================
elif st.session_state.step == STEP_PHOTO_CHECK:
    st.markdown("<div class='title-container'><h1>📸 제품 사진이 준비되어 있나요?</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='photo_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
            has_photo_radio = st.radio("",
                                       ["📷 네, 제가 찍은 제품 사진이 있어요 (배경 제거 후 합성)", "🎨 아니요, AI가 제품부터 새로 그려주세요 (100% AI 생성)"],
                                       label_visibility="collapsed")
            col_b1, _, col_b2 = st.columns([3, 1, 3])
            with col_b1:
                if st.button("← 이전", use_container_width=True):
                    st.session_state.step = STEP_SERVICE_SELECT
                    st.rerun()
            with col_b2:
                if st.button("다음 →", use_container_width=True):
                    if "네" in has_photo_radio:
                        st.session_state.has_photo = True
                        st.session_state.step = STEP_UPLOAD
                    else:
                        st.session_state.has_photo = False
                        st.session_state.step = STEP_CATEGORY
                    st.rerun()

# ==================== Step 3-A: 사진 업로드 ====================
elif st.session_state.step == STEP_UPLOAD:
    st.markdown("<div class='title-container'><h1>🎞️ 제품 사진을 업로드해주세요</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='upload_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
            uploaded_file = st.file_uploader("이미지 선택 (1장)", type=['png', 'jpg', 'jpeg'])
            if uploaded_file: st.image(Image.open(uploaded_file), use_container_width=True)
            col_b1, _, col_b2 = st.columns([3, 1, 3])
            with col_b1:
                if st.button("← 이전", use_container_width=True):
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
            with col_b2:
                if uploaded_file and st.button("다음 →", use_container_width=True):
                    st.session_state.uploaded_file = uploaded_file
                    st.session_state.step = STEP_DETAILS
                    st.rerun()

# ==================== Step 3-B: 카테고리 선택 ====================
elif st.session_state.step == STEP_CATEGORY:
    st.markdown("<div class='title-container'><h1>🥐 어떤 제품을 홍보하시나요?</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='cat_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
            category = st.radio("", ["☕ 커피/음료", "🍰 베이커리/디저트", "🍝 식사류", "🎁 기타"], label_visibility="collapsed")
            col_b1, _, col_b2 = st.columns([3, 1, 3])
            with col_b1:
                if st.button("← 이전", use_container_width=True):
                    st.session_state.step = STEP_PHOTO_CHECK
                    st.rerun()
            with col_b2:
                if st.button("다음 →", use_container_width=True):
                    st.session_state.product_category = category
                    st.session_state.step = STEP_DETAILS
                    st.rerun()

# ==================== 🛠️ Step 4: 상세 설정 (입력 폼 화면) ====================
elif st.session_state.step == STEP_DETAILS:

    # 🚨 [핵심 1] 입력 폼 전체를 담을 빈 껍데기(컨테이너)를 만듭니다.
    details_container = st.empty()

    # 모든 입력 폼 요소를 이 컨테이너 안에 집어넣습니다.
    with details_container.container():
        st.markdown("<div class='title-container'><h1>⚙️ 광고 설정 마무리</h1></div>", unsafe_allow_html=True)
        _, col2, _ = st.columns([0.5, 4, 0.5])
        with col2:
            with stylable_container(key='detail_card',
                                    css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):
                st.markdown("<h3 style='color: #1B263B;'>📝 기본 정보</h3>", unsafe_allow_html=True)
                product_name = st.text_input("제품명 (예: 시그니처 아메리카노)")
                platform = st.selectbox("광고 비율", ["인스타그램 (1:1)", "블로그 (16:9)", "페이스북 (4:5)"])

                vibe_display = None;
                theme_eng_selected = None;
                text_position = None;
                font_type = None;
                font_size = None;
                font_color = None;
                copy_tone = None;
                product_scale = None;
                custom_prompt = None;
                text_gen_mode = None;
                custom_text = None

                if st.session_state.app_mode == 'expert':
                    st.markdown("<br><h3 style='color: #1B263B;'>🖼️ 1. 배경 테마 선택</h3>", unsafe_allow_html=True)
                    img_options = ["https://images.unsplash.com/photo-1554118811-1e0d58224f24?w=500&q=80",
                                   "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=500&q=80",
                                   "https://images.unsplash.com/photo-1559925393-8be0ec4767c8?w=500&q=80",
                                   "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?w=500&q=80",
                                   "https://images.unsplash.com/photo-1497935586351-b67a49e012bf?w=500&q=80"]
                    captions = ["우드톤의 따뜻한 배경", "모던하고 세련된 배경", "밝고 경쾌한 배경", "고급스럽고 우아한 배경", "자연 친화적인 배경"]
                    expert_theme_keywords = ["vintage", "modern cafe", "nature", "luxury", "nature"]
                    selected_index = image_select(label="", images=img_options, captions=captions,
                                                  use_container_width=True, return_value="index")
                    theme_eng_selected = expert_theme_keywords[selected_index]
                    vibe_display = captions[selected_index]

                    st.markdown("<br><h3 style='color: #1B263B;'>🪄 2. AI 배경 & 제품 디테일</h3>",
                                unsafe_allow_html=True)
                    col_d1, col_d2 = st.columns(2)
                    with col_d1:
                        product_scale = st.select_slider("제품 크기 조절", options=["작게 (20%)", "보통 (50%)", "크게 (80%)"],
                                                         value="보통 (50%)")
                    with col_d2:
                        custom_prompt = st.text_input("추가 요청사항 (선택)", placeholder="예: 햇살이 들어오게 해주세요, 옆에 꽃병 추가")

                    st.markdown("<br><h3 style='color: #1B263B;'>✍️ 3. 텍스트 및 디자인 커스텀</h3>",
                                unsafe_allow_html=True)
                    text_gen_mode = st.radio("문구 작성 방식", ["🤖 AI 자동 생성 (추천)", "✍️ 직접 문구 입력하기"], horizontal=True)
                    if "AI 자동 생성" in text_gen_mode:
                        copy_tone = st.selectbox("AI 문구 톤앤매너",
                                                 ["감성적인 (인스타 감성)", "친근한 (단골 유도)", "위트있는 (B급 감성)", "전문적인 (신뢰감)"])
                    else:
                        custom_text = st.text_area("광고에 들어갈 문구를 적어주세요",
                                                   placeholder="예: 봄맞이 신상 딸기 라떼 출시! 지금 방문하시면 10% 할인해 드립니다.")
                    st.markdown("<br>", unsafe_allow_html=True)
                    col_opt1, col_opt2 = st.columns(2)
                    
                    with col_opt1:
                        # 🔥 [변경 1] 우리가 만든 26종 폰트 리스트 적용!
                        font_list = [
                            "G마켓 산스", "프리텐다드", "나눔고딕", "나눔명조",
                            "제주돌담체", "메모먼트 꾹꾹체", "카페24 슬림맥스",
                            "읏맨-궁서체", "정선아리랑체", "영월체",
                            "인천교육자람체", "평창평화체", "케리스 케듀체 Line",
                            "그리운 경찰공평체", "그리운 경찰감성체",
                            "배달의민족 도현체", "배달의민족 연성체", "배달의민족 주아체", 
                            "배달의민족 한나는열한살체", "배달의민족 한나체 Air", "배달의민족 한나체 Pro", 
                            "배달의민족 을지로체", "배달의민족 을지로10년후체", "배달의민족 을지로오래오래체", 
                            "배달의민족 기랑해랑체", "배달의민족 꾸불림체"
                        ]
                        font_type = st.selectbox("폰트 선택", font_list)
                        font_size = st.slider("글씨 크기", min_value=10, max_value=100, value=50, step=5)
                    with col_opt2:
                        text_position = st.selectbox("텍스트 위치", ["자동 (AI 판단)", "상단 배치", "중앙 배치", "하단 배치"])
                        font_color = st.color_picker("글씨 색상", "#FFFFFF")
                else:
                    st.markdown("<br><h3 style='color: #1B263B;'>🎨 배경 테마</h3>", unsafe_allow_html=True)
                    vibe_display = st.selectbox("분위기 선택", ["ai가 알아서 해 (AI)", "모던하고 세련된 (Modern)", "따뜻하고 아늑한 (Vintage)",
                                                             "밝고 경쾌한 (Nature)", "고급스럽고 우아한 (Luxury)"])

                col_b1, _, col_b2 = st.columns([3, 1, 3])
                with col_b1:
                    if st.button("← 이전", use_container_width=True):
                        st.session_state.step = STEP_UPLOAD if st.session_state.has_photo else STEP_CATEGORY
                        st.rerun()
                with col_b2:
                    if product_name and st.button("✨ 최종 생성하기", use_container_width=True):
                        scale_map = {"작게 (20%)": "small", "보통 (50%)": "default", "크게 (80%)": "large"}
                        st.session_state.details = {
                            'name': product_name, 'platform': platform, 'vibe_display': vibe_display,
                            'theme_eng': theme_eng_selected, 'text_position': text_position, 'font_type': font_type,
                            'font_size': font_size, 'font_color': font_color, 'copy_tone': copy_tone,
                            'product_scale': scale_map.get(product_scale, "default"), 'custom_prompt': custom_prompt,
                            'text_gen_mode': text_gen_mode, 'custom_text': custom_text
                        }

                        # 상태를 로딩으로 넘김
                        st.session_state.step = STEP_LOADING
                        st.session_state.start_api_call = False

                        # 🚨 [핵심 2] 버튼을 누르는 순간 위에서 만든 details_container 껍데기를 날려버립니다.
                        details_container.empty()

                        # 그 후 화면 새로고침
                        st.rerun()


# ==================== ⏳ Step 5: 로딩 애니메이션 및 통신 전용 화면 ====================
elif st.session_state.step == STEP_LOADING:
    st.markdown("<div class='title-container'><h1>⏳ 광고물 생성중...</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='loading_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):

            import json, os
            from streamlit_lottie import st_lottie

            try:
                lottie_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loading", "Dino_Loading.json")
                with open(lottie_path, "r", encoding="utf-8") as f:
                    lottie_json = json.load(f)
                st_lottie(lottie_json, height=400, key="generating_lottie")
            except Exception:
                pass

            st.info("🎨 AI가 마법을 부리는 중입니다... (약 30초 소요)")

    # 🔥 [스트림릿 블로킹 해결 핵심 코드]
    if not st.session_state.start_api_call:
        st.session_state.start_api_call = True
        st.rerun()

    # 여기서부터 실제 통신 (브라우저에는 이미 폼이 사라지고 완벽하게 로딩창만 떠 있음)
    else:
        try:
            ratio_raw = st.session_state.details['platform']
            ratio = "1:1" if "1:1" in ratio_raw else "16:9" if "16:9" in ratio_raw else "4:5"
            
            # 🔥 [변경 2] 모드에 따라 주소와 Payload를 똑똑하게 나눕니다!
            if st.session_state.app_mode == 'expert':
                theme_eng = st.session_state.details['theme_eng']
                # config에 EXPERT_GENERATE가 없을 수 있으므로 EASY_GENERATE 주소를 재활용해서 치환합니다.
                target_url = config.API.EASY_GENERATE.replace("/easy/", "/expert/")
                
                payload = {
                    "mode": "i2i" if st.session_state.has_photo else "t2i",
                    "ratio": ratio,
                    "product_name": st.session_state.details['name'],
                    "theme": theme_eng,
                    "product_scale": st.session_state.details.get('product_scale', 'default'),
                    "custom_prompt": st.session_state.details.get('custom_prompt', ''),
                    "text_gen_mode": st.session_state.details.get('text_gen_mode', ''),
                    "copy_tone": st.session_state.details.get('copy_tone', ''),
                    "custom_text": st.session_state.details.get('custom_text', ''),
                    "font_type": st.session_state.details.get('font_type', 'G마켓 산스'),
                    "font_size": st.session_state.details.get('font_size', 50),
                    "font_color": st.session_state.details.get('font_color', '#FFFFFF'),
                    "text_position": st.session_state.details.get('text_position', '자동 (AI 판단)')
                }
            else:
                vibe_map = {"모던하고 세련된 (Modern)": "modern cafe", "따뜻하고 아늑한 (Vintage)": "vintage",
                            "밝고 경쾌한 (Nature)": "nature", "고급스럽고 우아한 (Luxury)": "luxury"}
                theme_eng = vibe_map.get(st.session_state.details['vibe_display'], "modern cafe")
                target_url = config.API.EASY_GENERATE
                
                payload = {
                    "mode": "i2i" if st.session_state.has_photo else "t2i",
                    "ratio": ratio,
                    "product_name": st.session_state.details['name'],
                    "theme": theme_eng
                }

            if not st.session_state.has_photo: 
                payload["category"] = st.session_state.product_category.split(' ')[-1]
                
            files = {"image": st.session_state.uploaded_file.getvalue()} if (
                        st.session_state.has_photo and st.session_state.uploaded_file) else None

            # 결정된 target_url로 쏩니다!
            response = requests.post(target_url, data=payload, files=files, timeout=180)

            if response.status_code == 200:
                st.session_state.final_result_img = Image.open(io.BytesIO(response.content))
                st.session_state.step = STEP_RESULT  # 완료 시 결과 화면으로 넘어감
                st.rerun()
            else:
                st.error(f"서버 에러 발생: {response.status_code}")
                if st.button("홈으로 가기"): st.session_state.step = STEP_HOME; st.rerun()

        except Exception as e:
            st.error(f"연결 실패: 백엔드 서버가 켜져 있는지 확인하세요. ({e})")
            if st.button("홈으로 가기"): st.session_state.step = STEP_HOME; st.rerun()


# ==================== 🎉 Step 6: 최종 결과 화면 ====================
elif st.session_state.step == STEP_RESULT:
    st.markdown("<div class='title-container'><h1>🎉 광고물이 완성되었어요!</h1></div>", unsafe_allow_html=True)
    _, col2, _ = st.columns([1, 3, 1])
    with col2:
        with stylable_container(key='result_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; }"):

            # 최종 이미지 및 알림 출력
            st.image(st.session_state.final_result_img, use_container_width=True)
            st.success(f"✅ [{st.session_state.app_mode.upper()} 모드] AI 합성 이미지 생성 완료!")

            col_r1, col_r2 = st.columns(2)
            with col_r1:
                if st.button("🏠 처음부터 새로 만들기", use_container_width=True):
                    st.session_state.clear()
                    st.rerun()
            with col_r2:
                if st.button("🔄 다시 생성하기", use_container_width=True):
                    st.session_state.final_result_img = None
                    st.session_state.start_api_call = False
                    st.session_state.step = STEP_LOADING  # 다시 생성 시 로딩 단계로 복귀
                    st.rerun()