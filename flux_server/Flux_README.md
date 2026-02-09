# Team AdGen - Flux Server 가이드 (GCP Ver.)

이 가이드는 **GCP(Deep Learning VM)** 환경을 기준으로 작성되었습니다.
복잡한 설치 없이 스크립트 한 방으로 세팅이 끝납니다.

> **⚠️ 중요 알림 (필독!)**
> 따로 모델을 다운로드하거나 업로드하지 마세요! (`make app` 하면 알아서 연결됩니다.)

터미널을 열고 아래 명령어들을 순서대로 입력하세요.

---

## 🆕 1. 최초로 실행할 때

### 1. 프로젝트로 이동

```bash
cd Team-AdGen-Project/flux_server

```

### 2. 자동 세팅 스크립트 실행

이 스크립트가 **가상환경(flux_env) 생성**과 **필요한 라이브러리 설치**를 자동으로 처리합니다.
(GCP에 기본 내장된 Conda를 사용하므로 별도 설치가 필요 없습니다.)

```bash
bash setup_all.sh

```

### 3. 서버 실행

세팅이 끝나면 가상환경에 들어가서 서버를 켭니다.

```bash
# 1. 방 들어가기 (필수)
conda activate flux_env

# 2. 서버 실행 (라이브러리 확인 + 모델 연결 + 실행)
make app

```

---

## 🚀 2. 평소에 실행할 때

다음에 다시 접속했을 때는 이것만 기억하세요.

```bash
# 1. 폴더 이동
cd ~/Team-AdGen-Project/flux_server

# 2. 방 들어가기
conda activate flux_env

# 3. 서버 실행
make app

```

---

## ❓ FAQ

**Q. `make app`을 쳤는데 에러가 나요**
A. 두 가지를 확인해주세요.

1. **현재 위치:** `ls`를 쳤을 때 `server.py`가 보여야 합니다. (`flux_server` 폴더 안인지 확인)
2. **가상환경:** 터미널 프롬프트 앞에 `(flux_env)`가 떠 있어야 합니다. 안 떠 있다면 `conda activate flux_env`를 입력하세요.

**Q. `Permission denied` (권한 오류)가 떠요.**
A. 공유 모델 폴더에 접근 권한이 없는 경우입니다. 슬랙/카톡으로 준영(`spai0535`)에게 **"폴더 권한 풀어주세요"** 라고 요청하세요.

**Q. 서버를 끄고 싶어요.**
A. `Ctrl + C`를 누르면 서버가 안전하게 종료됩니다.

**Q. API 문서(Swagger) 주소는?**
A. 서버 실행 후 아래 주소로 접속하세요.

* **외부 접속:** [http://35.226.245.91:8000/docs](http://35.226.245.91:8000/docs) (IP가 바뀌면 접속 불가)
* **VS Code 사용 시:** `PORTS` 탭에서 8000번 지구본 아이콘 클릭

