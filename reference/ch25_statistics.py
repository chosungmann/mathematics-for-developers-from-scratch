"""25장: PyTorch의 분산과 표준편차가 기본으로 n - 1로 나눈다는 것을 확인해 둔다.

실행: 참조용 가상 환경에서 python reference/ch25_statistics.py
출력: reference/ch25_expected.json
"""

import json
from pathlib import Path

import torch

values = torch.tensor([1.0, 2.0, 3.0, 4.0, 5.0], dtype=torch.float64)
expected = {
    "torch_version": torch.__version__,
    "torch_var": torch.var(values).item(),
    "torch_std": torch.std(values).item(),
    "torch_var_correction_0": torch.var(values, correction=0).item(),
}
Path(__file__).with_name("ch25_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
