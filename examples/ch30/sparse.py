generator = np.random.default_rng(0)
features = generator.normal(size=(60, 8))
true_weights = np.array([3.0, 0.0, 0.0, -2.0, 0.0, 0.0, 0.0, 1.0])  # 여덟 중 셋만 쓸모 있다
targets = features @ true_weights + generator.normal(0, 0.5, size=60)


def descend(penalty, strength=0.4, learning_rate=0.05, steps=2000):
    weights = np.zeros(8)
    for _ in range(steps):
        weights -= learning_rate * 2 * features.T @ (features @ weights - targets) / 60
        if penalty == "L2":
            weights -= learning_rate * 2 * strength * weights  # 크기에 비례해서 줄인다
        if penalty == "L1":
            shrunk = np.abs(weights) - learning_rate * strength  # 늘 같은 양만큼 줄인다
            weights = np.sign(weights) * np.maximum(shrunk, 0)  # 0을 지나치면 0에 멈춘다
    return weights


for penalty in ["없음", "L2", "L1"]:
    weights = descend(penalty)
    shown = " ".join(f"{weight + 0:6.2f}" for weight in np.round(weights, 2))
    print(f"{shown}  / 정확히 0인 칸 {np.sum(weights == 0)}개 ({penalty})")
