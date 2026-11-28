import random

random.seed(0)
inputs = [(0, 0), (0, 1), (1, 0), (1, 1)]
targets = [0, 1, 1, 0]

hidden_size = 4
hidden_weights = [[Value(random.uniform(-1, 1)) for _ in range(2)] for _ in range(hidden_size)]
hidden_biases = [Value(0.0) for _ in range(hidden_size)]
output_weights = [Value(random.uniform(-1, 1)) for _ in range(hidden_size)]
output_bias = Value(0.0)
parameters = [w for row in hidden_weights for w in row] + hidden_biases + output_weights + [output_bias]


def network(x1, x2):
    hidden = [(row[0] * x1 + row[1] * x2 + bias).tanh() for row, bias in zip(hidden_weights, hidden_biases)]
    return sum((weight * h for weight, h in zip(output_weights, hidden)), output_bias)


history = []
for step in range(301):
    loss = sum(((network(x1, x2) - target) ** 2 for (x1, x2), target in zip(inputs, targets)), Value(0.0)) * 0.25
    history.append(loss.data)
    for parameter in parameters:
        parameter.gradient = 0.0
    loss.backward()
    for parameter in parameters:
        parameter.data -= 0.2 * parameter.gradient
    if step % 75 == 0:
        print(f"{step:3d}걸음: 손실 {loss.data:.5f}")

print("매개변수의 수:", len(parameters))
for (x1, x2), target in zip(inputs, targets):
    output = round(network(x1, x2).data, 3) + 0.0   # + 0.0 은 -0.0 을 0.0 으로 바꾼다
    print(f"입력 {x1} {x2} -> 출력 {output:5.3f}  (정답 {target})")
