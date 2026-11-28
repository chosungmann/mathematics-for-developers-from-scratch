def normal_log_likelihood(data, mean, deviation):
    """정규분포의 로그 밀도를 데이터마다 구해서 더한다."""
    distance = -((data - mean) ** 2) / (2 * deviation**2)
    return np.sum(distance - np.log(deviation) - 0.5 * np.log(2 * np.pi))


generator = np.random.default_rng(0)
data = generator.normal(170, 6, size=200)
print(f"데이터의 평균 {np.mean(data):.2f}, 표준편차 {np.std(data):.2f}")

for mean, deviation in [(160, 6), (170, 2), (170, 20), (np.mean(data), np.std(data))]:
    score = normal_log_likelihood(data, mean, deviation)
    print(f"평균 {mean:6.2f}, 표준편차 {deviation:5.2f}: 로그 가능도 {score:9.2f}")
