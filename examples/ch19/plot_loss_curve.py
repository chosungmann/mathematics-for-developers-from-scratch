import matplotlib.pyplot as plt

plt.plot(history)
plt.yscale("log")
plt.xlabel("step")
plt.ylabel("loss (log scale)")
plt.grid(True)
plt.show()

print("처음 손실:", round(history[0], 4))
print("10걸음 뒤:", round(history[10], 4))
print("200걸음 뒤:", round(history[200], 6))
