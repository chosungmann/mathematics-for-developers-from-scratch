def dropout(values, rate, generator, training=True):
    """학습할 때만: 칸마다 rate의 확률로 끄고, 살아남은 칸은 1 / (1 - rate)배로 키운다."""
    if not training:
        return values
    keep = generator.random(values.shape) >= rate
    return values * keep / (1 - rate)


generator = np.random.default_rng(0)
hidden = np.ones(10)
print("학습할 때:", dropout(hidden, 0.5, generator))
print("한 번 더  :", dropout(hidden, 0.5, generator))
print("쓸 때     :", dropout(hidden, 0.5, generator, training=False))

many = dropout(np.ones(100_000), 0.5, generator)
print("꺼진 칸의 비율:", round(np.mean(many == 0), 3), "/ 평균:", round(np.mean(many), 3))
