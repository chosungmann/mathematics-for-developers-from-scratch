import matplotlib.pyplot as plt

plt.scatter(heights, weights, s=12)
plt.axvline(np.mean(heights), linestyle="--", color="gray")
plt.axhline(np.mean(weights), linestyle="--", color="gray")
plt.xlabel("height (cm)")
plt.ylabel("weight (kg)")
plt.grid(True)
plt.show()

print("키와 몸무게의 공분산  :", round(covariance(heights, weights), 2))
print("키와 몸무게의 상관계수:", round(correlation(heights, weights), 3))

line = np.linspace(-3, 3, 61)
print("y = x²의 상관계수     :", round(correlation(line, line**2), 3) + 0)
