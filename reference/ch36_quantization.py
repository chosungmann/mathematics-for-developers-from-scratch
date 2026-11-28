"""36장: 직접 만든 양자화를 PyTorch의 quantize_per_tensor와 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch36_quantization.py
출력: reference/ch36_expected.json
"""

import json
from pathlib import Path

import torch

weights = torch.tensor([0.3, -0.72, 0.004, 1.0, -1.0])
symmetric = torch.quantize_per_tensor(weights, scale=1.0 / 127, zero_point=0, dtype=torch.qint8)
activations = torch.tensor([0.0, 0.5, 1.7, 3.2, 6.0])
affine = torch.quantize_per_tensor(activations, scale=6.0 / 255, zero_point=-128, dtype=torch.qint8)

expected = {
    "torch_version": torch.__version__,
    "symmetric_numbers": symmetric.int_repr().tolist(),
    "symmetric_restored": symmetric.dequantize().tolist(),
    "affine_numbers": affine.int_repr().tolist(),
    "affine_restored": affine.dequantize().tolist(),
    "float16_of_one_third": torch.tensor(1 / 3, dtype=torch.float16).item(),
    "float16_maximum": torch.finfo(torch.float16).max,
}
Path(__file__).with_name("ch36_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
