"""17장: 적분에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def left_sum(function, start, end, pieces):
    width = (end - start) / pieces
    return sum(function(start + i * width) * width for i in range(pieces))


def test_hand_calculation_of_the_bars():
    identity = lambda x: x
    # 본문: 막대 4개 0.5 × (0 + 0.5 + 1 + 1.5) = 1.5, 8개 1.75.
    assert left_sum(identity, 0, 2, 4) == 1.5
    assert left_sum(identity, 0, 2, 8) == 1.75
    assert left_sum(identity, 0, 2, 100) == pytest.approx(1.98)
    assert left_sum(identity, 0, 2, 10_000) == pytest.approx(1.9998)
    # 모자라는 양은 정확히 2 / 막대의 수.
    for pieces in (4, 8, 100):
        assert 2 - left_sum(identity, 0, 2, pieces) == pytest.approx(2 / pieces)


def test_bars_under_the_parabola(run_chapter):
    namespace = run_chapter("ch17")
    middle_sum = np.sum(namespace["square"](namespace["middles"]) * namespace["width"])
    assert middle_sum == pytest.approx(2.65625)
    assert 8 / 3 == pytest.approx(2.6667, abs=1e-4)


def test_integrate_matches_antiderivatives(run_chapter):
    namespace = run_chapter("ch17")
    integrate, square = namespace["integrate"], namespace["square"]
    assert integrate(square, 0, 1) == pytest.approx(1 / 3, abs=1e-9)
    assert integrate(np.sin, 0, np.pi) == pytest.approx(2, abs=1e-9)
    assert integrate(np.sin, 0, 2 * np.pi) == pytest.approx(0, abs=1e-9)
    assert integrate(lambda x: x, 0, 2) == pytest.approx(2)
    # 역도함수로 구하는 식 F(b) - F(a).
    for start, end in [(0, 2), (1, 3), (-1, 2)]:
        assert integrate(square, start, end) == pytest.approx(end**3 / 3 - start**3 / 3, abs=1e-8)
        assert integrate(np.exp, start, end) == pytest.approx(math.exp(end) - math.exp(start), abs=1e-7)


def test_fundamental_theorem(run_chapter):
    namespace = run_chapter("ch17")
    area_up_to, square = namespace["area_up_to"], namespace["square"]
    for x in (1.0, 1.5, 2.0):
        assert area_up_to(x) == pytest.approx(x**3 / 3, abs=1e-8)
    assert namespace["slope_of_area"] == pytest.approx(square(1.5), abs=1e-6)
    # 움직이는 그림 ch17_accumulate가 쓰는 넓이 함수들.
    integrate = namespace["integrate"]
    for x in np.linspace(0.5, 3, 6):
        assert integrate(lambda v: v, 0, x) == pytest.approx(x**2 / 2, abs=1e-8)
        assert integrate(lambda v: np.full_like(v, 1.5), 0, x) == pytest.approx(1.5 * x, abs=1e-8)
        assert integrate(np.cos, 0, x) == pytest.approx(math.sin(x), abs=1e-8)
        assert integrate(lambda v: 2 - v, 0, x) == pytest.approx(2 * x - x**2 / 2, abs=1e-8)


def test_bell_curve_areas(run_chapter):
    namespace = run_chapter("ch17")
    integrate, bell = namespace["integrate"], namespace["bell"]
    assert integrate(bell, -8, 8) == pytest.approx(1, abs=1e-6)
    assert integrate(bell, -1, 1) == pytest.approx(0.6827, abs=1e-4)
    assert integrate(bell, -2, 2) == pytest.approx(0.9545, abs=1e-4)
    assert integrate(bell, 0, 8) == pytest.approx(0.5, abs=1e-6)


def test_sampling_average(run_chapter):
    generator = np.random.default_rng(0)
    for count, tolerance in [(100, 0.1), (10_000, 0.02), (1_000_000, 0.002)]:
        samples = generator.uniform(0, 1, size=count)
        assert np.mean(samples**2) == pytest.approx(1 / 3, abs=tolerance)
    run_chapter("ch17")


def test_exercise_solutions(run_chapter):
    integrate = run_chapter("ch17")["integrate"]
    assert left_sum(lambda x: x, 0, 2, 2) == 1.0
    assert integrate(lambda x: 2 * x, 0, 3) == pytest.approx(9)
    assert integrate(lambda x: np.full_like(x, 5.0), 0, 2) == pytest.approx(10)


def test_exercise_four(run_chapter):
    namespace = run_chapter("ch17")
    outside_right = namespace["integrate"](namespace["bell"], 1, 8)
    assert outside_right == pytest.approx((1 - 0.6827) / 2, abs=1e-4)
    assert outside_right == pytest.approx(0.159, abs=1e-3)
