matrix = np.array([[4.0, 0.0], [3.0, -5.0]])
left, strengths, right = np.linalg.svd(matrix)  # matrix = left @ diag(strengths) @ right

print("특잇값:", np.round(strengths, 4), "/ 제곱:", np.round(strengths**2, 4))

first = strengths[0] * np.outer(left[:, 0], right[0])  # 가장 중요한 랭크 1 조각
second = strengths[1] * np.outer(left[:, 1], right[1])  # 그다음 조각
print("첫 조각:")
print(np.round(first, 3))
print("두 조각을 더하면 원래 행렬인가:", np.allclose(first + second, matrix))
print("첫 조각만 썼을 때 빠진 것의 크기:", round(np.linalg.norm(matrix - first), 4), "= 둘째 특잇값")
