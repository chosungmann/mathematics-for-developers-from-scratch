examples = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]


def network_with(output_weight, x1, x2):
    hidden1 = relu(x1 + x2)
    hidden2 = relu(x1 + x2 - 1)
    return hidden1 + output_weight * hidden2


def error(output_weight):
    total = 0
    for (x1, x2), answer in examples:
        difference = network_with(output_weight, x1, x2) - answer
        total += difference * difference
    return total


print("가중치가 -2.0일 때 오차:", error(-2.0))
print("가중치가 -1.0일 때 오차:", error(-1.0))
