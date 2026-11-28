"""28장: 손글씨 숫자 분류기의 본문 숫자, 그래디언트, 그림이 쓰는 식, 연습 문제 풀이를 확인한다.

데이터는 scripts/download_data.py가 data/에 내려받는다.
"""

import json
import math
from pathlib import Path

import numpy as np
import pytest

# 본문이 인용하는 숫자와, 움직이는 그림을 브라우저에서 확인할 때 대조할 값.
TEST_ACCURACY, WRONG = 0.973, 8
FIGURE_VALUES = [2.29936892, 0.10091498, -0.03150627, -0.07933939, 0.11016413, 0.01531475, -0.22707935]
EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch28_expected.json").read_text())


def test_data(run_chapter):
    namespace = run_chapter("ch28")
    images, labels = namespace["images"], namespace["labels"]
    assert images.shape == (1797, 64) and labels.shape == (1797,)
    assert (images.min(), images.max()) == (0, 16)
    assert np.bincount(labels).tolist() == [178, 182, 177, 183, 181, 182, 181, 179, 174, 180]
    assert labels[:10].tolist() == list(range(10))
    assert namespace["train_inputs"].shape == (1500, 64)
    assert namespace["test_inputs"].shape == (297, 64)
    # 학습용과 시험용은 겹치지 않는다.
    assert len(set(namespace["train"]) & set(namespace["test"])) == 0
    assert len(set(namespace["train"]) | set(namespace["test"])) == 1797


def test_parameter_count():
    # 본문의 손 계산.
    assert 64 * 32 + 32 == 2080
    assert 32 * 10 + 10 == 330
    assert 2080 + 330 == 2410


def fresh_network(namespace):
    """학습 전의 가중치로 층 둘을 다시 만들어 이름 공간에 끼운다."""
    generator = np.random.default_rng(0)
    namespace["first"] = namespace["Linear"](64, 32, generator)
    namespace["second"] = namespace["Linear"](32, 10, generator)


def test_loss_before_training_is_near_log_ten(run_chapter):
    namespace = run_chapter("ch28")
    fresh_network(namespace)
    probabilities = namespace["forward"](namespace["train_inputs"])[1]
    assert probabilities.sum(axis=1) == pytest.approx(np.ones(1500))
    loss = namespace["cross_entropy"](probabilities, namespace["train_labels"])
    # 26장의 약속: 아무것도 모르는 모델의 손실은 log 10 = 2.303 근처다.
    assert round(loss, 4) == 2.2862
    assert loss == pytest.approx(math.log(10), abs=0.05)


def test_backward_matches_pytorch(run_chapter):
    namespace = run_chapter("ch28")
    fresh_network(namespace)
    inputs = np.random.default_rng(28).random((5, 64))
    answers = np.array(EXPECTED["answers"])
    hidden_scores, probabilities = namespace["forward"](inputs)
    assert namespace["cross_entropy"](probabilities, answers) == pytest.approx(EXPECTED["loss"], abs=1e-12)
    namespace["backward"](hidden_scores, probabilities, answers)
    gradients = {
        "first_weight": namespace["first"].gradient_weight,
        "first_bias": namespace["first"].gradient_bias,
        "second_weight": namespace["second"].gradient_weight,
        "second_bias": namespace["second"].gradient_bias,
    }
    # 같은 float64 계산이라 1e-12 안에서 같아야 한다.
    for name, gradient in gradients.items():
        assert np.linalg.norm(gradient) == pytest.approx(EXPECTED[name]["norm"], abs=1e-12)
        assert gradient.sum() == pytest.approx(EXPECTED[name]["sum"], abs=1e-12)
        assert gradient.ravel()[:6] == pytest.approx(EXPECTED[name]["first_entries"], abs=1e-12)


def test_backward_matches_numerical_gradient(run_chapter):
    namespace = run_chapter("ch28")
    fresh_network(namespace)
    forward, backward, cross_entropy = namespace["forward"], namespace["backward"], namespace["cross_entropy"]
    batch, answers = namespace["train_inputs"][:8], namespace["train_labels"][:8]
    backward(*forward(batch), answers)
    generator = np.random.default_rng(3)
    for layer in (namespace["first"], namespace["second"]):
        analytic = layer.gradient_weight.copy()
        for _ in range(20):
            row, column = generator.integers(layer.weight.shape[0]), generator.integers(layer.weight.shape[1])
            original = layer.weight[row, column]
            layer.weight[row, column] = original + 1e-6
            above = cross_entropy(forward(batch)[1], answers)
            layer.weight[row, column] = original - 1e-6
            below = cross_entropy(forward(batch)[1], answers)
            layer.weight[row, column] = original
            # 가운데 차분의 오차는 간격의 제곱(1e-12) 크기다. ReLU가 꺾이는 자리를 넘지 않는 한 1e-8이면 넉넉하다.
            assert (above - below) / 2e-6 == pytest.approx(analytic[row, column], abs=1e-8)
    assert namespace["numerical"] == pytest.approx(0.00302697, abs=5e-9)


def test_training_result(run_chapter):
    namespace = run_chapter("ch28")
    history = namespace["history"]
    assert len(history) == 30
    assert history[-1] < 0.1 < history[0]
    accuracy = namespace["accuracy"]
    assert accuracy(namespace["train_inputs"], namespace["train_labels"]) > 0.98
    # 본문이 인용하는 숫자.
    assert round(accuracy(namespace["test_inputs"], namespace["test_labels"]), 3) == TEST_ACCURACY
    assert len(namespace["wrong"]) == WRONG
    assert WRONG == round((1 - TEST_ACCURACY) * 297)
    # 연습 문제 4의 풀이: 늘 같은 답만 하면 열 중 하나쯤 맞힌다.
    assert np.mean(namespace["test_labels"] == 0) == pytest.approx(0.1, abs=0.03)


def test_interactive_figure_formulas(run_chapter):
    # 움직이는 그림 ch28_digits는 같은 신경망을 자바스크립트로 만든다. 사인 함수로 정한
    # 가중치와 입력으로 손실과 그래디언트 몇 칸을 계산해 두고, 브라우저에서 그림의
    # 함수(network.js의 lossAndGradients)가 같은 값을 내는지 대조한다.
    namespace = run_chapter("ch28")
    Linear, forward, backward = namespace["Linear"], namespace["forward"], namespace["backward"]
    first, second = Linear(64, 32, np.random.default_rng(0)), Linear(32, 10, np.random.default_rng(0))
    first.weight = 0.2 * np.sin(np.arange(32 * 64) * 0.7).reshape(32, 64)
    first.bias = 0.1 * np.cos(np.arange(32) * 1.3)
    second.weight = 0.2 * np.sin(np.arange(10 * 32) * 1.1 + 0.5).reshape(10, 32)
    second.bias = 0.1 * np.cos(np.arange(10) * 0.9)
    namespace["first"], namespace["second"] = first, second
    inputs = (0.5 + 0.5 * np.sin(np.arange(3 * 64) * 0.37)).reshape(3, 64)
    answers = np.array([2, 7, 5])
    hidden_scores, probabilities = forward(inputs)
    loss = namespace["cross_entropy"](probabilities, answers)
    backward(hidden_scores, probabilities, answers)
    values = [loss, probabilities[0, 2], first.gradient_weight[0, 0], first.gradient_weight[5, 9], first.gradient_bias[3], second.gradient_weight[2, 4], second.gradient_bias[7]]
    assert [round(float(value), 8) for value in values] == FIGURE_VALUES


def run_variant(edit_train=None, edit_backward=None, edit_network=None):
    """예제 몇 줄을 고쳐서 학습까지 실행하고, 손실의 기록과 시험용 정확도를 돌려준다."""
    import contextlib
    import io

    import matplotlib.pyplot as plt

    examples = Path(__file__).resolve().parent
    edits = {"train.py": edit_train, "backward.py": edit_backward, "network.py": edit_network}
    namespace = {"__name__": "__main__"}
    plt.show = lambda *arguments, **keywords: plt.close("all")
    for name in (examples / "order.txt").read_text(encoding="utf-8").split():
        source = (examples / name).read_text(encoding="utf-8")
        if edits.get(name) is not None:
            old, new = edits[name]
            assert old in source
            source = source.replace(old, new)
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(source, name, "exec"), namespace)
        if name == "train.py":
            break
    return namespace["history"], namespace["accuracy"](namespace["test_inputs"], namespace["test_labels"])


LEARNING_RATE_LINE = "learning_rate, batch_size = 0.1, 32"


def test_exercise_solutions():
    # 1. 가운데 층이 16칸이면 매개변수 1,210개이고 정확도는 거의 그대로다.
    assert 16 * 64 + 16 + 10 * 16 + 10 == 1210
    layers = ("first = Linear(64, 32, generator)\nsecond = Linear(32, 10, generator)", "first = Linear(64, 16, generator)\nsecond = Linear(16, 10, generator)")
    history, accuracy = run_variant(edit_network=layers)
    assert round(accuracy, 3) == 0.98
    # 2. 1500 = 23 × 64 + 28.
    assert divmod(1500, 64) == (23, 28)
    assert divmod(1500, 32) == (46, 28)
    assert 47 * 30 == 1410
    # 3. 학습률 1.0은 더 빠르고, 0.001은 너무 느리다.
    history, accuracy = run_variant(edit_train=(LEARNING_RATE_LINE, "learning_rate, batch_size = 1.0, 32"))
    assert (round(history[0], 2), round(history[-1], 3), round(accuracy, 3)) == (0.80, 0.005, 0.98)
    history, accuracy = run_variant(edit_train=(LEARNING_RATE_LINE, "learning_rate, batch_size = 0.001, 32"))
    assert (round(history[-1], 2), round(accuracy, 2)) == (2.21, 0.26)
    history, accuracy = run_variant(edit_train=(LEARNING_RATE_LINE, "learning_rate, batch_size = 3.2, 32"))
    assert history[-1] > 2.3 and accuracy < 0.15
    # 5. 평균으로 나누는 줄을 지우면 학습률 3.2와 같은 꼴이 된다.
    divide = ("    gradient_scores /= count  # 손실이 평균이므로 N으로 나눈다\n", "")
    history, accuracy = run_variant(edit_backward=divide)
    assert history[-1] > 2.3 and round(accuracy, 2) == 0.08


def test_hand_calculation_of_the_starting_gradient(run_chapter):
    namespace = run_chapter("ch28")
    fresh_network(namespace)
    batch, answers = namespace["train_inputs"][:4], namespace["train_labels"][:4]
    probabilities = namespace["forward"](batch)[1]
    assert answers[0] == 6
    assert np.round(probabilities[0], 3).tolist() == [0.099, 0.109, 0.087, 0.106, 0.103, 0.093, 0.096, 0.104, 0.1, 0.102]
    assert round(0.096 - 1, 3) == -0.904


def test_a_huge_learning_rate_switches_every_hidden_unit_off():
    # 연습 3의 풀이: 학습률 3.2에서는 가운데 층의 칸이 모두 꺼져서 더 배우지 못한다.
    import contextlib
    import io

    examples = Path(__file__).resolve().parent
    namespace = {"__name__": "__main__"}
    for name in ("load_digits.py", "prepare.py", "network.py", "forward.py", "backward.py", "train.py"):
        source = (examples / name).read_text(encoding="utf-8").replace(LEARNING_RATE_LINE, "learning_rate, batch_size = 3.2, 32")
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(source, name, "exec"), namespace)
    hidden_scores = namespace["forward"](namespace["train_inputs"])[0]
    assert np.all(hidden_scores <= 0)
