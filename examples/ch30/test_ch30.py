"""30장: 규제에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch30_expected.json").read_text())
# 움직이는 그림 ch30_strength를 브라우저에서 확인할 때 대조할 값: λ = 0.01일 때의
# 학습 오차, 새 데이터에서의 오차의 기댓값, 계수의 크기.
FIGURE_VALUES = [0.017549, 0.058537, 4.034406]
# 연습 문제 5: 늘 0을 예측할 때의 시험 오차.
EXERCISE_FIVE = 0.51


def test_overfitting_polynomial(run_chapter):
    namespace = run_chapter("ch30")
    fit, error = namespace["fit"], namespace["error"]
    train = (namespace["train_x"], namespace["train_y"])
    test = (namespace["test_x"], namespace["test_y"])
    results = {degree: (error(fit(degree), *train), error(fit(degree), *test)) for degree in (1, 3, 9)}
    assert [round(value, 4) for value in results[1]] == [0.2016, 0.2914]
    assert [round(value, 4) for value in results[3]] == [0.0215, 0.0845]
    assert [round(value, 4) for value in results[9]] == [0.0041, 0.9133]
    # 차수를 올리면 학습 오차는 줄기만 한다. 시험 오차는 줄었다가 다시 커진다.
    assert results[1][0] > results[3][0] > results[9][0]
    assert results[3][1] < results[1][1] < results[9][1]
    # 잡음의 분산 0.2² = 0.04보다 시험 오차를 낮출 수는 없다.
    assert 0.2**2 == pytest.approx(0.04)
    assert min(value[1] for value in results.values()) > 0.04
    # fit은 제곱 오차의 합 + λ × 계수의 제곱의 합을 가장 작게 한다: 그 그래디언트가 0이다.
    powers = namespace["powers"]
    features = powers(namespace["train_x"], 9)
    for strength in (0.001, 0.01, 1.0):
        weights = fit(9, strength)
        gradient = 2 * features.T @ (features @ weights - namespace["train_y"]) + 2 * strength * weights
        assert np.max(np.abs(gradient)) < 1e-8


def test_regularization_strength(run_chapter):
    namespace = run_chapter("ch30")
    fit, error = namespace["fit"], namespace["error"]
    test = (namespace["test_x"], namespace["test_y"])
    errors = [error(fit(9, strength), *test) for strength in (0, 0.0001, 0.001, 0.01, 0.1, 1)]
    assert [round(value, 4) for value in errors] == [0.9133, 0.1918, 0.0813, 0.064, 0.0954, 0.2382]
    sizes = [np.sqrt(np.sum(fit(9, strength) ** 2)) for strength in (0, 0.0001, 0.001, 0.01, 0.1, 1)]
    assert sizes == sorted(sizes, reverse=True)
    assert round(sizes[0], 2) == 144.0 and round(sizes[3], 2) == 4.03
    best = int(np.argmin(namespace["test_errors"]))
    assert round(namespace["strengths"][best], 4) == 0.0052
    assert round(namespace["test_errors"][best], 4) == 0.0595
    # 본문: 14배 줄었다 (0.9133 / 0.064).
    assert 0.9133 / 0.064 == pytest.approx(14.3, abs=0.05)


def test_weight_decay_step(run_chapter):
    namespace = run_chapter("ch30")
    assert namespace["with_penalty"] == pytest.approx(namespace["shrink_then_step"])
    # 본문의 손 계산: 2 − 0.1 × (0.3 + 2 × 0.05 × 2) = 2 − 0.05 = 1.95.
    assert 2 - 0.1 * (0.3 + 2 * 0.05 * 2) == pytest.approx(1.95)
    assert 0.99 * 2 - 0.1 * 0.3 == pytest.approx(1.95)
    assert namespace["with_penalty"] == pytest.approx([1.95, -0.97, 0.485])
    # PyTorch의 SGD(weight_decay=d)는 그래디언트에 d × w를 더한다. 본문의 λ로는 d = 2λ.
    assert EXPECTED["sgd_weight_decay_step"] == pytest.approx([1.95, -0.97, 0.485], abs=1e-12)
    # 0.99를 100번 곱하면 0.366.
    assert 0.99**100 == pytest.approx(0.366, abs=5e-4)


def test_sparse_weights(run_chapter):
    descend = run_chapter("ch30")["descend"]
    plain, ridge, lasso = descend("없음"), descend("L2"), descend("L1")
    assert np.sum(plain == 0) == 0 and np.sum(ridge == 0) == 0
    assert np.flatnonzero(lasso == 0).tolist() == [1, 2, 4, 5, 6]
    assert np.round(lasso, 2).tolist() == [2.73, 0, 0, -1.77, 0, 0, 0, 0.77]
    # L2는 모든 칸을 0 쪽으로 줄이지만 0으로 만들지는 않는다.
    assert np.all(np.abs(ridge[[0, 3, 7]]) < np.abs(plain[[0, 3, 7]]))
    # 본문의 손 계산: 한 걸음에 L1이 줄이는 양은 0.05 × 0.4 = 0.02로 늘 같다.
    assert 0.05 * 0.4 == pytest.approx(0.02)
    assert 0.05 * 2 * 0.4 * 3 == pytest.approx(0.12)
    assert 0.05 * 2 * 0.4 * 0.01 == pytest.approx(0.0004)


def test_dropout(run_chapter):
    namespace = run_chapter("ch30")
    dropout = namespace["dropout"]
    generator = np.random.default_rng(1)
    values = generator.normal(size=(1000, 50))
    assert dropout(values, 0.5, generator, training=False) is values
    dropped = dropout(values, 0.5, generator)
    assert set(np.unique(np.round(dropped[values != 0] / values[values != 0], 6))) == {0.0, 2.0}
    # 살아남은 칸을 키우기 때문에 평균이 유지된다. 5만 칸이면 표준 오차가 0.01쯤이다.
    for rate in (0.2, 0.5, 0.8):
        ones = dropout(np.ones(50_000), rate, generator)
        assert np.mean(ones) == pytest.approx(1, abs=0.03)
        assert np.mean(ones == 0) == pytest.approx(rate, abs=0.01)
        assert np.max(ones) == pytest.approx(1 / (1 - rate))
    # PyTorch의 드롭아웃도 살아남은 칸을 1 / (1 − p)배로 키우고, eval 모드에서는 그대로 둔다.
    assert EXPECTED["dropout_training_values"] == [0.0, 2.0]
    assert EXPECTED["dropout_evaluation_values"] == [1.0]
    # 본문의 손 계산: 0.5의 확률로 0, 0.5의 확률로 2이면 기댓값은 1.
    assert 0.5 * 0 + 0.5 * 2 == 1


def test_small_data_experiment(run_chapter):
    train = run_chapter("ch30")["train"]
    results = [train(), train(decay=0.005), train(rate=0.5), train(decay=0.005, rate=0.5)]
    assert [seen for seen, new in results] == [1.0, 1.0, 1.0, 1.0]
    assert [round(new, 3) for seen, new in results] == [0.903, 0.918, 0.912, 0.925]
    # 28장: 1,500장으로 학습했을 때는 97.3%였다.
    assert all(new < 0.973 for seen, new in results)


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch30")
    powers, truth = namespace["powers"], namespace["truth"]
    train_x = np.round(namespace["train_x"], 4)
    train_y = np.round(namespace["train_y"], 4)
    assert train_x.tolist() == [-0.9945, -0.9669, -0.9181, -0.4604, 0.0872, 0.2133, 0.2739, 0.459, 0.6265, 0.6317, 0.8255, 0.8701]
    assert train_y.tolist() == [-0.4822, -0.1474, -0.5038, -1.1387, 0.1618, 0.5577, 0.8405, 1.2002, 0.8963, 1.1889, 0.3881, 0.467]
    features = np.vstack([powers(train_x, 9), np.sqrt(0.01) * np.eye(10)])
    weights = np.linalg.lstsq(features, np.concatenate([train_y, np.zeros(10)]), rcond=None)[0]
    grid = np.linspace(-1, 1, 200)
    training = np.mean((powers(train_x, 9) @ weights - train_y) ** 2)
    fresh = 0.04 + np.mean((powers(grid, 9) @ weights - truth(grid)) ** 2)
    values = [round(float(value), 6) for value in (training, fresh, np.sqrt(np.sum(weights**2)))]
    assert values == FIGURE_VALUES


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch30")
    # 1. w = (3, −4): L2 노름 5, 제곱의 합 25, L1 노름 7.
    weights = np.array([3.0, -4.0])
    assert (np.sqrt(np.sum(weights**2)), np.sum(weights**2), np.sum(np.abs(weights))) == (5, 25, 7)
    # 2. 학습률 0.1, λ = 0.01이면 매 걸음 0.998배. 1000걸음이면 0.135배.
    assert 1 - 2 * 0.1 * 0.01 == pytest.approx(0.998)
    assert 0.998**1000 == pytest.approx(0.135, abs=5e-4)
    # 3. 드롭아웃 비율 0.2: 살아남은 칸은 1.25배, 기댓값은 그대로.
    assert 1 / (1 - 0.2) == pytest.approx(1.25)
    assert 0.8 * 1.25 == pytest.approx(1)
    # 4. 11차식은 점 12개를 모두 지난다.
    fit, error = namespace["fit"], namespace["error"]
    assert error(fit(11), namespace["train_x"], namespace["train_y"]) < 1e-12
    assert error(fit(11), namespace["test_x"], namespace["test_y"]) > 1000
    # 5. λ가 아주 크면 모든 계수가 0에 가까워져 늘 0을 예측한다. 그때의 오차는 정답의 제곱의 평균.
    weights = fit(9, 1e6)
    assert np.max(np.abs(weights)) < 1e-4
    assert error(weights, namespace["test_x"], namespace["test_y"]) == pytest.approx(np.mean(namespace["test_y"] ** 2), rel=1e-3)
    assert round(np.mean(namespace["test_y"] ** 2), 2) == EXERCISE_FIVE
