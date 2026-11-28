def perplexity(sentence, probabilities):
    """정답 토큰에 준 확률의 -log를 평균 내고, e의 지수로 올린다."""
    numbers = encode(sentence)
    chances = [probabilities[before, after] for before, after in zip(numbers[:-1], numbers[1:])]
    return np.exp(-np.mean(np.log(chances)))


uniform = np.full((len(tokens), len(tokens)), 1 / len(tokens))  # 아무것도 모르는 모델

for sentence in ["나는 오늘 수학을 공부했다", "너는 어제 커피를 마셨다", "공부했다 수학을 오늘 나는"]:
    print(f"{perplexity(sentence, model):7.2f} (고른 모델 {perplexity(sentence, uniform):.2f})  {sentence}")

chances = np.array([0.5, 0.25, 0.125])
print("손 계산: 확률 0.5, 0.25, 0.125 →", np.exp(-np.mean(np.log(chances))))
