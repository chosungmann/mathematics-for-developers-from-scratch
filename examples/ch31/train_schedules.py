digits = np.loadtxt("data/optdigits.tes", delimiter=",", dtype=int)
images, answers = digits[:1500, :64] / 16.0, digits[:1500, 64]


def train(rate_at, limit=None, deviation=None, steps=500):
    """29장의 깊은 신경망(가운데 층 8개). 처음 손실과 마지막 50걸음의 평균 손실을 돌려준다."""
    generator = np.random.default_rng(0)
    shapes = [(32, 64)] + [(32, 32)] * 7 + [(10, 32)]
    weights = [(deviation or np.sqrt(2 / columns)) * generator.normal(size=(rows, columns)) for rows, columns in shapes]
    losses = []
    for step in range(steps):
        picked = generator.integers(0, 1500, size=32)
        values = [images[picked]]
        for weight in weights[:-1]:
            values.append(np.maximum(0, values[-1] @ weight.T))
        scores = values[-1] @ weights[-1].T
        chances = np.exp(scores - scores.max(axis=1, keepdims=True))
        chances /= chances.sum(axis=1, keepdims=True)
        losses.append(-np.mean(np.log(np.maximum(chances[np.arange(32), answers[picked]], 1e-12))))
        chances[np.arange(32), answers[picked]] -= 1
        gradient, gradients = chances / 32, []
        for index in reversed(range(len(weights))):
            gradients.append(gradient.T @ values[index])
            gradient = (gradient @ weights[index]) * (values[index] > 0)
        scale = 1.0
        if limit is not None:  # 모든 층의 그래디언트를 한 벡터로 보고 길이를 잰다
            length = np.sqrt(sum(np.sum(each**2) for each in gradients))
            scale = min(1.0, limit / length)
        for weight, each in zip(weights, reversed(gradients)):
            weight -= rate_at(step) * scale * each
    return round(losses[0], 4), round(np.mean(losses[-50:]), 4)


print("상수 0.05                 :", train(lambda step: 0.05)[1])
print("코사인, 0.1에서 시작      :", train(lambda step: cosine(step, 500, 0.1))[1])
print("코사인, 0.15에서 시작     :", train(lambda step: cosine(step, 500, 0.15))[1])
print("워밍업 + 코사인, 꼭대기 0.15:", train(lambda step: warmup_cosine(step, 500, 0.15))[1])
