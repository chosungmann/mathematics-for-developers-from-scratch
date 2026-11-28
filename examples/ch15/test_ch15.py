"""15장: 미분 규칙을 모두 수치 미분과 대조한다. 본문의 표와 움직이는 그림이 쓰는 공식이다."""

import math

import numpy as np
import pytest


def slope_at(function, x, h=1e-6):
    return (function(x + h) - function(x - h)) / (2 * h)


POINTS = [0.3, 0.9, 1.7, 2.5]


@pytest.mark.parametrize("n", [1, 2, 3, 4, -1, -2, 0.5, 1.5])
def test_power_rule(n):
    for x in POINTS:
        assert slope_at(lambda value: value**n, x) == pytest.approx(n * x ** (n - 1), rel=1e-6)


def test_special_cases_of_the_power_rule():
    for x in POINTS:
        assert slope_at(lambda value: 7.0, x) == 0
        assert slope_at(lambda value: 1 / value, x) == pytest.approx(-1 / x**2, rel=1e-6)
        assert slope_at(math.sqrt, x) == pytest.approx(1 / (2 * math.sqrt(x)), rel=1e-6)


def test_sum_and_constant_multiple(run_chapter):
    namespace = run_chapter("ch15")
    for x in [-2.0, -1.0, 0.0, 1.0, 2.0]:
        assert slope_at(namespace["polynomial"], x) == pytest.approx(namespace["polynomial_derivative"](x), abs=1e-6)
    # 손 계산: 3x^2 + 2x - 5 의 도함수 6x + 2 는 x = 1에서 8.
    assert namespace["polynomial_derivative"](1) == 8


def test_product_and_quotient_rules(run_chapter):
    namespace = run_chapter("ch15")
    assert namespace["by_rule"] == pytest.approx(slope_at(namespace["product"], 1.3), rel=1e-6)
    assert abs(namespace["tempting_but_wrong"] - namespace["by_rule"]) > 1
    for x in POINTS:
        # 곱: (x^2 sin x)' = 2x sin x + x^2 cos x
        assert slope_at(lambda v: v**2 * math.sin(v), x) == pytest.approx(2 * x * math.sin(x) + x**2 * math.cos(x), rel=1e-6)
        # 몫: (sin x / x)' = (x cos x - sin x) / x^2
        assert slope_at(lambda v: math.sin(v) / v, x) == pytest.approx((x * math.cos(x) - math.sin(x)) / x**2, rel=1e-5, abs=1e-8)
        # 직사각형 그림: 넓이 f g 의 증가분은 f dg + g df 에 작은 귀퉁이 df dg 를 더한 것.
        f, g, df, dg = x**2, math.sin(x), 1e-3, 2e-3
        assert (f + df) * (g + dg) - f * g == pytest.approx(f * dg + g * df + df * dg)


def test_exponential_logarithm_and_trigonometric_rules():
    for x in POINTS:
        assert slope_at(math.exp, x) == pytest.approx(math.exp(x), rel=1e-6)
        assert slope_at(math.log, x) == pytest.approx(1 / x, rel=1e-6)
        assert slope_at(lambda v: 2**v, x) == pytest.approx(2**x * math.log(2), rel=1e-6)
        assert slope_at(math.sin, x) == pytest.approx(math.cos(x), rel=1e-6, abs=1e-8)
        assert slope_at(math.cos, x) == pytest.approx(-math.sin(x), rel=1e-6)


def test_activation_derivatives(run_chapter):
    namespace = run_chapter("ch15")
    sigmoid, relu = namespace["sigmoid"], namespace["relu"]
    for x in np.linspace(-5, 5, 21):
        assert slope_at(sigmoid, x) == pytest.approx(sigmoid(x) * (1 - sigmoid(x)), abs=1e-8)
        assert slope_at(math.tanh, x) == pytest.approx(1 - math.tanh(x) ** 2, abs=1e-8)
        if abs(x) > 1e-3:
            assert slope_at(relu, x) == pytest.approx(1.0 if x > 0 else 0.0)
    assert sigmoid(0) * (1 - sigmoid(0)) == 0.25
    assert 1 - math.tanh(0) ** 2 == 1
    # 움직이는 그림이 쓰는 나머지 도함수.
    for x in np.linspace(-2, 2, 9):
        assert slope_at(lambda v: v**3 - 3 * v, x) == pytest.approx(3 * x**2 - 3, abs=1e-6)


def test_second_derivative_mentioned_in_the_text():
    # x^2 의 도함수 2x 를 한 번 더 미분하면 2: 어디서나 같은 정도로 위로 휘어 있다.
    for x in POINTS:
        assert slope_at(lambda v: 2 * v, x) == pytest.approx(2)


def test_loss_derivative(run_chapter):
    namespace = run_chapter("ch15")
    for prediction, expected in [(2.0, -6.0), (5.0, 0.0), (7.0, 4.0)]:
        assert 2 * (prediction - namespace["target"]) == expected
        assert slope_at(namespace["squared_error"], prediction) == pytest.approx(expected, abs=1e-6)


def test_exercise_solutions():
    for x in POINTS:
        assert slope_at(lambda v: v**4, x) == pytest.approx(4 * x**3, rel=1e-6)
        assert slope_at(lambda v: 5 * v**3 - v + 7, x) == pytest.approx(15 * x**2 - 1, rel=1e-6)
        assert slope_at(lambda v: v * math.exp(v), x) == pytest.approx(math.exp(x) + x * math.exp(x), rel=1e-6)
        assert 2 * x * x**3 + x**2 * 3 * x**2 == pytest.approx(5 * x**4)
    assert math.exp(0) + 0 * math.exp(0) == 1
