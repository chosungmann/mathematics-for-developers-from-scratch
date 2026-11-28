def entropy(distribution):
    positive = distribution[distribution > 0]
    return -np.sum(positive * np.log2(positive)) + 0


for temperature in [0.2, 0.5, 1.0, 2.0, 5.0]:
    distribution = softmax(logits / temperature)
    print(f"T = {temperature:3.1f}: {show(distribution, 3)}  엔트로피 {entropy(distribution):.2f}비트")
