"""4장: 지수와 로그에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math

import pytest


def test_exponent_rules_in_the_text():
    assert 2**3 * 2**2 == 2**5 == 32
    assert (2**3) ** 2 == 2**6 == 64
    assert 2**0 == 1 and 2**-1 == 0.5 and 2**-3 == 0.125
    assert 9**0.5 == 3 and 2**10 == 1024
    assert math.sqrt(2) == pytest.approx(2**0.5)


def test_folding_paper_reaches_the_moon(run_chapter):
    run_chapter("ch04")
    kilometers = 0.1 * 2**42 / 1_000_000
    # 본문: 42번 접으면 약 44만 km, 달까지의 거리 약 38만 km를 넘는다.
    assert 439_000 < kilometers < 440_000
    assert 0.1 * 2**10 == pytest.approx(102.4)  # 10번: 약 10 cm
    assert 0.1 * 2**20 / 1000 == pytest.approx(104.8576)  # 20번: 약 105 m


def test_compound_interest_approaches_e():
    assert (1 + 1 / 1) ** 1 == 2
    assert (1 + 1 / 1_000_000) ** 1_000_000 == pytest.approx(math.e, abs=1e-5)
    assert f"{math.e:.5f}" == "2.71828"


def test_logarithm_facts():
    assert math.log2(8) == 3 and math.log10(1000) == pytest.approx(3) and math.log(math.e) == 1
    assert 19.9 < math.log2(1_000_000) < 20
    assert math.log(1) == 0
    assert math.log(0.5) < 0
    assert math.log(0.1) == pytest.approx(-2.302585, abs=1e-6)
    # 학습률을 로그 눈금에 놓으면 등간격이다.
    steps = [math.log10(rate) for rate in (0.1, 0.01, 0.001, 0.0001)]
    assert steps == pytest.approx([-1, -2, -3, -4])


def test_logarithm_rules():
    assert math.log2(8 * 4) == math.log2(8) + math.log2(4) == 5
    assert math.log2(8 / 4) == math.log2(8) - math.log2(4) == 1
    assert math.log2(8**3) == 3 * math.log2(8) == 9


def test_product_underflows_but_log_sum_does_not(run_chapter):
    namespace = run_chapter("ch04")
    assert namespace["product"] == 0.0
    assert namespace["log_sum"] == pytest.approx(400 * math.log(0.1))
    assert namespace["log_sum"] == pytest.approx(-921.03, abs=0.01)
    # 움직이는 그림 ch04_underflow: 0.1을 거듭 곱하면 324번째에서 처음 0이 된다.
    product, count = 1.0, 0
    while product > 0:
        product *= 0.1
        count += 1
    assert count == 324
    # 본문: 0.5는 1075번째에서 처음 0이 된다.
    product, count = 1.0, 0
    while product > 0:
        product *= 0.5
        count += 1
    assert count == 1075


def test_log_sum_exp(run_chapter):
    namespace = run_chapter("ch04")
    with pytest.raises(OverflowError):
        math.exp(1000)
    assert namespace["shifted"] == [-2.0, -1.0, 0.0]
    # 손 계산: 1002 + log(e^-2 + e^-1 + 1)
    by_hand = 1002 + math.log(math.exp(-2) + math.exp(-1) + 1)
    assert namespace["stable"] == pytest.approx(by_hand)
    assert namespace["stable"] == pytest.approx(1002.4076, abs=1e-4)
    # 작은 값에서는 두 방법이 같은 답을 낸다.
    small = [1.0, 2.0, 3.0]
    naive = math.log(sum(math.exp(v) for v in small))
    stable = 3.0 + math.log(sum(math.exp(v - 3.0) for v in small))
    assert naive == pytest.approx(stable)


def test_exercise_solutions():
    assert 2**5 * 2**-2 == 2**3 == 8
    assert math.log2(64) == 6 and math.log10(0.01) == pytest.approx(-2)
    assert math.log2(16) + math.log2(4) == math.log2(64)
    # 0.5를 1100번 곱하면 0이 되지만 로그의 합은 멀쩡하다.
    assert 0.5**1100 == 0.0
    assert -332 < 1100 * math.log10(0.5) < -331
    assert 1100 * math.log(0.5) == pytest.approx(-762.46, abs=0.01)
