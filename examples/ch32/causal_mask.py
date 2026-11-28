count = 4
mask = np.tril(np.ones((count, count), dtype=bool))  # 자기 자신과 그 앞만 본다
print("마스크 (True인 자리만 볼 수 있다):")
print(mask.astype(int))

generator = np.random.default_rng(0)
vectors = generator.normal(size=(count, 8))
mixed, weights = attention(vectors, vectors, vectors, mask)
print("가중치:")
print(np.round(weights, 3))
print("줄의 합:", np.round(weights.sum(axis=1), 6))
