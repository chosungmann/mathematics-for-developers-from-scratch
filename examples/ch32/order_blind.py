first, _ = attend("나는 배를 먹었다")
second, _ = attend("먹었다 배를 나는")  # 같은 토큰, 순서만 거꾸로

print("'배를'의 출력 (원래 순서):", np.round(first[1], 3))
print("'배를'의 출력 (거꾸로)   :", np.round(second[1], 3))
print("거꾸로 한 문장의 출력은 원래 출력을 거꾸로 한 것과 같은가:", np.allclose(second, first[::-1]))
