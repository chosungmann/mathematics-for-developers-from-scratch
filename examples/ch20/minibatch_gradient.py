import numpy as np

generator = np.random.default_rng(0)
xs = generator.uniform(-1, 1, size=1000)
ys = 2 * xs + 1 + generator.normal(0, 0.1, size=1000)


def gradient(w, b, batch_xs, batch_ys):
    errors = w * batch_xs + b - batch_ys
    return np.array([np.mean(2 * errors * batch_xs), np.mean(2 * errors)])


w, b = 0.0, 0.0
print("데이터 1000개 전부로 구한 그래디언트:", gradient(w, b, xs, ys).round(3))

for batch_size in [10, 100]:
    print(f"{batch_size}개만 뽑아서 구한 그래디언트 다섯 번:")
    for _ in range(5):
        chosen = generator.choice(1000, size=batch_size, replace=False)
        print("  ", gradient(w, b, xs[chosen], ys[chosen]).round(3))
