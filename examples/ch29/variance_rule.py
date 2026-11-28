generator = np.random.default_rng(0)
count, deviation = 100, 0.3

values = generator.uniform(-2, 2, size=(20_000, count))  # 입력 100칸. 정규분포가 아니어도 된다
weights = deviation * generator.normal(size=(20_000, count))
sums = np.sum(weights * values, axis=1)  # z = w1 x1 + ... + w100 x100

print("입력의 제곱의 평균:", round(np.mean(values**2), 3))
print("합 z의 분산 (잰 값)      :", round(np.var(sums), 2))
print("n × 가중치의 분산 × 그것:", round(count * deviation**2 * np.mean(values**2), 2))

after = np.maximum(0, sums)
print("ReLU 뒤 제곱의 평균:", round(np.mean(after**2), 2), "/ z의 분산의 절반:", round(np.var(sums) / 2, 2))
