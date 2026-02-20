# main.py
import uvicorn
import os
from fastapi import FastAPI
from pathlib import Path
import sys

# ============================================================================
# [설정] 경로 인식 (매우 중요)
# ============================================================================
# services나 routers 폴더를 import 할 때 경로 에러를 방지합니다.
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.append(str(BASE_DIR))

# ============================================================================
# [앱 초기화]
# ============================================================================
app = FastAPI(
    title="Flux Easy Server",
    description="Flux + IS-Net 기반의 통합 이미지 생성 서버",
    version="2.0"
)

# ============================================================================
# [라우터 연결]
# ============================================================================
# 우리가 만든 'easy_mode' 웨이터를 고용합니다.
from routers import easy_mode
from routers import expert_mode  # ✨ 1. 여기에 expert_mode 가져오기 추가!

app.include_router(easy_mode.router)
app.include_router(expert_mode.router) # ✨ 2. 여기에 expert_mode 연결 추가!

@app.get("/")
def health_check():
    return {"status": "ok", "message": "Flux Server is Running! 🚀"}

# ============================================================================
# [서버 실행]
# ============================================================================
if __name__ == "__main__":
    # 포트 8000번에서 실행
    print("🔥 서버를 시작합니다...")
    uvicorn.run(app, host="0.0.0.0", port=8000)