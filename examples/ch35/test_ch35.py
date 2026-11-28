"""35장: 랭크와 저랭크 근사에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch35_expected.json").read_text())
# 움직이는 그림 ch35_low_rank를 브라우저에서 확인할 때 대조할 값: 그림의 큰 특잇값 넷,
# 칸의 합, 랭크 8 근사의 상대 오차.
FIGURE_VALUES = ([34.083502, 7.080777, 4.633617, 2.787735], 2051.0, 0.117842)
# 연습 문제 5: 그림의 상대 오차가 10% 아래로 내려가는 데 필요한 조각의 수.
NEEDED = 11


def test_times_table_has_rank_one(run_chapter):
    namespace = run_chapter("ch35")
    table = namespace["table"]
    assert table.shape == (9, 9) and table[6, 7] == 56
    assert np.linalg.matrix_rank(table) == 1 == EXPECTED["rank_of_times_table"]
    # 모든 줄이 첫째 줄의 몇 배다.
    for row in range(9):
        assert np.all(table[row] == (row + 1) * table[0])
    assert (table.size, 2 * 9) == (81, 18)


def test_rank_examples(run_chapter):
    namespace = run_chapter("ch35")
    ranks = [int(np.linalg.matrix_rank(matrix)) for matrix in namespace["examples"].values()]
    assert ranks == [3, 1, 1, 2]
    assert np.linalg.matrix_rank(namespace["product"]) == 2 == EXPECTED["rank_of_product"]
    assert (namespace["product"].size, namespace["tall"].size + namespace["wide"].size) == (48, 28)
    # 본문: m × n 행렬을 랭크 r로 쪼개면 숫자가 r(m + n)개.
    assert 2 * (6 + 8) == 28
    # 10장: 랭크가 모자란 2 × 2 행렬은 평면을 직선으로 접는다(행렬식이 0).
    assert np.linalg.det(np.array([[1.0, 2.0], [2.0, 4.0]])) == 0


def test_singular_values(run_chapter):
    namespace = run_chapter("ch35")
    matrix = namespace["matrix"]
    strengths = np.linalg.svd(matrix, compute_uv=False)
    assert strengths == pytest.approx(EXPECTED["singular_values"], abs=1e-12)
    # 본문의 손 계산: 특잇값의 제곱은 40과 10. 제곱의 합 50은 칸의 제곱의 합 16 + 9 + 25와 같다.
    assert strengths**2 == pytest.approx([40, 10])
    assert np.sum(matrix**2) == 50
    assert math.sqrt(40) == pytest.approx(6.3246, abs=5e-5) and math.sqrt(10) == pytest.approx(3.1623, abs=5e-5)
    assert namespace["first"] == pytest.approx(np.array([[2, -2], [4, -4]]))
    assert namespace["first"] + namespace["second"] == pytest.approx(matrix)
    assert np.linalg.norm(matrix - namespace["first"]) == pytest.approx(math.sqrt(10))
    assert np.linalg.matrix_rank(namespace["first"]) == 1


def test_first_piece_is_the_best_rank_one_approximation(run_chapter):
    namespace = run_chapter("ch35")
    matrix, first = namespace["matrix"], namespace["first"]
    best = np.linalg.norm(matrix - first)
    # 아무 랭크 1 행렬 2000개를 만들어, 각각 가장 알맞은 크기로 맞춰도 첫 조각보다 가깝지 않다.
    generator = np.random.default_rng(35)
    for _ in range(2000):
        candidate = np.outer(generator.normal(size=2), generator.normal(size=2))
        scale = np.sum(candidate * matrix) / np.sum(candidate**2)
        assert np.linalg.norm(matrix - scale * candidate) >= best - 1e-12


def test_picture(run_chapter):
    namespace = run_chapter("ch35")
    image, strengths, energy = namespace["image"], namespace["strengths"], namespace["energy"]
    assert image.shape == (64, 64)
    assert [round(float(value), 6) for value in strengths[:4]] == FIGURE_VALUES[0]
    assert round(float(image.sum()), 6) == FIGURE_VALUES[1]
    assert [round(float(100 * energy[count - 1]), 3) for count in (1, 2, 4, 8, 16)] == [91.307, 95.248, 97.546, 98.611, 99.514]
    low_rank = namespace["low_rank"]
    errors = [np.linalg.norm(image - low_rank(count)) / np.linalg.norm(image) for count in (1, 4, 16, 64)]
    assert [round(float(100 * error), 2) for error in errors] == [29.48, 15.67, 6.97, 0.0]
    assert round(float(np.linalg.norm(image - low_rank(8)) / np.linalg.norm(image)), 6) == FIGURE_VALUES[2]
    # 오차는 버린 특잇값들의 제곱의 합의 제곱근이다.
    for count in (1, 4, 16):
        assert np.linalg.norm(image - low_rank(count)) == pytest.approx(math.sqrt(np.sum(strengths[count:] ** 2)))
        assert np.linalg.matrix_rank(low_rank(count)) == count
    # 본문의 손 계산: 저장할 숫자 k(64 + 64 + 1). 31개까지는 원래보다 적고, 32개부터는 많다.
    assert [count * 129 for count in (1, 4, 16, 64)] == [129, 516, 2064, 8256]
    assert 31 * 129 < 4096 < 32 * 129


def test_principal_direction(run_chapter):
    namespace = run_chapter("ch35")
    main, spreads, centered = namespace["main"], namespace["spreads"], namespace["centered"]
    assert round(float(main[1] / main[0]), 3) == 1.145
    # 첫 방향으로 내려 놓은 값의 분산이 어느 방향보다 크다(1도 간격으로 확인).
    largest = np.var(centered @ main)
    for degree in range(180):
        direction = np.array([math.cos(math.radians(degree)), math.sin(math.radians(degree))])
        assert np.var(centered @ direction) <= largest + 1e-9
    assert spreads[0] ** 2 / 200 == pytest.approx(largest)
    # 두 방향의 분산을 더하면 키의 분산 + 몸무게의 분산이다(25장의 공분산 행렬의 대각선).
    assert np.sum(spreads**2) / 200 == pytest.approx(np.var(centered[:, 0]) + np.var(centered[:, 1]))
    assert round(float(spreads[0] ** 2 / np.sum(spreads**2)), 3) == 0.886


def test_lora(run_chapter):
    namespace = run_chapter("ch35")
    adapt, frozen, change = namespace["adapt"], namespace["frozen"], namespace["change"]
    assert np.linalg.matrix_rank(change) == 2
    before = np.mean((namespace["inputs"] @ frozen.T - namespace["targets"]) ** 2)
    results = {rank: adapt(rank) for rank in (1, 2, 4)}
    assert [results[rank][1] for rank in (1, 2, 4)] == [64, 128, 256]
    assert results[1][0] == pytest.approx(0.027258, abs=5e-7)
    assert results[2][0] < 1e-12 and results[4][0] < 1e-12
    assert results[1][0] < before
    # 본문의 손 계산: 2 × 32 × 2 = 128, 32 × 32 = 1024, 8분의 1.
    assert 2 * 32 * 2 == 128 and 32 * 32 == 1024 and 1024 // 128 == 8
    # 본문의 숫자: d = 768, r = 8이면 12,288개로 전체 589,824개의 2.1%.
    assert 2 * 768 * 8 == 12_288 and 768 * 768 == 589_824
    assert 12_288 / 589_824 == pytest.approx(0.021, abs=5e-4)


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch35")
    # 1. [[1, 2, 3], [2, 4, 6]]은 랭크 1, [[1, 0], [0, 1], [1, 1]]은 랭크 2.
    assert np.linalg.matrix_rank(np.array([[1.0, 2.0, 3.0], [2.0, 4.0, 6.0]])) == 1
    assert np.linalg.matrix_rank(np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])) == 2
    # 2. 1000 × 1000을 랭크 10으로: 20,000개, 50분의 1.
    assert 10 * (1000 + 1000) == 20_000 and 1_000_000 // 20_000 == 50
    # 3. 특잇값이 (10, 1, 0.1)이면 첫 조각이 제곱의 합의 99%.
    assert 100 / (100 + 1 + 0.01) == pytest.approx(0.990, abs=5e-4)
    # 4. d = 4096, r = 16: 131,072개, 전체의 0.78%.
    assert 2 * 4096 * 16 == 131_072
    assert 131_072 / 4096**2 == pytest.approx(0.0078, abs=5e-5)
    # 5. 그림에서 오차를 10% 아래로 낮추려면 조각이 11개 필요하다.
    image, low_rank = namespace["image"], namespace["low_rank"]
    errors = [np.linalg.norm(image - low_rank(count)) / np.linalg.norm(image) for count in range(1, 20)]
    assert next(count for count, error in enumerate(errors, start=1) if error < 0.10) == NEEDED
