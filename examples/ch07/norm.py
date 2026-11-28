a = np.array([3.0, 4.0])

by_hand = np.sqrt(np.sum(a**2))
print("제곱해서 더하고 제곱근:", by_hand)
print("np.linalg.norm        :", np.linalg.norm(a))

unit = a / np.linalg.norm(a)
print("방향만 남긴 벡터:", unit)
print("그 길이:", np.linalg.norm(unit))

b = np.array([6.0, 8.0])
print("a와 b 사이의 거리:", np.linalg.norm(b - a))
