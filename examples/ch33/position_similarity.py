def cosine_similarity(first, second):
    return first @ second / (np.linalg.norm(first) * np.linalg.norm(second))


for other in [10, 11, 12, 15, 20, 40]:
    print(f"위치 10과 위치 {other:2d}의 코사인 유사도: {cosine_similarity(encoding[10], encoding[other]):.3f}")

print("위치 30과 위치 31:", round(cosine_similarity(encoding[30], encoding[31]), 3), "(위치 10과 11일 때와 같다)")
