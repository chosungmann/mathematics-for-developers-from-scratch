transformations = {
    "그대로": np.array([[1, 0], [0, 1]]),
    "가로로 2배": np.array([[2, 0], [0, 1]]),
    "좌우 뒤집기": np.array([[-1, 0], [0, 1]]),
    "기울이기": np.array([[1, 1], [0, 1]]),
    "직각 회전": np.array([[0, -1], [1, 0]]),
}

point = np.array([2, 1])
for name, matrix in transformations.items():
    print(f"{name}: (2, 1) -> {matrix @ point}")
