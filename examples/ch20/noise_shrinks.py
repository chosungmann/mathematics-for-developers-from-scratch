full = gradient(w, b, xs, ys)

for batch_size in [1, 10, 100, 1000]:
    estimates = []
    for _ in range(2000):
        chosen = generator.choice(1000, size=batch_size, replace=False)
        estimates.append(gradient(w, b, xs[chosen], ys[chosen]))
    estimates = np.array(estimates)
    average = estimates.mean(axis=0)
    spread = estimates.std(axis=0)
    print(f"배치 크기 {batch_size:4d}: 평균 {average.round(2)}, 흩어진 정도 {spread.round(3)}")

print("전부로 구한 값:", full.round(2))
