generator = np.random.default_rng(0)

for count in [100, 10_000, 1_000_000]:
    samples = generator.uniform(0, 1, size=count)
    print(f"무작위로 뽑은 {count:9,d}개의 x²의 평균: {np.mean(square(samples)):.3f}")

print("적분으로 구한 값 1/3:", round(1 / 3, 3))
