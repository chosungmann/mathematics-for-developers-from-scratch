"""30장: 가중치 감쇠와 드롭아웃이 PyTorch에서 어떻게 동작하는지 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch30_regularization.py
출력: reference/ch30_expected.json
"""

import json
from pathlib import Path

import torch

# 본문의 예: w = (2, −1, 0.5), 그래디언트 (0.3, −0.2, 0.1), 학습률 0.1, λ = 0.05.
# PyTorch의 weight_decay d는 그래디언트에 d × w를 더하므로 d = 2λ = 0.1이다.
weights = torch.tensor([2.0, -1.0, 0.5], dtype=torch.float64, requires_grad=True)
optimizer = torch.optim.SGD([weights], lr=0.1, weight_decay=0.1)
loss = (weights * torch.tensor([0.3, -0.2, 0.1], dtype=torch.float64)).sum()
loss.backward()
optimizer.step()

torch.manual_seed(0)
layer = torch.nn.Dropout(0.5)
training_values = sorted(set(layer(torch.ones(1000)).tolist()))
layer.eval()
evaluation_values = sorted(set(layer(torch.ones(1000)).tolist()))

expected = {
    "torch_version": torch.__version__,
    "sgd_weight_decay_step": weights.tolist(),
    "dropout_training_values": training_values,
    "dropout_evaluation_values": evaluation_values,
}
Path(__file__).with_name("ch30_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
