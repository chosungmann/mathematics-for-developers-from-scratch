"""29장: 초기화와 정규화 층에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch29_expected.json").read_text())
HE = math.sqrt(2 / 100)


def test_identical_weights_stay_identical(run_chapter):
    namespace = run_chapter("ch29")
    gradient = namespace["gradient_first"]
    assert np.all(gradient == gradient[0])
    # 본문의 손 계산: 0.3 × (0.5 − 1 + 2) = 0.45, 출력 4 × 0.3 × 0.45 = 0.54,
    # 그래디언트 (0.54 − 1) × 0.3 = −0.138, 거기에 입력을 곱한다.
    assert namespace["hidden"][0] == pytest.approx([0.45] * 4)
    assert namespace["output"][0, 0] == pytest.approx(0.54)
    assert gradient[0] == pytest.approx([-0.138 * 0.5, -0.138 * -1.0, -0.138 * 2.0])
    # 한 걸음 가도 네 줄은 여전히 같다.
    updated = namespace["first"] - 0.1 * gradient
    assert np.all(updated == updated[0])


def test_forward_sizes(run_chapter):
    forward_sizes = run_chapter("ch29")["forward_sizes"]
    small, kept, large = forward_sizes(0.1), forward_sizes(HE), forward_sizes(0.2)
    # 이론: 층마다 sqrt(n × 분산 / 2)배. 0.1이면 0.7071배, 0.2이면 1.4142배.
    assert math.sqrt(100 * 0.1**2 / 2) == pytest.approx(0.7071, abs=5e-5)
    assert math.sqrt(100 * 0.2**2 / 2) == pytest.approx(1.4142, abs=5e-5)
    assert math.sqrt(100 * HE**2 / 2) == pytest.approx(1)
    # 폭이 100으로 유한해서 층마다 몇 퍼센트씩 어긋난다. 스무 층에서 두 배 안이면 맞는 것으로 본다.
    assert small[-1] == pytest.approx(0.7071**20, rel=1.0)
    assert large[-1] == pytest.approx(1.4142**20, rel=1.0)
    assert 0.5 < kept[-1] < 2
    assert small[-1] < 0.001 and large[-1] > 500
    # 본문이 인용하는 숫자.
    assert [float(f"{value:.3g}") for value in (small[0], small[19], kept[19], large[19])] == [0.701, 0.000612, 0.627, 642]
    assert 0.7071**20 == pytest.approx(0.00098, abs=5e-6)
    assert 1.4142**20 == pytest.approx(1024, rel=1e-3)


def test_variance_rule(run_chapter):
    namespace = run_chapter("ch29")
    sums, values = namespace["sums"], namespace["values"]
    predicted = 100 * 0.3**2 * np.mean(values**2)
    # 2만 개로 잰 분산의 상대 오차는 sqrt(2 / 20000) = 1%쯤이다. 세 배를 허용한다.
    assert np.var(sums) == pytest.approx(predicted, rel=0.03)
    assert np.mean(namespace["after"] ** 2) == pytest.approx(np.var(sums) / 2, rel=0.03)
    # 고르게 뽑은 −2 ~ 2의 제곱의 평균은 4/3.
    assert np.mean(values**2) == pytest.approx(4 / 3, rel=0.01)
    # 본문의 손 계산: 100 × 0.09 × 1.333 = 12.
    assert 100 * 0.09 * 4 / 3 == pytest.approx(12)


def test_backward_sizes(run_chapter):
    backward_sizes = run_chapter("ch29")["backward_sizes"]
    small, kept, large = backward_sizes(0.1), backward_sizes(HE), backward_sizes(0.2)
    assert small[0] < 0.01 and large[0] > 100
    assert 0.5 < kept[0] < 2
    assert [float(f"{value:.3g}") for value in (small[0], kept[0], large[0])] == [0.00101, 1.03, 1060]


def test_normalization_matches_pytorch(run_chapter):
    namespace = run_chapter("ch29")
    batch_norm, layer_norm, table = namespace["batch_norm"], namespace["layer_norm"], namespace["table"]
    assert (EXPECTED["batch_norm_epsilon"], EXPECTED["layer_norm_epsilon"]) == (1e-5, 1e-5)
    assert batch_norm(table) == pytest.approx(np.array(EXPECTED["batch_norm"]), abs=1e-12)
    assert layer_norm(table) == pytest.approx(np.array(EXPECTED["layer_norm"]), abs=1e-12)
    # 본문의 손 계산: (1, 2, 3)의 평균 2, 분산 2/3, 표준화하면 ±1.225.
    assert math.sqrt(3 / 2) == pytest.approx(1.225, abs=5e-4)
    assert layer_norm(table)[0] == pytest.approx([-1.225, 0, 1.225], abs=5e-4)
    # (4, 6, 8)은 (1, 2, 3)을 2배 하고 2를 더한 것이라 층 정규화의 결과가 같다.
    assert layer_norm(table)[1] == pytest.approx(layer_norm(table)[0], abs=1e-5)
    # 첫째 열 (1, 4, 7, 0): 평균 3, 분산 7.5.
    assert (np.mean(table[:, 0]), np.var(table[:, 0])) == (3, 7.5)
    assert batch_norm(table)[0, 0] == pytest.approx((1 - 3) / math.sqrt(7.5), abs=1e-5)


def test_he_initialization_matches_pytorch():
    assert EXPECTED["relu_gain"] == pytest.approx(math.sqrt(2))
    # PyTorch의 kaiming_normal_로 채운 20만 칸의 표준편차. 표준 오차는 0.1414 / sqrt(4e5) = 0.0002.
    assert EXPECTED["kaiming_normal_standard_deviation"] == pytest.approx(HE, abs=0.001)
    # 본문의 숫자: 입력이 64칸이면 0.177, 32칸이면 0.25, 100칸이면 0.141.
    assert math.sqrt(2 / 64) == pytest.approx(0.177, abs=5e-4)
    assert math.sqrt(2 / 32) == 0.25
    assert HE == pytest.approx(0.141, abs=5e-4)


def test_normalization_keeps_the_size(run_chapter):
    normalized_sizes = run_chapter("ch29")["normalized_sizes"]
    for deviation in (0.01, 0.1, HE, 0.2, 10.0):
        sizes = normalized_sizes(deviation)
        assert max(sizes) - min(sizes) < 0.1
        # 표준 정규분포에 ReLU를 씌운 것의 제곱의 평균은 1/2이라 크기는 0.707쯤이다.
        assert sizes[0] == pytest.approx(math.sqrt(0.5), abs=0.01)


def test_training_a_deep_network(run_chapter):
    train = run_chapter("ch29")["train"]
    assert train(lambda count: 0.01) == (2.3026, 2.3026)
    assert train(lambda count: math.sqrt(2 / count)) == (3.2959, 0.2031)
    assert train(lambda count: 0.5) == (26.7676, 2.3026)
    assert round(math.log(10), 4) == 2.3026


def test_why_the_two_bad_starts_fail():
    # 본문: 너무 작으면 그래디언트가 사라져 움직이지 못하고, 너무 크면 첫 걸음들이
    # 가운데 층의 칸을 모두 꺼 버린다. train을 고쳐 가중치를 꺼내서 확인한다.
    import contextlib
    import io

    examples = Path(__file__).resolve().parent
    namespace = {"__name__": "__main__", "np": np}
    source = (examples / "train_deep.py").read_text(encoding="utf-8")
    ending = "    return round(losses[0], 4), round(np.mean(losses[-100:]), 4)"
    assert ending in source
    with contextlib.redirect_stdout(io.StringIO()):
        # 함수의 정의까지만 실행한다(끝의 반복문은 돌려주는 값이 둘이라고 가정한다).
        exec(source[: source.index("for name, rule in")].replace(ending, "    return weights"), namespace)
    images = namespace["images"]

    def last_hidden(weights):
        values = images
        for weight in weights[:-1]:
            values = np.maximum(0, values @ weight.T)
        return values

    start = np.random.default_rng(0).normal(size=(32, 64))  # train이 처음 뽑는 난수와 같다
    small = namespace["train"](lambda count: 0.01)
    # 500걸음을 걸어도 첫 층의 가중치가 처음 값에서 거의 움직이지 않았다.
    assert np.max(np.abs(small[0] - 0.01 * start)) < 1e-6
    large = namespace["train"](lambda count: 0.5)
    assert np.all(last_hidden(large) == 0)
    good = namespace["train"](lambda count: math.sqrt(2 / count))
    assert np.mean(last_hidden(good) > 0) > 0.2


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch29")
    # 1. sqrt(2 / 512) = 1/16.
    assert math.sqrt(2 / 512) == 0.0625
    # 2. 층마다 sqrt(2)배, 열 층이면 32배. 본문의 실험에서 10층의 크기는 28.4.
    assert math.sqrt(100 * 0.2**2 / 2) == pytest.approx(math.sqrt(2))
    assert math.sqrt(2) ** 10 == pytest.approx(32)
    assert float(f"{namespace['forward_sizes'](0.2)[9]:.3g}") == 28.4
    # 3. 10배 한 것은 정규화하면 같다.
    layer_norm = namespace["layer_norm"]
    assert layer_norm(np.array([[10.0, 20.0, 30.0]]))[0] == pytest.approx([-1.225, 0, 1.225], abs=5e-4)
    # 4. 배치가 1이면 배치 정규화의 결과는 전부 0이고, 층 정규화는 그대로다.
    table = namespace["table"]
    assert np.all(namespace["batch_norm"](table[:1]) == 0)
    assert layer_norm(table[:1]) == pytest.approx(layer_norm(table)[:1])
    # 5. 층이 둘이면 0.5도 학습되고, 0.01은 여전히 제자리다.
    train = namespace["train"]
    assert train(lambda count: 0.5, depth=2)[1] == pytest.approx(0.17, abs=0.005)
    assert train(lambda count: math.sqrt(2 / count), depth=2)[1] == pytest.approx(0.16, abs=0.005)
    assert train(lambda count: 0.01, depth=2)[1] == pytest.approx(2.30, abs=0.005)
