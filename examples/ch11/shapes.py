first = np.ones((2, 3))
second = np.ones((3, 4))

print("(2, 3) @ (3, 4) ->", (first @ second).shape)

try:
    second @ first
except ValueError:
    print("(3, 4) @ (2, 3) -> 곱할 수 없다. 안쪽의 4와 2가 다르다.")
