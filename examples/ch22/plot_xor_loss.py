import matplotlib.pyplot as plt

plt.plot(history)
plt.yscale("log")
plt.xlabel("step")
plt.ylabel("loss (log scale)")
plt.grid(True)
plt.show()

print("처음 손실:", round(history[0], 4), " 마지막 손실:", round(history[-1], 6))
