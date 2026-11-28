"""11장: 행렬곱, 단위행렬, 전치에 관한 본문의 숫자와 연습 문제 풀이를 확인한다."""

import numpy as np
import pytest


def test_hand_calculation_of_the_product(run_chapter):
    namespace = run_chapter("ch11")
    shear, turn = namespace["shear"], namespace["turn"]
    assert (shear @ turn).tolist() == [[1, -1], [1, 0]]
    assert (turn @ shear).tolist() == [[0, -1], [1, 1]]
    # 원소 하나: 앞 행렬의 행과 뒤 행렬의 열의 내적. 움직이는 그림도 이 식을 쓴다.
    product = shear @ turn
    for i in range(2):
        for j in range(2):
            assert product[i, j] == shear[i] @ turn[:, j]
    # 열의 눈: 곱의 j열은 앞 행렬이 뒤 행렬의 j열을 옮긴 것.
    for j in range(2):
        assert product[:, j].tolist() == (shear @ turn[:, j]).tolist()


def test_product_is_composition(run_chapter):
    namespace = run_chapter("ch11")
    assert namespace["one_by_one"].tolist() == namespace["all_at_once"].tolist() == [1, 2]
    assert (namespace["turn"] @ (namespace["shear"] @ namespace["point"])).tolist() == [-1, 3]
    generator = np.random.default_rng(0)
    for _ in range(50):
        A, B, C = generator.uniform(-2, 2, size=(3, 2, 2))
        x = generator.uniform(-2, 2, size=2)
        assert A @ (B @ x) == pytest.approx((A @ B) @ x)
        assert (A @ B) @ C == pytest.approx(A @ (B @ C))
        assert (A @ B).T == pytest.approx(B.T @ A.T)


def test_shapes(run_chapter):
    namespace = run_chapter("ch11")
    assert (namespace["first"] @ namespace["second"]).shape == (2, 4)
    with pytest.raises(ValueError):
        namespace["second"] @ namespace["first"]


def test_identity_and_inverse(run_chapter):
    namespace = run_chapter("ch11")
    assert namespace["identity"].tolist() == [[1, 0], [0, 1]]
    assert (namespace["undo"] @ namespace["shear"]).tolist() == [[1, 0], [0, 1]]
    assert (namespace["shear"] @ namespace["undo"]).tolist() == [[1, 0], [0, 1]]
    # NumPy가 구한 역행렬과 같다.
    assert np.linalg.inv(namespace["shear"]) == pytest.approx(namespace["undo"])
    with pytest.raises(np.linalg.LinAlgError):
        np.linalg.inv(np.array([[1.0, 1.0], [1.0, 1.0]]))


def test_transpose(run_chapter):
    namespace = run_chapter("ch11")
    assert namespace["table"].T.tolist() == [[1, 4], [2, 5], [3, 6]]
    assert namespace["table"].T.shape == (3, 2)
    assert namespace["column"].shape == (2, 1)
    assert (namespace["column"].T @ namespace["other"]).tolist() == [[5]]


def test_linear_layers_collapse_into_one(run_chapter):
    namespace = run_chapter("ch11")
    assert namespace["through_both"].tolist() == [-1, 12]
    assert namespace["combined"].tolist() == [[1, -1], [2, 5]]
    assert (namespace["combined"] @ namespace["inputs"]).tolist() == [-1, 12]


def test_pairwise_scores(run_chapter):
    namespace = run_chapter("ch11")
    scores, embedding = namespace["scores"], namespace["embedding"]
    assert scores.shape == (4, 4)
    for i in range(4):
        for j in range(4):
            assert scores[i, j] == pytest.approx(embedding[i] @ embedding[j])
    assert scores[0, 1] == pytest.approx(1.46)
    assert scores == pytest.approx(scores.T)


def test_exercise_solutions():
    A = np.array([[1, 2], [3, 4]])
    swap = np.array([[0, 1], [1, 0]])
    assert (A @ swap).tolist() == [[2, 1], [4, 3]]
    assert (swap @ A).tolist() == [[3, 4], [1, 2]]
    assert (np.ones((4, 2)) @ np.ones((2, 5))).shape == (4, 5)
    with pytest.raises(ValueError):
        np.ones((2, 5)) @ np.ones((4, 2))
    turn = np.array([[0, -1], [1, 0]])
    assert (turn @ turn).tolist() == [[-1, 0], [0, -1]]
