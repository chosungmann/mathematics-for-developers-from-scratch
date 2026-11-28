import numpy as np

weights = np.array([1.0, 2.0])
bias = -4.0

for point in [(2, 2), (1, 1), (4, 0), (0, 0)]:
    score = weights @ np.array(point) + bias
    side = "양수 쪽" if score > 0 else "경계 위" if score == 0 else "음수 쪽"
    print(f"{point}: 1 × {point[0]} + 2 × {point[1]} - 4 = {score:4.1f}  {side}")
