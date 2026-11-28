def accuracy(batch, answers):
    return np.mean(np.argmax(forward(batch)[1], axis=1) == answers)


learning_rate, batch_size = 0.1, 32
history = []
generator = np.random.default_rng(1)

for epoch in range(1, 31):
    shuffled = generator.permutation(len(train_inputs))
    for start in range(0, len(shuffled), batch_size):
        picked = shuffled[start : start + batch_size]
        hidden_scores, probabilities = forward(train_inputs[picked])
        backward(hidden_scores, probabilities, train_labels[picked])
        for layer in (first, second):
            layer.weight -= learning_rate * layer.gradient_weight
            layer.bias -= learning_rate * layer.gradient_bias
    history.append(cross_entropy(forward(train_inputs)[1], train_labels))
    if epoch in (1, 2, 5, 10, 20, 30):
        print(f"{epoch:2d}바퀴: 손실 {history[-1]:.4f}, 학습용 정확도 {accuracy(train_inputs, train_labels):.3f}")

print("시험용 정확도:", round(accuracy(test_inputs, test_labels), 3))
