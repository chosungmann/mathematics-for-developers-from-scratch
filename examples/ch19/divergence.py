x = 1.0
for step in range(1, 1101):
    x = x - 1.5 * 2 * x
    if step in (1, 2, 3, 10, 100, 1000, 1100):
        print(f"{step:4d}걸음: x = {x:.3e}, 손실 = {x * x:.3e}")
