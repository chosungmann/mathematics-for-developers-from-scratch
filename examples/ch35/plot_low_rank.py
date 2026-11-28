import matplotlib.pyplot as plt


def low_rank(count):
    """큰 특잇값 count개만 남긴 근사."""
    return (left[:, :count] * strengths[:count]) @ right[:count]


figure, axes = plt.subplots(1, 4, figsize=(8, 2.4))
for axis, count in zip(axes, [1, 4, 16, 64]):
    axis.imshow(low_rank(count), cmap="gray", vmin=0, vmax=1.4)
    axis.set_title(f"rank {count}")
    axis.axis("off")
plt.show()

for count in [1, 4, 16, 64]:
    error = np.linalg.norm(image - low_rank(count)) / np.linalg.norm(image)
    print(f"랭크 {count:2d}: 저장할 숫자 {count * (64 + 64 + 1):4d}개 (원래 4096개), 오차 {100 * error:.2f}%")
