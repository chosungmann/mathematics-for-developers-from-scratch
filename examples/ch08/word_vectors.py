# 설명을 위해 손으로 지어낸 벡터다. 진짜 임베딩은 학습으로 얻는다.
words = {
    "고양이": np.array([0.9, 0.8, 0.1]),
    "개": np.array([0.8, 0.9, 0.2]),
    "자동차": np.array([0.1, 0.2, 0.9]),
}

for first, second in [("고양이", "개"), ("고양이", "자동차"), ("개", "자동차")]:
    similarity = cosine_similarity(words[first], words[second])
    print(f"{first} - {second}: {similarity:.2f}")
