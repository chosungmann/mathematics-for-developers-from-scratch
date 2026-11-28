generator = np.random.default_rng(0)

for size in [4, 64, 1024]:
    queries = generator.normal(size=(2000, size))
    keys = generator.normal(size=(2000, size))
    products = np.sum(queries * keys, axis=1)  # 2000쌍의 내적
    raw = softmax(queries[:8] @ keys[:8].T)  # 토큰 8개의 가중치, 나누지 않았을 때
    scaled = softmax(queries[:8] @ keys[:8].T / np.sqrt(size))  # 나눴을 때
    print(
        f"차원 {size:4d}: 내적의 표준편차 {np.std(products):6.2f} (제곱근 {np.sqrt(size):5.1f}), "
        f"가장 큰 가중치의 평균 {raw.max(axis=1).mean():.3f} → {scaled.max(axis=1).mean():.3f}"
    )
