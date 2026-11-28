vocabulary_size, size, count = 50, 16, 6
embeddings = generator.normal(size=(vocabulary_size, size))
layers = [random_weights(size, generator) for _ in range(4)]
numbers = np.array([3, 17, 42, 8, 8, 25])  # 토큰 번호 6개

values = embeddings[numbers] + positional_encoding(count, size)  # 임베딩 + 위치
mask = np.tril(np.ones((count, count), dtype=bool))  # 미래를 가린다
for depth, weights in enumerate(layers, start=1):
    values = block(values, weights, heads=4, mask=mask)
    print(f"블록 {depth}: 모양", values.shape)

scores = values @ embeddings.T  # 토큰마다 낱말 50개의 점수
chances = softmax(scores)
print("점수의 모양:", scores.shape)
print("마지막 토큰 다음에 올 낱말의 확률 중 가장 큰 것:", round(chances[-1].max(), 3), "/ 합:", round(chances[-1].sum(), 6))
