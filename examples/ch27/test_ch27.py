"""27장: 정보 이론에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch27_expected.json").read_text())
LOG_TWO = math.log(2)
# 움직이는 그림 ch27_temperature를 브라우저에서 확인할 때 대조할 값.
TEMPERATURE_START, TEMPERATURE_ENTROPY = [0.563, 0.207, 0.126, 0.076, 0.028], 1.741


def test_information(run_chapter):
    information = run_chapter("ch27")["information"]
    assert [information(chance) for chance in (1, 1 / 2, 1 / 4, 1 / 8)] == [0, 1, 2, 3]
    assert information(1 / 1024) == 10
    # 독립인 일의 정보량은 더해진다.
    assert information(1 / 2 * 1 / 4) == information(1 / 2) + information(1 / 4)
    # 본문: 확률 0.9는 0.152비트, 0.1은 3.322비트, 0.01은 6.644비트.
    assert information(0.9) == pytest.approx(0.152, abs=5e-4)
    assert information(0.1) == pytest.approx(3.322, abs=5e-4)
    assert information(0.01) == pytest.approx(6.644, abs=5e-4)


def test_entropy(run_chapter):
    namespace = run_chapter("ch27")
    entropy = namespace["entropy"]
    assert entropy(np.array([0.5, 0.5])) == 1
    # 본문의 손 계산: 0.9 × 0.152 + 0.1 × 3.322 = 0.137 + 0.332 = 0.469.
    assert 0.9 * 0.152 + 0.1 * 3.322 == pytest.approx(0.469, abs=5e-4)
    assert entropy(np.array([0.9, 0.1])) == pytest.approx(0.469, abs=5e-4)
    assert entropy(np.array([1.0, 0.0])) == 0
    for count in (2, 4, 6, 10):
        assert entropy(np.full(count, 1 / count)) == pytest.approx(math.log2(count))
    letters = namespace["letters"]
    assert entropy(letters) == 1.75
    assert np.sum(letters * namespace["code_lengths"]) == 1.75
    assert entropy(letters, np.log) == pytest.approx(EXPECTED["entropy_nats"], abs=1e-12)
    # 비트와 내트는 log 2 배 차이다.
    assert entropy(letters, np.log) == pytest.approx(1.75 * LOG_TWO)
    assert round(1.75 * LOG_TWO, 3) == 1.213
    # 고른 분포가 엔트로피를 가장 크게 한다.
    generator = np.random.default_rng(27)
    for weights in generator.uniform(0.01, 1, size=(200, 4)):
        assert entropy(weights / np.sum(weights)) <= 2 + 1e-12
    assert namespace["chances"][np.argmax(namespace["values"])] == 0.5


def test_cross_entropy_and_divergence(run_chapter):
    namespace = run_chapter("ch27")
    cross_entropy, divergence, entropy = namespace["cross_entropy"], namespace["divergence"], namespace["entropy"]
    letters, uniform, skewed = namespace["letters"], namespace["uniform"], namespace["skewed"]
    assert cross_entropy(letters, letters) == entropy(letters)
    assert cross_entropy(letters, uniform) == 2
    assert divergence(letters, uniform) == 0.25
    assert round(cross_entropy(letters, skewed), 4) == 1.9183
    assert divergence(letters, skewed) * LOG_TWO == pytest.approx(EXPECTED["kl_letters_from_skewed_nats"], abs=1e-12)
    assert divergence(skewed, letters) * LOG_TWO == pytest.approx(EXPECTED["kl_skewed_from_letters_nats"], abs=1e-12)
    assert round(divergence(letters, skewed), 4) == 0.1683
    assert round(divergence(skewed, letters), 4) == 0.1432
    # KL 발산의 다른 식 sum p log(p / q) 와 같고, 음수가 되지 않는다.
    generator = np.random.default_rng(27)
    for first, second in generator.uniform(0.01, 1, size=(200, 2, 4)):
        first, second = first / np.sum(first), second / np.sum(second)
        direct = np.sum(first * np.log2(first / second))
        assert divergence(first, second) == pytest.approx(direct, abs=1e-12)
        assert direct >= 0


def test_one_hot_target_gives_the_loss_of_chapter_26(run_chapter):
    namespace = run_chapter("ch27")
    cross_entropy, divergence, entropy = namespace["cross_entropy"], namespace["divergence"], namespace["entropy"]
    answer, prediction = namespace["answer"], namespace["prediction"]
    assert entropy(answer, np.log) == 0
    assert cross_entropy(answer, prediction, np.log) == pytest.approx(-math.log(0.7))
    assert divergence(answer, prediction, np.log) == pytest.approx(-math.log(0.7))
    assert -math.log(0.7) == pytest.approx(0.3567, abs=5e-5)


def test_temperature(run_chapter):
    namespace = run_chapter("ch27")
    softmax, entropy, scores = namespace["softmax"], namespace["entropy"], namespace["scores"]
    assert softmax(scores, 2.0) == pytest.approx(EXPECTED["softmax_temperature_2"], abs=1e-12)
    spreads = [entropy(softmax(scores, temperature)) for temperature in (0.1, 0.5, 1.0, 2.0, 10.0)]
    assert spreads == sorted(spreads)
    assert spreads[0] < 0.01 and spreads[-1] == pytest.approx(2, abs=0.01)
    assert np.round(softmax(scores), 3).tolist() == [0.579, 0.213, 0.129, 0.078]
    assert round(2 ** entropy(softmax(scores)), 2) == 3.03


def test_gradient_descent_matches_the_target(run_chapter):
    namespace = run_chapter("ch27")
    softmax, target = namespace["softmax"], namespace["target"]
    assert softmax(namespace["logits"]) == pytest.approx(target, abs=1e-6)
    # 그래디언트가 belief - target 이라는 것을 PyTorch의 값과 수치 미분으로 확인한다.
    start = np.zeros(4)
    assert softmax(start) - target == pytest.approx(EXPECTED["gradient_with_soft_target"], abs=1e-12)
    loss = lambda logits: namespace["cross_entropy"](target, softmax(logits), np.log)
    assert loss(start) == pytest.approx(EXPECTED["cross_entropy_with_soft_target"], abs=1e-12)
    point = np.array([0.3, -0.2, 0.5, 0.1])
    for index in range(4):
        nudge = np.zeros(4)
        nudge[index] = 1e-6
        slope = (loss(point + nudge) - loss(point - nudge)) / 2e-6
        assert slope == pytest.approx((softmax(point) - target)[index], abs=1e-8)
    # 본문: 처음의 KL 발산은 0.25비트 = 0.17329내트.
    assert 0.25 * LOG_TWO == pytest.approx(0.17329, abs=5e-6)


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch27")
    cross_entropy, divergence, entropy = namespace["cross_entropy"], namespace["divergence"], namespace["entropy"]
    # ch27_distributions의 처음 값: p는 무게 (4, 2, 1, 1), q는 고르게.
    truth = np.array([4, 2, 1, 1]) / 8
    belief = np.full(4, 0.25)
    assert (entropy(truth), cross_entropy(truth, belief), divergence(truth, belief)) == (1.75, 2, 0.25)
    assert divergence(belief, truth) == 0.25
    # "p를 한 칸에 몰기" 버튼: p = (1, 0, 0, 0), q가 고르면 교차 엔트로피 2비트.
    assert cross_entropy(np.array([1.0, 0, 0, 0]), belief) == 2
    # ch27_temperature: 점수 (2, 1, 0.5, 0, -1), T = 1.
    softmax = namespace["softmax"]
    distribution = softmax(np.array([2.0, 1.0, 0.5, 0.0, -1.0]))
    assert np.round(distribution, 3).tolist() == TEMPERATURE_START
    assert round(entropy(distribution), 3) == TEMPERATURE_ENTROPY


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch27")
    cross_entropy, divergence, entropy = namespace["cross_entropy"], namespace["divergence"], namespace["entropy"]
    # 1. 카드 52장 중 한 장: log2(52) = 5.70비트. 스페이드라는 것만: 2비트.
    assert math.log2(52) == pytest.approx(5.70, abs=5e-3)
    assert namespace["information"](1 / 4) == 2
    # 2. (0.5, 0.5, 0, 0)의 엔트로피 1비트, (0.25, 0.25, 0.25, 0.25)는 2비트.
    assert entropy(np.array([0.5, 0.5, 0, 0])) == 1
    assert entropy(np.full(4, 0.25)) == 2
    # 3. p = (0.5, 0.5), q = (0.25, 0.75): H(p, q) = 1.2075, KL = 0.2075.
    truth, belief = np.array([0.5, 0.5]), np.array([0.25, 0.75])
    assert cross_entropy(truth, belief) == pytest.approx(1.2075, abs=5e-5)
    assert divergence(truth, belief) == pytest.approx(0.2075, abs=5e-5)
    assert 0.5 * 2 + 0.5 * math.log2(4 / 3) == pytest.approx(1.2075, abs=5e-5)
    # 4. 손실 0.693내트는 1비트, 2.303내트는 3.32비트.
    assert 0.693 / LOG_TWO == pytest.approx(1, abs=5e-4)
    assert 2.303 / LOG_TWO == pytest.approx(3.32, abs=5e-3)
    # 5. 엔트로피가 log 4 = 1.386내트이면 고른 분포이고 실질적인 선택지는 4개.
    assert math.exp(math.log(4)) == pytest.approx(4)
