def positional_encoding(count, size):
    """위치 0부터 count - 1까지의 위치 인코딩. 모양은 (count, size)."""
    positions = np.arange(count)[:, None]  # (count, 1)
    pairs = np.arange(0, size, 2)[None, :]  # 짝수 칸의 번호 (1, size / 2)
    angles = positions / 10000 ** (pairs / size)
    encoding = np.zeros((count, size))
    encoding[:, 0::2] = np.sin(angles)  # 짝수 칸에는 사인
    encoding[:, 1::2] = np.cos(angles)  # 홀수 칸에는 코사인
    return encoding


encoding = positional_encoding(50, 16)
print("모양:", encoding.shape)
for position in [0, 1, 2, 10]:
    print(f"위치 {position:2d}:", np.round(encoding[position, :6], 3))
print("칸 0의 파장:", round(2 * np.pi, 2), "/ 칸 14의 파장:", round(2 * np.pi * 10000 ** (14 / 16)))
