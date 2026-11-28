import numpy as np

faces = np.array([1, 2, 3, 4, 5, 6])
fair = np.full(6, 1 / 6)


def expectation(values, probabilities):
    """값에 확률을 곱해서 모두 더한다."""
    return np.sum(values * probabilities)


def variance(values, probabilities):
    """평균에서 벗어난 거리의 제곱을 평균 낸다."""
    center = expectation(values, probabilities)
    return np.sum((values - center) ** 2 * probabilities)


print("기댓값  :", round(expectation(faces, fair), 4))
print("분산    :", round(variance(faces, fair), 4))
print("표준편차:", round(np.sqrt(variance(faces, fair)), 4))
