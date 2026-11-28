counts = np.zeros((len(tokens), len(tokens)))  # counts[앞, 뒤]: 앞 토큰 다음에 뒤 토큰이 나온 횟수
for sentence in sentences:
    numbers = encode(sentence)
    for before, after in zip(numbers[:-1], numbers[1:]):
        counts[before, after] += 1

smoothed = counts + 0.01  # 한 번도 못 본 쌍에도 아주 조금 준다
model = smoothed / smoothed.sum(axis=1, keepdims=True)  # 줄마다 합이 1


def ranked(distribution):
    """확률이 큰 순서의 토큰 번호. 확률이 같으면 번호가 작은 것이 먼저다."""
    return np.argsort(-distribution, kind="stable")


def show(distribution, top=4):
    order = ranked(distribution)[:top]
    return ", ".join(f"{tokens[number]} {distribution[number]:.3f}" for number in order)


print("'오늘' 다음에 나온 횟수:", {tokens[number]: int(count) for number, count in enumerate(counts[number_of["오늘"]]) if count > 0})
print("'오늘' 다음의 확률:", show(model[number_of["오늘"]]))
print("'<시작>' 다음의 확률:", show(model[number_of["<시작>"]]))
print("줄의 합:", round(model[number_of["오늘"]].sum(), 6))
