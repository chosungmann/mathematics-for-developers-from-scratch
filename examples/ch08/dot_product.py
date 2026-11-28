import numpy as np

a = np.array([2, 1])
b = np.array([1, 3])

total = 0
for i in range(len(a)):
    total += a[i] * b[i]

print("반복문으로:", total)
print("np.dot으로:", np.dot(a, b))
print("@ 연산자로:", a @ b)
