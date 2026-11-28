"""21장: 야코비안과 층의 그래디언트 식을 수치 미분과 대조한다."""

import numpy as np
import pytest


def numeric_jacobian(function, x, h=1e-6):
    outputs = function(x)
    table = np.zeros((outputs.size, x.size))
    for j in range(x.size):
        up, down = x.copy(), x.copy()
        up[j] += h
        down[j] -= h
        table[:, j] = (function(up) - function(down)) / (2 * h)
    return table


def softmax(v):
    exponentials = np.exp(v - v.max())
    return exponentials / exponentials.sum()


def test_jacobian_of_a_linear_map_is_the_matrix(run_chapter):
    namespace = run_chapter("ch21")
    W, x = namespace["W"], namespace["x"]
    assert namespace["jacobian"](lambda v: W @ v, x) == pytest.approx(W, abs=1e-8)
    generator = np.random.default_rng(0)
    for _ in range(10):
        matrix = generator.normal(size=(4, 3))
        point = generator.normal(size=3)
        assert numeric_jacobian(lambda v: matrix @ v, point) == pytest.approx(matrix, abs=1e-7)


def test_jacobians_shown_in_the_figure():
    # 움직이는 그림 ch21_jacobian이 쓰는 식.
    generator = np.random.default_rng(1)
    for _ in range(10):
        z = generator.normal(size=4)
        # 원소별 함수: 대각선에 도함수.
        assert numeric_jacobian(lambda v: np.maximum(0, v), z) == pytest.approx(np.diag((z > 0).astype(float)), abs=1e-7)
        sigmoid = lambda v: 1 / (1 + np.exp(-v))
        assert numeric_jacobian(sigmoid, z) == pytest.approx(np.diag(sigmoid(z) * (1 - sigmoid(z))), abs=1e-7)
        # 소프트맥스: 대각선은 p_i (1 - p_i), 나머지는 -p_i p_j.
        p = softmax(z)
        assert numeric_jacobian(softmax, z) == pytest.approx(np.diag(p) - np.outer(p, p), abs=1e-7)
        # 다 더하기: 한 줄짜리 표, 모든 칸이 1.
        assert numeric_jacobian(lambda v: np.array([v.sum()]), z) == pytest.approx(np.ones((1, 4)), abs=1e-7)
    # 소프트맥스의 표는 열마다 합이 0이다(확률의 합이 늘 1이므로).
    assert numeric_jacobian(softmax, np.array([2.0, -1.0, 0.5])).sum(axis=0) == pytest.approx([0, 0, 0], abs=1e-7)


def test_layer_gradients_by_hand(run_chapter):
    namespace = run_chapter("ch21")
    assert namespace["z"].tolist() == [3.0, 8.0]
    assert namespace["delta"].tolist() == [2.0, 3.0]
    assert namespace["gradient_x"].tolist() == [2.0, 7.0, 9.0]
    assert namespace["gradient_W"].tolist() == [[2.0, 2.0, 4.0], [3.0, 3.0, 6.0]]
    assert namespace["measured_W"] == pytest.approx(namespace["gradient_W"], abs=1e-6)
    assert namespace["measured_x"] == pytest.approx(namespace["gradient_x"], abs=1e-6)
    # 바깥곱은 브로드캐스팅으로 만든 곱셈표와 같다.
    delta, x = namespace["delta"], namespace["x"]
    assert np.array_equal(np.outer(delta, x), delta.reshape(2, 1) * x)


def test_layer_gradients_on_random_layers():
    generator = np.random.default_rng(2)
    for _ in range(20):
        W = generator.normal(size=(3, 4))
        b = generator.normal(size=3)
        x = generator.normal(size=4)
        target = generator.normal(size=3)
        loss = lambda weights, bias, inputs: 0.5 * np.sum((weights @ inputs + bias - target) ** 2)
        delta = W @ x + b - target
        assert numeric_jacobian(lambda v: np.array([loss(W, b, v)]), x)[0] == pytest.approx(W.T @ delta, abs=1e-6)
        assert numeric_jacobian(lambda v: np.array([loss(W, v, x)]), b)[0] == pytest.approx(delta, abs=1e-6)
        flat = numeric_jacobian(lambda v: np.array([loss(v.reshape(3, 4), b, x)]), W.reshape(-1))[0]
        assert flat.reshape(3, 4) == pytest.approx(np.outer(delta, x), abs=1e-6)


def test_batch_gradients(run_chapter):
    namespace = run_chapter("ch21")
    X, W, b, targets = (namespace[name] for name in ("X", "W", "b", "targets"))
    loss = lambda weights, bias, inputs: 0.5 * np.sum((inputs @ weights.T + bias - targets) ** 2)
    flat_W = numeric_jacobian(lambda v: np.array([loss(v.reshape(2, 3), b, X)]), W.reshape(-1))[0]
    assert flat_W.reshape(2, 3) == pytest.approx(namespace["batch_gradient_W"], abs=1e-5)
    assert numeric_jacobian(lambda v: np.array([loss(W, v, X)]), b)[0] == pytest.approx(namespace["batch_gradient_b"], abs=1e-5)
    flat_X = numeric_jacobian(lambda v: np.array([loss(W, b, v.reshape(4, 3))]), X.reshape(-1))[0]
    assert flat_X.reshape(4, 3) == pytest.approx(namespace["batch_gradient_X"], abs=1e-5)
    assert namespace["batch_gradient_W"].shape == W.shape
    assert namespace["batch_gradient_b"].shape == b.shape
    assert namespace["batch_gradient_X"].shape == X.shape


def test_linear_backward(run_chapter):
    namespace = run_chapter("ch21")
    Linear, X, targets = namespace["Linear"], namespace["X"], namespace["targets"]
    layer = Linear(3, 2, np.random.default_rng(5))
    gradient_input = layer.backward(layer.forward(X) - targets)

    def loss_with(weight):
        return 0.5 * np.sum((X @ weight.T + layer.bias - targets) ** 2)

    flat = numeric_jacobian(lambda v: np.array([loss_with(v.reshape(2, 3))]), layer.weight.reshape(-1))[0]
    assert flat.reshape(2, 3) == pytest.approx(layer.gradient_weight, abs=1e-5)
    assert gradient_input.shape == X.shape
    assert namespace["loss_after"] < namespace["loss_before"]


def test_exercise_solutions():
    W = np.array([[2.0, 0.0], [1.0, 3.0]])
    delta = np.array([1.0, -1.0])
    x = np.array([4.0, 5.0])
    assert (W.T @ delta).tolist() == [1.0, -3.0]
    assert np.outer(delta, x).tolist() == [[4.0, 5.0], [-4.0, -5.0]]
    assert np.zeros((128, 784)).shape == (128, 784)
    assert 4096 * 4096 == 16_777_216
