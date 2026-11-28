"""14장: 변화율, 극한, 수치 미분에 관한 본문의 숫자와 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def test_secant_slopes_approach_two(run_chapter):
    f = run_chapter("ch14")["f"]
    slopes = [(f(1 + h) - f(1)) / h for h in [1, 0.1, 0.01, 0.001]]
    assert slopes == pytest.approx([3, 2.1, 2.01, 2.001])
    # 손으로 유도한 식: 두 점 사이의 기울기는 정확히 2x + h.
    for x in (-2.0, 0.5, 1.0, 3.0):
        for h in (1.0, 0.1, 0.001):
            assert (f(x + h) - f(x)) / h == pytest.approx(2 * x + h)


def test_derivative_of_square_is_two_x(run_chapter):
    namespace = run_chapter("ch14")
    for x in np.linspace(-3, 3, 13):
        assert namespace["slope_at"](namespace["f"], x) == pytest.approx(2 * x, abs=1e-6)


def test_tangent_and_secant_lines(run_chapter):
    f = run_chapter("ch14")["f"]
    # 접선 y = 2x - 1: x = 1에서 곡선과 만나고 기울기가 2.
    assert 2 * 1 - 1 == f(1)
    # 할선 y = 3x - 2: (1, 1)과 (2, 4)를 지난다.
    assert 3 * 1 - 2 == f(1) and 3 * 2 - 2 == f(2)


def test_linear_approximation(run_chapter):
    f = run_chapter("ch14")["f"]
    for change, real, guess in [(1, 4, 3), (0.1, 1.21, 1.2), (0.01, 1.0201, 1.02)]:
        assert f(1 + change) == pytest.approx(real)
        assert f(1) + 2 * change == pytest.approx(guess)
        # 어림의 오차는 옮긴 양의 제곱이다.
        assert f(1 + change) - (f(1) + 2 * change) == pytest.approx(change**2)


def test_step_size_tradeoff(run_chapter):
    f = run_chapter("ch14")["f"]

    def forward_error(exponent):
        h = 10.0**-exponent
        return abs((f(1 + h) - f(1)) / h - 2.0)

    # 본문: 간격을 줄이면 오차가 줄다가, 너무 줄이면 다시 커진다.
    assert forward_error(1) > forward_error(3) > forward_error(5) > forward_error(8)
    assert forward_error(8) < 1e-7
    assert forward_error(13) > forward_error(8)
    assert forward_error(15) > 0.1
    # 가운데를 재는 방법은 같은 간격에서 더 정확하다.
    h = 1e-3
    forward = abs((math.sin(1 + h) - math.sin(1)) / h - math.cos(1))
    central = abs((math.sin(1 + h) - math.sin(1 - h)) / (2 * h) - math.cos(1))
    assert central < forward / 1000


def test_descent_preview(run_chapter):
    namespace = run_chapter("ch14")
    error, slope_at = namespace["error"], namespace["slope_at"]
    assert slope_at(error, -0.5) == pytest.approx(3)
    # 한 걸음: w = -0.5 - 0.1 * 3 = -0.8, 오차 2.25 -> 1.44.
    assert error(-0.5) == 2.25 and error(-0.8) == pytest.approx(1.44)
    # 열 걸음 뒤: 바닥까지의 거리가 걸음마다 0.8배가 된다.
    w = -0.5
    for _ in range(10):
        w -= 0.1 * slope_at(error, w)
    assert 2 + w == pytest.approx(1.5 * 0.8**10, abs=1e-6)
    assert error(w) == pytest.approx(0.0259, abs=1e-4)


def test_relu_has_two_slopes_at_zero():
    def relu(x):
        return max(0.0, x)

    h = 1e-6
    assert (relu(0 + h) - relu(0)) / h == pytest.approx(1)
    assert (relu(0) - relu(0 - h)) / h == 0


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch14")
    f, slope_at = namespace["f"], namespace["slope_at"]
    assert (f(2.1) - f(2)) / 0.1 == pytest.approx(4.1)
    assert slope_at(f, 2) == pytest.approx(4)
    assert slope_at(lambda x: 3 * x + 1, 5.0) == pytest.approx(3)
    assert slope_at(lambda x: x**3, 2.0) == pytest.approx(12, abs=1e-6)


def test_exercise_four_diverges(run_chapter):
    # 학습률 1.1: 바닥까지의 거리가 걸음마다 -1.2배가 되어 점점 멀어진다.
    namespace = run_chapter("ch14")
    error, slope_at = namespace["error"], namespace["slope_at"]
    w = -0.5
    errors = [error(w)]
    for _ in range(10):
        w -= 1.1 * slope_at(error, w)
        errors.append(error(w))
    assert all(later > earlier for earlier, later in zip(errors, errors[1:]))
    assert 2 + w == pytest.approx(1.5 * (-1.2) ** 10, rel=1e-4)
