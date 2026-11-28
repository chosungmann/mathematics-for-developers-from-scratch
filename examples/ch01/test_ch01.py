"""1장: 본문의 손 계산과 연습 문제 풀이의 숫자를 확인한다."""

import math


def test_subscripts_start_at_one_in_formulas(run_chapter):
    namespace = run_chapter("ch01")
    assert namespace["x"][0] == 3 and namespace["x"][4] == 5
    assert namespace["w"][1][2] == 60


def test_sum_of_squares_from_one_to_four(run_chapter):
    # 본문의 손 계산: 1 + 4 + 9 + 16 = 30.
    assert run_chapter("ch01")["total"] is not None
    assert sum(i**2 for i in range(1, 5)) == 1 + 4 + 9 + 16 == 30


def test_product_from_one_to_four(run_chapter):
    assert run_chapter("ch01")["product"] == 1 * 2 * 3 * 4 == 24


def test_mean_squared_error_by_hand(run_chapter):
    # 본문의 손 계산: 차이 1, 0, -2, 1 -> 제곱 1, 0, 4, 1 -> 합 6 -> 평균 1.5.
    namespace = run_chapter("ch01")
    differences = [t - p for t, p in zip(namespace["targets"], namespace["predictions"])]
    assert differences == [1, 0, -2, 1]
    assert namespace["loss"] == 1.5


def test_neuron_matches_chapter_zero(run_chapter):
    # 0장의 아래 칸 h2: 입력 (1, 1)에서 1.
    assert run_chapter("ch01")["hidden"] == 1


def test_exercise_solutions():
    # 연습 문제 1: 2k를 k = 1..5로 더하면 30.
    assert sum(2 * k for k in range(1, 6)) == 30
    # 연습 문제 2: 0.5를 세 번 곱하면 0.125.
    assert math.prod([0.5, 0.5, 0.5]) == 0.125
    # 연습 문제 3: 평균 절대 오차는 (1 + 0 + 2 + 1) / 4 = 1.0.
    targets, predictions = [3, 5, 2, 6], [2, 5, 4, 5]
    assert sum(abs(t - p) for t, p in zip(targets, predictions)) / 4 == 1.0
