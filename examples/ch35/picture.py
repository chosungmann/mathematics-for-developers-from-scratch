def picture(size=64):
    """식으로 그린 흑백 그림: 옆으로 밝아지는 바탕, 원반, 비스듬한 띠, 어두운 네모."""
    row, column = np.mgrid[0:size, 0:size] / (size - 1)  # 0부터 1까지
    image = 0.25 + 0.3 * column
    image += 0.6 * ((row - 0.38) ** 2 + (column - 0.36) ** 2 < 0.22**2)
    image += 0.4 * (np.abs(row - column - 0.2) < 0.04)
    image -= 0.2 * ((row > 0.70) & (row < 0.88) & (column > 0.55) & (column < 0.92))
    return image


image = picture()
left, strengths, right = np.linalg.svd(image)
energy = np.cumsum(strengths**2) / np.sum(strengths**2)

print("그림의 모양:", image.shape, "/ 특잇값의 수:", len(strengths))
print("큰 특잇값 여섯:", np.round(strengths[:6], 2))
for count in [1, 2, 4, 8, 16]:
    print(f"조각 {count:2d}개까지: 전체의 {100 * energy[count - 1]:.3f}%")
