import streamlit as st
import requests
from PIL import Image
import io
import time

# API 서버 주소 (GCP 외부 IP 확인됨)
API_BASE_URL = "http://localhost:8000"  # 필요시 변경

st.title("🎨 AdGen API 테스트")
st.write(f"**API 서버:** `{API_BASE_URL}`")

# 사이드바에 연결 상태 확인
with st.sidebar:
    st.header("🔌 API 서버 상태")
    st.code(API_BASE_URL)
    
    if st.button("연결 테스트", type="primary"):
        try:
            # /docs 엔드포인트로 서버 상태 확인
            response = requests.get(f"{API_BASE_URL}/docs", timeout=5)
            if response.status_code == 200:
                st.success("✅ 서버 연결 성공!")
                st.info(f"Swagger UI: {API_BASE_URL}/docs")
            else:
                st.error(f"⚠️ 서버 응답 이상 (Status: {response.status_code})")
        except requests.exceptions.ConnectionError:
            st.error("❌ 서버에 연결할 수 없습니다")
        except requests.exceptions.Timeout:
            st.error("⏱️ 연결 시간 초과")
        except Exception as e:
            st.error(f"오류: {str(e)}")

# 탭으로 T2I와 I2I 구분
tab1, tab2 = st.tabs(["📝 Text-to-Image", "🖼️ Image-to-Image"])

# ==================== T2I 테스트 ====================
with tab1:
    st.header("텍스트로 이미지 생성")
    
    prompt = st.text_area(
        "프롬프트 입력",
        value="A modern minimalist coffee shop advertisement poster with elegant typography",
        height=100,
        help="생성하고 싶은 이미지를 설명하세요"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        width = st.number_input("너비 (width)", value=1360, min_value=512, max_value=2048, step=64)
    with col2:
        height = st.number_input("높이 (height)", value=768, min_value=512, max_value=2048, step=64)
    
    if st.button("🎨 T2I 생성 시작", type="primary", use_container_width=True):
        if not prompt.strip():
            st.error("프롬프트를 입력해주세요")
        else:
            with st.spinner("이미지 생성 중... (약 30-60초 소요)"):
                start_time = time.time()
                
                try:
                    # API 호출
                    response = requests.post(
                        f"{API_BASE_URL}/generate/t2i",
                        json={
                            "prompt": prompt,
                            "width": width,
                            "height": height
                        },
                        timeout=120  # 2분
                    )
                    
                    elapsed_time = time.time() - start_time
                    
                    if response.status_code == 200:
                        st.success(f"✅ 생성 완료! (소요 시간: {elapsed_time:.2f}초)")
                        
                        # 이미지 표시
                        image = Image.open(io.BytesIO(response.content))
                        st.image(image, caption=f"생성된 이미지 ({width}x{height})", use_container_width=True)
                        
                        # 다운로드 버튼
                        st.download_button(
                            label="💾 이미지 다운로드",
                            data=response.content,
                            file_name="generated_t2i.png",
                            mime="image/png",
                            use_container_width=True
                        )
                        
                        # 디버깅 정보
                        with st.expander("🔍 응답 정보"):
                            st.write(f"**Status Code:** {response.status_code}")
                            st.write(f"**Content-Type:** {response.headers.get('content-type')}")
                            st.write(f"**Content-Length:** {len(response.content):,} bytes ({len(response.content)/1024/1024:.2f}MB)")
                            st.write(f"**생성 시간:** {elapsed_time:.2f}초")
                    else:
                        st.error(f"❌ 생성 실패 (Status: {response.status_code})")
                        try:
                            error_detail = response.json().get("detail", "Unknown error")
                            st.error(f"**에러 메시지:** {error_detail}")
                        except:
                            st.error(f"**응답 내용:** {response.text[:500]}")
                            
                except requests.exceptions.Timeout:
                    st.error("⏱️ 요청 시간 초과. 서버가 응답하지 않습니다.")
                except requests.exceptions.ConnectionError:
                    st.error(f"❌ 서버 연결 실패. API 서버 주소를 확인해주세요: {API_BASE_URL}")
                except Exception as e:
                    st.error(f"❌ 오류 발생: {str(e)}")

# ==================== I2I 테스트 ====================
with tab2:
    st.header("이미지 기반 이미지 생성")
    
    uploaded_file = st.file_uploader(
        "참조 이미지 업로드",
        type=['png', 'jpg', 'jpeg'],
        help="참조할 이미지를 업로드하세요"
    )
    
    if uploaded_file:
        reference_image = Image.open(uploaded_file)
        st.image(reference_image, caption="업로드된 참조 이미지", width=300)
        
        # 이미지 크기 체크
        file_size_mb = len(uploaded_file.getvalue()) / (1024 * 1024)
        st.info(f"📊 이미지 크기: {file_size_mb:.2f}MB")
        
        if file_size_mb > 10:
            st.warning("⚠️ 이미지가 너무 큽니다. 10MB 이하로 업로드해주세요.")
    
    prompt_i2i = st.text_area(
        "프롬프트 입력 (I2I)",
        value="Transform this into a professional advertisement poster with modern design",
        height=100,
        help="참조 이미지를 어떻게 변형할지 설명하세요"
    )
    
    col1, col2 = st.columns(2)
    with col1:
        width_i2i = st.number_input("너비 (I2I)", value=1360, min_value=512, max_value=2048, step=64)
    with col2:
        height_i2i = st.number_input("높이 (I2I)", value=768, min_value=512, max_value=2048, step=64)
    
    if st.button("🎨 I2I 생성 시작", type="primary", use_container_width=True):
        if not uploaded_file:
            st.error("참조 이미지를 업로드해주세요")
        elif not prompt_i2i.strip():
            st.error("프롬프트를 입력해주세요")
        else:
            with st.spinner("이미지 생성 중... (약 30-60초 소요)"):
                start_time = time.time()
                
                try:
                    # 이미지를 바이트로 변환
                    img_byte_arr = io.BytesIO()
                    reference_image.save(img_byte_arr, format='PNG')
                    img_byte_arr = img_byte_arr.getvalue()
                    
                    # multipart/form-data로 전송
                    files = {'image': ('reference.png', img_byte_arr, 'image/png')}
                    data = {
                        'prompt': prompt_i2i,
                        'width': width_i2i,
                        'height': height_i2i
                    }
                    
                    response = requests.post(
                        f"{API_BASE_URL}/generate/i2i",
                        files=files,
                        data=data,
                        timeout=120
                    )
                    
                    elapsed_time = time.time() - start_time
                    
                    if response.status_code == 200:
                        st.success(f"✅ 생성 완료! (소요 시간: {elapsed_time:.2f}초)")
                        
                        # 이미지 표시
                        image = Image.open(io.BytesIO(response.content))
                        st.image(image, caption=f"생성된 이미지 ({width_i2i}x{height_i2i})", use_container_width=True)
                        
                        # 다운로드 버튼
                        st.download_button(
                            label="💾 이미지 다운로드",
                            data=response.content,
                            file_name="generated_i2i.png",
                            mime="image/png",
                            use_container_width=True
                        )
                        
                        # 디버깅 정보
                        with st.expander("🔍 응답 정보"):
                            st.write(f"**Status Code:** {response.status_code}")
                            st.write(f"**Content-Type:** {response.headers.get('content-type')}")
                            st.write(f"**Content-Length:** {len(response.content):,} bytes ({len(response.content)/1024/1024:.2f}MB)")
                            st.write(f"**생성 시간:** {elapsed_time:.2f}초")
                    else:
                        st.error(f"❌ 생성 실패 (Status: {response.status_code})")
                        try:
                            error_detail = response.json().get("detail", "Unknown error")
                            st.error(f"**에러 메시지:** {error_detail}")
                        except:
                            st.error(f"**응답 내용:** {response.text[:500]}")
                            
                except requests.exceptions.Timeout:
                    st.error("⏱️ 요청 시간 초과. 서버가 응답하지 않습니다.")
                except requests.exceptions.ConnectionError:
                    st.error(f"❌ 서버 연결 실패. API 서버 주소를 확인해주세요: {API_BASE_URL}")
                except Exception as e:
                    st.error(f"❌ 오류 발생: {str(e)}")

# 하단 정보
st.divider()
st.caption("💡 **Tip:** 사이드바에서 서버 연결 상태를 먼저 확인하세요!")