generator = np.random.default_rng(0)
heights = generator.normal(170, 6, size=200)
weights = 0.9 * heights - 90 + generator.normal(0, 4, size=200)  # 25장의 키와 몸무게
cloud = np.column_stack([heights, weights])
centered = cloud - cloud.mean(axis=0)

_, spreads, directions = np.linalg.svd(centered, full_matrices=False)
main = directions[0]
print("가장 길게 퍼진 방향의 기울기 (몸무게 / 키):", round(main[1] / main[0], 3))
print("그 방향으로 퍼진 정도 (표준편차):", round(spreads[0] / np.sqrt(200), 2))
print("수직인 방향으로 퍼진 정도        :", round(spreads[1] / np.sqrt(200), 2))
print("첫 방향이 설명하는 분산의 비율:", round(spreads[0] ** 2 / np.sum(spreads**2), 3))
