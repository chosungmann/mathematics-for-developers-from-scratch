"""12장: 신경망의 한 층에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import numpy as np
import pytest


def test_neuron_scores_and_boundary(run_chapter):
    namespace = run_chapter("ch12")
    weights, bias = namespace["weights"], namespace["bias"]
    scores = [float(weights @ np.array(p) + bias) for p in [(2, 2), (1, 1), (4, 0), (0, 0)]]
    assert scores == [2.0, -1.0, 0.0, -4.0]
    # 경계 위의 점: x2 = (4 - x1) / 2. 움직이는 그림도 이 직선을 그린다.
    for x1 in np.linspace(-5, 5, 11):
        assert weights @ np.array([x1, (4 - x1) / 2]) + bias == pytest.approx(0)
    # 가중치 벡터는 경계에 수직이다: 경계를 따라 가는 방향 (2, -1)과의 내적이 0.
    assert weights @ np.array([2.0, -1.0]) == 0
    # 경계에서 가중치 방향으로 한 걸음 가면 점수가 양수가 된다.
    assert weights @ (np.array([4.0, 0.0]) + weights) + bias > 0
    # 원점에서 경계까지의 거리는 |b| / ||w||.
    assert abs(bias) / np.linalg.norm(weights) == pytest.approx(1.789, abs=1e-3)


def test_layer_by_hand(run_chapter):
    namespace = run_chapter("ch12")
    # 본문의 손 계산: 입력 (1, 1)에서 z = (-1, 0, 1.5), 꺾으면 (0, 0, 1.5).
    assert namespace["z"].tolist() == [-1.0, 0.0, 1.5]
    assert namespace["a"].tolist() == [0.0, 0.0, 1.5]
    assert namespace["W"].shape == (3, 2) and namespace["b"].shape == (3,)


def test_batch_matches_one_by_one(run_chapter):
    namespace = run_chapter("ch12")
    assert namespace["all_at_once"].shape == (4, 3)
    assert namespace["all_at_once"].tolist() == [[2, 0, 2], [-1, 0, 1.5], [0, -4, 3], [-4, 0, 1]]
    assert np.array_equal(namespace["one_by_one"], namespace["all_at_once"])


def test_linear_class(run_chapter):
    namespace = run_chapter("ch12")
    layer = namespace["layer"]
    assert layer.weight.shape == (3, 2) and layer.bias.shape == (3,)
    assert layer.forward(namespace["X"]).shape == (4, 3)
    assert layer.parameter_count() == 9
    # 한 줄씩 계산한 것과 같다.
    for row, result in zip(namespace["X"], layer.forward(namespace["X"])):
        assert result == pytest.approx(layer.weight @ row + layer.bias)


def test_exclusive_or_as_one_batch(run_chapter):
    namespace = run_chapter("ch12")
    assert namespace["hidden"].tolist() == [[0, 0], [1, 0], [1, 0], [2, 1]]
    assert namespace["output"].shape == (4, 1)
    assert namespace["output"].reshape(4).tolist() == [0, 1, 1, 0]


def test_parameter_counts(run_chapter):
    assert run_chapter("ch12")["total"] == 109_386
    assert 784 * 128 + 128 == 100_480
    assert 128 * 64 + 64 == 8_256
    assert 64 * 10 + 10 == 650
    # 모양 계산기 그림이 쓰는 식.
    for inputs, outputs in [(2, 3), (5, 1), (784, 128)]:
        assert np.zeros((outputs, inputs)).size + np.zeros(outputs).size == inputs * outputs + outputs


def test_exercise_solutions():
    weights, bias = np.array([1.0, -1.0]), 0.0
    assert weights @ np.array([3.0, 1.0]) + bias > 0 > weights @ np.array([1.0, 3.0]) + bias
    assert weights @ np.array([2.0, 2.0]) + bias == 0
    assert 10 * 4 + 4 == 44
    assert (np.zeros((32, 10)) @ np.zeros((4, 10)).T).shape == (32, 4)
    assert 512 * 512 + 512 == 262_656
