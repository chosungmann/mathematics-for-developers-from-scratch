inputs, weight, bias, target = 2.0, 0.5, 0.0, 1.0

# 앞으로 계산한다.
z = weight * inputs + bias
a = sigmoid(z)
loss = (a - target) ** 2
print(f"z = {z:.4f}, a = {a:.4f}, 손실 = {loss:.4f}")

# 단계마다의 기울기를 구한다.
loss_by_a = 2 * (a - target)
a_by_z = a * (1 - a)
z_by_weight = inputs
print(f"dL/da = {loss_by_a:.4f}, da/dz = {a_by_z:.4f}, dz/dw = {z_by_weight:.4f}")

# 곱한다.
loss_by_weight = loss_by_a * a_by_z * z_by_weight
print(f"셋을 곱한 dL/dw = {loss_by_weight:.4f}")


def loss_for(changed_weight):
    return (sigmoid(changed_weight * inputs + bias) - target) ** 2


print(f"직접 잰 dL/dw   = {slope_at(loss_for, weight):.4f}")
