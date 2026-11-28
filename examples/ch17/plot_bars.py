import matplotlib.pyplot as plt
import numpy as np


def square(x):
    return x**2


pieces = 8
edges = np.linspace(0, 2, pieces + 1)
middles = (edges[:-1] + edges[1:]) / 2
width = edges[1] - edges[0]

xs = np.linspace(0, 2, 101)
plt.bar(middles, square(middles), width=width, alpha=0.4, edgecolor="black")
plt.plot(xs, square(xs))
plt.grid(True)
plt.show()

print("막대 8개의 넓이 합:", np.sum(square(middles) * width))
print("진짜 넓이 8/3     :", 8 / 3)
