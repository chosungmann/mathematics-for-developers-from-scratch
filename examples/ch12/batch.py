X = np.array([
    [2.0, 2.0],
    [1.0, 1.0],
    [4.0, 0.0],
    [0.0, 0.0],
])

one_by_one = np.array([W @ row + b for row in X])
all_at_once = X @ W.T + b

print("X의 모양:", X.shape, " W.T의 모양:", W.T.shape)
print("결과의 모양:", all_at_once.shape)
print(all_at_once)
print("하나씩 한 것과 같은가:", np.array_equal(one_by_one, all_at_once))
