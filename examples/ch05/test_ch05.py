"""5장: 각도와 삼각함수에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def test_degrees_and_radians():
    assert math.radians(180) == math.pi
    assert math.radians(360) == pytest.approx(6.2832, abs=1e-4)
    assert math.radians(90) == pytest.approx(1.5708, abs=1e-4)
    assert math.radians(1) == pytest.approx(0.01745, abs=1e-5)
    assert math.degrees(1) == pytest.approx(57.3, abs=0.05)
    # 본문: 도를 그대로 넣으면 0.894가 나온다.
    assert math.sin(90) == pytest.approx(0.894, abs=1e-3)
    assert math.sin(math.radians(90)) == 1


@pytest.mark.parametrize(
    "degrees, x, y",
    [(0, 1, 0), (90, 0, 1), (180, -1, 0), (270, 0, -1), (45, 0.707, 0.707), (60, 0.5, 0.866), (30, 0.866, 0.5)],
)
def test_points_on_the_unit_circle(degrees, x, y):
    angle = math.radians(degrees)
    assert math.cos(angle) == pytest.approx(x, abs=1e-3)
    assert math.sin(angle) == pytest.approx(y, abs=1e-3)


def test_hand_calculations():
    # 45도: 가로와 세로가 같고 제곱의 합이 1이므로 각각 1/sqrt(2).
    assert 1 / math.sqrt(2) == pytest.approx(0.7071, abs=1e-4)
    assert 2 * (1 / math.sqrt(2)) ** 2 == pytest.approx(1)
    # 60도: 가로가 0.5이면 세로는 sqrt(1 - 0.25).
    assert math.sqrt(1 - 0.5**2) == pytest.approx(0.8660, abs=1e-4)


def test_identity_and_period():
    for angle in np.linspace(-10, 10, 41):
        assert math.sin(angle) ** 2 + math.cos(angle) ** 2 == pytest.approx(1)
        assert math.sin(angle + 2 * math.pi) == pytest.approx(math.sin(angle))
        assert math.cos(angle) == pytest.approx(math.sin(angle + math.pi / 2))
        # sin(2x)의 주기는 pi.
        assert math.sin(2 * (angle + math.pi)) == pytest.approx(math.sin(2 * angle), abs=1e-9)


def test_cosine_as_agreement_of_directions():
    assert math.cos(0) == 1
    assert math.cos(math.radians(90)) == pytest.approx(0)
    assert math.cos(math.radians(180)) == -1
    assert math.cos(math.radians(60)) == pytest.approx(0.5)


def test_frequency_example(run_chapter):
    namespace = run_chapter("ch05")
    # 느린 물결은 여섯 위치 동안 조금씩만 오른다.
    assert np.all(np.diff(namespace["slow"]) > 0)
    assert namespace["slow"][5] == pytest.approx(math.sin(0.5))
    # 빠른 물결은 그 사이에 올라갔다 내려온다.
    assert namespace["fast"][2] > 0 > namespace["fast"][4]


def test_cosine_schedule():
    def schedule(progress, start=0.1):
        return start * 0.5 * (1 + math.cos(math.pi * progress))

    assert schedule(0) == pytest.approx(0.1)
    assert schedule(0.5) == pytest.approx(0.05)
    assert schedule(1) == pytest.approx(0)
    assert schedule(0.25) == pytest.approx(0.0854, abs=1e-4)


def test_exercise_solutions():
    assert math.radians(270) == pytest.approx(3 * math.pi / 2)
    assert math.cos(math.radians(270)) == pytest.approx(0, abs=1e-12)
    assert math.sin(math.radians(270)) == -1
    assert math.sin(math.radians(30)) == pytest.approx(0.5)
    assert math.sqrt(1 - 0.5**2) == pytest.approx(math.cos(math.radians(30)))
