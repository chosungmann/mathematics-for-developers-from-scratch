"""22장에서 직접 만든 자동 미분의 정답을 PyTorch로 만든다.

실행: python reference/ch22_autograd.py
출력: reference/ch22_expected.json

같은 식과 같은 초깃값을 PyTorch로 계산해 그래디언트를 저장한다.
examples/ch22/test_ch22.py가 이 파일을 읽어 Value 클래스의 결과와 비교한다.
"""

import json
import random
from pathlib import Path

import torch

OUTPUT = Path(__file__).resolve().parent / "ch22_expected.json"


def hand_example():
    a = torch.tensor(2.0, dtype=torch.float64, requires_grad=True)
    b = torch.tensor(3.0, dtype=torch.float64, requires_grad=True)
    loss = (a * b + a) ** 2
    loss.backward()
    return {"loss": loss.item(), "gradient_a": a.grad.item(), "gradient_b": b.grad.item()}


def xor_network():
    # examples/ch22/train_xor.py와 같은 순서로 난수를 뽑아 같은 초깃값을 만든다.
    random.seed(0)
    hidden_size = 4
    hidden_weights = torch.tensor(
        [[random.uniform(-1, 1) for _ in range(2)] for _ in range(hidden_size)],
        dtype=torch.float64,
        requires_grad=True,
    )
    hidden_biases = torch.zeros(hidden_size, dtype=torch.float64, requires_grad=True)
    output_weights = torch.tensor(
        [random.uniform(-1, 1) for _ in range(hidden_size)], dtype=torch.float64, requires_grad=True
    )
    output_bias = torch.zeros((), dtype=torch.float64, requires_grad=True)

    inputs = torch.tensor([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=torch.float64)
    targets = torch.tensor([0, 1, 1, 0], dtype=torch.float64)
    hidden = torch.tanh(inputs @ hidden_weights.T + hidden_biases)
    outputs = hidden @ output_weights + output_bias
    loss = torch.mean((outputs - targets) ** 2)
    loss.backward()
    return {
        "loss": loss.item(),
        "hidden_weights": hidden_weights.grad.tolist(),
        "hidden_biases": hidden_biases.grad.tolist(),
        "output_weights": output_weights.grad.tolist(),
        "output_bias": output_bias.grad.item(),
    }


if __name__ == "__main__":
    expected = {"torch": torch.__version__, "hand_example": hand_example(), "xor_network": xor_network()}
    OUTPUT.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    print(OUTPUT.relative_to(OUTPUT.parents[1]))
