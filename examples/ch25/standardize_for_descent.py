def fit(inputs, targets, learning_rate, steps=1000):
    """19장의 경사 하강법으로 직선 y = wx + b를 맞추고 마지막 손실을 돌려준다."""
    w, b = 0.0, 0.0
    for _ in range(steps):
        errors = w * inputs + b - targets
        w -= learning_rate * np.mean(2 * errors * inputs)
        b -= learning_rate * np.mean(2 * errors)
    return np.mean((w * inputs + b - targets) ** 2)


slope, intercept = np.polyfit(heights, weights, 1)
best = np.mean((slope * heights + intercept - weights) ** 2)

print("가장 잘 맞는 직선의 손실   :", round(best, 2))
print("키를 그대로 넣고 천 걸음   :", round(fit(heights, weights, 0.00003), 2))
print("키를 표준화하고 천 걸음    :", round(fit(standardize(heights), weights, 0.1), 2))
