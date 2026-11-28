def f(x, y):
    return x**2 + 2 * y**2


def partial_x(function, x, y, h=1e-6):
    """y는 멈춰 두고 x만 움직여서 잰 기울기."""
    return (function(x + h, y) - function(x - h, y)) / (2 * h)


def partial_y(function, x, y, h=1e-6):
    """x는 멈춰 두고 y만 움직여서 잰 기울기."""
    return (function(x, y + h) - function(x, y - h)) / (2 * h)


x, y = 1.0, 1.0
print("x만 움직일 때의 기울기:", round(partial_x(f, x, y), 4), " 식으로는 2x =", 2 * x)
print("y만 움직일 때의 기울기:", round(partial_y(f, x, y), 4), " 식으로는 4y =", 4 * y)
