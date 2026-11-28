def bumpy(x):
    return x**4 - 3 * x**2 + x


def bumpy_slope(x):
    return 4 * x**3 - 6 * x + 1


for start in [-2.0, 2.0]:
    x = start
    for _ in range(200):
        x = x - 0.02 * bumpy_slope(x)
    print(f"{start:4.1f}에서 출발: x = {x:.4f}에 도착, 높이 {bumpy(x):.4f}")
