import matplotlib.pyplot as plt

xs = np.linspace(-1, 1, 400)
plt.plot(xs, truth(xs), linestyle="--", color="gray", label="truth")
plt.plot(xs, powers(xs, 3) @ fit(3), label="degree 3")
plt.plot(xs, powers(xs, 9) @ fit(9), label="degree 9")
plt.scatter(train_x, train_y, color="black", zorder=3, label="training data")
plt.ylim(-2.5, 2.5)
plt.legend()
plt.grid(True)
plt.show()

print("9차식의 계수:", np.round(fit(9), 1))
print("3차식의 계수:", np.round(fit(3), 1))
