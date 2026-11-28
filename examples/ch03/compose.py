def g(x):
    return 2 * x + 1


def square(u):
    return u**2


print("g(3) =", g(3))
print("square(g(3)) =", square(g(3)))
print("g(square(3)) =", g(square(3)))
