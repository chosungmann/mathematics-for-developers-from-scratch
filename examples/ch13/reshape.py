numbers = np.arange(12)
print("한 줄:", numbers)
print("3행 4열로:")
print(numbers.reshape(3, 4))
print("2행으로, 열은 알아서:", numbers.reshape(2, -1).shape)

pictures = np.zeros((16, 28, 28))
flat = pictures.reshape(16, -1)
print("그림 16장을 한 줄씩으로:", pictures.shape, "->", flat.shape)
