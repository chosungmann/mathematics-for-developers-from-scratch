import matplotlib.pyplot as plt

scale = np.max(np.abs(samples)) / 7  # 4비트
errors = dequantize(quantize(samples, scale, bits=4), scale) - samples

plt.hist(errors / scale, bins=40, edgecolor="black", alpha=0.5)
plt.xlabel("error / step size")
plt.ylabel("count")
plt.grid(True)
plt.show()

print("오차의 범위 (눈금 간격의 몇 배):", round(errors.min() / scale, 3), "부터", round(errors.max() / scale, 3))
print("오차의 평균:", round(np.mean(errors), 4))
