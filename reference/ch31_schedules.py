"""31장: 코사인 스케줄과 그래디언트 클리핑을 PyTorch의 것과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch31_schedules.py
출력: reference/ch31_expected.json
"""

import json
from pathlib import Path

import torch

parameter = torch.zeros(1, requires_grad=True)
optimizer = torch.optim.SGD([parameter], lr=0.1)
scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=500)
cosine = []
for step in range(500):
    cosine.append(optimizer.param_groups[0]["lr"])
    optimizer.step()
    scheduler.step()

first = torch.zeros(2, dtype=torch.float64, requires_grad=True)
second = torch.zeros(2, dtype=torch.float64, requires_grad=True)
first.grad = torch.tensor([3.0, 0.0], dtype=torch.float64)
second.grad = torch.tensor([0.0, 4.0], dtype=torch.float64)
length = torch.nn.utils.clip_grad_norm_([first, second], max_norm=1.0)

expected = {
    "torch_version": torch.__version__,
    "cosine_at": {str(step): cosine[step] for step in (0, 50, 100, 250, 400, 499)},
    "length_before_clipping": length.item(),
    "clipped": [first.grad.tolist(), second.grad.tolist()],
}
Path(__file__).with_name("ch31_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected)
