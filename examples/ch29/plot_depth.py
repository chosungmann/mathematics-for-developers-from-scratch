import matplotlib.pyplot as plt

layers = np.arange(1, 21)
for deviation, name in [(0.1, "0.1 (too small)"), (np.sqrt(2 / 100), "sqrt(2/n)"), (0.2, "0.2 (too large)")]:
    plt.plot(layers, forward_sizes(deviation), marker=".", label=name)

plt.yscale("log")
plt.xlabel("layer")
plt.ylabel("size of the values")
plt.legend()
plt.grid(True)
plt.show()

print("한 층을 지날 때마다 곱해지는 배수 sqrt(n × 분산 / 2):")
for deviation in [0.1, np.sqrt(2 / 100), 0.2]:
    print(f"  표준편차 {deviation:.4f}: {np.sqrt(100 * deviation**2 / 2):.4f}배")
