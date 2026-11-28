def descend(learning_rate, steps=10, start=1.0):
    """f(x) = x²의 골짜기를 내려간다. 기울기는 2x다."""
    x = start
    for _ in range(steps):
        x = x - learning_rate * 2 * x
    return x


for learning_rate in [0.01, 0.1, 0.45, 0.9, 1.1]:
    x = descend(learning_rate)
    factor = 1 - 2 * learning_rate
    print(f"학습률 {learning_rate:4.2f}: 걸음마다 {factor:5.2f}배, 10걸음 뒤 x = {x:9.5f}")
