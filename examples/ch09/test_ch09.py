"""9장: 행렬과 벡터의 곱에 관한 본문의 숫자와 연습 문제 풀이를 확인한다."""

import numpy as np
import pytest


def test_matrix_basics(run_chapter):
    W = run_chapter("ch09")["W"]
    assert W.shape == (3, 2)
    assert W[1, 1] == 3
    assert W[0].tolist() == [2, 1]
    assert W[:, 0].tolist() == [2, 0, 1]


def test_hand_calculation_of_matrix_times_vector(run_chapter):
    namespace = run_chapter("ch09")
    # 본문: 2*1 + 1*2 = 4, 0*1 + 3*2 = 6, 1*1 + (-1)*2 = -1
    assert [int(value) for value in namespace["result"]] == [4, 6, -1]
    assert (namespace["W"] @ namespace["x"]).tolist() == [4, 6, -1]
    assert (namespace["W"] @ namespace["x"]).shape == (3,)


def test_column_view(run_chapter):
    namespace = run_chapter("ch09")
    assert namespace["combination"].tolist() == [4, 6, -1]
    # 아무 행렬과 벡터에서나 두 관점은 같은 값을 낸다. 움직이는 그림도 이 식을 쓴다.
    generator = np.random.default_rng(0)
    for _ in range(50):
        matrix = generator.integers(-5, 6, size=(3, 2))
        vector = generator.integers(-5, 6, size=2)
        by_rows = [row @ vector for row in matrix]
        by_columns = vector[0] * matrix[:, 0] + vector[1] * matrix[:, 1]
        assert (matrix @ vector).tolist() == by_rows == by_columns.tolist()


def test_shape_mismatch_raises(run_chapter):
    namespace = run_chapter("ch09")
    with pytest.raises(ValueError):
        namespace["W"] @ namespace["too_long"]


def test_network_of_chapter_zero_as_matrices(run_chapter):
    namespace = run_chapter("ch09")
    outputs = []
    for inputs in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        hidden = np.maximum(0, namespace["hidden_weights"] @ np.array(inputs) + namespace["hidden_bias"])
        outputs.append(int(namespace["output_weights"] @ hidden))
    assert outputs == [0, 1, 1, 0]
    # 본문의 손 계산: 입력 (1, 1)에서 가운데 층은 (2, 1).
    hidden = np.maximum(0, namespace["hidden_weights"] @ np.array([1, 1]) + namespace["hidden_bias"])
    assert hidden.tolist() == [2, 1]


def test_embedding_lookup(run_chapter):
    namespace = run_chapter("ch09")
    assert namespace["embedding"].shape == (4, 3)
    assert namespace["index"] == 2
    assert namespace["embedding"][2].tolist() == [0.1, 0.2, 0.9]


def test_exercise_solutions():
    assert (np.array([[1, 2], [3, 4]]) @ np.array([1, 1])).tolist() == [3, 7]
    assert (np.ones((2, 3)) @ np.ones(3)).shape == (2,)
    with pytest.raises(ValueError):
        np.ones((2, 3)) @ np.ones(2)
    assert (np.array([[1, 0], [0, 1]]) @ np.array([5, 7])).tolist() == [5, 7]
    assert (np.array([[1, 2], [3, 4]]) @ np.array([2, 0])).tolist() == [2, 6]
