def relu(value):
    return max(0, value)


def network(x1, x2):
    hidden1 = relu(1 * x1 + 1 * x2 + 0)
    hidden2 = relu(1 * x1 + 1 * x2 - 1)
    return 1 * hidden1 - 2 * hidden2


for x1, x2 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(x1, x2, "->", network(x1, x2))
