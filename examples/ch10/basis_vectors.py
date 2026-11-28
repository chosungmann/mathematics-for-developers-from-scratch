import numpy as np

A = np.array([
    [2, -1],
    [1, 1],
])

right = np.array([1, 0])
up = np.array([0, 1])

print("오른쪽 화살표 (1, 0)이 가는 곳:", A @ right)
print("위쪽 화살표 (0, 1)이 가는 곳  :", A @ up)
print("행렬의 첫째 열:", A[:, 0], " 둘째 열:", A[:, 1])

point = np.array([3, 2])
print("(3, 2)가 가는 곳:", A @ point)
print("3 × 첫째 열 + 2 × 둘째 열:", 3 * A[:, 0] + 2 * A[:, 1])
