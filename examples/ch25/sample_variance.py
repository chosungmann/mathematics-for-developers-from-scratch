generator = np.random.default_rng(0)
samples = generator.standard_normal((100_000, 5))  # 진짜 분산이 1인 분포에서 5개씩, 십만 번

divided_by_count = np.var(samples, axis=1)
divided_by_one_less = np.var(samples, axis=1, ddof=1)

print("n으로 나눈 분산의 평균    :", round(np.mean(divided_by_count), 3))
print("n - 1로 나눈 분산의 평균  :", round(np.mean(divided_by_one_less), 3))
print("진짜 분산                 : 1")
