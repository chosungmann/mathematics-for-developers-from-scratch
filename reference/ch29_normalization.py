"""29장: 직접 만든 배치 정규화와 층 정규화를 PyTorch의 것과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch29_normalization.py
출력: reference/ch29_expected.json
"""

import json
import math
from pathlib import Path

import torch

table = torch.tensor([[1.0, 2.0, 3.0], [4.0, 6.0, 8.0], [7.0, 4.0, 13.0], [0.0, 0.0, 12.0]], dtype=torch.float64)
batch_norm = torch.nn.BatchNorm1d(3, dtype=torch.float64)  # 학습 모드: 배치의 평균과 분산을 쓴다
layer_norm = torch.nn.LayerNorm(3, dtype=torch.float64)

torch.manual_seed(0)
weight = torch.empty(2000, 100, dtype=torch.float64)
torch.nn.init.kaiming_normal_(weight, nonlinearity="relu")

expected = {
    "torch_version": torch.__version__,
    "batch_norm": batch_norm(table).tolist(),
    "layer_norm": layer_norm(table).tolist(),
    "batch_norm_epsilon": batch_norm.eps,
    "layer_norm_epsilon": layer_norm.eps,
    "relu_gain": torch.nn.init.calculate_gain("relu"),
    "kaiming_normal_standard_deviation": weight.std().item(),
    "square_root_of_two_over_fan_in": math.sqrt(2 / 100),
}
Path(__file__).with_name("ch29_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print({key: value for key, value in expected.items() if not isinstance(value, list)})
