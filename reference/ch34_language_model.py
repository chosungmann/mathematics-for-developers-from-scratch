"""34장: 온도, top-k, 퍼플렉시티를 PyTorch의 계산과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch34_language_model.py
출력: reference/ch34_expected.json
"""

import json
from pathlib import Path

import torch
import torch.nn.functional as F

# '오늘' 다음에 온 횟수(수학을 4, 책을 2, 커피를 2, 영화를 1)에 0.01을 더한 16칸의 분포.
counts = torch.zeros(16, dtype=torch.float64)
counts[7], counts[14], counts[15], counts[9] = 4, 2, 2, 1
logits = torch.log((counts + 0.01) / (counts + 0.01).sum())

top = torch.topk(logits, 3)
answers = torch.tensor([7, 14, 9])
loss = F.cross_entropy(logits.repeat(3, 1), answers)

expected = {
    "torch_version": torch.__version__,
    "softmax": F.softmax(logits, dim=0).tolist(),
    "softmax_temperature_half": F.softmax(logits / 0.5, dim=0).tolist(),
    "softmax_temperature_two": F.softmax(logits / 2.0, dim=0).tolist(),
    "top_three": sorted(top.indices.tolist()),
    "cross_entropy": loss.item(),
    "perplexity": torch.exp(loss).item(),
}
Path(__file__).with_name("ch34_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected["top_three"], expected["cross_entropy"], expected["perplexity"])
