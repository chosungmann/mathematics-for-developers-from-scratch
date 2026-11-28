def polynomial(x):
    return 3 * x**2 + 2 * x - 5


def polynomial_derivative(x):
    return 6 * x + 2


for x in [-1, 0, 1, 2]:
    print(f"x = {x:2d}: 잰 기울기 {slope_at(polynomial, x):7.4f}, 규칙으로 구한 6x + 2 = {polynomial_derivative(x)}")
