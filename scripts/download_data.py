"""책의 예제가 쓰는 데이터를 원래 공개 위치에서 내려받아 data/에 둔다.

실행: python3 scripts/download_data.py

데이터는 저장소에 넣지 않는다(data/는 Git이 무시한다). 내려받은 파일은
SHA-256으로 확인한다. 원래 위치가 응답하지 않으면 같은 파일의 거울에서 받는다.
브라우저의 실행 칸은 book/src/interactive/data_files.js가 같은 파일을 받는다.
"""

import gzip
import hashlib
import sys
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"

FILES = [
    {
        # Alpaydin, E. & Kaynak, C. (1998). Optical Recognition of Handwritten Digits.
        # UCI Machine Learning Repository. https://doi.org/10.24432/C50P49. CC BY 4.0.
        "name": "optdigits.tes",
        "sha256": "6ebb3d2fee246a4e99363262ddf8a00a3c41bee6014c373ed9d9216ba7f651b8",
        "sources": [
            ("https://archive.ics.uci.edu/ml/machine-learning-databases/optdigits/optdigits.tes", False),
            # scikit-learn이 싣고 있는 같은 파일(바이트까지 같다). gzip으로 눌려 있다.
            ("https://cdn.jsdelivr.net/gh/scikit-learn/scikit-learn@1.7.2/sklearn/datasets/data/digits.csv.gz", True),
        ],
    },
]


def fetch(url, compressed):
    request = urllib.request.Request(url, headers={"User-Agent": "download_data.py"})
    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()
    return gzip.decompress(content) if compressed else content


def download(entry):
    target = DATA / entry["name"]
    if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == entry["sha256"]:
        print(f"{entry['name']}: 이미 있음")
        return
    for url, compressed in entry["sources"]:
        try:
            content = fetch(url, compressed)
        except OSError as error:
            print(f"{url}: 실패 ({error})")
            continue
        if hashlib.sha256(content).hexdigest() != entry["sha256"]:
            print(f"{url}: 내용이 기대한 것과 다름")
            continue
        DATA.mkdir(exist_ok=True)
        target.write_bytes(content)
        print(f"{entry['name']}: {url} 에서 받음 ({len(content):,}바이트)")
        return
    sys.exit(f"{entry['name']}을 내려받지 못했습니다.")


if __name__ == "__main__":
    for entry in FILES:
        download(entry)
