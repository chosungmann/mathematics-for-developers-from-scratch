def softmax(scores):
    """줄마다 소프트맥스를 적용한다."""
    shifted = np.exp(scores - scores.max(axis=-1, keepdims=True))
    return shifted / shifted.sum(axis=-1, keepdims=True)


toy = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])  # 토큰 3개, 2차원

toy_scores = toy @ toy.T  # 모든 쌍의 내적
toy_scaled = toy_scores / np.sqrt(2)  # 차원의 제곱근으로 나눈다
toy_weights = softmax(toy_scaled)  # 줄마다 합이 1
toy_output = toy_weights @ toy  # 가중 평균

print("점수 (내적):")
print(toy_scores)
print("가중치:")
print(np.round(toy_weights, 3))
print("줄의 합:", toy_weights.sum(axis=1))
print("출력:")
print(np.round(toy_output, 3))
