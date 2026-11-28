import matplotlib.pyplot as plt

plt.plot(range(1, len(history) + 1), history)
plt.xlabel("epoch")
plt.ylabel("training loss")
plt.grid(True)
plt.show()

print("처음과 마지막 손실:", round(history[0], 4), "→", round(history[-1], 4))
