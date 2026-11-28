def velocities(gradients, beta=0.9):
    velocity = 0.0
    result = []
    for g in gradients:
        velocity = beta * velocity + g
        result.append(round(velocity, 3))
    return result


print("늘 같은 쪽을 가리킬 때:", velocities([1, 1, 1, 1, 1, 1]))
print("번갈아 반대를 가리킬 때:", velocities([1, -1, 1, -1, 1, -1]))
print("같은 쪽으로 오래 가면:", velocities([1] * 100)[-1])
