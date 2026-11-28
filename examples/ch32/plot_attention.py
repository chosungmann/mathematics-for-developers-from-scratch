import matplotlib.pyplot as plt

sentence = "나는 배를 탔다 사과를 먹었다"
mixed, weights = attend(sentence)

plt.imshow(weights, cmap="Blues", vmin=0, vmax=1)
plt.colorbar(label="attention weight")
plt.xlabel("token that is looked at")
plt.ylabel("token that looks")
plt.show()

for index, token in enumerate(sentence.split()):
    print(index, token, np.round(weights[index], 3))
