for strength in [0, 0.0001, 0.001, 0.01, 0.1, 1]:
    weights = fit(9, strength)
    size = np.sqrt(np.sum(weights**2))
    print(
        f"λ = {strength:<6}: 학습 오차 {error(weights, train_x, train_y):.4f}, "
        f"시험 오차 {error(weights, test_x, test_y):.4f}, 계수의 크기 {size:6.2f}"
    )
