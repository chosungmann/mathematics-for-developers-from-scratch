def normal_density(x, mean, deviation):
    """정규분포의 확률 밀도. mean은 평균, deviation은 표준편차."""
    return np.exp(-((x - mean) ** 2) / (2 * deviation**2)) / (deviation * np.sqrt(2 * np.pi))


def area(start, end, mean, deviation, pieces=100_000):
    """17장의 방법: 막대를 잘게 세워 넓이를 구한다."""
    width = (end - start) / pieces
    middles = start + width * (np.arange(pieces) + 0.5)
    return np.sum(normal_density(middles, mean, deviation) * width)


mean, deviation = 170.0, 6.0
print("전체 넓이:", round(area(mean - 10 * deviation, mean + 10 * deviation, mean, deviation), 4))
for reach in [1, 2, 3]:
    inside = area(mean - reach * deviation, mean + reach * deviation, mean, deviation)
    print(f"평균에서 표준편차의 {reach}배 안: {inside:.4f}")
print("꼭대기의 높이:", round(normal_density(mean, mean, deviation), 4))
print("표준편차가 0.1이면:", round(normal_density(0.0, 0.0, 0.1), 4))
