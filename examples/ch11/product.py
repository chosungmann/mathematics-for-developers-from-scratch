import numpy as np

shear = np.array([[1, 1], [0, 1]])
turn = np.array([[0, -1], [1, 0]])

# 곱의 1행 2열: 앞 행렬의 1행과 뒤 행렬의 2열의 내적.
print("1행 2열을 손으로:", shear[0] @ turn[:, 1])

print("shear @ turn:")
print(shear @ turn)
print("turn @ shear:")
print(turn @ shear)
