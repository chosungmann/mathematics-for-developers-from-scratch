"""35장: 특잇값과 랭크를 PyTorch의 계산과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch35_rank.py
출력: reference/ch35_expected.json
"""

import json
from pathlib import Path

import torch

matrix = torch.tensor([[4.0, 0.0], [3.0, -5.0]], dtype=torch.float64)
generator = torch.Generator().manual_seed(35)
tall = torch.randn(6, 2, generator=generator, dtype=torch.float64)
wide = torch.randn(2, 8, generator=generator, dtype=torch.float64)

expected = {
    "torch_version": torch.__version__,
    "singular_values": torch.linalg.svdvals(matrix).tolist(),
    "rank_of_product": int(torch.linalg.matrix_rank(tall @ wide)),
    "rank_of_times_table": int(torch.linalg.matrix_rank(torch.outer(torch.arange(1.0, 10.0), torch.arange(1.0, 10.0)))),
}
Path(__file__).with_name("ch35_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
