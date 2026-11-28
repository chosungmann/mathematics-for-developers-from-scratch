scores = np.zeros((4, 3))
bias = np.array([10, 20, 30])

print("(4, 3) + (3,):")
print(scores + bias)

column = np.array([[1], [2], [3]])
row = np.array([1, 2, 3, 4])
print("(3, 1) * (4,):")
print(column * row)

try:
    scores + np.array([1, 2, 3, 4])
except ValueError:
    print("(4, 3) + (4,): 더할 수 없다. 맨 뒤의 3과 4가 다르다.")
