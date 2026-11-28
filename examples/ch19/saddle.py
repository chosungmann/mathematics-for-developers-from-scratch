def saddle_gradient(position):
    """f(x, y) = x² − y²의 그래디언트."""
    return np.array([2 * position[0], -2 * position[1]])


for start in [(1.0, 0.0), (1.0, 0.001)]:
    position = np.array(start)
    print("출발:", start)
    for step in range(1, 41):
        position = position - 0.1 * saddle_gradient(position)
        if step % 10 == 0:
            print(f"  {step}걸음: x = {position[0]:.4f}, y = {position[1]:.4f}")
