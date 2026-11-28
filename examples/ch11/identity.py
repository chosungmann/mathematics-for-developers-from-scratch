identity = np.eye(2)
print("단위행렬:")
print(identity)
print("곱해도 그대로인가:", np.array_equal(shear @ identity, shear))

# 오른쪽으로 기울인 것을 되돌리려면 왼쪽으로 같은 만큼 기울인다.
undo = np.array([[1, -1], [0, 1]])
print("기울였다가 되돌리면:")
print(undo @ shear)
