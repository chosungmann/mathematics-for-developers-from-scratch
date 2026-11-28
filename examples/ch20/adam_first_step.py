for scale in [0.001, 1.0, 1000.0]:
    g = np.array([scale, -3 * scale])
    state = {}
    moved = adam(0.1)(np.zeros(2), g, state, 1)
    print(f"그래디언트 {g}: 첫 걸음 {moved.round(4)}")
