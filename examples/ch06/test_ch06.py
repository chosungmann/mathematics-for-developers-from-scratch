"""6장: 활성화 함수와 소프트맥스에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def error_function_approximation(x):
    """움직이는 그림 ch06_activations가 GELU를 그릴 때 쓰는 erf의 근사식.

    Abramowitz와 Stegun의 식 7.1.26. 자바스크립트에는 erf가 없어서 이 식을 쓴다.
    """
    sign = -1 if x < 0 else 1
    x = abs(x)
    t = 1 / (1 + 0.3275911 * x)
    polynomial = ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t
    return sign * (1 - polynomial * math.exp(-x * x))


def test_error_function_approximation_is_close():
    for x in np.linspace(-5, 5, 201):
        assert error_function_approximation(x) == pytest.approx(math.erf(x), abs=2e-7)


def test_sigmoid_values_in_the_text(run_chapter):
    assert run_chapter("ch06")["sigmoid"](0) == 0.5
    assert sigmoid(2) == pytest.approx(0.8808, abs=1e-4)
    assert sigmoid(-2) == pytest.approx(0.1192, abs=1e-4)
    assert sigmoid(6) == pytest.approx(0.9975, abs=1e-4)
    # 손 계산: e^-2 = 0.135, 1 / 1.135 = 0.881
    assert math.exp(-2) == pytest.approx(0.135, abs=1e-3)
    assert 1 / 1.135 == pytest.approx(0.881, abs=1e-3)
    # 대칭: sigmoid(-x) = 1 - sigmoid(x)
    for x in np.linspace(-8, 8, 33):
        assert sigmoid(-x) == pytest.approx(1 - sigmoid(x))


def test_tanh_facts():
    assert math.tanh(0) == 0
    assert math.tanh(1) == pytest.approx(0.7616, abs=1e-4)
    for x in np.linspace(-5, 5, 41):
        by_definition = (math.exp(x) - math.exp(-x)) / (math.exp(x) + math.exp(-x))
        assert math.tanh(x) == pytest.approx(by_definition)
        assert math.tanh(x) == pytest.approx(2 * sigmoid(2 * x) - 1)


def test_variants_drawn_in_the_figure():
    def gelu(x):
        return x * 0.5 * (1 + math.erf(x / math.sqrt(2)))

    def silu(x):
        return x * sigmoid(x)

    assert gelu(0) == 0 and silu(0) == 0
    assert gelu(1) == pytest.approx(0.8413, abs=1e-4)
    assert silu(1) == pytest.approx(0.7311, abs=1e-4)
    # 둘 다 음수 쪽에서 살짝 내려갔다가 0으로 돌아온다.
    assert gelu(-1) == pytest.approx(-0.1587, abs=1e-4)
    assert silu(-1) == pytest.approx(-0.2689, abs=1e-4)
    assert abs(gelu(-6)) < 1e-6
    # 큰 양수에서는 ReLU와 거의 같다.
    assert gelu(5) == pytest.approx(5, abs=1e-5)
    # Leaky ReLU: 음수 쪽 기울기 0.01
    assert 0.01 * -3 == pytest.approx(-0.03)


def test_slopes_in_the_saturation_example(run_chapter):
    namespace = run_chapter("ch06")
    slope, relu = namespace["slope"], namespace["relu"]
    assert slope(sigmoid, 0) == pytest.approx(0.25, abs=1e-6)
    assert slope(sigmoid, 2) == pytest.approx(0.104994, abs=1e-6)
    assert slope(sigmoid, 6) == pytest.approx(0.002467, abs=1e-6)
    assert slope(sigmoid, 10) == pytest.approx(0.000045, abs=1e-6)
    assert slope(relu, 10) == pytest.approx(1)
    assert slope(relu, -3) == 0


def test_softmax_by_hand(run_chapter):
    namespace = run_chapter("ch06")
    assert [round(v, 3) for v in namespace["exponentials"]] == [7.389, 2.718, 1.0]
    assert namespace["total"] == pytest.approx(11.107, abs=1e-3)
    assert [round(v, 3) for v in namespace["probabilities"]] == [0.665, 0.245, 0.09]
    assert sum(namespace["probabilities"]) == pytest.approx(1)


def test_softmax_properties(run_chapter):
    softmax = run_chapter("ch06")["softmax"]
    base = softmax([2.0, 1.0, 0.0])
    assert softmax([1002.0, 1001.0, 1000.0]) == pytest.approx(base)
    assert softmax([3.0, 2.0, 1.0]) == pytest.approx(base)
    assert [round(v, 3) for v in softmax([4.0, 2.0, 0.0])] == [0.867, 0.117, 0.016]
    assert softmax([2.0, 0.0])[0] == pytest.approx(sigmoid(2))
    with pytest.raises(OverflowError):
        math.exp(1002.0)


def test_exercise_solutions(run_chapter):
    softmax = run_chapter("ch06")["softmax"]
    assert sigmoid(-1) + sigmoid(1) == pytest.approx(1)
    assert sigmoid(1) == pytest.approx(0.7311, abs=1e-4)
    assert max(0, -3) == 0 and max(0, 2.5) == 2.5
    assert softmax([1.0, 1.0, 1.0]) == pytest.approx([1 / 3] * 3)
    assert softmax([0.0, 0.0]) == pytest.approx([0.5, 0.5])
    assert [round(v, 3) for v in softmax([3.0, 0.0, 0.0])] == [0.909, 0.045, 0.045]
