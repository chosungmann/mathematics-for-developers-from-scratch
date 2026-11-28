import matplotlib.pyplot as plt

plt.plot(x, y, marker="o")
plt.title(f"y = {slope}x + {intercept}")
plt.grid(True)
plt.show()

print("점의 개수:", len(x))
