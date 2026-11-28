"""7장: 벡터의 덧셈, 스칼라배, 노름에 관한 본문의 숫자와 연습 문제 풀이를 확인한다."""

import math

import numpy as np
import pytest


def test_list_and_array_addition_differ(run_chapter):
    namespace = run_chapter("ch07")
    assert namespace["numbers"] + [1, 2] == [3, 4, 1, 2]
    assert (namespace["vector"] + np.array([1, 2])).tolist() == [4, 6]
    assert namespace["vector"].shape == (2,)


def test_hand_calculations(run_chapter):
    namespace = run_chapter("ch07")
    u, v = namespace["u"], namespace["v"]
    assert (u + v).tolist() == [3, 4]
    assert (v - u).tolist() == [-1, 2]
    assert (2 * u).tolist() == [4, 2]
    assert (-1 * v).tolist() == [-1, -3]
    # u에 (v - u)를 더하면 v에 도착한다.
    assert (u + (v - u)).tolist() == v.tolist()


def test_norm(run_chapter):
    namespace = run_chapter("ch07")
    assert namespace["by_hand"] == 5.0 == np.linalg.norm(namespace["a"])
    assert namespace["unit"].tolist() == [0.6, 0.8]
    assert np.linalg.norm(namespace["unit"]) == pytest.approx(1)
    assert np.linalg.norm(namespace["b"] - namespace["a"]) == 5.0
    # 스칼라배의 길이는 |c|배다. 움직이는 그림 ch07_scale이 보여 주는 식.
    for c in (-2, -0.5, 0, 1.5):
        assert np.linalg.norm(c * namespace["a"]) == pytest.approx(abs(c) * 5)
    # L1 노름: 절댓값의 합.
    assert np.sum(np.abs(np.array([3.0, -4.0]))) == 7


def test_image_as_vector(run_chapter):
    namespace = run_chapter("ch07")
    assert namespace["image"].shape == (3, 3)
    assert namespace["pixels"].tolist() == [0, 1, 0, 1, 1, 1, 0, 1, 0]
    assert np.linalg.norm(namespace["pixels"]) == pytest.approx(math.sqrt(5))
    assert 28 * 28 == 784


def test_update_step(run_chapter):
    namespace = run_chapter("ch07")
    assert namespace["new_weights"] == pytest.approx([0.48, -0.96, 1.9])
    # 움직인 거리 = 학습률 * 그래디언트의 길이
    expected = 0.1 * np.linalg.norm(namespace["gradient"])
    assert np.linalg.norm(namespace["new_weights"] - namespace["weights"]) == pytest.approx(expected)


def test_exercise_solutions():
    assert (np.array([1, 2]) + np.array([3, -1])).tolist() == [4, 1]
    assert (3 * np.array([1, 2])).tolist() == [3, 6]
    assert np.linalg.norm([6, 8]) == 10
    assert (np.array([6, 8]) / 10).tolist() == [0.6, 0.8]
    assert np.linalg.norm(np.array([4, 5]) - np.array([1, 1])) == 5
    assert np.linalg.norm([1, 1, 1, 1]) == 2
