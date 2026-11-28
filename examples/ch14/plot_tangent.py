import matplotlib.pyplot as plt
import numpy as np

xs = np.linspace(-1, 3, 81)

plt.plot(xs, f(xs), label="f(x) = x^2")
plt.plot(xs, 3 * xs - 2, linestyle="--", label="secant, h = 1")
plt.plot(xs, 2 * xs - 1, label="tangent at x = 1")
plt.scatter([1], [1])
plt.ylim(-2, 9)
plt.legend()
plt.grid(True)
plt.show()

print("접선은 x = 1에서 곡선과 같은 높이:", 2 * 1 - 1, "=", f(1))
