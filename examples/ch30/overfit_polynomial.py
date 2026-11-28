import numpy as np


def truth(x):
    return np.sin(np.pi * x)


generator = np.random.default_rng(0)
train_x = np.sort(generator.uniform(-1, 1, size=12))
train_y = truth(train_x) + generator.normal(0, 0.2, size=12)
test_x = np.linspace(-1, 1, 200)
test_y = truth(test_x) + generator.normal(0, 0.2, size=200)


def powers(x, degree):
    """x를 1, x, x², ..., x^degree의 열로 편다."""
    return x[:, None] ** np.arange(degree + 1)


def fit(degree, strength=0.0):
    """제곱 오차 + strength × (계수의 제곱의 합)을 가장 작게 하는 계수를 구한다."""
    features = np.vstack([powers(train_x, degree), np.sqrt(strength) * np.eye(degree + 1)])
    targets = np.concatenate([train_y, np.zeros(degree + 1)])
    return np.linalg.lstsq(features, targets, rcond=None)[0]


def error(weights, x, y):
    return np.mean((powers(x, len(weights) - 1) @ weights - y) ** 2)


for degree in [1, 3, 9]:
    weights = fit(degree)
    print(f"{degree}차식: 학습 오차 {error(weights, train_x, train_y):.4f}, 시험 오차 {error(weights, test_x, test_y):.4f}")
