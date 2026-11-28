def covariance(first, second):
    """두 값이 각자의 평균에서 벗어난 거리를 곱해서 평균 낸다."""
    return np.mean((first - np.mean(first)) * (second - np.mean(second)))


def correlation(first, second):
    return covariance(first, second) / (np.std(first) * np.std(second))


ys = np.array([2.0, 4.0, 5.0, 4.0, 5.0])
print("벗어난 거리의 곱:", (xs - np.mean(xs)) * (ys - np.mean(ys)) + 0)
print("공분산          :", covariance(xs, ys))
print("상관계수        :", round(correlation(xs, ys), 4))
print("np.corrcoef     :", round(np.corrcoef(xs, ys)[0, 1], 4))
print("단위를 바꿔도(x를 100배): 공분산", covariance(100 * xs, ys), "/ 상관계수", round(correlation(100 * xs, ys), 4))
