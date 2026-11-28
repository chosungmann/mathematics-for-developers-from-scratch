"""8장: 내적의 두 가지 정의, 코사인 유사도, 정사영에 관한 본문의 숫자를 확인한다."""

import math

import numpy as np
import pytest


def test_hand_calculation(run_chapter):
    namespace = run_chapter("ch08")
    assert namespace["total"] == 2 * 1 + 1 * 3 == 5
    assert namespace["a"] @ namespace["b"] == 5 == np.dot(namespace["a"], namespace["b"])


def test_two_definitions_agree(run_chapter):
    namespace = run_chapter("ch08")
    assert namespace["by_lengths"] == pytest.approx(5)
    assert np.degrees(namespace["angle"]) == pytest.approx(45)
    # 아무 화살표 쌍에서나 성립한다. 움직이는 그림 ch08_dot이 보여 주는 식.
    generator = np.random.default_rng(0)
    for _ in range(200):
        first, second = generator.uniform(-5, 5, size=(2, 2))
        angle = namespace["angle_between"](first, second)
        expected = np.linalg.norm(first) * np.linalg.norm(second) * np.cos(angle)
        assert first @ second == pytest.approx(expected)
    assert namespace["a"] @ namespace["a"] == pytest.approx(np.linalg.norm(namespace["a"]) ** 2)


def test_sign_of_the_dot_product():
    # 그림의 세 경우: 예각은 양수, 직각은 0, 둔각은 음수.
    base = np.array([3, 0])
    assert base @ np.array([2, 2]) == 6
    assert base @ np.array([0, 2]) == 0
    assert base @ np.array([-2, 2]) == -6


def test_cosine_similarity(run_chapter):
    cosine_similarity = run_chapter("ch08")["cosine_similarity"]
    assert cosine_similarity(np.array([3, 4]), np.array([4, 3])) == pytest.approx(24 / 25)
    assert cosine_similarity(np.array([1, 2]), np.array([10, 20])) == pytest.approx(1)
    assert cosine_similarity(np.array([1, 0]), np.array([0, 5])) == 0
    assert cosine_similarity(np.array([1, 2]), np.array([-1, -2])) == pytest.approx(-1)
    # 0.96은 약 16도에 해당한다.
    assert math.degrees(math.acos(0.96)) == pytest.approx(16.26, abs=0.01)


def test_word_vectors(run_chapter):
    namespace = run_chapter("ch08")
    words, cosine_similarity = namespace["words"], namespace["cosine_similarity"]
    assert cosine_similarity(words["고양이"], words["개"]) == pytest.approx(0.99, abs=0.005)
    assert cosine_similarity(words["고양이"], words["자동차"]) == pytest.approx(0.30, abs=0.005)
    assert cosine_similarity(words["개"], words["자동차"]) == pytest.approx(0.39, abs=0.005)


def test_projection(run_chapter):
    namespace = run_chapter("ch08")
    assert namespace["shadow_length"] == pytest.approx(4 / math.sqrt(2))
    assert namespace["shadow_length"] == pytest.approx(2.828, abs=1e-3)
    assert namespace["shadow"] == pytest.approx([2, 2])
    assert namespace["vector"] - namespace["shadow"] == pytest.approx([-1, 1])
    assert namespace["shadow"] @ (namespace["vector"] - namespace["shadow"]) == pytest.approx(0)


def test_pattern_detector(run_chapter):
    namespace = run_chapter("ch08")
    cross, pictures = namespace["cross"], namespace["pictures"]
    assert [int(cross @ picture) for picture in pictures.values()] == [5, 3, 0]
    assert [max(0, int(cross @ picture) - 4) for picture in pictures.values()] == [1, 0, 0]


def test_exercise_solutions(run_chapter):
    cosine_similarity = run_chapter("ch08")["cosine_similarity"]
    assert np.array([1, 2, 3]) @ np.array([4, 5, 6]) == 32
    assert np.array([1, 1]) @ np.array([1, -1]) == 0
    assert cosine_similarity(np.array([1, 0]), np.array([1, 1])) == pytest.approx(1 / math.sqrt(2))
    assert np.array([3, 4]) @ np.array([1, 0]) == 3
