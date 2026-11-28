generator = np.random.default_rng(0)
size = 32
frozen = generator.normal(size=(size, size)) / np.sqrt(size)  # 이미 학습된 가중치. 건드리지 않는다
change = generator.normal(size=(size, 2)) @ generator.normal(size=(2, size)) / size  # 배워야 할 변화 (랭크 2)
inputs = generator.normal(size=(500, size))
targets = inputs @ (frozen + change).T  # 새 과제의 정답


def adapt(rank, steps=2000):
    """frozen은 그대로 두고, 변화량을 up @ down 꼴로만 학습한다."""
    generator = np.random.default_rng(1)
    down = 0.01 * generator.normal(size=(rank, size))  # A: 작은 난수로 시작
    up = np.zeros((size, rank))  # B: 0으로 시작. 그래서 처음에는 변화가 0이다
    for _ in range(steps):
        errors = inputs @ (frozen + up @ down).T - targets
        gradient = errors.T @ inputs / len(inputs)  # 변화량 전체에 대한 그래디언트 (32, 32)
        up, down = up - 0.1 * gradient @ down.T, down - 0.1 * up.T @ gradient
    return np.mean((inputs @ (frozen + up @ down).T - targets) ** 2), up.size + down.size


print("고치기 전의 손실:", round(np.mean((inputs @ frozen.T - targets) ** 2), 6))
for rank in [1, 2, 4]:
    loss, count = adapt(rank)
    print(f"랭크 {rank}: 학습한 숫자 {count:3d}개, 손실 {loss:.6f}")
print("행렬을 통째로 고치면 학습할 숫자:", frozen.size, "개")
