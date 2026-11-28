import matplotlib.pyplot as plt

for dice in [1, 2, 5, 30]:
    total = np.array([1.0])
    for _ in range(dice):
        total = np.convolve(total, fair)  # 주사위 하나를 더 더한 합의 분포
    averages = np.arange(dice, 6 * dice + 1) / dice
    spread = np.sqrt(variance(averages, total))
    print(f"주사위 {dice:2d}개의 평균: 기댓값 {expectation(averages, total):.2f}, 표준편차 {spread:.4f}")
    plt.plot(averages, total * dice, marker=".", label=f"{dice} dice")

plt.xlabel("average of the dice")
plt.ylabel("density")
plt.legend()
plt.grid(True)
plt.show()

print("1.7078 / sqrt(30) =", round(np.sqrt(variance(faces, fair) / 30), 4))
