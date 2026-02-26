# 🚀 AdGen: 1분 만에 만드는 전문가급 AI 광고 생성기

> **"소상공인을 위한 가장 쉽고 완벽한 마케팅 파트너"** > 사용자의 간단한 입력만으로 고퀄리티 상품 이미지, 최적화된 프롬프트, 감성적인 광고 카피를 한 번에 제공합니다.

---

## 📺 Project Demo
<img width="1360" height="768" alt="36efb088eca855eea71bcbe8c9ff0020a43d7716939b2d80804ce381" src="https://github.com/user-attachments/assets/2c536916-6841-491f-8f1c-74b920680ba0" />

<img width="1360" height="768" alt="36efb088eca855eea71bcbe8c9ff0020a43d7716939b2d80804ce381" src="https://github.com/user-attachments/assets/2c536916-6841-491f-8f1c-74b920680ba0" />


---

## ✨ 핵심 기능 (Key Features)

### 1. AI 광고 이미지 생성 파이프라인
- **Vision AI 분석**: 원본 피사체의 특징(질감, 형태, 색상)을 완벽하게 분석하여 보존합니다.
- **I2I 업스케일링**: 생성된 이미지의 해상도를 높이고 배경과 피사체의 빛/그림자를 자연스럽게 융합합니다.

### 2. GPT 모델 기반 융합 솔루션
- **프롬프트 엔지니어링**: 사용자의 짧은 키워드를 AI 모델 최적화 프롬프트로 자동 변환합니다.
- **자동 카피 생성**: 상품의 분위기에 맞는 감성적인 광고 문구를 실시간으로 생성합니다.

### 3. 독립적 텍스트 렌더링 기술
- **작업 분리 전략**: 이미지 생성과 텍스트 삽입 과정을 완전히 분리하여 기존 AI의 고질병인 '글씨 뭉개짐'을 해결했습니다.
- **자체 렌더링 시스템**: 좌표 계산 알고리즘을 통해 상업용 폰트를 이미지 위에 완벽한 가독성으로 배치합니다.

---

## ⚙️ Model Serving & Setup

본 프로젝트의 핵심인 AI 모델 서버를 구동하기 위해서는 **`flux_server`** 디렉토리 내의 전용 가이드를 반드시 확인해 주시기 바랍니다.

- **모델 구동 가이드**: [📄 Flux_README.md](./flux_server/Flux_README.md)
- **주요 내용**: 
  - GPU 환경 설정 및 필수 의존성 설치 방법
  - 최적화된 모델 로드 및 추론(Inference) 실행 스크립트 상세 설명

---

## ⚙️ Model Serving & Setup

본 프로젝트의 핵심인 AI 모델 서버를 구동하기 위해서는 **`flux_server`** 디렉토리 내의 전용 가이드를 반드시 확인해 주시기 바랍니다.

- **모델 구동 가이드**: [📄 Flux_README.md](./flux_server/Flux_README.md)
- **주요 내용**: 
  - GPU 환경 설정 및 필수 의존성 설치 방법
  - 최적화된 모델 로드 및 추론(Inference) 실행 스크립트 상세 설명

---

## 🛠 Tech Stack

### AI & Data
- **Flux-2-Klein-4b** (벤치마킹 및 최종 채택)
- **GPT-5, GPT-5-mini** (Prompt & Copywriting)
- **Diffusers**, **PyTorch**, **ONNX**

### Backend & Infrastructure
- **Python (FastAPI)**
- **SSE (Server-Sent Events)**: 실시간 이미지 생성 상태 피드백 구현
- **Linux Swap Memory / Symbolic Link**: 제한된 GPU 리소스 환경에서의 OOM 에러 극복 및 스토리지 최적화

### Frontend
- **Streamlit**
- **Streamlit**

---

## 🔥 Troubleshooting (기술적 도전과 해결)

### 1. 30초의 벽: UX 로딩 문제 해결
- **Problem**: 생성형 AI 특성상 발생하는 긴 대기 시간(약 30초) 동안 유저 이탈 발생.
- **Solution**: **SSE(Server-Sent Events)** 통신을 도입하여 백엔드 처리 과정을 실시간 프로그레스 바(커피잔 UI)로 시각화, 심리적 대기 시간을 단축하고 UX를 개선했습니다.

### 2. 인프라 한계 극복: OOM(Out Of Memory) 해결
- **Problem**: 대용량 AI 모델 로드 시 물리적 RAM 부족으로 인한 시스템 크래시 발생.
- **Solution**: **Swap 메모리** 설정을 통해 가상 메모리 공간을 확보하고, **심볼릭 링크(Symbolic Link)**를 활용해 중복 모델 파일을 효율적으로 관리하여 저사양 인프라에서도 안정적인 모델 서빙을 구현했습니다.

---

## 🗺️ Roadmap (Future Vision)
- **Text-to-Vision Native Model**: 레이어 합성 방식을 넘어 텍스트가 이미지 질감에 직접 녹아드는 네이티브 텍스트 생성 모델 도입 예정
- **Font & Layout Recommendation**: AI가 이미지 무드에 맞는 폰트와 레이아웃을 스스로 제안하는 완전 자동화 시스템 구축

---

## 👥 Team AdGen
- **Backend & AI**: 오병주, 정재문, 최준영
- **Frontend & UX**: 김소희, 이청수

## 📂 Project Assets & Records

### Presentation Materials (PPT)
- **발표 자료**: [AdGen_Final_Presentation.pdf](./docs/AdGen_Final_Presentation.pdf)
- **기획 의도**: 소상공인의 마케팅 진입 장벽을 낮추기 위한 비즈니스 모델 및 기술 검증 장표 포함

### 🗓️ 협업 및 개발 기록 (Meeting Logs)
우리 팀은 투명한 정보 공유와 빠른 의사결정을 위해 협업 일지를 작성하며 프로젝트를 진행했습니다.
- **협업 툴**: Notion
- **회의록 전체 보기**: [단체 협업 일지 링크](https://www.notion.so/AI-Team-AdGen-2f8657925cde81ba8630c41e75ddd1dc?source=copy_link)

---

| 성명 | 역할 및 담당 업무 | GitHub | Individual Logs |
| :---: | :--- | :---: | :---: |
| **오병주** | **Team Leader** / Backend | [@GitHub](https://github.com/OH-BJ) | [📔 개인 일지](개인_일지_링크) |
| **정재문** | **AI Backend** / Backend | [@GitHub](https://github.com/JaeMoonJeong) | [📔 개인 일지](개인_일지_링크) |
| **최준영** | **Full-Stack** / Backend | [@GitHub](https://github.com/joon0Dev) | [📔 개인 일지](개인_일지_링크) |
| **김소희** | **Frontend/UI** / Frontend | [@GitHub](https://github.com/hellomoomoo) | [📔 개인 일지](개인_일지_링크) |
| **이청수** | **Design/QA** / Frontend | [@GitHub](https://github.com/chung2000) | [📔 개인 일지](https://www.notion.so/2fb657925cde809e98f3c822f9e5a368?source=copy_link) |