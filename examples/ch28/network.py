class Linear:
    """21장의 층. 가중치를 작은 난수로 시작하는 것만 다르다."""

    def __init__(self, input_size, output_size, generator):
        self.weight = 0.1 * generator.normal(size=(output_size, input_size))
        self.bias = np.zeros(output_size)

    def forward(self, inputs):
        self.inputs = inputs
        return inputs @ self.weight.T + self.bias

    def backward(self, gradient_output):
        self.gradient_weight = gradient_output.T @ self.inputs
        self.gradient_bias = gradient_output.sum(axis=0)
        return gradient_output @ self.weight


def relu(scores):
    return np.maximum(0, scores)


def softmax(scores):
    shifted = np.exp(scores - scores.max(axis=1, keepdims=True))
    return shifted / shifted.sum(axis=1, keepdims=True)


def cross_entropy(probabilities, answers):
    return -np.mean(np.log(probabilities[np.arange(len(answers)), answers]))


generator = np.random.default_rng(0)
first = Linear(64, 32, generator)
second = Linear(32, 10, generator)
print("매개변수의 수:", first.weight.size + first.bias.size + second.weight.size + second.bias.size)
