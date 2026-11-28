def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def relu(x):
    return max(0.0, x)


print("    x | sigmoid: 잰 값, 공식 | tanh: 잰 값, 공식 | ReLU: 잰 값, 공식")
for x in [-2.0, -0.5, 0.5, 2.0]:
    s = sigmoid(x)
    t = math.tanh(x)
    print(
        f"{x:5.1f} | {slope_at(sigmoid, x):.4f}, {s * (1 - s):.4f}     "
        f"| {slope_at(math.tanh, x):.4f}, {1 - t**2:.4f}  "
        f"| {slope_at(relu, x):.1f}, {1.0 if x > 0 else 0.0}"
    )

print("sigmoid의 기울기가 가장 큰 곳은 x = 0:", sigmoid(0) * (1 - sigmoid(0)))
