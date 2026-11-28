import matplotlib.pyplot as plt

chances = np.linspace(0, 1, 201)
values = [entropy(np.array([chance, 1 - chance])) for chance in chances]

plt.plot(chances, values)
plt.xlabel("probability of heads")
plt.ylabel("entropy (bits)")
plt.grid(True)
plt.show()

print("엔트로피가 가장 큰 p:", chances[np.argmax(values)])
print("그때의 엔트로피     :", max(values))
