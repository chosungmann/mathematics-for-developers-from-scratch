def f(x):
    return x**2


x = 1
for h in [1, 0.1, 0.01, 0.001, 0.0001]:
    slope = (f(x + h) - f(x)) / h
    print(f"간격 h = {h:<6}: 두 점 사이의 기울기 {slope:.4f}")
