def standardize(values):
    """평균을 빼고 표준편차로 나눈다. 열마다 따로 한다."""
    return (values - np.mean(values, axis=0)) / np.std(values, axis=0)


generator = np.random.default_rng(0)
heights = generator.normal(170, 6, size=200)  # cm
weights = 0.9 * heights - 90 + generator.normal(0, 4, size=200)  # kg

print(f"키    : 평균 {np.mean(heights):6.2f}, 표준편차 {np.std(heights):.2f}")
print(f"몸무게: 평균 {np.mean(weights):6.2f}, 표준편차 {np.std(weights):.2f}")

scaled = standardize(heights)
print(f"표준화한 키: 평균 {round(np.mean(scaled), 2) + 0:.2f}, 표준편차 {np.std(scaled):.2f}")
print("처음 세 사람의 키      :", np.round(heights[:3], 1))
print("처음 세 사람의 z-점수  :", np.round(scaled[:3], 2))
