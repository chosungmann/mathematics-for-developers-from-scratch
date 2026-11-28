"""32장: 직접 만든 어텐션을 PyTorch의 scaled_dot_product_attention과 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch32_attention.py
출력: reference/ch32_expected.json
"""

import json
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

generator = np.random.default_rng(32)
queries = generator.normal(size=(5, 8))
keys = generator.normal(size=(5, 8))
values = generator.normal(size=(5, 3))

plain = F.scaled_dot_product_attention(torch.tensor(queries), torch.tensor(keys), torch.tensor(values))
causal = F.scaled_dot_product_attention(torch.tensor(queries), torch.tensor(keys), torch.tensor(values), is_causal=True)

table = torch.tensor(generator.normal(size=(6, 5)))
looked_up = F.embedding(torch.tensor([0, 1, 4]), table)

expected = {
    "torch_version": torch.__version__,
    "plain": plain.tolist(),
    "causal": causal.tolist(),
    "embedding_table": table.tolist(),
    "embedding_rows": looked_up.tolist(),
}
Path(__file__).with_name("ch32_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(plain[0].tolist(), causal[0].tolist())
