import matplotlib.pyplot as plt
import numpy as np

chances = np.linspace(0, 1, 1001)
values = likelihood(chances)
best = chances[np.argmax(values)]

plt.plot(chances, values)
plt.axvline(best, linestyle="--", color="gray")
plt.xlabel("p")
plt.ylabel("likelihood")
plt.grid(True)
plt.show()

print("가능도가 가장 큰 p:", round(best, 3))
print("앞면의 비율 7/10  :", heads / (heads + tails))
