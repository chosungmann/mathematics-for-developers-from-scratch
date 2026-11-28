digits = np.loadtxt("data/optdigits.tes", delimiter=",", dtype=int)
order = np.random.default_rng(0).permutation(len(digits))
images, answers = digits[:, :64] / 16.0, digits[:, 64]
few, unseen = order[:100], order[1000:]  # 학습에는 100장만 쓴다


def train(decay=0.0, rate=0.0, steps=3000):
    generator = np.random.default_rng(0)
    first = np.sqrt(2 / 64) * generator.normal(size=(64, 64))
    second = np.sqrt(2 / 64) * generator.normal(size=(10, 64))

    def chances(hidden):
        scores = hidden @ second.T
        shifted = np.exp(scores - scores.max(axis=1, keepdims=True))
        return shifted / shifted.sum(axis=1, keepdims=True)

    for _ in range(steps):
        picked = few[generator.integers(0, 100, size=20)]
        hidden = dropout(np.maximum(0, images[picked] @ first.T), rate, generator)
        gradient = chances(hidden)
        gradient[np.arange(20), answers[picked]] -= 1
        back = (gradient / 20) @ second * (hidden > 0) / (1 - rate)
        second -= 0.1 * ((gradient / 20).T @ hidden + 2 * decay * second)
        first -= 0.1 * (back.T @ images[picked] + 2 * decay * first)

    def accuracy(rows):
        hidden = np.maximum(0, images[rows] @ first.T)
        return np.mean(np.argmax(chances(hidden), axis=1) == answers[rows])

    return accuracy(few), accuracy(unseen)


for name, options in [("규제 없음", {}), ("가중치 감쇠", {"decay": 0.005}), ("드롭아웃", {"rate": 0.5}), ("둘 다", {"decay": 0.005, "rate": 0.5})]:
    seen, new = train(**options)
    print(f"학습용 100장 {seen:.3f}, 처음 보는 797장 {new:.3f}  ({name})")
