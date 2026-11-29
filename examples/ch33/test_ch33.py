"""33장: 트랜스포머 블록에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

# 움직이는 그림 ch33_positions를 브라우저에서 확인할 때 대조할 값: 위치 3과 50의 코사인 유사도.
FIGURE_SIMILARITY = 0.287
EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch33_expected.json").read_text())


def test_positional_encoding(run_chapter):
    positional_encoding = run_chapter("ch33")["positional_encoding"]
    encoding = positional_encoding(50, 16)
    assert encoding.shape == (50, 16)
    # 논문의 식: 짝수 칸 2i는 sin(pos / 10000^(2i/d)), 홀수 칸 2i+1은 cos(같은 각).
    for position in (0, 1, 7, 49):
        for pair in range(8):
            angle = position / 10000 ** (2 * pair / 16)
            assert encoding[position, 2 * pair] == pytest.approx(math.sin(angle))
            assert encoding[position, 2 * pair + 1] == pytest.approx(math.cos(angle))
    # 본문의 손 계산: 위치 1의 첫 두 칸은 sin 1 = 0.841, cos 1 = 0.540. 위치 0은 (0, 1, 0, 1, ...).
    assert encoding[0].tolist() == [0, 1] * 8
    assert encoding[1, :2] == pytest.approx([0.841, 0.540], abs=5e-4)
    # 셋째 칸의 각: 1 / 10000^(2/16) = 0.3162, sin 0.3162 = 0.311.
    assert 1 / 10000 ** (2 / 16) == pytest.approx(0.3162, abs=5e-5)
    assert encoding[1, 2] == pytest.approx(0.311, abs=5e-4)
    # 파장: 첫 쌍은 2π, 마지막 쌍은 2π × 10000^(14/16).
    assert 2 * math.pi == pytest.approx(6.28, abs=5e-3)
    assert round(2 * math.pi * 10000 ** (14 / 16)) == 19869
    # 모든 위치의 벡터는 길이가 같다: sin² + cos² = 1이 여덟 쌍.
    assert np.linalg.norm(encoding, axis=1) == pytest.approx(np.full(50, math.sqrt(8)))


def test_nearby_positions_are_similar(run_chapter):
    namespace = run_chapter("ch33")
    similarity, encoding = namespace["cosine_similarity"], namespace["encoding"]
    values = [similarity(encoding[10], encoding[other]) for other in (10, 11, 12, 15, 20, 40)]
    assert [round(float(value), 3) for value in values] == [1.0, 0.936, 0.796, 0.767, 0.456, 0.337]
    # 유사도는 두 위치의 차이에만 달려 있다.
    for offset in (1, 2, 5, 10):
        assert similarity(encoding[10], encoding[10 + offset]) == pytest.approx(similarity(encoding[30], encoding[30 + offset]))


def test_position_breaks_the_symmetry(run_chapter):
    namespace = run_chapter("ch33")
    assert np.allclose(namespace["plain"][0], namespace["plain_backward"][-1])
    assert not np.allclose(namespace["with_position"][0], namespace["with_position_backward"][-1])


def test_residual_connections_keep_the_signal(run_chapter):
    sizes = run_chapter("ch33")["sizes"]
    forward, backward = sizes(False)
    assert forward < 1e-20 and backward < 1e-20
    forward, backward = sizes(True)
    assert 0.5 < forward < 2 and 0.5 < backward < 2
    assert (float(f"{forward:.3g}"), float(f"{backward:.3g}")) == (1.38, 1.06)
    # 본문: 가중치가 크면 잔차 연결이 있어도 불어난다. 그래서 층 정규화가 함께 쓰인다.
    assert sizes(True, deviation=0.1)[0] > 1000


def test_block_matches_pytorch(run_chapter):
    namespace = run_chapter("ch33")
    block = namespace["block"]
    weights = {name: np.array(value) for name, value in EXPECTED["weights"].items()}
    tokens = np.array(EXPECTED["tokens"])
    assert block(tokens, weights, EXPECTED["heads"]) == pytest.approx(np.array(EXPECTED["plain"]), abs=1e-10)
    mask = np.tril(np.ones((5, 5), dtype=bool))
    assert block(tokens, weights, EXPECTED["heads"], mask) == pytest.approx(np.array(EXPECTED["causal"]), abs=1e-10)
    # 가중치의 수: 본문의 768개에 층 정규화 두 개의 16개를 더하면 PyTorch의 수와 같다.
    assert sum(weight.size for weight in weights.values()) == 768
    assert EXPECTED["layer_norm_parameters"] == 16
    assert EXPECTED["parameter_count"] == 768 + 16
    assert EXPECTED["has_norm_first_option"]


def test_parameter_count_by_hand(run_chapter):
    namespace = run_chapter("ch33")
    # 본문의 손 계산: 어텐션 4 × 8 × 8 = 256, 피드포워드 8 × 32 × 2 = 512, 합 768.
    assert 4 * 8 * 8 == 256 and 2 * 8 * 32 == 512 and 256 + 512 == 768
    assert sum(weight.size for weight in namespace["block_weights"].values()) == 768
    # 논문의 크기(d = 512, 넓힌 폭 2048)라면 블록 하나에 4 × 512² + 2 × 512 × 2048 = 3,145,728개.
    assert 4 * 512**2 + 2 * 512 * 2048 == 3_145_728
    # 연습 문제 3: d = 768이면 12d² = 7,077,888.
    assert 12 * 768**2 == 7_077_888
    assert round(12 * 7_077_888 / 1e6) == 85


def test_stack(run_chapter):
    namespace = run_chapter("ch33")
    assert namespace["values"].shape == (6, 16)
    assert namespace["scores"].shape == (6, 50)
    assert namespace["chances"].sum(axis=1) == pytest.approx(np.ones(6))
    # 미래를 가렸으므로, 뒤의 토큰을 바꿔도 앞 토큰의 출력은 그대로다.
    block, positional_encoding, embeddings = namespace["block"], namespace["positional_encoding"], namespace["embeddings"]

    def run(numbers):
        values = embeddings[numbers] + positional_encoding(6, 16)
        for weights in namespace["layers"]:
            values = block(values, weights, heads=4, mask=namespace["mask"])
        return values

    first = run(np.array([3, 17, 42, 8, 8, 25]))
    second = run(np.array([3, 17, 42, 8, 1, 30]))
    assert first[:4] == pytest.approx(second[:4])
    assert not np.allclose(first[4:], second[4:])
    # 같은 단어(번호 8)이 넷째와 다섯째 자리에 있어도 위치가 달라 출력이 다르다.
    assert not np.allclose(first[3], first[4])


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch33")
    encoding = namespace["positional_encoding"](61, 16)
    similarity = namespace["cosine_similarity"]
    # ch33_positions의 처음 값(위치 10과 12)과 대조할 값.
    assert np.round(encoding[10, :4], 3).tolist() == [-0.544, -0.839, -0.021, -1.0]
    assert round(float(similarity(encoding[10], encoding[12])), 3) == 0.796
    assert round(float(similarity(encoding[3], encoding[50])), 3) == FIGURE_SIMILARITY


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch33")
    encoding = namespace["positional_encoding"](10, 4)
    # 1. d = 4일 때 위치 1: (sin 1, cos 1, sin 0.01, cos 0.01).
    assert encoding[1] == pytest.approx([0.841, 0.540, 0.010, 1.000], abs=5e-4)
    # 2. 헤드가 4개이고 d = 16이면 헤드 하나는 4차원.
    assert 16 // 4 == 4
    # 4. 잔차 연결 f(x) = x + g(x)에서 g의 기울기가 0.01이어도 전체의 기울기는 1.01.
    assert 1 + 0.01 == pytest.approx(1.01)
    assert 1.01**20 == pytest.approx(1.22, abs=5e-3)
    assert 0.01**20 == pytest.approx(1e-40)
