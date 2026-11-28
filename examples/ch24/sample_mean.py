generator = np.random.default_rng(0)

for count in [10, 1_000, 100_000]:
    rolls = generator.integers(1, 7, size=count)
    print(f"{count:7,d}번 던짐: 평균 {np.mean(rolls):.4f}, 분산 {np.var(rolls):.4f}")

print("식으로 구한 값: 평균 3.5000, 분산", round(variance(faces, fair), 4))
