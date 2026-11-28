class Linear:
    """입력 여러 개를 받아 가중치를 곱하고 편향을 더하는 층."""

    def __init__(self, input_size, output_size, generator):
        self.weight = generator.normal(size=(output_size, input_size))
        self.bias = np.zeros(output_size)

    def forward(self, inputs):
        return inputs @ self.weight.T + self.bias

    def parameter_count(self):
        return self.weight.size + self.bias.size


generator = np.random.default_rng(0)
layer = Linear(input_size=2, output_size=3, generator=generator)

print("가중치의 모양:", layer.weight.shape)
print("편향의 모양  :", layer.bias.shape)
print("출력의 모양  :", layer.forward(X).shape)
print("매개변수의 수:", layer.parameter_count())
