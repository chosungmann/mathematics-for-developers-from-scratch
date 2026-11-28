"""13장: 텐서의 모양, 축, 브로드캐스팅에 관한 본문의 숫자와 그림이 쓰는 규칙을 확인한다."""

import numpy as np
import pytest


def broadcast(first, second):
    """움직이는 그림 ch13_broadcast가 쓰는 규칙. 맞지 않으면 None을 돌려준다.

    뒤에서부터 축을 맞춘다. 두 크기가 같거나 한쪽이 1이면 큰 쪽이 결과가 되고,
    한쪽에 축이 없으면 1로 본다.
    """
    result = []
    for offset in range(1, max(len(first), len(second)) + 1):
        a = first[-offset] if offset <= len(first) else 1
        b = second[-offset] if offset <= len(second) else 1
        if a != b and a != 1 and b != 1:
            return None
        result.append(max(a, b))
    return tuple(reversed(result))


def test_broadcast_rule_matches_numpy():
    generator = np.random.default_rng(0)
    checked_failures = 0
    for _ in range(2000):
        first = tuple(int(n) for n in generator.integers(1, 5, size=generator.integers(0, 4)))
        second = tuple(int(n) for n in generator.integers(1, 5, size=generator.integers(0, 4)))
        try:
            expected = np.broadcast_shapes(first, second)
        except ValueError:
            expected = None
            checked_failures += 1
        assert broadcast(first, second) == expected
    assert checked_failures > 100
    # 본문과 그림의 예.
    assert broadcast((4, 3), (3,)) == (4, 3)
    assert broadcast((4, 3), (4,)) is None
    assert broadcast((3, 1), (4,)) == (3, 4)
    assert broadcast((3, 1), (3,)) == (3, 3)
    assert broadcast((16, 3, 32, 32), (3, 1, 1)) == (16, 3, 32, 32)
    assert broadcast((8, 5, 64), (64,)) == (8, 5, 64)


def test_shapes_and_sizes(run_chapter):
    examples = run_chapter("ch13")["examples"]
    facts = {name: (tensor.shape, tensor.ndim, tensor.size) for name, tensor in examples.items()}
    assert facts["숫자 하나"] == ((), 0, 1)
    assert facts["벡터"] == ((3,), 1, 3)
    assert facts["컬러 그림 한 장"] == ((3, 32, 32), 3, 3072)
    assert facts["컬러 그림 16장"] == ((16, 3, 32, 32), 4, 49152)
    assert facts["단어 5개인 문장 8개"] == ((8, 5, 64), 3, 2560)


def test_axis(run_chapter):
    table = run_chapter("ch13")["table"]
    assert table.sum() == 21
    assert table.sum(axis=0).tolist() == [5, 7, 9]
    assert table.sum(axis=1).tolist() == [6, 15]
    assert table.mean(axis=0).tolist() == [2.5, 3.5, 4.5]
    assert table.sum(axis=1, keepdims=True).shape == (2, 1)


def test_reshape(run_chapter):
    namespace = run_chapter("ch13")
    assert namespace["numbers"].reshape(3, 4)[1].tolist() == [4, 5, 6, 7]
    assert namespace["numbers"].reshape(2, -1).shape == (2, 6)
    assert namespace["flat"].shape == (16, 784)
    with pytest.raises(ValueError):
        namespace["numbers"].reshape(5, 3)


def test_broadcasting_examples(run_chapter):
    namespace = run_chapter("ch13")
    assert (namespace["scores"] + namespace["bias"])[3].tolist() == [10, 20, 30]
    assert (namespace["column"] * namespace["row"]).tolist() == [[1, 2, 3, 4], [2, 4, 6, 8], [3, 6, 9, 12]]
    with pytest.raises(ValueError):
        namespace["scores"] + np.array([1, 2, 3, 4])


def test_pitfall(run_chapter):
    namespace = run_chapter("ch13")
    assert namespace["wrong"].shape == (3, 3)
    assert namespace["right"].tolist() == [-1.0, 0.0, 2.0]
    # 잘못된 표의 대각선에만 원하던 값이 있다.
    assert np.diag(namespace["wrong"]).tolist() == [-1.0, 0.0, 2.0]


def test_elementwise_and_matrix_product_differ(run_chapter):
    namespace = run_chapter("ch13")
    assert (namespace["A"] * namespace["B"]).tolist() == [[10, 40], [90, 160]]
    assert (namespace["A"] @ namespace["B"]).tolist() == [[70, 100], [150, 220]]


def test_centering(run_chapter):
    namespace = run_chapter("ch13")
    assert namespace["column_means"].tolist() == [171.0, 64.0]
    assert namespace["centered"][0].tolist() == [-1.0, -4.0]
    assert namespace["centered"].mean(axis=0) == pytest.approx([0, 0])


def test_exercise_solutions():
    assert np.zeros((32, 3, 224, 224)).size == 4_816_896
    table = np.array([[1, 2], [3, 4], [5, 6]])
    assert table.sum(axis=0).tolist() == [9, 12] and table.sum(axis=1).tolist() == [3, 7, 11]
    assert broadcast((5, 1), (1, 6)) == (5, 6)
    assert broadcast((2, 3), (2,)) is None
    assert broadcast((2, 3), (2, 1)) == (2, 3)
    assert np.zeros((10, 28, 28)).reshape(10, -1).shape == (10, 784)
