chance = 0.3
outcomes = np.array([0, 1])
bernoulli = np.array([1 - chance, chance])

print("기댓값:", round(expectation(outcomes, bernoulli), 4), "/ p =", chance)
print("분산  :", round(variance(outcomes, bernoulli), 4), "/ p(1 - p) =", round(chance * (1 - chance), 4))

generator = np.random.default_rng(0)
flips = (generator.random(100_000) < chance).astype(int)
print("처음 열 개:", flips[:10])
print("십만 개의 평균:", round(np.mean(flips), 4), "/ 분산:", round(np.var(flips), 4))
