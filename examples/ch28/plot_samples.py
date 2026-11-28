import matplotlib.pyplot as plt

figure, axes = plt.subplots(2, 5)
for index, axis in enumerate(axes.ravel()):
    axis.imshow(images[index].reshape(8, 8), cmap="gray_r")
    axis.set_title(str(labels[index]))
    axis.axis("off")
plt.show()

print("한 장을 펼친 벡터의 길이:", images[0].size)
print("첫 번째 이미지의 넷째 줄:", images[0].reshape(8, 8)[3])
