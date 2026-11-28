import matplotlib.pyplot as plt
import numpy as np

angle = np.linspace(0, 4 * np.pi, 200)

plt.plot(angle, np.sin(angle), label="sin")
plt.plot(angle, np.cos(angle), label="cos")
plt.legend()
plt.grid(True)
plt.show()

print("한 바퀴 뒤에도 같은 값인가:", np.isclose(np.sin(1.0), np.sin(1.0 + 2 * np.pi)))
print("cos은 sin을 앞당긴 것인가:", np.isclose(np.cos(1.0), np.sin(1.0 + np.pi / 2)))
