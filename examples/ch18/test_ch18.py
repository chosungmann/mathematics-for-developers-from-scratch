"""18장: 편미분과 그래디언트에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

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


# 움직이는 그림 ch18_gradient와 ch18_slice가 쓰는 함수와 그 그래디언트.
SURFACES = {
    "bowl": (lambda x, y: x**2 + y**2, lambda x, y: (2 * x, 2 * y)),
    "ellipse": (lambda x, y: x**2 + 2 * y**2, lambda x, y: (2 * x, 4 * y)),
    "saddle": (lambda x, y: x**2 - y**2, lambda x, y: (2 * x, -2 * y)),
    "plane": (lambda x, y: x + 2 * y, lambda x, y: (1.0, 2.0)),
    "hills": (
        lambda x, y: math.sin(x) * math.cos(y),
        lambda x, y: (math.cos(x) * math.cos(y), -math.sin(x) * math.sin(y)),
    ),
}


@pytest.mark.parametrize("name", list(SURFACES))
def test_gradients_of_the_surfaces_in_the_figures(name):
    surface, formula = SURFACES[name]
    generator = np.random.default_rng(0)
    for x, y in generator.uniform(-2.5, 2.5, size=(20, 2)):
        assert numeric_gradient(surface, x, y) == pytest.approx(np.array(formula(x, y)), abs=1e-6)


def test_hand_calculations(run_chapter):
    namespace = run_chapter("ch18")
    f, g = namespace["f"], namespace["g"]
    assert numeric_gradient(f, 1.0, 1.0) == pytest.approx([2, 4], abs=1e-6)
    assert numeric_gradient(g, 2.0, 5.0) == pytest.approx([20, 7], abs=1e-6)
    assert np.linalg.norm([2, 4]) == pytest.approx(4.4721, abs=1e-4)


def test_meaning_of_the_gradient(run_chapter):
    f = run_chapter("ch18")["f"]
    grad = numeric_gradient(f, 1.0, 1.0)
    rates = {}
    for degrees in np.arange(0, 360, 1.0):
        angle = math.radians(degrees)
        direction = np.array([math.cos(angle), math.sin(angle)])
        rates[degrees] = grad @ direction
        # 방향으로 조금 가서 직접 잰 기울기와 같다.
        h = 1e-5
        measured = (f(1 + h * direction[0], 1 + h * direction[1]) - f(1 - h * direction[0], 1 - h * direction[1])) / (2 * h)
        assert measured == pytest.approx(rates[degrees], abs=1e-6)
    steepest = max(rates, key=rates.get)
    # 가장 가파른 방향은 그래디언트의 방향 (2, 4): 약 63.43도.
    assert steepest == pytest.approx(math.degrees(math.atan2(4, 2)), abs=1)
    assert math.degrees(math.atan2(4, 2)) == pytest.approx(63.43, abs=0.01)
    assert max(rates.values()) == pytest.approx(np.linalg.norm(grad), abs=1e-3)
    # 등고선을 따라가는 방향(그래디언트와 직각)에서는 0, 반대 방향에서는 가장 가파른 내리막.
    along = np.array([-4.0, 2.0]) / np.linalg.norm([4, 2])
    assert grad @ along == pytest.approx(0, abs=1e-6)
    assert min(rates.values()) == pytest.approx(-np.linalg.norm(grad), abs=1e-3)


def test_steps_downhill(run_chapter):
    namespace = run_chapter("ch18")
    f = namespace["f"]
    position = np.array([1.0, 1.0])
    heights = [f(*position)]
    for _ in range(3):
        position = position - 0.1 * numeric_gradient(f, *position)
        heights.append(f(*position))
    # x는 걸음마다 0.8배, y는 0.6배가 된다.
    assert position == pytest.approx([0.8**3, 0.6**3], abs=1e-6)
    assert heights == sorted(heights, reverse=True)
    assert heights[1] == pytest.approx(0.8**2 + 2 * 0.6**2)


def test_two_paths_add(run_chapter):
    namespace = run_chapter("ch18")
    assert namespace["by_first_path"] + namespace["by_second_path"] == 15
    assert namespace["measured"] == pytest.approx(15, abs=1e-6)
    # (x + 1) * 3x = 3x^2 + 3x, 도함수 6x + 3.
    assert 6 * 2 + 3 == 15


def test_line_fit_gradient(run_chapter):
    namespace = run_chapter("ch18")
    loss, loss_gradient = namespace["loss"], namespace["loss_gradient"]
    assert loss(0.0, 0.0) == pytest.approx(56 / 3)
    assert loss_gradient(0.0, 0.0) == pytest.approx([-56 / 3, -8])
    generator = np.random.default_rng(1)
    for w, b in generator.uniform(-3, 3, size=(20, 2)):
        assert loss_gradient(w, b) == pytest.approx(numeric_gradient(loss, w, b), abs=1e-6)
    # 정답 w = 2, b = 0에서는 손실도 그래디언트도 0.
    assert loss(2.0, 0.0) == 0 and loss_gradient(2.0, 0.0) == pytest.approx([0, 0])
    assert loss(namespace["w"], namespace["b"]) < loss(0.0, 0.0)


def test_exercise_solutions():
    surface = lambda x, y: 3 * x + x * y + y**2
    assert numeric_gradient(surface, 1.0, 2.0) == pytest.approx([3 + 2, 1 + 4], abs=1e-6)
    bowl = lambda x, y: x**2 + y**2
    assert numeric_gradient(bowl, 3.0, 4.0) == pytest.approx([6, 8], abs=1e-6)
    assert np.linalg.norm([6, 8]) == 10
    saddle = lambda x, y: x**2 - y**2
    assert numeric_gradient(saddle, 0.0, 0.0) == pytest.approx([0, 0], abs=1e-9)
    assert saddle(0.5, 0) > saddle(0, 0) > saddle(0, 0.5)
