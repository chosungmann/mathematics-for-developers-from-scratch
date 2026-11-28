import numpy as np


def gradient(function, x, y):
    return np.array([partial_x(function, x, y), partial_y(function, x, y)])


point = (1.0, 1.0)
grad = gradient(f, *point)
print("그래디언트:", grad.round(4))
print("그래디언트의 길이:", np.linalg.norm(grad).round(4))

for degrees in [0, 45, 63.43, 90, 153.43, 180]:
    angle = np.radians(degrees)
    direction = np.array([np.cos(angle), np.sin(angle)])
    rate = grad @ direction
    print(f"{degrees:6.2f}도 방향으로 갈 때의 기울기: {rate:6.3f}")
