weights = np.array([
    [1, 1],
    [1, 1],
])
bias = np.array([0, -1])

for inputs, answer in [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]:
    stretched = weights @ np.array(inputs)
    shifted = stretched + bias
    folded = np.maximum(0, shifted)
    print(f"{inputs} 정답 {answer}: 곱하면 {stretched}, 더하면 {shifted}, 접으면 {folded}")
