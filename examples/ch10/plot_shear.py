import matplotlib.pyplot as plt

corners = np.array([[0, 0], [2, 0], [2, 1], [1, 1], [1, 3], [0, 3], [0, 0]])
shear = np.array([[1, 0.5], [0, 1]])
moved = np.array([shear @ corner for corner in corners])

plt.plot(corners[:, 0], corners[:, 1], marker="o", label="before")
plt.plot(moved[:, 0], moved[:, 1], marker="o", label="after")
plt.axis("equal")
plt.legend()
plt.grid(True)
plt.show()

print("꼭짓점 (1, 3)이 간 곳:", shear @ np.array([1, 3]))
