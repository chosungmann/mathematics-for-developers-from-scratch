"""22장: 손으로 한 역전파와 직접 만든 자동 미분을 수치 미분, 그리고 PyTorch의 값과 대조한다."""

import json
import math
import random
from pathlib import Path

import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch22_expected.json").read_text(encoding="utf-8"))


def test_hand_calculation(run_chapter):
    namespace = run_chapter("ch22")
    assert (namespace["d"], namespace["e"]) == (6.0, 8.0)
    assert namespace["gradient_e"] == 16 and namespace["gradient_d"] == 16
    assert namespace["gradient_a"] == 64 and namespace["gradient_b"] == 32
    # 식으로 확인: L = a²(b + 1)² 이니 dL/da = 2a(b + 1)², dL/db = 2a²(b + 1).
    assert 2 * 2 * (3 + 1) ** 2 == 64 and 2 * 2**2 * (3 + 1) == 32
    # 수치 미분으로 확인.
    f = lambda a, b: (a * b + a) ** 2
    h = 1e-6
    assert (f(2 + h, 3) - f(2 - h, 3)) / (2 * h) == pytest.approx(64, abs=1e-5)
    assert (f(2, 3 + h) - f(2, 3 - h)) / (2 * h) == pytest.approx(32, abs=1e-5)


def test_value_matches_pytorch_on_the_hand_example(run_chapter):
    Value = run_chapter("ch22")["Value"]
    a, b = Value(2.0), Value(3.0)
    loss = (a * b + a) ** 2
    loss.backward()
    expected = EXPECTED["hand_example"]
    assert loss.data == expected["loss"] == 64
    assert a.gradient == expected["gradient_a"]
    assert b.gradient == expected["gradient_b"]


def test_each_operation_against_numerical_derivatives(run_chapter):
    Value = run_chapter("ch22")["Value"]
    generator = random.Random(0)
    expressions = [
        lambda x, y: x + y,
        lambda x, y: x * y,
        lambda x, y: x - y,
        lambda x, y: x**3,
        lambda x, y: (x * y).tanh(),
        lambda x, y: (x * y + x) ** 2,
        lambda x, y: (x * 2 + 1).tanh() * y + x * x,
        lambda x, y: 3 * x + y * 0.5 + 1 - x,
    ]
    plain = [
        lambda x, y: x + y,
        lambda x, y: x * y,
        lambda x, y: x - y,
        lambda x, y: x**3,
        lambda x, y: math.tanh(x * y),
        lambda x, y: (x * y + x) ** 2,
        lambda x, y: math.tanh(x * 2 + 1) * y + x * x,
        lambda x, y: 3 * x + y * 0.5 + 1 - x,
    ]
    h = 1e-6
    for with_values, with_floats in zip(expressions, plain):
        for _ in range(10):
            x0, y0 = generator.uniform(-2, 2), generator.uniform(-2, 2)
            x, y = Value(x0), Value(y0)
            result = with_values(x, y)
            result.backward()
            assert result.data == pytest.approx(with_floats(x0, y0))
            assert x.gradient == pytest.approx((with_floats(x0 + h, y0) - with_floats(x0 - h, y0)) / (2 * h), abs=1e-5)
            assert y.gradient == pytest.approx((with_floats(x0, y0 + h) - with_floats(x0, y0 - h)) / (2 * h), abs=1e-5)


def test_gradients_accumulate_until_cleared(run_chapter):
    Value = run_chapter("ch22")["Value"]
    w = Value(3.0)
    for expected in (6.0, 12.0, 18.0):
        (w * w).backward()
        assert w.gradient == expected


def test_network_gradients_match_pytorch(run_chapter):
    namespace = run_chapter("ch22")
    Value = namespace["Value"]
    random.seed(0)
    hidden_weights = [[Value(random.uniform(-1, 1)) for _ in range(2)] for _ in range(4)]
    hidden_biases = [Value(0.0) for _ in range(4)]
    output_weights = [Value(random.uniform(-1, 1)) for _ in range(4)]
    output_bias = Value(0.0)

    def network(x1, x2):
        hidden = [(row[0] * x1 + row[1] * x2 + bias).tanh() for row, bias in zip(hidden_weights, hidden_biases)]
        return sum((weight * h for weight, h in zip(output_weights, hidden)), output_bias)

    samples = zip([(0, 0), (0, 1), (1, 0), (1, 1)], [0, 1, 1, 0])
    loss = sum(((network(x1, x2) - target) ** 2 for (x1, x2), target in samples), Value(0.0)) * 0.25
    loss.backward()

    expected = EXPECTED["xor_network"]
    assert loss.data == pytest.approx(expected["loss"], rel=1e-12)
    assert namespace["history"][0] == pytest.approx(expected["loss"], rel=1e-12)
    for row, expected_row in zip(hidden_weights, expected["hidden_weights"]):
        assert [w.gradient for w in row] == pytest.approx(expected_row, rel=1e-10, abs=1e-12)
    assert [b.gradient for b in hidden_biases] == pytest.approx(expected["hidden_biases"], rel=1e-10, abs=1e-12)
    assert [w.gradient for w in output_weights] == pytest.approx(expected["output_weights"], rel=1e-10, abs=1e-12)
    assert output_bias.gradient == pytest.approx(expected["output_bias"], rel=1e-10, abs=1e-12)


def test_training_solves_exclusive_or(run_chapter):
    namespace = run_chapter("ch22")
    assert len(namespace["parameters"]) == 17 == 4 * 2 + 4 + 4 + 1
    outputs = [namespace["network"](x1, x2).data for x1, x2 in [(0, 0), (0, 1), (1, 0), (1, 1)]]
    assert outputs == pytest.approx([0, 1, 1, 0], abs=0.01)
    history = namespace["history"]
    assert history[0] > 0.5 and history[-1] < 1e-4


def test_local_rules_in_the_figure():
    # 움직이는 그림 ch22_graph의 뒤로 가는 단계들: L = (a b + a)².
    for a, b in [(2.0, 3.0), (-1.5, 0.5), (0.5, -2.0)]:
        d = a * b
        e = d + a
        gradient_e = 2 * e
        gradient_d = gradient_e
        gradient_b = gradient_d * a
        gradient_a = gradient_e + gradient_d * b
        assert gradient_a == pytest.approx(2 * a * (b + 1) ** 2)
        assert gradient_b == pytest.approx(2 * a**2 * (b + 1))
    # 움직이는 그림 ch22_neuron: L = (max(0, w1 x1 + w2 x2 + b) - t)².
    generator = random.Random(1)
    h = 1e-6
    for _ in range(50):
        w1, w2, bias, x1, x2, t = (generator.uniform(-2, 2) for _ in range(6))
        loss = lambda p1, p2, p3: (max(0.0, p1 * x1 + p2 * x2 + p3) - t) ** 2
        z = w1 * x1 + w2 * x2 + bias
        if abs(z) < 1e-3:
            continue
        gate = 1.0 if z > 0 else 0.0
        upstream = 2 * (max(0.0, z) - t) * gate
        assert upstream * x1 == pytest.approx((loss(w1 + h, w2, bias) - loss(w1 - h, w2, bias)) / (2 * h), abs=1e-5)
        assert upstream * x2 == pytest.approx((loss(w1, w2 + h, bias) - loss(w1, w2 - h, bias)) / (2 * h), abs=1e-5)
        assert upstream == pytest.approx((loss(w1, w2, bias + h) - loss(w1, w2, bias - h)) / (2 * h), abs=1e-5)


def test_exercise_solutions(run_chapter):
    Value = run_chapter("ch22")["Value"]
    x, y = Value(3.0), Value(4.0)
    result = x * y + y
    result.backward()
    assert (result.data, x.gradient, y.gradient) == (16.0, 4.0, 4.0)
    x = Value(2.0)
    result = x * x * x
    result.backward()
    assert x.gradient == 12.0


def test_exercise_four_without_clearing_gradients():
    import contextlib
    import io

    examples = Path(__file__).resolve().parent
    namespace = {}
    training = (examples / "train_xor.py").read_text(encoding="utf-8")
    clearing = "    for parameter in parameters:\n        parameter.gradient = 0.0\n"
    assert clearing in training
    with contextlib.redirect_stdout(io.StringIO()):
        exec((examples / "value_class.py").read_text(encoding="utf-8"), namespace)
        exec(training.replace(clearing, ""), namespace)
    history = namespace["history"]
    # 손실이 오르내리고, 300걸음 뒤에도 충분히 줄지 않는다.
    assert any(later > earlier for earlier, later in zip(history, history[1:]))
    assert history[-1] == pytest.approx(0.113, abs=0.01)
    assert history[-1] > 1000 * 1e-4
