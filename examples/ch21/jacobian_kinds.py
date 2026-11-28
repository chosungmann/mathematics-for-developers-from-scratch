def relu(v):
    return np.maximum(0, v)


def softmax(v):
    exponentials = np.exp(v - v.max())
    return exponentials / exponentials.sum()


z = np.array([2.0, -1.0, 0.5])

print("ReLU의 표 (대각선에만 값이 있다):")
print(jacobian(relu, z).round(3) + 0)
print("소프트맥스의 표 (모든 칸에 값이 있다):")
print(jacobian(softmax, z).round(3))
