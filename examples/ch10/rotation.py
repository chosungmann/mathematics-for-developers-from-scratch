def rotation(degrees):
    angle = np.radians(degrees)
    return np.array([
        [np.cos(angle), -np.sin(angle)],
        [np.sin(angle), np.cos(angle)],
    ])


turned = rotation(30) @ np.array([2.0, 1.0])
print("30도 돌린 (2, 1):", turned.round(3))
print("돌리기 전의 길이:", np.linalg.norm([2.0, 1.0]).round(3))
print("돌린 뒤의 길이  :", np.linalg.norm(turned).round(3))
print("직각 회전 행렬:")
print(rotation(90).round(3))
