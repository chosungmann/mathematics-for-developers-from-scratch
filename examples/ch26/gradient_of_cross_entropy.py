def softmax(scores):
    shifted = np.exp(scores - np.max(scores))
    return shifted / np.sum(shifted)


def loss_from_scores(scores, answer):
    return -np.log(softmax(scores)[answer])


scores = np.array([2.0, 1.0, 0.1])
answer = 0
one_hot = np.array([1.0, 0.0, 0.0])

numerical = np.zeros(3)
for index in range(3):
    nudged = scores.copy()
    nudged[index] += 1e-6
    numerical[index] = (loss_from_scores(nudged, answer) - loss_from_scores(scores, answer)) / 1e-6

print("소프트맥스의 출력 p:", np.round(softmax(scores), 4))
print("수치 미분          :", np.round(numerical, 4))
print("p - 정답           :", np.round(softmax(scores) - one_hot, 4))
