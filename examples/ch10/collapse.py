flatten = np.array([
    [1, 1],
    [1, 1],
])

for point in [(1, 0), (0, 1), (2, -1), (0.5, 0.5)]:
    print(point, "->", flatten @ np.array(point))
