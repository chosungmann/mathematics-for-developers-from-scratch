"""24장: 확률변수와 분포에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def test_expectation_and_variance_of_a_die(run_chapter):
    namespace = run_chapter("ch24")
    expectation, variance = namespace["expectation"], namespace["variance"]
    faces, fair = namespace["faces"], namespace["fair"]
    # 본문의 손 계산: 21 / 6 = 3.5, 제곱의 합 17.5 / 6 = 35 / 12.
    assert expectation(faces, fair) == pytest.approx(21 / 6)
    assert sum((face - 3.5) ** 2 for face in range(1, 7)) == 17.5
    assert variance(faces, fair) == pytest.approx(35 / 12)
    assert math.sqrt(35 / 12) == pytest.approx(1.7078, abs=5e-5)
    # 분산의 다른 식 E[X^2] - E[X]^2 과 같다.
    assert variance(faces, fair) == pytest.approx(expectation(faces**2, fair) - 3.5**2)


def test_bernoulli(run_chapter):
    namespace = run_chapter("ch24")
    expectation, variance = namespace["expectation"], namespace["variance"]
    outcomes, bernoulli = namespace["outcomes"], namespace["bernoulli"]
    assert expectation(outcomes, bernoulli) == pytest.approx(0.3)
    # 본문의 손 계산: 0.7 × 0.09 + 0.3 × 0.49 = 0.063 + 0.147 = 0.21.
    assert 0.7 * 0.09 + 0.3 * 0.49 == pytest.approx(0.21)
    assert variance(outcomes, bernoulli) == pytest.approx(0.21)
    # 십만 번이면 평균의 표준 오차가 sqrt(0.21 / 1e5) = 0.0014. 세 배를 허용한다.
    assert np.mean(namespace["flips"]) == pytest.approx(0.3, abs=0.0045)
    # 연습 문제 2: p(1 - p)는 p = 0.5에서 가장 크다.
    chances = np.linspace(0, 1, 101)
    assert chances[np.argmax(chances * (1 - chances))] == pytest.approx(0.5)
    assert 0.5 * 0.5 == 0.25


def test_categorical_sampling(run_chapter):
    namespace = run_chapter("ch24")
    categorical, draws = namespace["categorical"], namespace["draws"]
    assert np.sum(categorical) == pytest.approx(1)
    assert np.round(categorical, 3).tolist() == [0.659, 0.242, 0.099]
    frequencies = np.bincount(draws, minlength=3) / len(draws)
    # 만 번이면 표준 오차가 가장 큰 칸에서 sqrt(0.66 × 0.34 / 1e4) = 0.0047. 세 배를 허용한다.
    assert frequencies == pytest.approx(categorical, abs=0.015)


def test_normal_density(run_chapter):
    namespace = run_chapter("ch24")
    normal_density, area = namespace["normal_density"], namespace["area"]
    assert area(-10, 10, 0, 1) == pytest.approx(1, abs=1e-9)
    # 오차 함수로 구한 참값과 비교한다. 가운데 막대 10만 개의 오차는 1e-9보다 작다.
    for reach in (1, 2, 3):
        assert area(-reach, reach, 0, 1) == pytest.approx(math.erf(reach / math.sqrt(2)), abs=1e-9)
        assert area(170 - 6 * reach, 170 + 6 * reach, 170, 6) == pytest.approx(math.erf(reach / math.sqrt(2)), abs=1e-9)
    assert round(math.erf(1 / math.sqrt(2)), 4) == 0.6827
    assert round(math.erf(2 / math.sqrt(2)), 4) == 0.9545
    assert round(math.erf(3 / math.sqrt(2)), 4) == 0.9973
    # 밀도는 1을 넘을 수 있다.
    assert normal_density(0.0, 0.0, 0.1) == pytest.approx(3.9894, abs=5e-5)
    assert normal_density(170.0, 170.0, 6.0) == pytest.approx(1 / (6 * math.sqrt(2 * math.pi)))
    # 본문: 표준 정규분포의 꼭대기는 약 0.4.
    assert normal_density(0.0, 0.0, 1.0) == pytest.approx(0.3989, abs=5e-5)


def test_samples_follow_the_density(run_chapter):
    namespace = run_chapter("ch24")
    heights = namespace["heights"]
    # 만 개면 평균의 표준 오차가 6 / 100 = 0.06. 세 배를 허용한다.
    assert np.mean(heights) == pytest.approx(170, abs=0.18)
    assert np.std(heights) == pytest.approx(6, abs=0.15)
    assert np.mean((heights > 164) & (heights < 176)) == pytest.approx(0.6827, abs=0.015)


def test_shift_and_scale(run_chapter):
    namespace = run_chapter("ch24")
    standard, moved = namespace["standard"], namespace["moved"]
    assert np.mean(moved) == pytest.approx(5 + 2 * np.mean(standard))
    assert np.std(moved) == pytest.approx(2 * np.std(standard))
    assert np.var(moved) == pytest.approx(4 * np.var(standard))
    # 규칙은 표본이 아니라 분포에 대해서도 정확히 성립한다(주사위로 확인).
    expectation, variance = namespace["expectation"], namespace["variance"]
    faces, fair = namespace["faces"], namespace["fair"]
    assert expectation(5 + 2 * faces, fair) == pytest.approx(5 + 2 * 3.5)
    assert variance(5 + 2 * faces, fair) == pytest.approx(4 * 35 / 12)


def test_average_of_dice(run_chapter):
    namespace = run_chapter("ch24")
    expectation, variance, fair = namespace["expectation"], namespace["variance"], namespace["fair"]
    for dice in (1, 2, 5, 30):
        total = np.array([1.0])
        for _ in range(dice):
            total = np.convolve(total, fair)
        assert np.sum(total) == pytest.approx(1)
        sums = np.arange(dice, 6 * dice + 1)
        # 독립인 것을 더하면 분산이 더해진다.
        assert variance(sums, total) == pytest.approx(dice * 35 / 12)
        assert variance(sums / dice, total) == pytest.approx(35 / 12 / dice)
        assert expectation(sums / dice, total) == pytest.approx(3.5)
    assert math.sqrt(35 / 12 / 30) == pytest.approx(0.3118, abs=5e-5)
    assert math.sqrt(35 / 12 / 2) == pytest.approx(1.2076, abs=5e-5)
    # 주사위 30개의 평균은 종 모양에 가깝다: 정규분포와 견준 차이가 꼭대기 높이의 1%보다 작다.
    averages = np.arange(30, 181) / 30
    density = namespace["total"] * 30
    bell = namespace["normal_density"](averages, 3.5, math.sqrt(35 / 12 / 30))
    assert np.max(np.abs(density - bell)) < 0.01 * np.max(bell)


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch24")
    expectation, variance, faces = namespace["expectation"], namespace["variance"], namespace["faces"]
    # ch24_balance: 막대의 높이(무게)를 합으로 나눈 것이 확률이다. 처음 값과,
    # 그림을 확인할 때 대조할 값 하나를 고정한다.
    weights = np.array([0.5, 0.5, 0.5, 0.5, 0.5, 0.5])
    probabilities = weights / np.sum(weights)
    assert expectation(faces, probabilities) == pytest.approx(3.5)
    assert math.sqrt(variance(faces, probabilities)) == pytest.approx(1.708, abs=5e-4)
    weights = np.array([0.5, 0.5, 0.5, 0.5, 0.5, 1.0])
    probabilities = weights / np.sum(weights)
    assert probabilities[-1] == pytest.approx(1 / 3.5)
    assert expectation(faces, probabilities) == pytest.approx(13.5 / 3.5)
    assert round(13.5 / 3.5, 3) == 3.857
    assert round(math.sqrt(variance(faces, probabilities)), 3) == 1.807
    # ch24_normal: 밀도의 식은 예제의 normal_density와 같다. 꼭대기 높이는 1 / (σ sqrt(2π)).
    assert namespace["normal_density"](1.0, 1.0, 0.5) == pytest.approx(0.7979, abs=5e-5)


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch24")
    expectation, variance = namespace["expectation"], namespace["variance"]
    values, probabilities = np.array([1, 2, 3]), np.array([0.2, 0.5, 0.3])
    # 1. 0.2 + 1.0 + 0.9 = 2.1, 분산 0.242 + 0.005 + 0.243 = 0.49.
    assert expectation(values, probabilities) == pytest.approx(2.1)
    assert variance(values, probabilities) == pytest.approx(0.49)
    assert 1.1**2 * 0.2 == pytest.approx(0.242)
    assert 0.1**2 * 0.5 == pytest.approx(0.005)
    assert 0.9**2 * 0.3 == pytest.approx(0.243)
    # 3. N(10, 2^2)에서 6과 14 사이는 표준편차의 두 배 안, 12보다 클 확률은 (1 - 0.6827) / 2.
    area = namespace["area"]
    assert area(6, 14, 10, 2) == pytest.approx(0.9545, abs=5e-5)
    assert area(12, 30, 10, 2) == pytest.approx((1 - 0.6827) / 2, abs=5e-5)
    assert round((1 - 0.6827) / 2, 4) == 0.1587
    # 5. 배치를 네 배로 하면 평균의 표준편차는 절반.
    assert math.sqrt(1 / 4) == 0.5
