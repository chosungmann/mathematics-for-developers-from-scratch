import numpy as np


def jacobian(function, x, h=1e-6):
    """입력을 하나씩 건드려 보고, 출력이 변한 비율을 표로 모은다."""
    outputs = function(x)
    table = np.zeros((outputs.size, x.size))
    for j in range(x.size):
        nudged_up, nudged_down = x.copy(), x.copy()
        nudged_up[j] += h
        nudged_down[j] -= h
        table[:, j] = (function(nudged_up) - function(nudged_down)) / (2 * h)
    return table


W = np.array([
    [1.0, 2.0, 0.0],
    [0.0, 1.0, 3.0],
])
x = np.array([1.0, 1.0, 2.0])

print("출력:", W @ x)
print("입력을 하나씩 건드려서 잰 표:")
print(jacobian(lambda v: W @ v, x).round(4))
print("W와 같은가:", np.allclose(jacobian(lambda v: W @ v, x), W))
