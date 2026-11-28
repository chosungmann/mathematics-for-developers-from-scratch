"""19장: 경사 하강법에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def numeric_gradient(function, x, y, h=1e-6):
    return np.array(
        [
            (function(x + h, y) - function(x - h, y)) / (2 * h),
            (function(x, y + h) - function(x, y - h)) / (2 * h),
        ]
    )


# 움직이는 그림 ch19_descent가 쓰는 지형과 그 그래디언트.
TERRAINS = {
    "bowl": (lambda x, y: x**2 + y**2, lambda x, y: (2 * x, 2 * y)),
    "valley": (lambda x, y: 0.5 * x**2 + 4 * y**2, lambda x, y: (x, 8 * y)),
    "two_wells": (lambda x, y: (x**2 - 1) ** 2 + y**2 + 0.3 * x, lambda x, y: (4 * x * (x**2 - 1) + 0.3, 2 * y)),
    "saddle": (lambda x, y: x**2 - y**2, lambda x, y: (2 * x, -2 * y)),
    "hills": (
        lambda x, y: math.sin(x) * math.cos(y) + 0.1 * (x**2 + y**2),
        lambda x, y: (math.cos(x) * math.cos(y) + 0.2 * x, -math.sin(x) * math.sin(y) + 0.2 * y),
    ),
}


@pytest.mark.parametrize("name", list(TERRAINS))
def test_gradients_of_the_terrains_in_the_figure(name):
    terrain, formula = TERRAINS[name]
    generator = np.random.default_rng(0)
    for x, y in generator.uniform(-2.5, 2.5, size=(20, 2)):
        assert numeric_gradient(terrain, x, y) == pytest.approx(np.array(formula(x, y)), abs=1e-6)


def test_training_loop_finds_the_line(run_chapter):
    namespace = run_chapter("ch19")
    # 200걸음으로는 아직 조금 모자란다(본문이 그 이유를 설명한다).
    assert namespace["w"] == pytest.approx(1.97, abs=0.01)
    assert namespace["b"] == pytest.approx(0.065, abs=0.01)
    # 더 오래 걸으면 정답 w = 2, b = 0에 닿는다.
    w, b = 0.0, 0.0
    for _ in range(3000):
        errors = w * namespace["xs"] + b - namespace["ys"]
        w, b = w - 0.05 * np.mean(2 * errors * namespace["xs"]), b - 0.05 * np.mean(2 * errors)
    assert (w, b) == pytest.approx((2, 0), abs=1e-6)
    history = namespace["history"]
    assert history[0] == pytest.approx(56 / 3)
    assert all(later < earlier for earlier, later in zip(history, history[1:]))
    assert history[200] < 1e-3
    # 첫 걸음은 18장에서 손으로 구한 것과 같다: w = 0.9333, b = 0.4.
    assert 0.05 * 56 / 3 == pytest.approx(0.9333, abs=1e-4) and 0.05 * 8 == pytest.approx(0.4)


def test_learning_rate_on_the_parabola(run_chapter):
    descend = run_chapter("ch19")["descend"]
    for learning_rate in [0.01, 0.1, 0.45, 0.9, 1.1]:
        # 손으로 유도한 식: 걸음마다 (1 - 2η)배.
        assert descend(learning_rate) == pytest.approx((1 - 2 * learning_rate) ** 10)
    assert descend(0.01) == pytest.approx(0.81707, abs=1e-5)
    assert descend(0.1) == pytest.approx(0.10737, abs=1e-5)
    assert descend(0.5) == 0
    assert abs(descend(0.9)) < 1 and abs(descend(1.1)) > 1
    assert abs(descend(1.0)) == 1


def test_two_minima(run_chapter):
    namespace = run_chapter("ch19")
    bumpy, slope = namespace["bumpy"], namespace["bumpy_slope"]
    arrivals = {}
    for start in (-2.0, 2.0):
        x = start
        for _ in range(200):
            x -= 0.02 * slope(x)
        arrivals[start] = x
        assert slope(x) == pytest.approx(0, abs=1e-6)
    assert arrivals[-2.0] == pytest.approx(-1.3008, abs=1e-4)
    assert arrivals[2.0] == pytest.approx(1.1309, abs=1e-4)
    assert bumpy(arrivals[-2.0]) == pytest.approx(-3.5139, abs=1e-4)
    assert bumpy(arrivals[2.0]) == pytest.approx(-1.0702, abs=1e-4)
    assert bumpy(arrivals[-2.0]) < bumpy(arrivals[2.0])
    # 수치 미분과 맞는다.
    for x in np.linspace(-2, 2, 9):
        assert (bumpy(x + 1e-6) - bumpy(x - 1e-6)) / 2e-6 == pytest.approx(slope(x), abs=1e-5)


def test_saddle(run_chapter):
    saddle_gradient = run_chapter("ch19")["saddle_gradient"]
    on_the_ridge = np.array([1.0, 0.0])
    beside_it = np.array([1.0, 0.001])
    for _ in range(40):
        on_the_ridge = on_the_ridge - 0.1 * saddle_gradient(on_the_ridge)
        beside_it = beside_it - 0.1 * saddle_gradient(beside_it)
    # x는 걸음마다 0.8배, y는 1.2배.
    assert on_the_ridge == pytest.approx([0.8**40, 0])
    assert beside_it == pytest.approx([0.8**40, 0.001 * 1.2**40])
    assert 0.001 * 1.2**40 == pytest.approx(1.4698, abs=1e-4)


def test_divergence_reaches_infinity():
    x = 1.0
    values = {}
    for step in range(1, 1101):
        x = x - 1.5 * 2 * x
        values[step] = x
    assert values[1] == -2 and values[2] == 4 and values[3] == -8
    assert values[10] == 1024
    # 1000걸음: x는 아직 담기지만 제곱한 손실은 넘쳐서 inf.
    assert math.isinf(values[1000] * values[1000]) and not math.isinf(values[1000])
    # 조금 뒤 x도 inf가 되고, 그다음 걸음의 inf - inf가 nan을 만든다.
    first_infinite = min(step for step, value in values.items() if math.isinf(value))
    assert math.isnan(values[first_infinite + 1])
    assert math.isnan(values[1100])
    assert math.isnan(float("inf") - float("inf"))


def test_exercise_solutions(run_chapter):
    descend = run_chapter("ch19")["descend"]
    # 1. x = 3, 학습률 0.25: 3 -> 1.5 -> 0.75
    assert descend(0.25, steps=1, start=3.0) == 1.5
    assert descend(0.25, steps=2, start=3.0) == 0.75
    # 2. 학습률 0.5면 한 걸음에 바닥.
    assert descend(0.5, steps=1, start=3.0) == 0
    # 3. f(x) = 3x²: 기울기 6x, 걸음마다 (1 - 6η)배. η < 1/3 이어야 수렴한다.
    for learning_rate, converges in [(0.3, True), (0.34, False)]:
        assert (abs(1 - 6 * learning_rate) < 1) == converges


def test_exercise_four(run_chapter):
    namespace = run_chapter("ch19")
    xs, ys = namespace["xs"], namespace["ys"]

    def final_loss(learning_rate):
        w, b = 0.0, 0.0
        for _ in range(201):
            errors = w * xs + b - ys
            loss = np.mean(errors**2)
            w, b = w - learning_rate * np.mean(2 * errors * xs), b - learning_rate * np.mean(2 * errors)
        return loss

    assert final_loss(0.2) > 1e35
    assert final_loss(0.01) == pytest.approx(0.0298, abs=1e-3)
    assert final_loss(0.01) > 40 * final_loss(0.05)
