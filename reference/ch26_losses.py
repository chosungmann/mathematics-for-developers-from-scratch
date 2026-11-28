"""26장: 본문의 손실 함수가 PyTorch의 것과 같은 값을 내는지 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch26_losses.py
출력: reference/ch26_expected.json
"""

import json
from pathlib import Path

import torch
import torch.nn.functional as F

labels = torch.tensor([1.0, 1.0, 0.0, 1.0, 0.0], dtype=torch.float64)
confident = torch.tensor([0.9, 0.8, 0.1, 0.9, 0.2], dtype=torch.float64)
probabilities = torch.tensor([[0.7, 0.2, 0.1], [0.1, 0.8, 0.1], [0.3, 0.3, 0.4]], dtype=torch.float64)
answers = torch.tensor([0, 1, 0])
scores = torch.tensor([[2.0, 1.0, 0.1]], dtype=torch.float64, requires_grad=True)
loss = F.cross_entropy(scores, torch.tensor([0]))
loss.backward()

expected = {
    "torch_version": torch.__version__,
    "binary_cross_entropy": F.binary_cross_entropy(confident, labels).item(),
    "nll_loss_of_log_probabilities": F.nll_loss(torch.log(probabilities), answers).item(),
    "cross_entropy_from_scores": loss.item(),
    "gradient_of_cross_entropy": scores.grad[0].tolist(),
    "gaussian_nll": F.gaussian_nll_loss(
        torch.tensor([1.0, 2.0], dtype=torch.float64),
        torch.tensor([1.5, 1.0], dtype=torch.float64),
        torch.tensor([4.0, 4.0], dtype=torch.float64),
        full=True,
        reduction="sum",
    ).item(),
}
Path(__file__).with_name("ch26_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
