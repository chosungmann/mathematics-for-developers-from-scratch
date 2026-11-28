import numpy as np

W = np.array([
    [2, 1],
    [0, 3],
    [1, -1],
])

print("모양 (행, 열):", W.shape)
print("2행 2열의 원소:", W[1, 1])
print("첫째 행:", W[0])
print("첫째 열:", W[:, 0])
