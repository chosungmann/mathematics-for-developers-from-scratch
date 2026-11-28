import numpy as np

numbers = [3, 4]
vector = np.array([3, 4])

# 리스트의 +는 이어 붙이기이고, 배열의 +는 자리끼리 더하기다.
print("리스트 + 리스트:", numbers + [1, 2])
print("배열 + 배열   :", vector + np.array([1, 2]))

print("원소의 개수:", vector.shape)
print("첫 번째 원소:", vector[0])
