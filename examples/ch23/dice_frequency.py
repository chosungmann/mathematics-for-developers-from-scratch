import numpy as np

generator = np.random.default_rng(0)

for count in [10, 100, 10_000, 1_000_000]:
    rolls = generator.integers(1, 7, size=count)
    even = np.sum(rolls % 2 == 0)
    print(f"{count:9,d}번 던짐: 짝수가 나온 비율 {even / count:.4f}")

print("칸을 세어 구한 확률 3/6:", 3 / 6)
