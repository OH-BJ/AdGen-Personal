# frontend/expert_mode.py
import streamlit as st
from streamlit_extras.stylable_container import stylable_container
from streamlit_image_select import image_select
from streamlit_lottie import st_lottie
from streamlit_drawable_canvas import st_canvas
import numpy as np
import base64
import requests
import time
from PIL import Image
import io
import os
import json
import config


# ==================== 🔥 유틸 함수 ====================
def image_to_base64(image):
    buffered = io.BytesIO()
    if image.mode != "RGBA":
        image = image.convert("RGBA")
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"


# ==================== 🔥 세션 상태 초기화 ====================
def init_expert_session():
    if 'expert_step' not in st.session_state: st.session_state.expert_step = 'home'
    if 'expert_mode_type' not in st.session_state: st.session_state.expert_mode_type = None
    if 'uploaded_image' not in st.session_state: st.session_state.uploaded_image = None
    if 'selected_main_cat' not in st.session_state: st.session_state.selected_main_cat = None
    if 'selected_category' not in st.session_state: st.session_state.selected_category = None
    if 'selected_ratio' not in st.session_state: st.session_state.selected_ratio = None
    if 'background_style' not in st.session_state: st.session_state.background_style = None
    if 'food_position' not in st.session_state: st.session_state.food_position = None
    if 'product_scale' not in st.session_state: st.session_state.product_scale = "default"
    if 'product_name' not in st.session_state: st.session_state.product_name = ""
    if 'text_gen_mode' not in st.session_state: st.session_state.text_gen_mode = None
    if 'copy_tone' not in st.session_state: st.session_state.copy_tone = None
    if 'custom_text' not in st.session_state: st.session_state.custom_text = ""
    if 'selected_font' not in st.session_state: st.session_state.selected_font = "G마켓 산스"
    if 'font_size' not in st.session_state: st.session_state.font_size = 50
    if 'font_color' not in st.session_state: st.session_state.font_color = "#FFFFFF"
    if 'text_position' not in st.session_state: st.session_state.text_position = "자동 (AI 판단)"
    if 'final_image' not in st.session_state: st.session_state.final_image = None
    if 'start_expert_api' not in st.session_state: st.session_state.start_expert_api = False
    if 'api_called_already' not in st.session_state: st.session_state.api_called_already = False
    if 'update_counter' not in st.session_state: st.session_state.update_counter = 0


def render_home():
    st.markdown('<div class="title-container"><h1>🎨 AdGen Expert Mode</h1><p>세밀한 조정으로 완벽한 광고를 만드세요</p></div>',
                unsafe_allow_html=True)
    with stylable_container(key='expert_home_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.85); backdrop-filter: blur(20px); padding: 4rem 5rem; border-radius: 25px; box-shadow: 0 25px 70px rgba(0,0,0,0.4); margin: 2rem auto; max-width: 1000px; }"):
        st.markdown('<div class="navy-text"><h4>🎯 전문가 모드만의 특별한 기능</h4></div>', unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**✨ 세밀한 컨트롤**\n- 🎨 배경 스타일 시안 선택\n- 📍 제품 위치/크기 조절\n- ✍️ 카피 톤앤매너 설정\n- 🔤 26종 폰트 선택")
        with col2:
            st.markdown("**🎯 이런 분들께 추천**\n- 디테일한 조정이 필요한 분\n- 브랜드 정체성이 명확한 분\n- 다양한 시안을 만들어보고 싶은 분\n- 완벽한 퀄리티를 원하는 분")
        st.markdown("<br>", unsafe_allow_html=True)
        col_b1, col_b2 = st.columns(2)
        with col_b1:
            if st.button("⬅️ 메인 화면으로",
                         use_container_width=True): st.session_state.global_step = 'select_mode'; st.rerun()
        with col_b2:
            if st.button("🚀 전문가 모드 시작하기",
                         use_container_width=True): st.session_state.expert_step = 'select_path'; st.rerun()


def render_select_path():
    st.markdown('<div class="title-container"><h1>📸 제품 사진이 있으신가요?</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_path_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📤 네, 제품 사진이 있어요\n(I2I)", use_container_width=True):
                st.session_state.expert_mode_type = 'i2i';
                st.session_state.expert_step = 'upload_or_category';
                st.rerun()
        with col2:
            if st.button("🎨 아니요, AI가 만들어주세요\n(T2I)", use_container_width=True):
                st.session_state.expert_mode_type = 't2i';
                st.session_state.expert_step = 'upload_or_category';
                st.rerun()
        if st.button("⬅️ 이전"): st.session_state.expert_step = 'home'; st.rerun()


def render_upload_or_category():
    upload_placeholder = st.empty()

    with upload_placeholder.container():
        title = "📤 제품 사진을 업로드해주세요" if st.session_state.expert_mode_type == 'i2i' else "☕ 어떤 메뉴인가요?"
        st.markdown(f'<div class="title-container"><h1>{title}</h1></div>', unsafe_allow_html=True)
        with stylable_container(key='expert_upload_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
            can_proceed = False
            if st.session_state.expert_mode_type == 'i2i':
                uploaded_file = st.file_uploader("이미지를 선택하세요 (JPG, PNG)", type=['jpg', 'jpeg', 'png'])
                if uploaded_file:
                    st.session_state.uploaded_image = uploaded_file
                    st.image(Image.open(uploaded_file), caption="업로드된 이미지", use_container_width=True)
                    can_proceed = True
            else:
                menu_dict = {
                    "☕ 에스프레소 & 커피": ["에스프레소", "아메리카노", "카페 라떼", "바닐라 라떼", "카라멜 마끼아또", "카페 모카", "콜드브루"],
                    "🥛 밀크 베버리지": ["딸기 라떼", "녹차 라떼", "초코 라떼", "고구마 라떼", "밀크티"],
                    "🍹 에이드 & 스무디": ["레몬 에이드", "자몽 에이드", "청포도 에이드", "블루레몬 에이드", "요거트 스무디", "딸기 스무디", "망고 스무디", "초코 스무디"],
                    "🍰 디저트 (케이크)": ["치즈 케이크", "티라미수", "딸기 생크림 케이크", "초코 케이크"],
                    "🥐 디저트 (베이커리)": ["허니 브레드", "크로플", "소금빵", "베이글", "마카롱", "초코칩 쿠키"]
                }
                main_cat = st.selectbox("1. 대분류를 선택하세요", list(menu_dict.keys()))
                if main_cat:
                    sub_cat = st.selectbox("2. 상세 메뉴를 선택하세요", menu_dict[main_cat])
                    st.session_state.selected_category = sub_cat
                    st.success(f"✅ '{sub_cat}' 선택 완료!")
                    can_proceed = True

            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전"): st.session_state.expert_step = 'select_path'; st.rerun()
            with col2:
                if st.button("다음 ➡️", disabled=not can_proceed):
                    st.session_state.expert_step = 'select_ratio'
                    upload_placeholder.empty()
                    st.rerun()


def render_select_ratio():
    st.markdown('<div class="title-container"><h1>📐 이미지 비율을 선택하세요</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_ratio_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        ratios = {"1:1": "인스타그램 피드", "4:5": "인스타그램 세로형", "16:9": "유튜브, 블로그"}
        cols = st.columns(3)
        for idx, (ratio, desc) in enumerate(ratios.items()):
            with cols[idx]:
                if st.button(f"📱 {ratio}\n{desc}", use_container_width=True): st.session_state.selected_ratio = ratio
        if st.session_state.selected_ratio: st.success(f"✅ {st.session_state.selected_ratio} 선택됨!")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("⬅️ 이전"): st.session_state.expert_step = 'upload_or_category'; st.rerun()
        with col2:
            if st.button("다음 ➡️",
                         disabled=not st.session_state.selected_ratio): st.session_state.expert_step = 'select_background_style'; st.rerun()


def render_select_background_style():
    style_placeholder = st.empty()

    with style_placeholder.container():
        st.markdown('<div class="title-container"><h1>🎨 배경 스타일을 선택하세요</h1></div>', unsafe_allow_html=True)
        with stylable_container(key='expert_style_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):

            img_options = [
                "https://images.unsplash.com/photo-1528698827591-e19ccd7bc23d?w=500&q=80",
                "https://images.unsplash.com/photo-1554118811-1e0d58224f24?w=500&q=80",
                "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=500&q=80",
                "https://images.unsplash.com/photo-1559925393-8be0ec4767c8?w=500&q=80",
                "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?w=500&q=80"
            ]
            captions = ["✨ 깔끔한 스튜디오 (추천)", "따뜻한 빈티지", "모던 카페", "밝은 자연(Nature)", "고급스러운 럭셔리"]
            theme_keys = ["studio", "vintage", "modern cafe", "nature", "luxury"]

            selected_index = image_select(label="원하는 분위기를 클릭하세요", images=img_options, captions=captions,
                                          use_container_width=True, return_value="index")
            st.session_state.background_style = theme_keys[selected_index]

            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전"): st.session_state.expert_step = 'select_ratio'; st.rerun()
            with col2:
                if st.button("다음 ➡️"):
                    st.session_state.expert_step = 'select_position'
                    style_placeholder.empty()
                    st.rerun()


def render_select_position():
    pos_placeholder = st.empty()

    with pos_placeholder.container():
        st.markdown('<div class="title-container"><h1>📍 제품 배치 및 크기 조절</h1></div>', unsafe_allow_html=True)
        with stylable_container(key='expert_position_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):

            st.markdown("#### 📏 1. 제품 크기 (Scale)")
            scale_label = st.select_slider("", options=["작게 (20%)", "보통 (50%)", "크게 (80%)"], value="보통 (50%)")
            scale_map = {"작게 (20%)": "small", "보통 (50%)": "default", "크게 (80%)": "large"}
            st.session_state.product_scale = scale_map[scale_label]

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("#### 📍 2. 제품 위치 선택 (9분할 터치)")
            st.markdown(
                "<p style='color: #555; font-size: 0.95rem; margin-top: -10px;'>이미지 위를 클릭하여 제품이 놓일 위치를 선택해주세요.</p>",
                unsafe_allow_html=True)

            CANVAS_WIDTH = 300
            CANVAS_HEIGHT = 300
            cell_w = CANVAS_WIDTH / 3
            cell_h = CANVAS_HEIGHT / 3

            # 배경 이미지를 흰색(255)으로 꽉 채워서 생성
            if st.session_state.expert_mode_type == 'i2i' and st.session_state.uploaded_image:
                pil_image = Image.open(st.session_state.uploaded_image)
            else:
                pil_image = Image.fromarray(np.full((CANVAS_HEIGHT, CANVAS_WIDTH, 3), 255, dtype=np.uint8))

            pil_image = pil_image.resize((int(CANVAS_WIDTH), int(CANVAS_HEIGHT)))
            bg_base64 = image_to_base64(pil_image)

            initial_objects = []

            # 배경 이미지 덮기
            initial_objects.append({
                "type": "image", "src": bg_base64,
                "left": 0, "top": 0, "width": CANVAS_WIDTH, "height": CANVAS_HEIGHT,
                "selectable": False, "evented": False
            })

            # 선택된 빨간 박스
            if st.session_state.food_position:
                pos = st.session_state.food_position
                row = (pos - 1) // 3
                col = (pos - 1) % 3
                initial_objects.append({
                    "type": "rect", "left": col * cell_w, "top": row * cell_h,
                    "width": cell_w, "height": cell_h,
                    "fill": "rgba(255, 99, 71, 0.5)", "stroke": "red", "strokeWidth": 2,
                    "selectable": False, "evented": False
                })

            # 9분할 선
            for i in range(1, 3):
                initial_objects.append(
                    {"type": "line", "x1": i * cell_w, "y1": 0, "x2": i * cell_w, "y2": CANVAS_HEIGHT,
                     "stroke": "black", "strokeWidth": 2, "selectable": False, "evented": False})
                initial_objects.append(
                    {"type": "line", "x1": 0, "y1": i * cell_h, "x2": CANVAS_WIDTH, "y2": i * cell_h, "stroke": "black",
                     "strokeWidth": 2, "selectable": False, "evented": False})

            # ==========================================================
            # 🔥 [핵심 해결책] 캔버스를 담고 있는 iframe 자체의 크기를 강제 고정!
            # ==========================================================
            st.markdown(f"""
                <style>
                iframe[title*="streamlit_drawable_canvas"] {{
                    width: {CANVAS_WIDTH}px !important;
                    max-width: {CANVAS_WIDTH}px !important;
                    height: {CANVAS_HEIGHT}px !important;
                    margin: 0 auto !important; /* 무조건 중앙 정렬 */
                    display: block !important;
                    box-shadow: 0 4px 10px rgba(0,0,0,0.1); /* 살짝 그림자 추가로 예쁘게 */
                }}
                </style>
            """, unsafe_allow_html=True)

            # 불필요한 컬럼 나누기 제거하고 바로 출력
            dynamic_key = f"grid_canvas_{st.session_state.update_counter}"
            canvas_result = st_canvas(
                fill_color="rgba(0,0,0,0)",
                stroke_width=2,
                background_color="#ffffff",
                background_image=None,
                initial_drawing={"version": "4.4.0", "objects": initial_objects},
                update_streamlit=True,
                height=CANVAS_HEIGHT,
                width=CANVAS_WIDTH,
                drawing_mode="point",
                point_display_radius=0,
                display_toolbar=False,
                key=dynamic_key,
            )

            # 클릭 좌표 판별
            if canvas_result.json_data:
                objects = canvas_result.json_data["objects"]
                new_points = [obj for obj in objects if obj.get("type") == "circle"]

                if new_points:
                    last = new_points[-1]
                    col_idx = int(last["left"] // cell_w)
                    row_idx = int(last["top"] // cell_h)

                    if 0 <= col_idx < 3 and 0 <= row_idx < 3:
                        clicked_pos = row_idx * 3 + col_idx + 1

                        if st.session_state.food_position == clicked_pos:
                            st.session_state.food_position = None
                        else:
                            st.session_state.food_position = clicked_pos

                        st.session_state.update_counter += 1
                        st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)
            position_map = {1: "↖️ 좌상단", 2: "⬆️ 상단", 3: "↗️ 우상단", 4: "⬅️ 좌측", 5: "⏺️ 중앙", 6: "➡️ 우측", 7: "↙️ 좌하단",
                            8: "⬇️ 하단", 9: "↘️ 우하단"}
            if st.session_state.food_position:
                st.success(f"✅ 선택된 위치: {position_map[st.session_state.food_position]}")
            else:
                st.info("👆 위 이미지의 원하는 영역을 클릭해주세요.")

            st.markdown("<hr>", unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⬅️ 이전"): st.session_state.expert_step = 'select_background_style'; st.rerun()
            with col2:
                if st.button("다음 ➡️", disabled=not st.session_state.food_position):
                    st.session_state.expert_step = 'copy_and_font'
                    pos_placeholder.empty()
                    st.rerun()


def render_copy_and_font():
    font_placeholder = st.empty()

    with font_placeholder.container():
        st.markdown('<div class="title-container"><h1>✍️ 텍스트 옵션을 설정하세요</h1></div>', unsafe_allow_html=True)
        with stylable_container(key='expert_copy_card',
                                css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
            st.markdown("#### 📣 기본 정보 및 문구 설정")
            default_name = st.session_state.selected_category if st.session_state.selected_category else ""
            st.session_state.product_name = st.text_input("제품명", value=default_name)

            text_gen_mode = st.radio("문구 작성 방식", ["🤖 AI 자동 생성 (추천)", "✍️ 직접 문구 입력하기"], horizontal=True)
            st.session_state.text_gen_mode = text_gen_mode
            if "AI 자동 생성" in text_gen_mode:
                st.session_state.copy_tone = st.selectbox("AI 문구 톤앤매너", ["감성적인 (인스타 감성)", "친근한 (단골 유도)", "위트있는 (B급 감성)",
                                                                         "전문적인 (신뢰감)"])
            else:
                st.session_state.custom_text = st.text_area("광고에 들어갈 문구를 적어주세요")

            st.markdown("---")
            st.markdown("#### 🔤 폰트 및 디자인 설정")
            col1, col2 = st.columns(2)
            with col1:
                font_list = ["G마켓 산스", "프리텐다드", "나눔고딕", "나눔명조", "제주돌담체", "메모먼트 꾹꾹체", "카페24 슬림맥스", "읏맨-궁서체", "정선아리랑체",
                             "영월체", "인천교육자람체", "평창평화체", "케리스 케듀체 Line", "그리운 경찰공평체", "그리운 경찰감성체", "배달의민족 도현체",
                             "배달의민족 연성체", "배달의민족 주아체", "배달의민족 한나는열한살체", "배달의민족 한나체 Air", "배달의민족 한나체 Pro", "배달의민족 을지로체",
                             "배달의민족 을지로10년후체", "배달의민족 을지로오래오래체", "배달의민족 기랑해랑체", "배달의민족 꾸불림체"]
                st.session_state.selected_font = st.selectbox("폰트 선택", font_list)
                st.session_state.font_size = st.slider("글씨 크기", min_value=45, max_value=100, value=70, step=5)

            with col2:
                st.session_state.text_position = "자동 (AI 판단)"
                st.session_state.font_color = st.color_picker("글씨 색상", "#FFFFFF")

            col_b1, col_b2 = st.columns(2)
            with col_b1:
                if st.button("⬅️ 이전"): st.session_state.expert_step = 'select_position'; st.rerun()
            with col2:
                if st.session_state.product_name and st.button("✨최종 이미지 생성하기!"):
                    st.session_state.expert_step = 'generating_final'
                    st.session_state.start_expert_api = False
                    st.session_state.api_called_already = False

                    font_placeholder.empty()
                    st.rerun()


def render_generating_final():
    st.markdown("<div class='title-container'><h1>⏳ 최종 광고 이미지 생성 중...</h1></div>", unsafe_allow_html=True)
    with stylable_container(key='expert_final_gen_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.6); backdrop-filter: blur(20px); padding: 4rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        try:
            lottie_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loading", "Dino_Loading.json")
            with open(lottie_path, "r", encoding="utf-8") as f:
                st_lottie(json.load(f), height=400, key="final_lottie")
        except:
            pass
        st.info("🎨 AI가 모든 설정을 융합해 이미지를 그리고 있습니다... (약 30초 소요)")

        if st.session_state.get('api_called_already', False): return

        if not st.session_state.start_expert_api:
            st.session_state.start_expert_api = True
            st.rerun()
        else:
            try:
                st.session_state.api_called_already = True
                target_url = config.API.EXPERT_GENERATE  # 👈 실제 백엔드 전문가용 엔드포인트에 맞게 수정

                pos_eng_map = {1: "top-left", 2: "top", 3: "top-right", 4: "left", 5: "center", 6: "right",
                               7: "bottom-left", 8: "bottom", 9: "bottom-right"}
                target_pos = pos_eng_map.get(st.session_state.food_position, "center")

                payload = {
                    "mode": st.session_state.expert_mode_type,
                    "ratio": st.session_state.selected_ratio,
                    "user_prompt": st.session_state.background_style,
                    "position": target_pos,
                    "object_size": st.session_state.product_scale,
                    "product_name": st.session_state.product_name,
                    "text_gen_mode": st.session_state.text_gen_mode,
                    "copy_tone": st.session_state.copy_tone if st.session_state.copy_tone else "",
                    "custom_text": st.session_state.custom_text if st.session_state.custom_text else "",
                    "font_type": st.session_state.selected_font,
                    "font_size": st.session_state.font_size,
                    "font_color": st.session_state.font_color,
                    "text_position": st.session_state.text_position
                }
                if st.session_state.expert_mode_type == 't2i': payload["category"] = st.session_state.selected_category
                files = {"image": st.session_state.uploaded_image.getvalue()} if (
                            st.session_state.expert_mode_type == 'i2i' and st.session_state.uploaded_image) else None

                response = requests.post(target_url, data=payload, files=files, timeout=180)
                st.session_state.api_called_already = False

                if response.status_code == 200:
                    st.session_state.final_image = Image.open(io.BytesIO(response.content))
                    st.session_state.expert_step = 'result';
                    st.rerun()
                else:
                    st.error(f"서버 에러 발생: {response.status_code}")
                    if st.button("홈으로 가기"): st.session_state.global_step = 'select_mode'; st.rerun()
            except Exception as e:
                st.session_state.api_called_already = False
                st.error(f"연결 실패: 백엔드 서버 확인 필요 ({e})")
                if st.button("홈으로 가기"): st.session_state.global_step = 'select_mode'; st.rerun()


def render_result():
    st.markdown('<div class="title-container"><h1>🎉 완성되었습니다!</h1></div>', unsafe_allow_html=True)
    with stylable_container(key='expert_result_card',
                            css_styles="{ background-color: rgba(255, 255, 255, 0.85); padding: 4rem 5rem; border-radius: 25px; margin: 2rem auto; max-width: 1000px; }"):
        st.image(st.session_state.final_image, use_container_width=True)
        st.success("✅ 전문가 모드로 제작한 광고 이미지가 준비되었습니다!")
        st.balloons()
        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🏠 메인 화면으로 돌아가기", use_container_width=True):
                for key in list(st.session_state.keys()):
                    if 'expert' in key or key in ['uploaded_image', 'selected_main_cat', 'selected_category',
                                                  'selected_ratio', 'background_style', 'product_name', 'final_image',
                                                  'food_position', 'product_scale']:
                        del st.session_state[key]
                st.session_state.global_step = 'select_mode';
                st.rerun()
        with col2:
            if st.button("🔄 옵션 바꿔서 다시 생성", use_container_width=True):
                st.session_state.expert_step = 'copy_and_font';
                st.rerun()


def app():
    init_expert_session()
    step = st.session_state.expert_step

    if step == 'home':
        render_home()
    elif step == 'select_path':
        render_select_path()
    elif step == 'upload_or_category':
        render_upload_or_category()
    elif step == 'select_ratio':
        render_select_ratio()
    elif step == 'select_background_style':
        render_select_background_style()
    elif step == 'select_position':
        render_select_position()
    elif step == 'copy_and_font':
        render_copy_and_font()
    elif step == 'generating_final':
        render_generating_final()
    elif step == 'result':
        render_result()


if __name__ == "__main__":
    app()