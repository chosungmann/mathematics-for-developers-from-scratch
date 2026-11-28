def slope_at(function, x, h=1e-6):
    return (function(x + h) - function(x - h)) / (2 * h)


def inner(x):
    return 3 * x + 1


def outer(u):
    return u**2


def composed(x):
    return outer(inner(x))


x = 1.0
u = inner(x)
outer_slope = 2 * u
inner_slope = 3

print("안쪽의 값 u = 3x + 1 =", u)
print("바깥의 기울기 2u =", outer_slope)
print("안쪽의 기울기 =", inner_slope)
print("둘을 곱하면:", outer_slope * inner_slope)
print("직접 잰 기울기:", round(slope_at(composed, x), 4))
