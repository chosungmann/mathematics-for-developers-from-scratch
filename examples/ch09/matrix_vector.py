x = np.array([1, 2])

result = []
for row in W:
    result.append(row @ x)
    print("행", row, "· x =", row @ x)

print("W @ x      :", W @ x)
print("결과의 모양:", (W @ x).shape)
