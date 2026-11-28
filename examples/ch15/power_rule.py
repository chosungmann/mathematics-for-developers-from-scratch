def slope_at(function, x, h=1e-6):
    return (function(x + h) - function(x - h)) / (2 * h)


x = 2.0
for n in [1, 2, 3, -1, 0.5]:
    measured = slope_at(lambda value: value**n, x)
    by_rule = n * x ** (n - 1)
    print(f"x의 {n:>4}제곱: 잰 기울기 {measured:8.4f}, 규칙 n × x^(n-1) = {by_rule:8.4f}")
