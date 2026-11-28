def softmax(scores, temperature=1.0):
    scaled = scores / temperature
    shifted = np.exp(scaled - np.max(scaled))
    return shifted / np.sum(shifted)


scores = np.array([2.0, 1.0, 0.5, 0.0])
for temperature in [0.1, 0.5, 1.0, 2.0, 10.0]:
    distribution = softmax(scores, temperature)
    spread = entropy(distribution)
    print(f"T = {temperature:4.1f}: {np.round(distribution, 3)}  엔트로피 {spread:.3f} 비트, 2^엔트로피 = {2**spread:.2f}")
