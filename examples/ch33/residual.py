def sizes(skip, deviation=0.01, depth=20, width=100):
    """작은 가중치의 층 20개. 순전파의 마지막 값과 역전파로 1층에 닿은 그래디언트의 크기."""
    generator = np.random.default_rng(0)
    values = generator.normal(size=(500, width))
    weights, switches = [], []
    for _ in range(depth):
        weights.append(deviation * generator.normal(size=(width, width)))
        hidden = np.maximum(0, values @ weights[-1].T)
        switches.append(hidden > 0)
        values = values + hidden if skip else hidden  # 잔차 연결: 입력을 그대로 더한다
    gradient = generator.normal(size=values.shape)
    for weight, switch in zip(reversed(weights), reversed(switches)):
        through = (gradient * switch) @ weight
        gradient = gradient + through if skip else through  # 덧셈은 그래디언트를 그대로 넘긴다
    return np.sqrt(np.mean(values**2)), np.sqrt(np.mean(gradient**2))


for skip in [False, True]:
    forward, backward_size = sizes(skip)
    print(f"잔차 연결 {'있음' if skip else '없음'}: 20층의 값 {forward:.3g}, 1층에 닿은 그래디언트 {backward_size:.3g}")
