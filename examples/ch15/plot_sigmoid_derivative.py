import matplotlib.pyplot as plt
import numpy as np

xs = np.linspace(-6, 6, 241)
values = 1 / (1 + np.exp(-xs))

plt.plot(xs, values, label="sigmoid")
plt.plot(xs, values * (1 - values), label="derivative of sigmoid")
plt.legend()
plt.grid(True)
plt.show()

print("기울기의 최댓값:", (values * (1 - values)).max())
