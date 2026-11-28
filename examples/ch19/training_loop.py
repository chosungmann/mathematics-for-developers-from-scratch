import numpy as np

xs = np.array([1.0, 2.0, 3.0])
ys = np.array([2.0, 4.0, 6.0])

w, b = 0.0, 0.0
learning_rate = 0.05
history = []

for step in range(201):
    predictions = w * xs + b                # 1. 예측한다
    errors = predictions - ys
    loss = np.mean(errors**2)               # 2. 얼마나 틀렸는지 잰다
    history.append(loss)
    gradient_w = np.mean(2 * errors * xs)   # 3. 그래디언트를 구한다
    gradient_b = np.mean(2 * errors)
    if step % 50 == 0:
        print(f"{step:3d}걸음: w = {w:.4f}, b = {b:.4f}, 손실 = {loss:.6f}")
    w = w - learning_rate * gradient_w      # 4. 반대 방향으로 고친다
    b = b - learning_rate * gradient_b
