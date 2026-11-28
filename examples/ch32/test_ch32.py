"""32장: 임베딩과 어텐션에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch32_expected.json").read_text())


def test_embedding_lookup(run_chapter):
    namespace = run_chapter("ch32")
    embed, embeddings = namespace["embed"], namespace["embeddings"]
    assert embed("나는 배를 먹었다").shape == (3, 5)
    assert embed("나는 배를 먹었다").tolist() == embeddings[[0, 1, 4]].tolist()
    # 원-핫 벡터를 곱하는 것과 줄을 꺼내는 것은 같다(9장).
    for number in range(6):
        one_hot = np.zeros(6)
        one_hot[number] = 1
        assert (one_hot @ embeddings).tolist() == embeddings[number].tolist()
    # PyTorch의 embedding도 표에서 줄을 꺼낸다.
    table = np.array(EXPECTED["embedding_table"])
    assert table[[0, 1, 4]].tolist() == EXPECTED["embedding_rows"]
    # 본문: '배를'은 '사과를'과도 '버스를'과도 코사인 유사도가 0.707이고, 그 둘끼리는 0이다.
    cosine = lambda a, b: a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    assert cosine(embeddings[1], embeddings[2]) == pytest.approx(1 / math.sqrt(2))
    assert cosine(embeddings[1], embeddings[3]) == pytest.approx(0.707, abs=5e-4)
    assert cosine(embeddings[2], embeddings[3]) == 0


def test_attention_by_hand(run_chapter):
    namespace = run_chapter("ch32")
    assert namespace["toy_scores"].tolist() == [[1, 0, 1], [0, 1, 1], [1, 1, 2]]
    weights = namespace["toy_weights"]
    # 본문의 손 계산, 첫 줄: 점수 (1, 0, 1) / 1.414 = (0.707, 0, 0.707),
    # e^0.707 = 2.028, e^0 = 1, 합 5.056, 가중치 (0.401, 0.198, 0.401).
    assert math.exp(1 / math.sqrt(2)) == pytest.approx(2.028, abs=5e-4)
    assert 2 * 2.028 + 1 == pytest.approx(5.056)
    assert weights[0] == pytest.approx([2.028 / 5.056, 1 / 5.056, 2.028 / 5.056], abs=5e-4)
    assert np.round(weights[0], 3).tolist() == [0.401, 0.198, 0.401]
    assert weights.sum(axis=1) == pytest.approx([1, 1, 1])
    # 출력의 첫 줄: 0.401 × (1, 0) + 0.198 × (0, 1) + 0.401 × (1, 1) = (0.802, 0.599).
    assert namespace["toy_output"][0] == pytest.approx([0.802, 0.599], abs=5e-4)
    assert 0.401 + 0.401 == pytest.approx(0.802) and 0.198 + 0.401 == pytest.approx(0.599)


def test_attention_matches_pytorch(run_chapter):
    attention = run_chapter("ch32")["attention"]
    generator = np.random.default_rng(32)
    queries, keys, values = generator.normal(size=(5, 8)), generator.normal(size=(5, 8)), generator.normal(size=(5, 3))
    mixed, weights = attention(queries, keys, values)
    assert mixed == pytest.approx(np.array(EXPECTED["plain"]), abs=1e-12)
    assert weights.shape == (5, 5) and mixed.shape == (5, 3)
    mask = np.tril(np.ones((5, 5), dtype=bool))
    mixed, weights = attention(queries, keys, values, mask)
    assert mixed == pytest.approx(np.array(EXPECTED["causal"]), abs=1e-12)
    assert np.all(weights[~mask] == 0)
    assert weights.sum(axis=1) == pytest.approx(np.ones(5))


def test_context_changes_the_ambiguous_word(run_chapter):
    namespace = run_chapter("ch32")
    attend, embed = namespace["attend"], namespace["embed"]
    mixed, weights = attend("나는 배를 먹었다")
    # 본문의 손 계산: '배를'의 쿼리는 3 × (1 + 1) = 6, '먹었다'의 키는 1, 나머지 키는 0.
    # 점수 (0, 0, 6), 소프트맥스 e^6 / (e^6 + 2) = 0.995.
    assert math.exp(6) / (math.exp(6) + 2) == pytest.approx(0.995, abs=5e-4)
    assert weights[1] == pytest.approx([0.0025, 0.0025, 0.995], abs=5e-4)
    updated = embed("나는 배를 먹었다")[1] + mixed[1]
    assert updated[:2] == pytest.approx([1.995, 1.0], abs=5e-4)
    mixed, weights = attend("나는 배를 탔다")
    updated = embed("나는 배를 탔다")[1] + mixed[1]
    assert updated[:2] == pytest.approx([1.0, 1.995], abs=5e-4)
    # 동사가 둘이면 어느 쪽이 가까운지 모르고 반씩 본다.
    mixed, weights = attend("나는 배를 탔다 사과를 먹었다")
    assert weights[1, 2] == pytest.approx(weights[1, 4])
    assert np.round(weights[1], 3).tolist() == [0.001, 0.001, 0.498, 0.001, 0.498]
    # 키가 모두 0인 토큰('나는', 동사들)은 모든 토큰을 고르게 본다.
    assert weights[0] == pytest.approx([0.2] * 5)


def test_scaling_by_the_square_root_of_the_dimension(run_chapter):
    softmax = run_chapter("ch32")["softmax"]
    generator = np.random.default_rng(0)
    for size in (4, 64, 1024):
        queries, keys = generator.normal(size=(2000, size)), generator.normal(size=(2000, size))
        products = np.sum(queries * keys, axis=1)
        # 분산이 차원과 같다(29장의 규칙). 2000개로 잰 표준편차의 상대 오차는 1.6%쯤이라 5%를 허용한다.
        assert np.std(products) == pytest.approx(math.sqrt(size), rel=0.05)
        assert np.std(products / math.sqrt(size)) == pytest.approx(1, rel=0.05)
        raw = softmax(queries[:8] @ keys[:8].T).max(axis=1).mean()
        scaled = softmax(queries[:8] @ keys[:8].T / math.sqrt(size)).max(axis=1).mean()
        assert scaled < raw
    assert raw > 0.9 and scaled < 0.5


def test_attention_ignores_order(run_chapter):
    attend = run_chapter("ch32")["attend"]
    first, first_weights = attend("나는 배를 먹었다")
    second, second_weights = attend("먹었다 배를 나는")
    assert second == pytest.approx(first[::-1])
    assert second_weights == pytest.approx(first_weights[::-1, ::-1])


def test_interactive_figure_formulas(run_chapter):
    # ch32_attention은 같은 임베딩과 세 변환으로 계산한다. 브라우저에서 대조할 값.
    namespace = run_chapter("ch32")
    attend, embed = namespace["attend"], namespace["embed"]
    sentence = "나는 배를 탔다 사과를 먹었다"
    mixed, weights = attend(sentence)
    assert np.round(weights[3], 3).tolist() == [0.023, 0.023, 0.465, 0.023, 0.465]
    updated = embed(sentence) + mixed
    assert np.round(updated[3, :2], 3).tolist() == [1.465, 0.465]
    mask = np.tril(np.ones((5, 5), dtype=bool))
    mixed, weights = attend(sentence, mask)
    # 미래를 가리면 '배를'은 뒤에 오는 동사를 하나도 못 보고, '사과를'은 앞의 '탔다'만 본다.
    assert np.round(weights[1], 3).tolist() == [0.5, 0.5, 0, 0, 0]
    assert np.round(weights[3], 3).tolist() == [0.043, 0.043, 0.87, 0.043, 0]


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch32")
    softmax, attention = namespace["softmax"], namespace["attention"]
    # 1. 토큰 10개, 임베딩 16차원: (10, 16) → 점수 (10, 10) → 출력 (10, 16).
    vectors = np.random.default_rng(1).normal(size=(10, 16))
    mixed, weights = attention(vectors, vectors, vectors)
    assert (weights.shape, mixed.shape) == ((10, 10), (10, 16))
    # 2. 점수가 모두 같으면 가중치는 1/3씩, 출력은 값의 평균.
    values = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
    assert softmax(np.zeros((1, 3)))[0] == pytest.approx([1 / 3] * 3)
    assert (softmax(np.zeros((1, 3))) @ values)[0] == pytest.approx([3, 4])
    # 3. 점수 (2, 0)과 (20, 0)의 소프트맥스.
    assert softmax(np.array([[2.0, 0.0]]))[0, 0] == pytest.approx(0.881, abs=5e-4)
    assert softmax(np.array([[20.0, 0.0]]))[0, 0] == pytest.approx(1, abs=1e-8)
    # 4. 토큰이 1,000개면 가중치는 백만 칸, 2,000개면 사백만 칸.
    assert 1000**2 == 1_000_000 and 2000**2 == 4 * 1000**2
    # 5. 인과 마스크의 첫 줄은 자기 자신만 본다.
    mask = np.tril(np.ones((4, 4), dtype=bool))
    assert attention(vectors[:4], vectors[:4], vectors[:4], mask)[1][0].tolist() == [1, 0, 0, 0]
