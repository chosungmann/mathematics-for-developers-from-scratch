W = np.array([
    [1.0, 2.0],
    [-1.0, 1.0],
    [0.5, 0.0],
])
b = np.array([-4.0, 0.0, 1.0])

x = np.array([1.0, 1.0])
z = W @ x + b
a = np.maximum(0, z)

print("W의 모양:", W.shape, " b의 모양:", b.shape)
print("곱하고 더한 값 z:", z)
print("꺾은 값 a      :", a)
