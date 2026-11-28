weights = [1, 1]
inputs = [1, 1]
bias = -1

weighted_sum = 0
for j in range(len(inputs)):
    weighted_sum += weights[j] * inputs[j]

hidden = max(0, weighted_sum + bias)
print("곱해서 더한 값:", weighted_sum)
print("편향을 더하고 꺾은 값:", hidden)
