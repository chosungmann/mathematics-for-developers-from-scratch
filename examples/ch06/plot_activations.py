import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-6, 6, 241)

plt.plot(x, 1 / (1 + np.exp(-x)), label="sigmoid")
plt.plot(x, np.tanh(x), label="tanh")
plt.plot(x, np.maximum(0, x), label="ReLU")
plt.ylim(-1.5, 3)
plt.legend()
plt.grid(True)
plt.show()

print("x = 0에서:", 1 / (1 + np.exp(0.0)), np.tanh(0.0), np.maximum(0, 0.0))
