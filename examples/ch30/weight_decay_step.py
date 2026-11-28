weights = np.array([2.0, -1.0, 0.5])
gradient = np.array([0.3, -0.2, 0.1])  # 원래 손실의 그래디언트라고 하자
learning_rate, strength = 0.1, 0.05

with_penalty = weights - learning_rate * (gradient + 2 * strength * weights)
shrink_then_step = (1 - 2 * learning_rate * strength) * weights - learning_rate * gradient

print("벌점의 그래디언트를 더해서 한 걸음:", with_penalty)
print("먼저 줄이고 나서 한 걸음        :", shrink_then_step)
print("매 걸음 가중치에 곱해지는 수:", 1 - 2 * learning_rate * strength)
