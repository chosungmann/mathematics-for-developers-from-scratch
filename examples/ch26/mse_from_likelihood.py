inputs = generator.uniform(0, 4, size=50)
targets = 2 * inputs + 1 + generator.normal(0, 1, size=50)


def mean_squared_error(w, b):
    return np.mean((w * inputs + b - targets) ** 2)


def negative_log_likelihood(w, b):
    """정답이 예측 wx + b 주위에 표준편차 1인 정규분포로 흩어진다고 볼 때."""
    return -normal_log_likelihood(targets, w * inputs + b, 1.0)


constant = 50 * 0.5 * np.log(2 * np.pi)
for w, b in [(0.0, 0.0), (1.0, 1.0), (2.0, 1.0), (3.0, 0.0)]:
    error = mean_squared_error(w, b)
    score = negative_log_likelihood(w, b)
    print(f"w = {w}, b = {b}: MSE {error:7.3f}, NLL {score:8.3f}")
    print(f"                  25 × MSE + 상수 = {25 * error + constant:8.3f}")
