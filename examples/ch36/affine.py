def choose(values, bits=8):
    """값의 가장 작은 것과 큰 것이 정수 범위의 양 끝에 오도록 눈금 간격과 영점을 정한다."""
    lowest, highest = -(2 ** (bits - 1)), 2 ** (bits - 1) - 1
    scale = (values.max() - values.min()) / (highest - lowest)
    zero_point = int(np.round(lowest - values.min() / scale))
    return scale, zero_point


activations = np.array([0.0, 0.5, 1.7, 3.2, 6.0])  # ReLU를 지난 값: 음수가 없다
scale, zero_point = choose(activations)
numbers = quantize(activations, scale, zero_point)

print("눈금 간격:", round(scale, 5), "/ 영점:", zero_point)
print("칸 번호  :", numbers)
print("되돌린 값:", np.round(dequantize(numbers, scale, zero_point), 4))
print("0.0은 정확히 되돌아오는가:", dequantize(quantize(np.array([0.0]), scale, zero_point), scale, zero_point)[0] == 0.0)
