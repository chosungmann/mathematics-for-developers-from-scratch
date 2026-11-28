digits = np.loadtxt("data/optdigits.tes", delimiter=",", dtype=int)
images, answers = digits[:1500, :64] / 16.0, digits[:1500, 64]


def train(rule, depth=8, width=32, steps=500):
    """가운데 층이 depth개인 신경망을 학습시키고, 처음 손실과 마지막 100걸음의 평균 손실을 돌려준다."""
    generator = np.random.default_rng(0)
    shapes = [(width, 64)] + [(width, width)] * (depth - 1) + [(10, width)]
    weights = [rule(columns) * generator.normal(size=(rows, columns)) for rows, columns in shapes]
    losses = []
    for _ in range(steps):
        picked = generator.integers(0, 1500, size=32)
        values = [images[picked]]
        for weight in weights[:-1]:
            values.append(np.maximum(0, values[-1] @ weight.T))
        scores = values[-1] @ weights[-1].T
        chances = np.exp(scores - scores.max(axis=1, keepdims=True))
        chances /= chances.sum(axis=1, keepdims=True)
        correct = np.maximum(chances[np.arange(32), answers[picked]], 1e-12)  # log(0)을 피한다
        losses.append(-np.mean(np.log(correct)))
        chances[np.arange(32), answers[picked]] -= 1
        gradient = chances / 32
        for index in reversed(range(len(weights))):
            step = gradient.T @ values[index]
            gradient = (gradient @ weights[index]) * (values[index] > 0)
            weights[index] -= 0.05 * step
    return round(losses[0], 4), round(np.mean(losses[-100:]), 4)


for name, rule in [("0.01", lambda count: 0.01), ("sqrt(2/n)", lambda count: np.sqrt(2 / count)), ("0.5", lambda count: 0.5)]:
    start, end = train(rule)
    print(f"표준편차 {name:9s}: 처음 손실 {start:7.4f} → 500걸음 뒤 {end:.4f}")
