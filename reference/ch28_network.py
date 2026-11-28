"""28장: 직접 만든 역전파의 그래디언트를 PyTorch의 자동 미분과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch28_network.py
출력: reference/ch28_expected.json

데이터 파일 없이도 되도록 입력은 난수로 만든다. 가중치는 examples/ch28/network.py와
같은 방법(씨앗 0, 표준 정규분포의 0.1배)으로 만든다.
"""

import json
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

generator = np.random.default_rng(0)
first_weight = 0.1 * generator.normal(size=(32, 64))
second_weight = 0.1 * generator.normal(size=(10, 32))
inputs = np.random.default_rng(28).random((5, 64))
answers = [3, 1, 4, 1, 5]

parameters = {
    "first_weight": torch.tensor(first_weight, requires_grad=True),
    "first_bias": torch.zeros(32, dtype=torch.float64, requires_grad=True),
    "second_weight": torch.tensor(second_weight, requires_grad=True),
    "second_bias": torch.zeros(10, dtype=torch.float64, requires_grad=True),
}
hidden = torch.relu(torch.tensor(inputs) @ parameters["first_weight"].T + parameters["first_bias"])
scores = hidden @ parameters["second_weight"].T + parameters["second_bias"]
loss = F.cross_entropy(scores, torch.tensor(answers))
loss.backward()

expected = {"torch_version": torch.__version__, "loss": loss.item(), "answers": answers}
for name, parameter in parameters.items():
    gradient = parameter.grad.numpy()
    expected[name] = {
        "norm": float(np.linalg.norm(gradient)),
        "sum": float(gradient.sum()),
        "first_entries": gradient.ravel()[:6].tolist(),
    }
Path(__file__).with_name("ch28_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected["loss"], {name: expected[name]["norm"] for name in parameters})
