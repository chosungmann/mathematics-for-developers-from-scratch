generator = np.random.default_rng(0)
standard = generator.standard_normal(100_000)  # 평균 0, 표준편차 1
moved = 5 + 2 * standard

print("표준 정규분포: 평균", round(np.mean(standard), 3), "표준편차", round(np.std(standard), 3))
print("5 + 2 × z    : 평균", round(np.mean(moved), 3), "표준편차", round(np.std(moved), 3))
print("분산은 2의 제곱인 4배:", round(np.var(moved) / np.var(standard), 3))
