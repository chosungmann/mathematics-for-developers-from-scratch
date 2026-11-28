first_layer = np.array([[2, 0], [1, 1], [0, 3]])
second_layer = np.array([[1, -1, 0], [0, 2, 1]])

inputs = np.array([1, 2])
through_both = second_layer @ (first_layer @ inputs)

combined = second_layer @ first_layer
print("두 층을 차례로:", through_both)
print("합친 행렬:")
print(combined)
print("합친 행렬 하나로:", combined @ inputs)
