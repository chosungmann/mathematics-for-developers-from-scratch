def quantize(values, scale, zero_point=0, bits=8):
    """실수를 정수 칸 번호로: 눈금 간격으로 나누고, 반올림하고, 범위 안으로 자른다."""
    lowest, highest = -(2 ** (bits - 1)), 2 ** (bits - 1) - 1  # 8비트면 -128부터 127
    return np.clip(np.round(values / scale) + zero_point, lowest, highest).astype(int)


def dequantize(numbers, scale, zero_point=0):
    """칸 번호를 다시 실수로."""
    return scale * (numbers - zero_point)


weights = np.array([0.3, -0.72, 0.004, 1.0, -1.0])
scale = 1.0 / 127  # 가장 큰 크기 1.0이 127번 칸에 오도록

numbers = quantize(weights, scale)
restored = dequantize(numbers, scale)
print("눈금 간격:", round(scale, 5))
print("원래 값  :", weights)
print("칸 번호  :", numbers)
print("되돌린 값:", np.round(restored, 4))
print("오차     :", np.round(restored - weights, 4))
