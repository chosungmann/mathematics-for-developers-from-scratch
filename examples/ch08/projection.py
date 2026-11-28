vector = np.array([1.0, 3.0])
direction = np.array([4.0, 4.0])

unit = direction / np.linalg.norm(direction)
shadow_length = vector @ unit
shadow = shadow_length * unit

print("방향만 남긴 벡터:", unit)
print("그림자의 길이:", shadow_length)
print("그림자:", shadow)
print("나머지:", vector - shadow)
print("그림자와 나머지의 내적:", round(shadow @ (vector - shadow), 10))
