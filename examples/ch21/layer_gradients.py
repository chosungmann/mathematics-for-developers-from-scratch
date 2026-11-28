b = np.array([0.0, 1.0])
target = np.array([1.0, 5.0])


def loss_of(weights, bias, inputs):
    z = weights @ inputs + bias
    return 0.5 * np.sum((z - target) ** 2)


z = W @ x + b
delta = z - target
print("z =", z, " delta = dL/dz =", delta)

gradient_b = delta
gradient_x = W.T @ delta
gradient_W = np.outer(delta, x)

print("dL/db:", gradient_b, " 모양", gradient_b.shape)
print("dL/dx:", gradient_x, " 모양", gradient_x.shape)
print("dL/dW: 모양", gradient_W.shape)
print(gradient_W)
