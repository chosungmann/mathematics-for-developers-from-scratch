def backward(hidden_scores, probabilities, answers):
    count = len(answers)
    gradient_scores = probabilities.copy()
    gradient_scores[np.arange(count), answers] -= 1  # 26장: p - y
    gradient_scores /= count  # 손실이 평균이므로 N으로 나눈다
    gradient_hidden = second.backward(gradient_scores)  # 둘째 층을 거꾸로
    gradient_hidden_scores = gradient_hidden * (hidden_scores > 0)  # ReLU: 꺼진 칸은 0
    first.backward(gradient_hidden_scores)  # 첫째 층을 거꾸로


hidden_scores, probabilities = forward(batch)  # 층이 이 배치의 입력을 기억하게 한다
backward(hidden_scores, probabilities, answers)
print("둘째 층의 그래디언트:", second.gradient_weight.shape, second.gradient_bias.shape)
print("첫째 층의 그래디언트:", first.gradient_weight.shape, first.gradient_bias.shape)

# 수치 미분으로 확인한다: 가중치 한 칸을 살짝 건드려 손실의 변화를 잰다.
row, column = 3, 27
first.weight[row, column] += 1e-6
nudged = cross_entropy(forward(batch)[1], answers)
first.weight[row, column] -= 2e-6
numerical = (nudged - cross_entropy(forward(batch)[1], answers)) / 2e-6
first.weight[row, column] += 1e-6
print("역전파  :", round(first.gradient_weight[row, column], 8))
print("수치 미분:", round(numerical, 8))
