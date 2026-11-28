def forward(batch):
    hidden_scores = first.forward(batch)  # (N, 32)
    hidden = relu(hidden_scores)  # (N, 32)
    scores = second.forward(hidden)  # (N, 10)
    return hidden_scores, softmax(scores)  # 확률 (N, 10)


batch, answers = train_inputs[:4], train_labels[:4]
hidden_scores, probabilities = forward(batch)

print("입력:", batch.shape, "→ 가운데 층:", hidden_scores.shape, "→ 확률:", probabilities.shape)
print("첫 이미지의 확률:", np.round(probabilities[0], 3))
print("확률의 합:", round(probabilities[0].sum(), 6), "/ 정답:", answers[0])
print("학습 전의 손실:", round(cross_entropy(forward(train_inputs)[1], train_labels), 4))
print("log(10) =", round(np.log(10), 4))
