def backward_sizes(deviation, depth=20, width=100):
    """앞으로 갔다가, 맨 끝에서 크기 1인 그래디언트를 넣고 거꾸로 오며 크기를 잰다."""
    generator = np.random.default_rng(0)
    values = generator.normal(size=(500, width))
    weights, switches = [], []
    for _ in range(depth):
        weights.append(deviation * generator.normal(size=(width, width)))
        values = np.maximum(0, values @ weights[-1].T)
        switches.append(values > 0)  # ReLU가 켜진 칸
    gradient = generator.normal(size=values.shape)
    sizes = []
    for weight, switch in zip(reversed(weights), reversed(switches)):
        gradient = (gradient * switch) @ weight
        sizes.append(size_of(gradient))
    return sizes[::-1]  # 1층부터 차례로


for deviation in [0.1, np.sqrt(2 / 100), 0.2]:
    sizes = backward_sizes(deviation)
    print(f"표준편차 {deviation:.4f}: 20층에서 {sizes[19]:.3g} → 10층 {sizes[9]:.3g} → 1층 {sizes[0]:.3g}")
