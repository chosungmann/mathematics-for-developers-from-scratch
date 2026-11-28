"""25장: 통계에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest


def test_mean_and_median(run_chapter):
    namespace = run_chapter("ch25")
    salaries, with_founder = namespace["salaries"], namespace["with_founder"]
    assert np.mean(salaries) == pytest.approx(25600 / 7)
    assert np.median(salaries) == 3600
    assert np.mean(with_founder) == 14450
    assert np.median(with_founder) == 3700
    # 본문: 여덟 명 중 일곱 명이 평균보다 적게 받는다.
    assert np.sum(with_founder < np.mean(with_founder)) == 7


def test_variance_by_hand(run_chapter):
    namespace = run_chapter("ch25")
    assert namespace["center"] == 3
    assert namespace["deviations"].tolist() == [-2, -1, 0, 1, 2]
    assert namespace["spread"] == 2
    assert math.sqrt(2) == pytest.approx(1.4142, abs=5e-5)
    # n - 1로 나누면 10 / 4 = 2.5. PyTorch의 기본값이 이것이다.
    assert np.var(namespace["xs"], ddof=1) == 2.5
    expected = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch25_expected.json").read_text())
    assert expected["torch_var"] == pytest.approx(2.5)
    assert expected["torch_std"] == pytest.approx(math.sqrt(2.5))
    assert expected["torch_var_correction_0"] == pytest.approx(2.0)


def test_dividing_by_one_less_removes_the_bias(run_chapter):
    namespace = run_chapter("ch25")
    # 이론값: n으로 나누면 평균이 (n - 1) / n = 0.8, n - 1로 나누면 1.
    # 십만 번 평균의 표준 오차는 0.002쯤이라 0.01을 허용한다.
    assert np.mean(namespace["divided_by_count"]) == pytest.approx(0.8, abs=0.01)
    assert np.mean(namespace["divided_by_one_less"]) == pytest.approx(1.0, abs=0.01)


def test_standardize(run_chapter):
    namespace = run_chapter("ch25")
    standardize, heights, scaled = namespace["standardize"], namespace["heights"], namespace["scaled"]
    assert np.mean(scaled) == pytest.approx(0, abs=1e-12)
    assert np.std(scaled) == pytest.approx(1)
    # 본문의 손 계산: (1, 2, 3, 4, 5)를 표준화하면 ±1.414, ±0.707, 0.
    by_hand = standardize(namespace["xs"])
    assert by_hand == pytest.approx([-1.4142, -0.7071, 0, 0.7071, 1.4142], abs=5e-5)
    # 표준화는 단위를 바꿔도 같은 결과를 낸다.
    assert standardize(heights / 100) == pytest.approx(scaled)
    # 표 전체를 넣으면 열마다 따로 한다.
    table = standardize(namespace["table"])
    assert np.mean(table, axis=0) == pytest.approx([0, 0, 0], abs=1e-12)
    assert np.std(table, axis=0) == pytest.approx([1, 1, 1])


def test_covariance_and_correlation(run_chapter):
    namespace = run_chapter("ch25")
    covariance, correlation = namespace["covariance"], namespace["correlation"]
    xs, ys = namespace["xs"], namespace["ys"]
    # 본문의 손 계산: 곱 (4, 0, 0, 0, 2), 합 6, 공분산 1.2, 분산 2와 1.2.
    assert ((xs - 3) * (ys - 4)).tolist() == [4, 0, 0, 0, 2]
    assert covariance(xs, ys) == pytest.approx(1.2)
    assert np.var(ys) == pytest.approx(1.2)
    assert correlation(xs, ys) == pytest.approx(1.2 / math.sqrt(2 * 1.2))
    assert correlation(xs, ys) == pytest.approx(0.7746, abs=5e-5)
    assert correlation(xs, ys) == pytest.approx(np.corrcoef(xs, ys)[0, 1])
    # 자기 자신과의 공분산은 분산이다.
    assert covariance(xs, xs) == pytest.approx(np.var(xs))
    # 직선 위의 점은 상관계수가 정확히 1 또는 -1.
    assert correlation(xs, 3 * xs + 7) == pytest.approx(1)
    assert correlation(xs, -0.5 * xs + 2) == pytest.approx(-1)
    # 상관계수는 표준화한 값의 곱의 평균이고, 가운데를 맞춘 벡터의 코사인 유사도다(8장).
    standardize = namespace["standardize"]
    assert np.mean(standardize(xs) * standardize(ys)) == pytest.approx(correlation(xs, ys))
    a, b = xs - np.mean(xs), ys - np.mean(ys)
    assert a @ b / (np.linalg.norm(a) * np.linalg.norm(b)) == pytest.approx(correlation(xs, ys))
    # U자 모양은 관계가 뚜렷한데도 상관계수가 0이다.
    line = namespace["line"]
    assert correlation(line, line**2) == pytest.approx(0, abs=1e-12)


def test_covariance_matrix(run_chapter):
    namespace = run_chapter("ch25")
    matrix, table = namespace["covariance_matrix"], namespace["table"]
    assert matrix.shape == (3, 3)
    assert matrix == pytest.approx(matrix.T)
    assert np.diag(matrix) == pytest.approx(np.var(table, axis=0))
    assert matrix[0, 1] == pytest.approx(namespace["covariance"](namespace["heights"], namespace["weights"]))
    # np.cov의 기본값은 n - 1로 나눈다.
    assert np.cov(table, rowvar=False) == pytest.approx(matrix * 200 / 199)
    correlations = namespace["standardized"].T @ namespace["standardized"] / len(table)
    assert np.diag(correlations) == pytest.approx([1, 1, 1])
    assert correlations == pytest.approx(np.corrcoef(table, rowvar=False))


def test_standardizing_helps_gradient_descent(run_chapter):
    namespace = run_chapter("ch25")
    fit, standardize = namespace["fit"], namespace["standardize"]
    heights, weights, best = namespace["heights"], namespace["weights"], namespace["best"]
    raw = fit(heights, weights, 0.00003)
    scaled = fit(standardize(heights), weights, 0.1)
    assert scaled == pytest.approx(best, abs=1e-6)
    assert raw > best + 5
    # 본문: 학습률을 조금만 더 키우면 발산한다. 안정한 한계는 1 / mean(x^2).
    limit = 1 / np.mean(heights**2)
    assert 0.00003 < limit < 0.00004
    assert fit(heights, weights, 0.00004, steps=200) > 1e6
    # 본문: 그대로 넣으면 십만 걸음을 가도 다 내려가지 못한다.
    assert fit(heights, weights, 0.00003, steps=100_000) > best + 1


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch25")
    covariance, correlation = namespace["covariance"], namespace["correlation"]
    # ch25_correlation의 처음 점 여덟 개. 그림을 확인할 때 대조할 값을 고정한다.
    xs = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0])
    ys = np.array([2.0, 1.5, 3.5, 3.0, 5.0, 4.5, 6.5, 6.0])
    assert covariance(xs, ys) == pytest.approx(3.625)
    assert round(correlation(xs, ys), 3) == 0.933
    # "U자" 버튼의 점들은 상관계수가 0이다.
    ys = np.array([7.0, 4.5, 2.5, 1.5, 1.5, 2.5, 4.5, 7.0])
    assert correlation(xs, ys) == pytest.approx(0, abs=1e-12)
    # ch25_outlier의 처음 점들: 평균 4, 중앙값 4. 마지막 점을 13으로 끌면 평균 5.
    points = np.array([2.0, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0])
    assert (np.mean(points), np.median(points)) == (4, 4)
    points[-1] = 13
    assert (np.mean(points), np.median(points)) == (5, 4)
    assert round(np.std(points), 2) == 3.39


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch25")
    covariance, correlation, standardize = namespace["covariance"], namespace["correlation"], namespace["standardize"]
    # 1. (2, 4, 4, 6)의 평균 4, 분산 2, 표준편차 1.414. 표준화하면 (-1.414, 0, 0, 1.414).
    values = np.array([2.0, 4.0, 4.0, 6.0])
    assert (np.mean(values), np.var(values)) == (4, 2)
    assert standardize(values) == pytest.approx([-1.4142, 0, 0, 1.4142], abs=5e-5)
    # 2. 시험 점수 평균 70, 표준편차 10에서 85점의 z-점수는 1.5.
    assert (85 - 70) / 10 == 1.5
    # 3. x = (1, 2, 3), y = (6, 4, 2): 공분산 -4/3, 상관계수 -1.
    first, second = np.array([1.0, 2.0, 3.0]), np.array([6.0, 4.0, 2.0])
    assert covariance(first, second) == pytest.approx(-4 / 3)
    assert correlation(first, second) == pytest.approx(-1)
    # 4. 모든 값에 10을 더해도 분산과 상관은 그대로, 2를 곱하면 분산은 4배, 상관은 그대로.
    xs, ys = namespace["xs"], namespace["ys"]
    assert np.var(xs + 10) == pytest.approx(np.var(xs))
    assert np.var(2 * xs) == pytest.approx(4 * np.var(xs))
    assert correlation(2 * xs + 10, ys) == pytest.approx(correlation(xs, ys))
