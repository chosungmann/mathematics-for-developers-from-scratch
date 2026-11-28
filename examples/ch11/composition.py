point = np.array([2, 1])

one_by_one = shear @ (turn @ point)
all_at_once = (shear @ turn) @ point

print("돌린 다음 기울이기:", one_by_one)
print("곱해 둔 행렬 하나로:", all_at_once)
print("순서를 바꾸면:", turn @ (shear @ point))
