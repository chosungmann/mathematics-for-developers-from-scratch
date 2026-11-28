too_long = np.array([1, 2, 3])

try:
    print(W @ too_long)
except ValueError as problem:
    print("곱할 수 없다:", problem)

print("W의 모양:", W.shape, " 벡터의 모양:", too_long.shape)
