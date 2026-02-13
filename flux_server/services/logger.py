# services/logger.py
import logging
import sys

# 1. 로거(Logger) 생성
# 이름은 'FluxServer'로 지정
logger = logging.getLogger("FluxServer")
logger.setLevel(logging.INFO)

# 2. 출력 형식 설정 (여기가 핵심! ✨)
# 예: [14:30:25] 메시지 내용
formatter = logging.Formatter(
    fmt="[%(asctime)s] %(message)s",
    datefmt="%H:%M:%S" 
)

# 3. 콘솔 핸들러 (화면에 출력하는 놈)
stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setFormatter(formatter)

# 4. 로거에 핸들러 장착
# 중복 출력 방지: 핸들러가 없을 때만 추가
if not logger.handlers:
    logger.addHandler(stream_handler)

# 밖에서 쓸 때는 이 'log' 변수를 import 해서 쓰면 됨
log = logger