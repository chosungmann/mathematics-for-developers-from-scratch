def angle_between(first, second):
    """각 화살표가 가로축과 이루는 각도를 구해서 뺀다."""
    return np.arctan2(second[1], second[0]) - np.arctan2(first[1], first[0])


angle = angle_between(a, b)
by_lengths = np.linalg.norm(a) * np.linalg.norm(b) * np.cos(angle)

print("사이 각도:", np.degrees(angle), "도")
print("짝지어 곱해서 더하기:", a @ b)
print("길이 × 길이 × cos   :", by_lengths)
print("자기 자신과의 내적:", a @ a, "= 길이의 제곱", np.linalg.norm(a) ** 2)
