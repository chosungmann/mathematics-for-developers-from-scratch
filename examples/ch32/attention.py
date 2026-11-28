def attention(queries, keys, values, mask=None):
    """쿼리가 키와 맞는 정도로 값을 섞는다. 가중치도 함께 돌려준다."""
    scores = queries @ keys.T / np.sqrt(keys.shape[-1])
    if mask is not None:
        scores = np.where(mask, scores, -np.inf)  # 가린 자리는 점수를 -무한대로
    weights = softmax(scores)
    return weights @ values, weights


# 손으로 지은 세 변환. 쿼리: 명사가 "나를 설명할 동사"를 찾는다. 키: 동사가 손을 든다.
# 값: 먹기는 과일 쪽으로, 타기는 탈것 쪽으로 민다.
to_query = 3.0 * np.array([[1.0, 1.0, 0.0, 0.0, 0.0]])  # 모양 (1, 5)
to_key = np.array([[0.0, 0.0, 1.0, 1.0, 0.0]])  # 모양 (1, 5)
to_value = np.zeros((5, 5))
to_value[0, 2] = 1.0  # 먹기 → 과일
to_value[1, 3] = 1.0  # 타기 → 탈것


def attend(sentence, mask=None):
    vectors = embed(sentence)
    return attention(vectors @ to_query.T, vectors @ to_key.T, vectors @ to_value.T, mask)


for sentence in ["나는 배를 먹었다", "나는 배를 탔다"]:
    mixed, weights = attend(sentence)
    updated = embed(sentence)[1] + mixed[1]  # 원래 벡터에 문맥에서 온 것을 더한다
    print(sentence)
    print("  '배를'이 각 토큰을 보는 정도:", np.round(weights[1], 3))
    print("  고쳐진 '배를': 과일", round(updated[0], 3), "/ 탈것", round(updated[1], 3))
