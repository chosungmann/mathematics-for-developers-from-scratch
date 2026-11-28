image = np.array([
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0],
])

pixels = image.reshape(9)
print("그림의 모양:", image.shape)
print("한 줄로 편 벡터:", pixels)
print("벡터의 차원:", pixels.shape)
print("벡터의 길이:", np.linalg.norm(pixels))
