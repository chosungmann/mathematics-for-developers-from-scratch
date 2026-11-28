X = np.array([
    [1.0, 1.0, 2.0],
    [0.0, 2.0, 1.0],
    [1.0, 0.0, 0.0],
    [2.0, 1.0, 1.0],
])
targets = np.array([
    [1.0, 5.0],
    [3.0, 4.0],
    [0.0, 0.0],
    [2.0, 6.0],
])

Z = X @ W.T + b
delta_batch = Z - targets

batch_gradient_W = delta_batch.T @ X
batch_gradient_b = delta_batch.sum(axis=0)
batch_gradient_X = delta_batch @ W

print("X", X.shape, " Z", Z.shape, " delta", delta_batch.shape)
print("dL/dW 모양", batch_gradient_W.shape, " (W와 같다)")
print("dL/db 모양", batch_gradient_b.shape, " (b와 같다)")
print("dL/dX 모양", batch_gradient_X.shape, " (X와 같다)")

one_by_one = sum(np.outer(d, row) for d, row in zip(delta_batch, X))
print("한 줄씩 바깥곱을 구해 더한 것과 같은가:", np.allclose(batch_gradient_W, one_by_one))
