first_column = W[:, 0]
second_column = W[:, 1]

combination = x[0] * first_column + x[1] * second_column

print("첫째 열:", first_column, " 둘째 열:", second_column)
print("1 × 첫째 열 + 2 × 둘째 열:", combination)
print("W @ x와 같은가:", np.array_equal(combination, W @ x))
