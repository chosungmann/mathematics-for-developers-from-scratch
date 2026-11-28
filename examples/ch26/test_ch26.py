"""26장: 최대가능도 추정에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

# 움직이는 그림 ch26_fit을 브라우저에서 확인할 때 대조할 값.
FIT_START, FIT_BEST, FIT_BEST_SCORE = -25.92, (4.75, 1.03), -11.58
EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch26_expected.json").read_text())


def test_coin_likelihood(run_chapter):
    namespace = run_chapter("ch26")
    likelihood = namespace["likelihood"]
    # 본문의 손 계산: 0.5^10 = 1/1024, 0.7^7 × 0.3^3 = 0.0823543 × 0.027.
    assert likelihood(0.5) == pytest.approx(1 / 1024)
    assert 0.7**7 == pytest.approx(0.0823543)
    assert likelihood(0.7) == pytest.approx(0.0823543 * 0.027)
    assert round(likelihood(0.5), 6) == 0.000977
    assert round(likelihood(0.7), 6) == 0.002224
    assert likelihood(0.7) / likelihood(0.5) == pytest.approx(2.28, abs=0.005)
    # 가능도는 p에 대해 더해도(적분해도) 1이 아니다: 정확한 값은 7! 3! / 11! = 1/1320.
    chances = namespace["chances"]
    assert np.sum(namespace["values"]) * (chances[1] - chances[0]) == pytest.approx(1 / 1320, rel=1e-4)
    assert namespace["best"] == pytest.approx(0.7)


def test_log_likelihood(run_chapter):
    namespace = run_chapter("ch26")
    log_likelihood = namespace["log_likelihood"]
    assert namespace["product"] == 0.0
    assert log_likelihood(0.7, 7000, 3000) == pytest.approx(7000 * math.log(0.7) + 3000 * math.log(0.3))
    assert round(log_likelihood(0.7, 7000, 3000), 2) == -6108.64
    assert namespace["candidates"][np.argmax(namespace["candidate_scores"])] == pytest.approx(0.7)
    # 본문의 손 계산: 열 번일 때 로그 가능도와 그 기울기.
    assert log_likelihood(0.7, 7, 3) == pytest.approx(math.log(namespace["likelihood"](0.7)))
    assert round(log_likelihood(0.7, 7, 3), 3) == -6.109
    assert round(log_likelihood(0.5, 7, 3), 3) == -6.931
    step = 1e-6
    slope = (log_likelihood(0.7 + step, 7, 3) - log_likelihood(0.7 - step, 7, 3)) / (2 * step)
    # 가운데 차분의 오차는 step^2 크기라서 1e-6이면 넉넉하다.
    assert slope == pytest.approx(0, abs=1e-6)
    slope = (log_likelihood(0.5 + step, 7, 3) - log_likelihood(0.5 - step, 7, 3)) / (2 * step)
    assert slope == pytest.approx(7 / 0.5 - 3 / 0.5, abs=1e-6)


def test_binary_cross_entropy(run_chapter):
    namespace = run_chapter("ch26")
    binary_cross_entropy, labels = namespace["binary_cross_entropy"], namespace["labels"]
    assert binary_cross_entropy(labels, namespace["confident"]) == pytest.approx(EXPECTED["binary_cross_entropy"], abs=1e-12)
    assert binary_cross_entropy(labels, namespace["unsure"]) == pytest.approx(math.log(2))
    assert round(binary_cross_entropy(labels, namespace["wrong"]), 4) == 2.0253
    # 베르누이 가능도의 -log를 데이터 수로 나눈 것과 같다.
    confident = namespace["confident"]
    product = np.prod(np.where(labels == 1, confident, 1 - confident))
    assert -math.log(product) / 5 == pytest.approx(binary_cross_entropy(labels, confident))


def test_cross_entropy(run_chapter):
    namespace = run_chapter("ch26")
    cross_entropy = namespace["cross_entropy"]
    value = cross_entropy(namespace["probabilities"], namespace["answers"])
    assert value == pytest.approx(EXPECTED["nll_loss_of_log_probabilities"], abs=1e-12)
    assert namespace["picked"].tolist() == [0.7, 0.8, 0.3]
    assert round(value, 4) == 0.5946
    # 본문의 표: 정답에 준 확률과 손실.
    for chance, loss in ((0.99, 0.01), (0.9, 0.105), (0.5, 0.693), (0.1, 2.303), (0.01, 4.605)):
        assert -math.log(chance) == pytest.approx(loss, abs=5e-4)
    # 클래스가 둘이면 이진 교차 엔트로피와 같다.
    labels, confident = namespace["labels"], namespace["confident"]
    two_columns = np.column_stack([1 - confident, confident])
    assert cross_entropy(two_columns, labels) == pytest.approx(namespace["binary_cross_entropy"](labels, confident))


def test_fitting_a_normal_distribution(run_chapter):
    namespace = run_chapter("ch26")
    score, data = namespace["normal_log_likelihood"], namespace["data"]
    best = score(data, np.mean(data), np.std(data))
    assert round(best, 2) == -634.22
    # 평균과 (N으로 나눈) 표준편차가 로그 가능도를 가장 크게 한다. 주변의 어떤 값도 더 낫지 않다.
    for shift in (-0.5, -0.05, 0.05, 0.5):
        assert score(data, np.mean(data) + shift, np.std(data)) < best
        assert score(data, np.mean(data), np.std(data) + shift) < best
    assert score(data, np.mean(data), np.std(data, ddof=1)) < best
    # 로그 밀도의 식이 24장의 밀도에 로그를 씌운 것과 같다.
    density = math.exp(-((1.5 - 1.0) ** 2) / (2 * 2.0**2)) / (2.0 * math.sqrt(2 * math.pi))
    assert score(np.array([1.5]), 1.0, 2.0) == pytest.approx(math.log(density))
    # PyTorch의 gaussian_nll_loss(full=True)와 부호만 다르다.
    ours = score(np.array([1.5, 1.0]), np.array([1.0, 2.0]), 2.0)
    assert -ours == pytest.approx(EXPECTED["gaussian_nll"], abs=1e-12)


def test_mean_squared_error_comes_from_the_normal_distribution(run_chapter):
    namespace = run_chapter("ch26")
    mean_squared_error, negative_log_likelihood = namespace["mean_squared_error"], namespace["negative_log_likelihood"]
    constant = 50 * 0.5 * math.log(2 * math.pi)
    generator = np.random.default_rng(26)
    for w, b in generator.uniform(-3, 3, size=(50, 2)):
        assert negative_log_likelihood(w, b) == pytest.approx(25 * mean_squared_error(w, b) + constant)
    # 그래서 둘을 가장 작게 하는 (w, b)가 같다.
    grid = [(w, b) for w in np.linspace(0, 4, 41) for b in np.linspace(-1, 3, 41)]
    assert min(grid, key=lambda pair: mean_squared_error(*pair)) == min(grid, key=lambda pair: negative_log_likelihood(*pair))


def test_gradient_of_softmax_cross_entropy(run_chapter):
    namespace = run_chapter("ch26")
    softmax, scores = namespace["softmax"], namespace["scores"]
    analytic = softmax(scores) - namespace["one_hot"]
    # 앞쪽 차분의 오차는 간격(1e-6) 크기다.
    assert namespace["numerical"] == pytest.approx(analytic, abs=1e-5)
    assert analytic == pytest.approx(EXPECTED["gradient_of_cross_entropy"], abs=1e-12)
    assert namespace["loss_from_scores"](scores, 0) == pytest.approx(EXPECTED["cross_entropy_from_scores"], abs=1e-12)
    # 이진의 경우: 시그모이드와 이진 교차 엔트로피를 합치면 기울기가 p - y.
    sigmoid = lambda z: 1 / (1 + math.exp(-z))
    loss = lambda z, y: -(y * math.log(sigmoid(z)) + (1 - y) * math.log(1 - sigmoid(z)))
    for z, y in ((0.3, 1), (-1.2, 0), (2.0, 0)):
        slope = (loss(z + 1e-6, y) - loss(z - 1e-6, y)) / 2e-6
        assert slope == pytest.approx(sigmoid(z) - y, abs=1e-8)


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch26")
    score = namespace["normal_log_likelihood"]
    # ch26_fit의 데이터 여덟 개와 처음 값(평균 2, 표준편차 1.5)의 로그 가능도.
    data = np.array([3.1, 3.8, 4.2, 4.5, 4.9, 5.3, 5.6, 6.6])
    assert round(score(data, 2.0, 1.5), 2) == FIT_START
    assert (round(np.mean(data), 2), round(np.std(data), 2)) == FIT_BEST
    assert round(score(data, np.mean(data), np.std(data)), 2) == FIT_BEST_SCORE
    # ch26_coin: 앞면 7번, 뒷면 3번, p = 0.5에서 시작.
    assert round(namespace["likelihood"](0.5) / namespace["likelihood"](0.7), 3) == 0.439


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch26")
    # 1. 앞면 2번, 뒷면 8번: p = 0.2. 가능도 0.2^2 × 0.8^8.
    assert 0.2**2 * 0.8**8 == pytest.approx(0.00671, abs=5e-6)
    assert 0.5**10 < 0.2**2 * 0.8**8
    # 2. -log(0.25) = 1.386, -log(0.8) = 0.223.
    assert -math.log(0.25) == pytest.approx(1.386, abs=5e-4)
    assert -math.log(0.8) == pytest.approx(0.223, abs=5e-4)
    # 3. 클래스가 10개일 때 아무것도 모르는 모델의 손실은 log 10.
    assert math.log(10) == pytest.approx(2.303, abs=5e-4)
    uniform = np.full((4, 10), 0.1)
    assert namespace["cross_entropy"](uniform, np.array([0, 3, 5, 9])) == pytest.approx(math.log(10))
    # 4. 데이터 (2, 4, 6)에 맞는 정규분포: 평균 4, 분산 8/3.
    data = np.array([2.0, 4.0, 6.0])
    assert (np.mean(data), np.var(data)) == (4, pytest.approx(8 / 3))
    assert math.sqrt(8 / 3) == pytest.approx(1.633, abs=5e-4)
    # 5. 소프트맥스 (0.7, 0.2, 0.1), 정답이 둘째: 그래디언트 (0.7, -0.8, 0.1).
    assert np.array([0.7, 0.2, 0.1]) - np.array([0, 1, 0]) == pytest.approx([0.7, -0.8, 0.1])
