vocabulary = ["고양이", "개", "자동차", "버스"]

# 행 하나가 단어 하나의 벡터다. 손으로 지어낸 숫자다.
embedding = np.array([
    [0.9, 0.8, 0.1],
    [0.8, 0.9, 0.2],
    [0.1, 0.2, 0.9],
    [0.2, 0.1, 0.8],
])

print("표의 모양:", embedding.shape)
index = vocabulary.index("자동차")
print("자동차는", index, "번 행:", embedding[index])
