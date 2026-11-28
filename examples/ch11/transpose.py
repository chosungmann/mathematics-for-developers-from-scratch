table = np.array([
    [1, 2, 3],
    [4, 5, 6],
])

print("원래 모양:", table.shape)
print("전치:")
print(table.T)
print("전치의 모양:", table.T.shape)

column = np.array([[2], [1]])
other = np.array([[1], [3]])
print("세로 벡터의 모양:", column.shape)
print("눕혀서 곱하면:", column.T @ other)
