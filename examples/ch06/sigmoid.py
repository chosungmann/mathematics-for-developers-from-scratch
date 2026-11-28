import math


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


for x in [-6, -2, 0, 2, 6]:
    print(f"sigmoid({x:2d}) = {sigmoid(x):.4f}")
