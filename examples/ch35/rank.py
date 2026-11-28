examples = {
    "단위행렬 3 × 3": np.eye(3),
    "둘째 열이 첫째 열의 2배": np.array([[1.0, 2.0], [2.0, 4.0]]),
    "모든 칸이 1인 4 × 4": np.ones((4, 4)),
    "셋째 줄 = 첫째 줄 + 둘째 줄": np.array([[1.0, 0.0, 2.0], [0.0, 1.0, 1.0], [1.0, 1.0, 3.0]]),
}
for name, matrix in examples.items():
    print(f"랭크 {np.linalg.matrix_rank(matrix)}  ({name})")

generator = np.random.default_rng(0)
tall = generator.normal(size=(6, 2))  # 모양 (6, 2)
wide = generator.normal(size=(2, 8))  # 모양 (2, 8)
product = tall @ wide  # 모양 (6, 8)
print("(6, 2) @ (2, 8)의 모양:", product.shape, "/ 랭크:", np.linalg.matrix_rank(product))
print("칸의 수:", product.size, "/ 두 행렬의 칸의 수:", tall.size + wide.size)
