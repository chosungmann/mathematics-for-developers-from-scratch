#!/bin/sh
# 커밋 전 확인을 한 번에 한다: 저장된 출력, 테스트, 책 빌드.
# PYTHON으로 쓸 파이썬을 정할 수 있다(기본값 python3).
set -eu
cd "$(dirname "$0")/.."
PYTHON="${PYTHON:-python3}"
"$PYTHON" scripts/download_data.py
"$PYTHON" scripts/generate_outputs.py --check
"$PYTHON" -m pytest examples -q
mdbook build book
