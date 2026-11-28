import math


def product(x):
    return x**2 * math.sin(x)


x = 1.3
by_rule = 2 * x * math.sin(x) + x**2 * math.cos(x)
tempting_but_wrong = 2 * x * math.cos(x)

print("잰 기울기              :", round(slope_at(product, x), 6))
print("곱의 법칙              :", round(by_rule, 6))
print("각각 미분해서 곱한 것  :", round(tempting_but_wrong, 6), "(틀림)")
