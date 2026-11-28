inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

hidden_weight = np.array([[1, 1], [1, 1]])
hidden_bias = np.array([0, -1])
output_weight = np.array([[1, -2]])
output_bias = np.array([0])

hidden = np.maximum(0, inputs @ hidden_weight.T + hidden_bias)
output = hidden @ output_weight.T + output_bias

print("입력의 모양:", inputs.shape)
print("가운데 층의 모양:", hidden.shape)
print("출력의 모양:", output.shape)
print("출력:", output.reshape(4))
