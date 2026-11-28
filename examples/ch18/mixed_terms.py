def g(x, y):
    return x**2 * y + 3 * y


x, y = 2.0, 5.0
print("x로 편미분: 잰 값", round(partial_x(g, x, y), 4), " 식 2xy =", 2 * x * y)
print("y로 편미분: 잰 값", round(partial_y(g, x, y), 4), " 식 x² + 3 =", x**2 + 3)
