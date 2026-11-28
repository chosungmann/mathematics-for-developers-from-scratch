"""23장: 확률에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math
from fractions import Fraction

import numpy as np
import pytest


def test_frequencies_approach_the_probability(run_chapter):
    namespace = run_chapter("ch23")
    generator = np.random.default_rng(0)
    ratios = []
    for count in (10, 100, 10_000, 1_000_000):
        rolls = generator.integers(1, 7, size=count)
        ratios.append(np.mean(rolls % 2 == 0))
    # 본문이 인용하는 숫자.
    assert [round(float(ratio), 4) for ratio in ratios] == [0.6, 0.47, 0.5025, 0.4989]
    # 백만 번이면 표준 오차가 0.5 / sqrt(1e6) = 0.0005 이므로 0.003 안에 든다.
    assert abs(ratios[-1] - 0.5) < 0.003
    assert namespace["count"] == 1_000_000


def test_two_dice_by_counting(run_chapter):
    namespace = run_chapter("ch23")
    probability, outcomes = namespace["probability"], namespace["outcomes"]
    sum_is_eight, first_is_six = namespace["sum_is_eight"], namespace["first_is_six"]
    assert len(outcomes) == 36
    assert probability(sum_is_eight) == Fraction(5, 36)
    assert probability(first_is_six) == Fraction(1, 6)
    # 본문의 손 계산: 덧셈 규칙과 여사건.
    even = probability(lambda outcome: outcome[0] % 2 == 0)
    assert even == Fraction(1, 2)
    assert 1 - probability(first_is_six) == Fraction(5, 6)
    either = probability(lambda outcome: outcome[0] == 6 or outcome[1] == 6)
    both_six = probability(lambda outcome: outcome == (6, 6))
    assert either == Fraction(11, 36) == Fraction(1, 6) + Fraction(1, 6) - both_six


def test_conditional_probability(run_chapter):
    namespace = run_chapter("ch23")
    probability, both = namespace["probability"], namespace["both"]
    sum_is_eight, first_is_six = namespace["sum_is_eight"], namespace["first_is_six"]
    assert namespace["narrowed"] == [(6, second) for second in range(1, 7)]
    assert probability(sum_is_eight, namespace["narrowed"]) == Fraction(1, 6)
    assert namespace["joint"] == Fraction(1, 36)
    assert namespace["joint"] / probability(first_is_six) == Fraction(1, 6)
    # 첫째가 1이면 합이 8일 수 없다.
    first_is_one = [outcome for outcome in namespace["outcomes"] if outcome[0] == 1]
    assert probability(sum_is_eight, first_is_one) == 0
    # 순서를 바꾸면 값이 다르다: P(첫째가 6 | 합이 8) = 1/5.
    assert probability(both(sum_is_eight, first_is_six)) / probability(sum_is_eight) == Fraction(1, 5)


def test_independence(run_chapter):
    namespace = run_chapter("ch23")
    probability, both = namespace["probability"], namespace["both"]
    first_is_six, second_is_even = namespace["first_is_six"], namespace["second_is_even"]
    sum_is_eight = namespace["sum_is_eight"]
    assert probability(both(first_is_six, second_is_even)) == Fraction(1, 12)
    assert probability(first_is_six) * probability(second_is_even) == Fraction(1, 12)
    assert probability(first_is_six) * probability(sum_is_eight) == Fraction(5, 216)
    # 연습 문제 2: 합이 7인 사건은 첫째 주사위와 독립이다.
    sum_is_seven = lambda outcome: outcome[0] + outcome[1] == 7
    assert probability(sum_is_seven) == Fraction(1, 6)
    assert probability(both(sum_is_seven, first_is_six)) / probability(first_is_six) == Fraction(1, 6)
    # 본문: 동전 열 번이 모두 앞면일 확률.
    assert 0.5**10 == 1 / 1024


def test_bayes_by_counting_and_by_formula(run_chapter):
    namespace = run_chapter("ch23")
    assert (namespace["sick"], namespace["healthy"]) == (100, 9900)
    assert (namespace["sick_positive"], namespace["healthy_positive"]) == (99, 495)
    assert Fraction(99, 594) == Fraction(1, 6)
    posterior = namespace["posterior"]
    assert namespace["once"] == pytest.approx(1 / 6)
    # 본문의 손 계산: 0.0099 / (0.0099 + 0.0495) = 0.0099 / 0.0594.
    assert 0.99 * 0.01 == pytest.approx(0.0099)
    assert 0.05 * 0.99 == pytest.approx(0.0495)
    assert namespace["twice"] == pytest.approx(0.7984, abs=5e-5)
    assert posterior(0.001, 0.99, 0.05) == pytest.approx(0.0194, abs=5e-5)
    assert posterior(0.5, 0.99, 0.05) == pytest.approx(0.9519, abs=5e-5)
    # 검사가 아무것도 가려내지 못하면(두 확률이 같으면) 확률이 바뀌지 않는다.
    assert posterior(0.3, 0.4, 0.4) == pytest.approx(0.3)


def test_simulation_agrees_with_the_formula(run_chapter):
    namespace = run_chapter("ch23")
    simulated = np.mean(namespace["is_sick"][namespace["is_positive"]])
    # 양성 약 59,000명에서 비율의 표준 오차는 sqrt(1/6 * 5/6 / 59000) = 0.0015.
    # 그 세 배인 0.005를 허용한다.
    assert simulated == pytest.approx(1 / 6, abs=0.005)
    assert np.sum(namespace["is_positive"]) == pytest.approx(1_000_000 * 0.0594, rel=0.01)


def test_sentence_probability(run_chapter):
    namespace = run_chapter("ch23")
    assert namespace["sentence_probability"] == pytest.approx(0.0004)
    assert namespace["log_probability"] == pytest.approx(math.log(0.0004))
    assert round(namespace["log_probability"], 4) == -7.824


def test_interactive_figure_formulas(run_chapter):
    # 움직이는 그림 ch23_area는 넓이로 계산한다. 같은 계산을 여기서 해서 예제의
    # posterior와 같은지 확인하고, 그림을 확인할 때 대조할 값을 고정한다.
    posterior = run_chapter("ch23")["posterior"]

    def by_area(prior, likelihood, false_alarm):
        sick_positive = prior * likelihood
        healthy_positive = (1 - prior) * false_alarm
        return sick_positive + healthy_positive, sick_positive / (sick_positive + healthy_positive)

    generator = np.random.default_rng(23)
    for prior, likelihood, false_alarm in generator.uniform(0.01, 0.99, size=(200, 3)):
        positive, answer = by_area(prior, likelihood, false_alarm)
        assert answer == pytest.approx(posterior(prior, likelihood, false_alarm))
        assert 0 < positive < 1
    # 그림의 처음 값과 본문이 맞춰 보라고 하는 값.
    assert by_area(0.2, 0.9, 0.1) == pytest.approx((0.26, 0.18 / 0.26))
    assert round(0.18 / 0.26, 3) == 0.692
    assert by_area(0.01, 0.99, 0.05) == pytest.approx((0.0594, 1 / 6))


def test_exercise_solutions(run_chapter):
    posterior = run_chapter("ch23")["posterior"]
    # 1. 주사위 한 번에서 3 이상, 6이 아닐 확률.
    assert Fraction(4, 6) == Fraction(2, 3)
    assert 1 - Fraction(1, 6) == Fraction(5, 6)
    # 3. 유병률이 10%일 때.
    assert posterior(0.1, 0.99, 0.05) == pytest.approx(0.6875)
    # 4. 스팸: 0.5 × 0.2 = 0.1, 0.05 × 0.8 = 0.04, 0.1 / 0.14.
    assert posterior(0.2, 0.5, 0.05) == pytest.approx(0.1 / 0.14)
    assert round(0.1 / 0.14, 3) == 0.714
    # 5. 음성이 나왔는데 병이 있을 확률. 음성에 대해 같은 식을 쓴다.
    negative = posterior(0.01, 1 - 0.99, 1 - 0.05)
    assert negative == pytest.approx(0.0001 / (0.0001 + 0.9405))
    assert round(negative, 5) == 0.00011


def test_rare_fraud_claim(run_chapter):
    # 본문: 사기가 만 건 중 한 건이면, 99% 맞히는 모델이 사기라고 한 것의 대부분은 사기가 아니다.
    posterior = run_chapter("ch23")["posterior"]
    assert posterior(0.0001, 0.99, 0.01) < 0.01
