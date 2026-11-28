class Linear:
    """12장의 층에, 그래디언트를 거꾸로 전하는 backward를 더했다."""

    def __init__(self, input_size, output_size, generator):
        self.weight = generator.normal(size=(output_size, input_size))
        self.bias = np.zeros(output_size)

    def forward(self, inputs):
        self.inputs = inputs                     # 거꾸로 올 때 쓰려고 기억해 둔다
        return inputs @ self.weight.T + self.bias

    def backward(self, gradient_output):
        self.gradient_weight = gradient_output.T @ self.inputs
        self.gradient_bias = gradient_output.sum(axis=0)
        return gradient_output @ self.weight     # 앞 층에 넘겨줄 그래디언트


layer = Linear(3, 2, np.random.default_rng(0))
loss_before = 0.5 * np.sum((layer.forward(X) - targets) ** 2)
layer.backward(layer.forward(X) - targets)

layer.weight -= 0.01 * layer.gradient_weight
layer.bias -= 0.01 * layer.gradient_bias
loss_after = 0.5 * np.sum((layer.forward(X) - targets) ** 2)

print("그래디언트의 모양:", layer.gradient_weight.shape, layer.gradient_bias.shape)
print("한 걸음 전의 손실:", loss_before.round(4))
print("한 걸음 뒤의 손실:", loss_after.round(4))
