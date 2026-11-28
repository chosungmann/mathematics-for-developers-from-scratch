"""부록 B의 공식표를 수치 미분과 견줘 확인한다."""

import math

import numpy as np
import pytest

STEP = 1e-6
# 가운데 차분의 오차는 STEP의 제곱에 비례한다. 반올림 오차까지 넉넉히 잡아 1e-6을 허용한다.
TOLERANCE = 1e-6


def slope(function, x):
    return (function(x + STEP) - function(x - STEP)) / (2 * STEP)


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


POINTS = (-1.3, -0.4, 0.7, 2.1)


def test_basic_rules():
    f, df = math.sin, math.cos
    g, dg = math.exp, math.exp
    for x in POINTS:
        assert slope(lambda value: 5.0, x) == pytest.approx(0, abs=TOLERANCE)
        assert slope(lambda value: value**4, x) == pytest.approx(4 * x**3, abs=1e-5)
        assert slope(lambda value: 3 * f(value), x) == pytest.approx(3 * df(x), abs=TOLERANCE)
        assert slope(lambda value: f(value) + g(value), x) == pytest.approx(df(x) + dg(x), abs=1e-5)
        assert slope(lambda value: f(value) * g(value), x) == pytest.approx(df(x) * g(x) + f(x) * dg(x), abs=1e-5)
        assert slope(math.exp, x) == pytest.approx(math.exp(x), abs=1e-5)
        assert slope(math.sin, x) == pytest.approx(math.cos(x), abs=TOLERANCE)
        assert slope(math.cos, x) == pytest.approx(-math.sin(x), abs=TOLERANCE)
    for x in (0.3, 1.0, 4.2):
        assert slope(math.log, x) == pytest.approx(1 / x, abs=1e-5)


def test_activation_functions():
    for x in POINTS:
        assert slope(sigmoid, x) == pytest.approx(sigmoid(x) * (1 - sigmoid(x)), abs=TOLERANCE)
        assert slope(math.tanh, x) == pytest.approx(1 - math.tanh(x) ** 2, abs=TOLERANCE)
        assert slope(lambda value: max(0.0, value), x) == pytest.approx(1 if x > 0 else 0, abs=TOLERANCE)
    # 표의 "가장 큰 값".
    grid = np.linspace(-6, 6, 12001)
    assert np.max(1 / (1 + np.exp(-grid)) * (1 - 1 / (1 + np.exp(-grid)))) == pytest.approx(0.25)
    assert np.max(1 - np.tanh(grid) ** 2) == pytest.approx(1)


def test_chain_rule():
    a, b = 1.7, -0.6
    inner, inner_slope = (lambda value: value**2 + 1), (lambda value: 2 * value)
    for x in POINTS:
        assert slope(lambda value: math.sin(inner(value)), x) == pytest.approx(math.cos(inner(x)) * inner_slope(x), abs=1e-5)
        assert slope(lambda value: (a * value + b) ** 2, x) == pytest.approx(2 * a * (a * x + b), abs=1e-5)
        assert slope(lambda value: math.exp(inner(value)), x) == pytest.approx(math.exp(inner(x)) * inner_slope(x), abs=1e-3)
        assert slope(lambda value: math.log(inner(value)), x) == pytest.approx(inner_slope(x) / inner(x), abs=TOLERANCE)


def test_several_paths_add():
    # L = u × v, u = x², v = sin x. x가 두 길로 L에 닿는다.
    for x in POINTS:
        u, v = x**2, math.sin(x)
        by_rule = v * 2 * x + u * math.cos(x)
        assert slope(lambda value: value**2 * math.sin(value), x) == pytest.approx(by_rule, abs=1e-5)


def test_local_rules_of_backpropagation():
    a, b, g = 1.4, -2.2, 0.7
    # L = g × c 라고 두면 c에서 온 그래디언트가 g다.
    assert slope(lambda value: g * (value + b), a) == pytest.approx(g, abs=TOLERANCE)
    assert slope(lambda value: g * (a + value), b) == pytest.approx(g, abs=TOLERANCE)
    assert slope(lambda value: g * (value * b), a) == pytest.approx(g * b, abs=TOLERANCE)
    assert slope(lambda value: g * (a * value), b) == pytest.approx(g * a, abs=TOLERANCE)
    assert slope(lambda value: g * value**2, a) == pytest.approx(g * 2 * a, abs=TOLERANCE)
    assert slope(lambda value: g * max(0.0, value), a) == pytest.approx(g, abs=TOLERANCE)
    assert slope(lambda value: g * max(0.0, value), b) == pytest.approx(0, abs=TOLERANCE)
    # 잔차 연결: a + f(a)의 기울기는 1 + f'(a).
    assert slope(lambda value: g * (value + math.tanh(value)), a) == pytest.approx(g * (1 + 1 - math.tanh(a) ** 2), abs=TOLERANCE)


def numerical_gradient(function, array):
    gradient = np.zeros_like(array)
    for index in np.ndindex(array.shape):
        original = array[index]
        array[index] = original + STEP
        above = function()
        array[index] = original - STEP
        below = function()
        array[index] = original
        gradient[index] = (above - below) / (2 * STEP)
    return gradient


def test_layer_gradients():
    generator = np.random.default_rng(0)
    X, W, b = generator.normal(size=(5, 3)), generator.normal(size=(4, 3)), generator.normal(size=4)
    targets = generator.normal(size=(5, 4))
    loss = lambda: 0.5 * np.sum((X @ W.T + b - targets) ** 2)
    G = X @ W.T + b - targets  # 이 손실에서는 dL/dZ가 Z − 정답이다
    assert G.T @ X == pytest.approx(numerical_gradient(loss, W), abs=1e-5)
    assert G.sum(axis=0) == pytest.approx(numerical_gradient(loss, b), abs=1e-5)
    assert G @ W == pytest.approx(numerical_gradient(loss, X), abs=1e-5)
    assert (G.T @ X).shape == W.shape and G.sum(axis=0).shape == b.shape and (G @ W).shape == X.shape


def test_loss_gradients():
    generator = np.random.default_rng(1)
    # 평균 제곱 오차.
    predictions, targets = generator.normal(size=6), generator.normal(size=6)
    mse = lambda: np.mean((predictions - targets) ** 2)
    assert 2 / 6 * (predictions - targets) == pytest.approx(numerical_gradient(mse, predictions), abs=TOLERANCE)
    # 시그모이드 + 이진 교차 엔트로피.
    for z, y in ((0.4, 1.0), (-1.1, 0.0), (2.3, 0.0)):
        loss = lambda value: -(y * math.log(sigmoid(value)) + (1 - y) * math.log(1 - sigmoid(value)))
        assert slope(loss, z) == pytest.approx(sigmoid(z) - y, abs=TOLERANCE)
    # 소프트맥스 + 교차 엔트로피, 한 장과 N장의 평균.
    scores, answers = generator.normal(size=(4, 5)), np.array([2, 0, 4, 1])

    def softmax(values):
        shifted = np.exp(values - values.max(axis=1, keepdims=True))
        return shifted / shifted.sum(axis=1, keepdims=True)

    cross_entropy = lambda: -np.mean(np.log(softmax(scores)[np.arange(4), answers]))
    one_hot = np.eye(5)[answers]
    assert (softmax(scores) - one_hot) / 4 == pytest.approx(numerical_gradient(cross_entropy, scores), abs=TOLERANCE)
    single = scores[:1].copy()
    one = lambda: -np.log(softmax(single)[0, 2])
    assert softmax(single) - np.eye(5)[[2]] == pytest.approx(numerical_gradient(one, single), abs=TOLERANCE)
    # L2 벌점.
    weights, strength = generator.normal(size=5), 0.3
    penalty = lambda: strength * np.sum(weights**2)
    assert 2 * strength * weights == pytest.approx(numerical_gradient(penalty, weights), abs=TOLERANCE)


def test_update_rules():
    weights, gradient = np.array([2.0, -1.0, 0.5]), np.array([0.3, -0.2, 0.1])
    rate, strength = 0.1, 0.05
    # 가중치 감쇠는 벌점의 그래디언트를 더한 경사 하강법과 같다.
    assert (1 - 2 * rate * strength) * weights - rate * gradient == pytest.approx(weights - rate * (gradient + 2 * strength * weights))
    # 클리핑한 그래디언트의 길이는 한계를 넘지 않고 방향은 같다.
    steep = np.array([3.0, 4.0])
    clipped = steep * min(1, 1.0 / np.linalg.norm(steep))
    assert clipped == pytest.approx([0.6, 0.8])
    short = np.array([0.3, 0.4])
    assert short * min(1, 1.0 / np.linalg.norm(short)) == pytest.approx(short)
