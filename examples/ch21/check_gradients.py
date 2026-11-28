h = 1e-6

measured_W = np.zeros_like(W)
for i in range(W.shape[0]):
    for j in range(W.shape[1]):
        up, down = W.copy(), W.copy()
        up[i, j] += h
        down[i, j] -= h
        measured_W[i, j] = (loss_of(up, b, x) - loss_of(down, b, x)) / (2 * h)

measured_x = np.zeros_like(x)
for j in range(x.size):
    up, down = x.copy(), x.copy()
    up[j] += h
    down[j] -= h
    measured_x[j] = (loss_of(W, b, up) - loss_of(W, b, down)) / (2 * h)

print("하나씩 건드려서 잰 dL/dW:")
print(measured_W.round(4))
print("하나씩 건드려서 잰 dL/dx:", measured_x.round(4))
print("식과 같은가:", np.allclose(measured_W, gradient_W), np.allclose(measured_x, gradient_x))
