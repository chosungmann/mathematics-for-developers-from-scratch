"""16장: 연쇄 법칙에 관한 본문의 손 계산과 그림이 쓰는 식을 수치 미분과 대조한다."""

import math

import numpy as np
import pytest


def slope_at(function, x, h=1e-6):
    return (function(x + h) - function(x - h)) / (2 * h)


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def test_gears():
    # 톱니바퀴 그림: 비율은 곱해진다.
    assert 2 * 3 == 6
    for first, second in [(2, 3), (0.5, 4), (-1, 2.5)]:
        assert slope_at(lambda x: second * (first * x), 1.0) == pytest.approx(first * second)


def test_hand_calculation_of_the_basic_example(run_chapter):
    namespace = run_chapter("ch16")
    assert namespace["inner"](1.0) == 4
    assert slope_at(namespace["composed"], 1.0) == pytest.approx(24, abs=1e-6)
    # 괄호를 풀어 확인: (3x + 1)^2 = 9x^2 + 6x + 1, 도함수 18x + 6.
    for x in np.linspace(-2, 2, 9):
        assert namespace["composed"](x) == pytest.approx(9 * x**2 + 6 * x + 1)
        assert slope_at(namespace["composed"], x) == pytest.approx(6 * (3 * x + 1), abs=1e-6)
        assert 6 * (3 * x + 1) == pytest.approx(18 * x + 6)


def test_chain_rule_on_other_compositions():
    for x in np.linspace(-1.5, 1.5, 7):
        # exp(-x)
        assert slope_at(lambda v: math.exp(-v), x) == pytest.approx(-math.exp(-x), rel=1e-6)
        # 세 겹: exp(-(x^2))
        assert slope_at(lambda v: math.exp(-(v**2)), x) == pytest.approx(math.exp(-(x**2)) * -2 * x, abs=1e-8)
        # 제곱 오차를 연쇄 법칙으로: (p - 5)^2 -> 2(p - 5) * 1
        assert slope_at(lambda v: (v - 5) ** 2, x) == pytest.approx(2 * (x - 5), abs=1e-6)


def test_sigmoid_derivative_derived_by_chain_rule(run_chapter):
    namespace = run_chapter("ch16")
    assert namespace["by_chain_rule"] == pytest.approx(namespace["by_formula"])
    for x in np.linspace(-4, 4, 17):
        u = 1 + math.exp(-x)
        by_chain_rule = (-1 / u**2) * (-math.exp(-x))
        assert by_chain_rule == pytest.approx(sigmoid(x) * (1 - sigmoid(x)))
        # 유도의 중간 단계: 1 - sigmoid(x) = exp(-x) / (1 + exp(-x))
        assert 1 - sigmoid(x) == pytest.approx(math.exp(-x) / u)
        assert by_chain_rule == pytest.approx(slope_at(sigmoid, x), abs=1e-8)
        # tanh도 같은 방식으로: 1 - tanh^2
        assert slope_at(math.tanh, x) == pytest.approx(1 - math.tanh(x) ** 2, abs=1e-8)


def test_neuron_loss_by_hand(run_chapter):
    namespace = run_chapter("ch16")
    assert namespace["z"] == 1.0
    assert namespace["a"] == pytest.approx(0.7311, abs=1e-4)
    assert namespace["loss"] == pytest.approx(0.0723, abs=1e-4)
    assert namespace["loss_by_a"] == pytest.approx(-0.5379, abs=1e-4)
    assert namespace["a_by_z"] == pytest.approx(0.1966, abs=1e-4)
    assert namespace["loss_by_weight"] == pytest.approx(-0.2115, abs=1e-4)
    assert namespace["loss_by_weight"] == pytest.approx(slope_at(namespace["loss_for"], 0.5), abs=1e-7)


def test_neuron_figure_formulas():
    # 움직이는 그림 ch16_neuron이 쓰는 식을 아무 값에서나 확인한다.
    generator = np.random.default_rng(0)
    for _ in range(100):
        x, w, b, t = generator.uniform(-2, 2, size=4)

        def loss_of_weight(weight):
            return (sigmoid(weight * x + b) - t) ** 2

        def loss_of_bias(bias):
            return (sigmoid(w * x + bias) - t) ** 2

        a = sigmoid(w * x + b)
        assert 2 * (a - t) * a * (1 - a) * x == pytest.approx(slope_at(loss_of_weight, w), abs=1e-7)
        assert 2 * (a - t) * a * (1 - a) * 1 == pytest.approx(slope_at(loss_of_bias, b), abs=1e-7)


def test_one_update_lowers_the_loss(run_chapter):
    namespace = run_chapter("ch16")
    assert namespace["new_weight"] == pytest.approx(0.7115, abs=1e-4)
    assert namespace["loss_for"](namespace["new_weight"]) < namespace["loss_for"](0.5)
    assert namespace["loss_for"](namespace["new_weight"]) == pytest.approx(0.0377, abs=1e-4)


def test_products_of_many_slopes():
    assert 0.25**10 == pytest.approx(9.54e-7, rel=1e-2)
    assert 0.25**20 == pytest.approx(9.09e-13, rel=1e-2)
    assert 1.5**20 == pytest.approx(3.33e3, rel=1e-2)


def test_exercise_solutions():
    assert slope_at(lambda v: (2 * v + 5) ** 3, 0.0) == pytest.approx(150, rel=1e-6)
    for x in np.linspace(-1, 1, 5):
        assert slope_at(lambda v: (2 * v + 5) ** 3, x) == pytest.approx(6 * (2 * x + 5) ** 2, rel=1e-6)
        assert slope_at(lambda v: math.exp(3 * v), x) == pytest.approx(3 * math.exp(3 * x), rel=1e-6)
        assert slope_at(lambda v: math.log(v**2 + 1), x) == pytest.approx(2 * x / (x**2 + 1), abs=1e-7)
    assert 2 * 1 / (1**2 + 1) == 1
    # ReLU를 쓰는 칸: z > 0이면 dL/dw = 2(a - t) * 1 * x.
    x, w, b, t = 2.0, 0.5, 0.0, 3.0
    relu_loss = lambda weight: (max(0.0, weight * x + b) - t) ** 2
    assert 2 * (1.0 - t) * 1 * x == pytest.approx(slope_at(relu_loss, w), abs=1e-6) == pytest.approx(-8)
