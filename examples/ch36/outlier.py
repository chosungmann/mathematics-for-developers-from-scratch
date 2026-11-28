spoiled = samples.copy()
spoiled[0] = 40.0  # 유난히 큰 값 하나


def error_at(limit, bits=4):
    """크기가 limit을 넘는 값은 잘라 내고 양자화했을 때의 오차의 크기."""
    scale = limit / (2 ** (bits - 1) - 1)
    restored = dequantize(quantize(spoiled, scale, bits=bits), scale)
    return np.sqrt(np.mean((restored - spoiled) ** 2))


print("가장 큰 값에 맞춘 범위:", round(np.max(np.abs(spoiled)), 1), "→ 오차", round(error_at(np.max(np.abs(spoiled))), 4))
for limit in [4.0, 3.0, 2.0, 1.0]:
    print(f"범위 ±{limit}에서 자르기 → 오차 {error_at(limit):.4f}")
