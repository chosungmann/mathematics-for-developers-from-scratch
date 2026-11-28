import matplotlib.pyplot as plt
import numpy as np


def first(x):
    return x - 1


def second(u):
    return 2 * u + 1


x = np.linspace(-3, 3, 61)
straight = second(first(x))
bent = second(np.maximum(0, first(x)))

plt.plot(x, straight, label="second(first(x))")
plt.plot(x, bent, label="second(max(0, first(x)))")
plt.legend()
plt.grid(True)
plt.show()

print("직선끼리 합성:", second(first(0)), second(first(1)), second(first(2)))
