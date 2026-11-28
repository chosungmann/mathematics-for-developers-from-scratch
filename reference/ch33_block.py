"""33장: 직접 만든 트랜스포머 블록을 PyTorch의 TransformerEncoderLayer와 대조할 값을 만든다.

실행: 참조용 가상 환경에서 python reference/ch33_block.py
출력: reference/ch33_expected.json

PyTorch의 층을 편향 없이(bias=False), 드롭아웃 없이, 논문과 같은 순서
(norm_first=False: 잔차 연결 뒤에 층 정규화)로 만들고, 그 가중치와 출력을 적어 둔다.
"""

import json
from pathlib import Path

import torch

torch.manual_seed(33)
size, heads = 8, 2
layer = torch.nn.TransformerEncoderLayer(
    d_model=size, nhead=heads, dim_feedforward=4 * size, dropout=0.0, activation="relu",
    batch_first=True, norm_first=False, bias=False, dtype=torch.float64,
)
layer.eval()
tokens = torch.randn(1, 5, size, dtype=torch.float64)
mask = torch.nn.Transformer.generate_square_subsequent_mask(5, dtype=torch.float64)

with torch.no_grad():
    plain = layer(tokens)
    causal = layer(tokens, src_mask=mask, is_causal=True)

projection = layer.self_attn.in_proj_weight.detach()
expected = {
    "torch_version": torch.__version__,
    "heads": heads,
    "tokens": tokens[0].tolist(),
    "weights": {
        "query": projection[:size].tolist(),
        "key": projection[size : 2 * size].tolist(),
        "value": projection[2 * size :].tolist(),
        "output": layer.self_attn.out_proj.weight.detach().tolist(),
        "expand": layer.linear1.weight.detach().tolist(),
        "shrink": layer.linear2.weight.detach().tolist(),
    },
    "plain": plain[0].tolist(),
    "causal": causal[0].tolist(),
    "parameter_count": sum(parameter.numel() for parameter in layer.parameters()),
    "layer_norm_parameters": sum(parameter.numel() for parameter in layer.norm1.parameters()) + sum(parameter.numel() for parameter in layer.norm2.parameters()),
    "has_norm_first_option": hasattr(layer, "norm_first"),
}
Path(__file__).with_name("ch33_expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(expected["parameter_count"], expected["layer_norm_parameters"], plain[0, 0].tolist())
