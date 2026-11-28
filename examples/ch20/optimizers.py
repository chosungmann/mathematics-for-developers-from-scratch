def valley(position):
    return 0.5 * (position[0] ** 2 + 50 * position[1] ** 2)


def valley_gradient(position):
    return np.array([position[0], 50 * position[1]])


def steps_until_close(update, steps=2000):
    """손실이 0.001 아래로 내려갈 때까지 몇 걸음이 걸리는지 센다."""
    position = np.array([-2.5, 1.5])
    state = {}
    for step in range(1, steps + 1):
        position = update(position, valley_gradient(position), state, step)
        if not np.all(np.isfinite(position)) or np.abs(position).max() > 1e6:
            return "발산"
        if valley(position) < 0.001:
            return step
    return "2000걸음 안에 못 감"


def plain(learning_rate):
    def update(position, g, state, step):
        return position - learning_rate * g

    return update


def momentum(learning_rate, beta=0.9):
    def update(position, g, state, step):
        state["velocity"] = beta * state.get("velocity", 0.0) + g
        return position - learning_rate * state["velocity"]

    return update


def adam(learning_rate, beta1=0.9, beta2=0.999, epsilon=1e-8):
    def update(position, g, state, step):
        state["mean"] = beta1 * state.get("mean", 0.0) + (1 - beta1) * g
        state["square"] = beta2 * state.get("square", 0.0) + (1 - beta2) * g**2
        corrected_mean = state["mean"] / (1 - beta1**step)
        corrected_square = state["square"] / (1 - beta2**step)
        return position - learning_rate * corrected_mean / (np.sqrt(corrected_square) + epsilon)

    return update


print("경사 하강법, 학습률 0.039:", steps_until_close(plain(0.039)))
print("경사 하강법, 학습률 0.041:", steps_until_close(plain(0.041)))
print("모멘텀, 학습률 0.01      :", steps_until_close(momentum(0.01)))
for learning_rate in [0.05, 0.1, 0.5]:
    print(f"Adam, 학습률 {learning_rate:<4}       :", steps_until_close(adam(learning_rate)))
