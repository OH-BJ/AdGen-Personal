#!/bin/bash

# 에러가 나면 즉시 멈춤 (거짓말 방지)
set -e

echo "🚀 [Team-AdGen] 개발 환경 자동 세팅을 시작합니다!"

# 1. Conda 확인
if ! command -v conda &> /dev/null; then
    echo "❌ Conda가 설치되어 있지 않습니다!"
    echo "   GCP Deep Learning VM이 맞는지 확인해주세요."
    exit 1
fi

# 2. 권한 문제 해결 (사용자 홈 디렉토리 우선 사용 설정)
echo "🔧 Conda 권한 설정을 최적화합니다..."
mkdir -p ~/.conda/pkgs
mkdir -p ~/.conda/envs
conda config --add pkgs_dirs ~/.conda/pkgs 2>/dev/null || true
conda config --add envs_dirs ~/.conda/envs 2>/dev/null || true
echo "✅ 권한 설정 완료!"

# 3. 가상환경(flux_env) 만들기
echo "🛠️ 가상환경(flux_env) 상태를 확인합니다..."

# 이미 방이 있는지 확인
if conda env list | grep -q "flux_env"; then
    echo "✅ 가상환경이 이미 존재합니다. (Pass)"
else
    echo "🔥 가상환경이 없습니다. 새로 생성합니다..."
    # 파이썬 3.10 버전으로 방 만들기
    conda create -n flux_env python=3.10 -y
    echo "✅ 가상환경 생성 완료!"
fi

echo "========================================================"
echo "🎉 모든 준비가 끝났습니다!"
echo "이제 아래 순서대로 실행하세요:"
echo "1. conda activate flux_env"
echo "2. make app"
echo "========================================================"

