vocabulary = ["고양이", "개", "자동차", "버스"]
embedding = np.array([
    [0.9, 0.8, 0.1],
    [0.8, 0.9, 0.2],
    [0.1, 0.2, 0.9],
    [0.2, 0.1, 0.8],
])

scores = embedding @ embedding.T
print("모양:", scores.shape)
print(scores.round(2))
print("고양이와 개의 내적:", (embedding[0] @ embedding[1]).round(2))
