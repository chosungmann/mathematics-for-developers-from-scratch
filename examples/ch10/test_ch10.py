"""10장: 행렬을 변환으로 보는 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import numpy as np
import pytest


def square_area_after(matrix):
    """단위 정사각형이 옮겨진 평행사변형의 넓이(신발끈 공식)."""
    corners = [matrix @ np.array(corner) for corner in [(0, 0), (1, 0), (1, 1), (0, 1)]]
    total = 0.0
    for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
        total += x1 * y2 - x2 * y1
    return abs(total) / 2


def test_columns_are_where_the_basis_vectors_go(run_chapter):
    namespace = run_chapter("ch10")
    A = namespace["A"]
    assert (A @ np.array([1, 0])).tolist() == A[:, 0].tolist() == [2, 1]
    assert (A @ np.array([0, 1])).tolist() == A[:, 1].tolist() == [-1, 1]
    assert (A @ np.array([3, 2])).tolist() == [4, 5]
    generator = np.random.default_rng(0)
    for _ in range(50):
        matrix = generator.uniform(-3, 3, size=(2, 2))
        x, y = generator.uniform(-3, 3, size=2)
        assert matrix @ np.array([x, y]) == pytest.approx(x * matrix[:, 0] + y * matrix[:, 1])


def test_gallery(run_chapter):
    transformations = run_chapter("ch10")["transformations"]
    point = np.array([2, 1])
    results = {name: (matrix @ point).tolist() for name, matrix in transformations.items()}
    assert results == {
        "그대로": [2, 1],
        "가로로 2배": [4, 1],
        "좌우 뒤집기": [-2, 1],
        "기울이기": [3, 1],
        "직각 회전": [-1, 2],
    }


def test_rotation(run_chapter):
    rotation = run_chapter("ch10")["rotation"]
    assert rotation(90) == pytest.approx(np.array([[0, -1], [1, 0]]), abs=1e-12)
    assert rotation(180) == pytest.approx(np.array([[-1, 0], [0, -1]]), abs=1e-12)
    assert rotation(30) @ np.array([2.0, 1.0]) == pytest.approx([1.232, 1.866], abs=1e-3)
    for degrees in range(0, 360, 15):
        for vector in ([2.0, 1.0], [-1.0, 3.0]):
            assert np.linalg.norm(rotation(degrees) @ np.array(vector)) == pytest.approx(np.linalg.norm(vector))
        # 회전은 넓이를 바꾸지 않는다.
        assert square_area_after(rotation(degrees)) == pytest.approx(1)


def test_area_factor_shown_in_the_figure(run_chapter):
    # 움직이는 그림은 넓이가 몇 배가 되는지를 |ad - bc|로 계산한다.
    generator = np.random.default_rng(1)
    for _ in range(50):
        (a, b), (c, d) = matrix = generator.uniform(-3, 3, size=(2, 2))
        assert square_area_after(matrix) == pytest.approx(abs(a * d - b * c))
    assert square_area_after(np.array([[2, 0], [0, 1]])) == 2
    assert square_area_after(np.array([[1, 1], [0, 1]])) == 1
    assert square_area_after(np.array([[1, 1], [1, 1]])) == 0


def test_collapse(run_chapter):
    flatten = run_chapter("ch10")["flatten"]
    outputs = [(flatten @ np.array(point)).tolist() for point in [(1, 0), (0, 1), (2, -1), (0.5, 0.5)]]
    assert outputs == [[1, 1], [1, 1], [1, 1], [1, 1]]


def test_shear_plot(run_chapter):
    namespace = run_chapter("ch10")
    assert (namespace["shear"] @ np.array([1, 3])).tolist() == [2.5, 3]
    # 기울이기는 세로 위치를 바꾸지 않는다.
    assert namespace["moved"][:, 1].tolist() == namespace["corners"][:, 1].tolist()


def test_layer_separates_exclusive_or(run_chapter):
    namespace = run_chapter("ch10")
    folded = []
    for inputs in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        folded.append(np.maximum(0, namespace["weights"] @ np.array(inputs) + namespace["bias"]).tolist())
    assert folded == [[0, 0], [1, 0], [1, 0], [2, 1]]
    # 접힌 뒤에는 직선 h1 - 2 h2 = 0.5 하나로 정답이 갈린다.
    scores = [h1 - 2 * h2 for h1, h2 in folded]
    assert [score > 0.5 for score in scores] == [False, True, True, False]


def test_exercise_solutions():
    stretch = np.array([[3, 0], [0, 2]])
    assert (stretch @ np.array([1, 1])).tolist() == [3, 2]
    assert square_area_after(stretch) == 6
    built = np.array([[2, -1], [1, 1]])
    assert (built @ np.array([1, 1])).tolist() == [1, 2]
    flatten = np.array([[1, 1], [1, 1]])
    assert (flatten @ np.array([1, 0])).tolist() == (flatten @ np.array([0, 1])).tolist() == [1, 1]
