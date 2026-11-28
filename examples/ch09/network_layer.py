hidden_weights = np.array([
    [1, 1],
    [1, 1],
])
hidden_bias = np.array([0, -1])
output_weights = np.array([1, -2])

for inputs in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    hidden = np.maximum(0, hidden_weights @ np.array(inputs) + hidden_bias)
    output = output_weights @ hidden
    print(inputs, "-> 가운데 층", hidden, "-> 출력", output)
