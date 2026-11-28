def normalized_sizes(deviation, depth=20, width=100):
    """forward_sizes와 같지만, 층마다 ReLU 앞에서 층 정규화를 한다."""
    generator = np.random.default_rng(0)
    values = generator.normal(size=(500, width))
    sizes = []
    for _ in range(depth):
        weight = deviation * generator.normal(size=(width, width))
        values = np.maximum(0, layer_norm(values @ weight.T))
        sizes.append(size_of(values))
    return sizes


for deviation in [0.01, 0.1, np.sqrt(2 / 100), 0.2, 10.0]:
    sizes = normalized_sizes(deviation)
    print(f"표준편차 {deviation:7.4f}: 1층 {sizes[0]:.3f}, 10층 {sizes[9]:.3f}, 20층 {sizes[19]:.3f}")
