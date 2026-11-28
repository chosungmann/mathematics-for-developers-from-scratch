w, b = 0.0, 0.0
learning_rate = 0.1
batch_size = 20

for epoch in range(1, 6):
    order = generator.permutation(1000)
    for start in range(0, 1000, batch_size):
        chosen = order[start : start + batch_size]
        gradient_w, gradient_b = gradient(w, b, xs[chosen], ys[chosen])
        w = w - learning_rate * gradient_w
        b = b - learning_rate * gradient_b
    loss = np.mean((w * xs + b - ys) ** 2)
    print(f"에포크 {epoch}: 걸음 {epoch * 1000 // batch_size:3d}번, w = {w:.3f}, b = {b:.3f}, 손실 = {loss:.4f}")
