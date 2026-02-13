# ==========================================
# Flux Server 자동화 스크립트 (Make app)
# ==========================================

# 1. 설정 변수
PYTHON = python
PIP = pip

# [핵심] 공유 모델 경로 (수정 금지!)
SOURCE_MODEL_PATH = /home/spai0535/models_storage

# 2. 기본 타겟
all: app

# ==========================================
# [명령어 정의]
# ==========================================

# [0] 가상환경 체크
check_env:
	@if [ -z "$(CONDA_DEFAULT_ENV)" ]; then \
		echo "❌ [에러] Conda 가상환경이 활성화되지 않았습니다!"; \
		exit 1; \
	fi

# [1] 라이브러리 설치
install:
	@echo "📦 [1/3] 라이브러리 설치 중..."
	$(PIP) install --no-cache-dir -r requirements.txt
	@echo "✅ 설치 완료!"

# [2] 모델 연결: 심볼릭 링크 (공유 자원 활용) 🔗
link:
	@echo "🔗 [2/3] 모델 파일 심볼릭 링크 연결 중..."
	@# 1. 이미 models 폴더(또는 링크)가 있는지 확인
	@if [ -L "models" ]; then \
		echo "   ➡️ 이미 심볼릭 링크가 연결되어 있습니다. (Pass)"; \
	elif [ -d "models" ]; then \
		echo "   ⚠️ [주의] 'models'라는 실제 폴더가 이미 있습니다!"; \
		echo "   👉 공유 모델을 쓰려면 기존 폴더를 지우세요 (rm -rf models)"; \
		exit 1; \
	else \
		echo "   ➡️ 공유 모델($(SOURCE_MODEL_PATH)) -> './models' 연결 중..."; \
		ln -s $(SOURCE_MODEL_PATH) ./models; \
		echo "   ✅ 연결 완료!"; \
	fi

	@# 2. 권한 및 파일 검증 (3대장: Flux, VAE, Text Encoder)
	@echo "   🔎 연결된 파일 무결성 검사 중..."
	
	@# (1) Flux 메인 모델
	@if [ -f "models/flux-2-klein-4b.safetensors" ]; then \
		echo "   ✅ Flux 모델 확인됨"; \
	else \
		echo "   ❌ [오류] Flux 모델이 없습니다!"; \
		echo "   👉 원인: 권한 문제거나, 원본 경로($(SOURCE_MODEL_PATH))에 파일이 없습니다."; \
		exit 1; \
	fi

	@# (2) VAE (오토인코더) - 추가됨 ✨
	@if [ -f "models/ae.safetensors" ]; then \
		echo "   ✅ VAE (오토인코더) 확인됨"; \
	else \
		echo "   ❌ [오류] VAE 모델이 없습니다!"; \
		exit 1; \
	fi

	@# (3) Text Encoder 폴더 - 추가됨 ✨
	@if [ -d "models/hub/models--Qwen--Qwen3-4B-FP8" ]; then \
		echo "   ✅ Text Encoder 확인됨"; \
	else \
		echo "   ⚠️ [주의] Text Encoder 폴더가 안 보입니다. (자동 다운로드될 수 있음)"; \
	fi

# [3] 서버 실행
run:
	@echo "🔥 [3/3] 서버를 시작합니다..."
	$(PYTHON) main.py			y
# server.py
# ==========================================
# 실행 순서
# ==========================================
app: check_env install link run