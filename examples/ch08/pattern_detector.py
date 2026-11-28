cross = np.array([0, 1, 0, 1, 1, 1, 0, 1, 0])

pictures = {
    "십자": np.array([0, 1, 0, 1, 1, 1, 0, 1, 0]),
    "가로줄": np.array([0, 0, 0, 1, 1, 1, 0, 0, 0]),
    "네 귀퉁이": np.array([1, 0, 1, 0, 0, 0, 1, 0, 1]),
}

bias = -4
for name, picture in pictures.items():
    score = cross @ picture
    output = max(0, score + bias)
    print(f"{name}: 내적 {score}, 편향을 더하고 꺾으면 {output}")
