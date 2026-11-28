digits = np.loadtxt("data/optdigits.tes", delimiter=",", dtype=int)
order = np.random.default_rng(0).permutation(len(digits))
images, answers = digits[order, :64] / 16.0, digits[order, 64]

generator = np.random.default_rng(0)
first = np.sqrt(2 / 64) * generator.normal(size=(32, 64))
second = np.sqrt(2 / 32) * generator.normal(size=(10, 32))
for _ in range(2000):  # 28장의 학습을 줄여 쓴 것 (편향은 뺐다)
    picked = generator.integers(0, 1500, size=32)
    hidden = np.maximum(0, images[picked] @ first.T)
    scores = hidden @ second.T
    chances = np.exp(scores - scores.max(axis=1, keepdims=True))
    chances /= chances.sum(axis=1, keepdims=True)
    chances[np.arange(32), answers[picked]] -= 1
    back = (chances / 32) @ second * (hidden > 0)
    second -= 0.1 * (chances / 32).T @ hidden
    first -= 0.1 * back.T @ images[picked]


def accuracy(first_weights, second_weights):
    hidden = np.maximum(0, images[1500:] @ first_weights.T)
    return np.mean(np.argmax(hidden @ second_weights.T, axis=1) == answers[1500:])


def squeeze(weights, bits):
    """가중치를 bits비트 정수로 바꿨다가 되돌린다."""
    scale = np.max(np.abs(weights)) / (2 ** (bits - 1) - 1)
    return dequantize(quantize(weights, scale, bits=bits), scale)


print(f"float64 그대로: 정확도 {accuracy(first, second):.3f}")
for bits in [8, 6, 4, 3]:
    print(f"{bits}비트 ({2**bits:3d}칸): 정확도 {accuracy(squeeze(first, bits), squeeze(second, bits)):.3f}")
print(f"2비트로 줄이면 첫째 층 가중치 중 0이 되는 것: {np.mean(squeeze(first, 2) == 0):.1%}")
