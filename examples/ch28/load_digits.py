import numpy as np

table = np.loadtxt("data/optdigits.tes", delimiter=",", dtype=int)
images, labels = table[:, :64], table[:, 64]

print("표의 모양:", table.shape)
print("이미지:", images.shape, "/ 정답:", labels.shape)
print("픽셀 값은", images.min(), "부터", images.max(), "까지")
print("숫자마다 몇 장:", np.bincount(labels))

shades = " .:-=+*#%@"
print("첫 번째 이미지 / 정답:", labels[0])
for row in images[0].reshape(8, 8):
    print("".join(shades[value * 9 // 16] * 2 for value in row))
