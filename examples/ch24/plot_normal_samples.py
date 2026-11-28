import matplotlib.pyplot as plt

generator = np.random.default_rng(0)
heights = generator.normal(mean, deviation, size=10_000)

xs = np.linspace(mean - 4 * deviation, mean + 4 * deviation, 200)
plt.hist(heights, bins=40, density=True, alpha=0.4, edgecolor="black")
plt.plot(xs, normal_density(xs, mean, deviation))
plt.xlabel("x")
plt.ylabel("density")
plt.grid(True)
plt.show()

print("뽑은 값 다섯 개:", np.round(heights[:5], 1))
print("표본의 평균:", round(np.mean(heights), 2), "/ 표준편차:", round(np.std(heights), 2))
print("164와 176 사이의 비율:", np.mean((heights > 164) & (heights < 176)))
