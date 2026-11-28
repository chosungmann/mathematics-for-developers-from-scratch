def error(w):
    return (2 + w) ** 2


w = -0.5
for step in range(11):
    slope = slope_at(error, w)
    if step % 2 == 0:
        print(f"{step:2d}걸음: w = {w:.3f}, 오차 {error(w):.4f}, 기울기 {slope:.3f}")
    w = w - 0.1 * slope
