def binary_cross_entropy(labels, predictions):
    """베르누이 분포의 음의 로그 가능도를 데이터 수로 나눈 것."""
    return -np.mean(labels * np.log(predictions) + (1 - labels) * np.log(1 - predictions))


labels = np.array([1, 1, 0, 1, 0])
confident = np.array([0.9, 0.8, 0.1, 0.9, 0.2])
unsure = np.array([0.5, 0.5, 0.5, 0.5, 0.5])
wrong = np.array([0.1, 0.2, 0.9, 0.1, 0.8])

print("맞게 확신한 모델:", round(binary_cross_entropy(labels, confident), 4))
print("모르겠다는 모델 :", round(binary_cross_entropy(labels, unsure), 4))
print("틀리게 확신한 모델:", round(binary_cross_entropy(labels, wrong), 4))
print("log 2 =", round(math.log(2), 4))
