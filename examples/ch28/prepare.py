inputs = images / 16.0  # 0부터 1 사이로

generator = np.random.default_rng(0)
order = generator.permutation(len(inputs))
train, test = order[:1500], order[1500:]

train_inputs, train_labels = inputs[train], labels[train]
test_inputs, test_labels = inputs[test], labels[test]

print("학습용:", train_inputs.shape, train_labels.shape)
print("시험용:", test_inputs.shape, test_labels.shape)
print("입력의 범위:", train_inputs.min(), "부터", train_inputs.max())
