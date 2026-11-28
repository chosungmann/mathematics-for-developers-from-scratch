weights = np.array([0.5, -1.0, 2.0])
gradient = np.array([0.2, -0.4, 1.0])
learning_rate = 0.1

new_weights = weights - learning_rate * gradient
print("고치기 전:", weights)
print("고친 뒤  :", new_weights)
print("움직인 거리:", np.linalg.norm(new_weights - weights))
