import matplotlib.pyplot as plt

plt.imshow(positional_encoding(50, 32).T, cmap="RdBu", aspect="auto", vmin=-1, vmax=1)
plt.colorbar()
plt.xlabel("position")
plt.ylabel("dimension")
plt.show()

print("값의 범위:", encoding.min().round(3), "부터", encoding.max().round(3))
