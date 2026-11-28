import numpy as np


def softmax(scores):
    shifted = np.exp(scores - scores.max(axis=-1, keepdims=True))
    return shifted / shifted.sum(axis=-1, keepdims=True)


def attention(queries, keys, values, mask=None):
    """32장의 어텐션."""
    scores = queries @ keys.T / np.sqrt(keys.shape[-1])
    if mask is not None:
        scores = np.where(mask, scores, -np.inf)
    return softmax(scores) @ values


def layer_norm(values, tiny=1e-5):
    """29장의 층 정규화: 토큰마다 평균을 빼고 표준편차로 나눈다."""
    center = values.mean(axis=-1, keepdims=True)
    return (values - center) / np.sqrt(values.var(axis=-1, keepdims=True) + tiny)


generator = np.random.default_rng(0)
tokens = generator.normal(size=(5, 8))  # 토큰 5개, 8차원
print("어텐션을 지나도 모양은 그대로:", attention(tokens, tokens, tokens).shape)
print("층 정규화 뒤 토큰마다의 평균:", np.round(layer_norm(tokens).mean(axis=1), 6) + 0)
