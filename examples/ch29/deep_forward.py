def size_of(values):
    """값의 전형적인 크기: 제곱의 평균의 제곱근."""
    return np.sqrt(np.mean(values**2))


def forward_sizes(deviation, depth=20, width=100):
    """가중치의 표준편차가 deviation인 층을 depth개 쌓고, 층마다 값의 크기를 잰다."""
    generator = np.random.default_rng(0)
    values = generator.normal(size=(500, width))
    sizes = []
    for _ in range(depth):
        weight = deviation * generator.normal(size=(width, width))
        values = np.maximum(0, values @ weight.T)
        sizes.append(size_of(values))
    return sizes


for deviation in [0.1, np.sqrt(2 / 100), 0.2]:
    sizes = forward_sizes(deviation)
    print(f"표준편차 {deviation:.4f}: 1층 {sizes[0]:.3g}, 5층 {sizes[4]:.3g}, 10층 {sizes[9]:.3g}, 20층 {sizes[19]:.3g}")
