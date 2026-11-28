def cross_entropy(probabilities, answers):
    """범주형 분포의 음의 로그 가능도: 정답 칸의 확률에 -log를 씌워 평균 낸다."""
    picked = probabilities[np.arange(len(answers)), answers]
    return -np.mean(np.log(picked))


probabilities = np.array([
    [0.7, 0.2, 0.1],
    [0.1, 0.8, 0.1],
    [0.3, 0.3, 0.4],
])
answers = np.array([0, 1, 0])  # 정답 클래스의 번호

picked = probabilities[np.arange(3), answers]
print("정답 칸의 확률:", picked)
print("-log를 씌우면 :", np.round(-np.log(picked), 4))
print("교차 엔트로피 :", round(cross_entropy(probabilities, answers), 4))
print("세 확률을 곱한 가능도:", round(np.prod(picked), 4), "/ 그 -log를 3으로 나누면:", round(-np.log(np.prod(picked)) / 3, 4))
