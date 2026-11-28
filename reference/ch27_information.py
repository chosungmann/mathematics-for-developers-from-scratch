"""27장: 엔트로피, 교차 엔트로피, KL 발산을 PyTorch의 값과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch27_information.py
출력: reference/ch27_expected.json
"""

import json
from pathlib import Path

import torch
import torch.nn.functional as F

letters = torch.tensor([0.5, 0.25, 0.125, 0.125], dtype=torch.float64)
skewed = torch.tensor([0.7, 0.1, 0.1, 0.1], dtype=torch.float64)
scores = torch.tensor([2.0, 1.0, 0.5, 0.0], dtype=torch.float64)
logits = torch.zeros(1, 4, dtype=torch.float64, requires_grad=True)
soft_loss = F.cross_entropy(logits, letters.unsqueeze(0))
soft_loss.backward()

expected = {
    "torch_version": torch.__version__,
    "entropy_nats": torch.distributions.Categorical(probs=letters).entropy().item(),
    "kl_letters_from_skewed_nats": F.kl_div(torch.log(skewed), letters, reduction="sum").item(),
    "kl_skewed_from_letters_nats": F.kl_div(torch.log(letters), skewed, reduction="sum").item(),
    "softmax_temperature_2": F.softmax(scores / 2.0, dim=0).tolist(),
    "cross_entropy_with_soft_target": soft_loss.item(),
    "gradient_with_soft_target": logits.grad[0].tolist(),
}
Path(__file__).with_name("ch27_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
