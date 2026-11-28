labels = ["cat", "dog", "fox"]
scores = np.array([2.0, 1.0, 0.1])
categorical = np.exp(scores) / np.sum(np.exp(scores))  # 6장의 소프트맥스
print("확률:", np.round(categorical, 3), "/ 합:", round(np.sum(categorical), 6))

generator = np.random.default_rng(0)
draws = generator.choice(3, size=10_000, p=categorical)
print("처음 열 번 뽑은 것:", [labels[index] for index in draws[:10]])
for index, label in enumerate(labels):
    print(f"{label}: 만 번 중 {np.sum(draws == index):5d}번 ({np.mean(draws == index):.3f})")
