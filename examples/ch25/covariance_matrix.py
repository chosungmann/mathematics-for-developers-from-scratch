ages = generator.uniform(20, 60, size=200)
table = np.column_stack([heights, weights, ages])  # 모양 (200, 3)

centered = table - np.mean(table, axis=0)
covariance_matrix = centered.T @ centered / len(table)  # 모양 (3, 3)
print("공분산 행렬:")
print(np.round(covariance_matrix, 1))
print("np.cov와 같은가:", np.allclose(covariance_matrix, np.cov(table, rowvar=False, bias=True)))

standardized = standardize(table)
print("상관 행렬:")
print(np.round(standardized.T @ standardized / len(table), 2))
