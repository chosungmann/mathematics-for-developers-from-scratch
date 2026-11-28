position = np.array([1.0, 1.0])
print("출발:", position, " 높이", f(*position))

for step in range(1, 4):
    position = position - 0.1 * gradient(f, *position)
    print(f"{step}걸음: {position.round(3)}  높이 {f(*position):.3f}")
