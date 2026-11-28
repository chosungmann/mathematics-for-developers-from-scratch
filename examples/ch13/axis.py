table = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print("전부 더하기:", table.sum())
print("0번 축을 따라 더하기:", table.sum(axis=0), " 모양", table.sum(axis=0).shape)
print("1번 축을 따라 더하기:", table.sum(axis=1), " 모양", table.sum(axis=1).shape)
print("열마다 평균:", table.mean(axis=0))
print("축을 남겨 두면:", table.sum(axis=1, keepdims=True).shape)
