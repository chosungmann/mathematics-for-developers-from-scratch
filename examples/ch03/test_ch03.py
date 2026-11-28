"""3장: 함수에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import numpy as np
import pytest


def test_values_of_the_line(run_chapter):
    f = run_chapter("ch03")["f"]
    assert [f(x) for x in (-2, -1, 0, 1, 2)] == [-3, -1, 1, 3, 5]
    assert f(3) == 7


def test_slope_between_two_points(run_chapter):
    namespace = run_chapter("ch03")
    assert (namespace["y1"], namespace["y2"]) == (3, 9)
    assert namespace["slope"] == 2
    # 어느 두 점을 골라도 기울기는 같다.
    f = namespace["f"]
    assert (f(10) - f(-5)) / (10 - -5) == 2


def test_parabola_is_the_error_of_chapter_zero(run_chapter):
    namespace = run_chapter("ch03")
    for w in np.linspace(-4, 0, 17):
        assert namespace["error"](w) == pytest.approx(namespace["expanded"](w))
    # 꼭짓점: x = -b / (2a) = -4 / 2 = -2, 그때의 값은 0.
    a, b, c = 1, 4, 4
    vertex = -b / (2 * a)
    assert vertex == -2 and a * vertex**2 + b * vertex + c == 0


def test_composition_depends_on_order(run_chapter):
    namespace = run_chapter("ch03")
    g, square = namespace["g"], namespace["square"]
    assert g(3) == 7 and square(g(3)) == 49 and g(square(3)) == 19


def test_lines_compose_to_a_line(run_chapter):
    namespace = run_chapter("ch03")
    first, second = namespace["first"], namespace["second"]
    # second(first(x)) = 2(x - 1) + 1 = 2x - 1
    for x in np.linspace(-3, 3, 13):
        assert second(first(x)) == pytest.approx(2 * x - 1)
    # 본문의 예: 2(3x + 1) + 5 = 6x + 7
    for x in np.linspace(-3, 3, 13):
        assert 2 * (3 * x + 1) + 5 == pytest.approx(6 * x + 7)
    # 꺾인 쪽은 x = 1에서 꺾인다: 그 왼쪽은 1로 평평하고 오른쪽은 2x - 1.
    bent = namespace["bent"]
    x = namespace["x"]
    assert np.allclose(bent[x <= 1], 1)
    assert np.allclose(bent[x >= 1], 2 * x[x >= 1] - 1)


def test_inverse_function_in_the_text():
    # f(x) = 2x + 1을 되돌리는 함수는 (y - 1) / 2.
    for x in (-2, 0, 3.5):
        assert ((2 * x + 1) - 1) / 2 == x


def test_exercise_solutions():
    # 1. f(x) = 3x - 2
    assert 3 * 0 - 2 == -2 and 3 * 4 - 2 == 10
    # 2. (1, 5)와 (3, 11)을 지나는 직선: 기울기 3, 절편 2.
    slope = (11 - 5) / (3 - 1)
    intercept = 5 - slope * 1
    assert (slope, intercept) == (3, 2)
    # 3. f(u) = u + 1, g(x) = x^2
    assert 2**2 + 1 == 5 and (2 + 1) ** 2 == 9
    # 4. y = x^2 - 4x + 5의 꼭짓점은 (2, 1).
    vertex = 4 / 2
    assert vertex == 2 and vertex**2 - 4 * vertex + 5 == 1
