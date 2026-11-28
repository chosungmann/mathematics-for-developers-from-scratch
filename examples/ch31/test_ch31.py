"""31장: 학습률 스케줄, 워밍업, 클리핑에 관한 본문의 숫자, 그림이 쓰는 식, 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch31_expected.json").read_text())


def test_noisy_bowl(run_chapter):
    namespace = run_chapter("ch31")
    runs = namespace["runs"]
    large, small, decayed = runs["large (0.3)"], runs["small (0.01)"], runs["large to small"]
    # 큰 학습률은 빨리 내려가지만 높은 데서 흔들리고, 작은 학습률은 느리지만 낮은 데까지 간다.
    assert large[19] < 1 < small[19]
    assert np.mean(large[-100:]) > 10 * np.mean(small[-100:])
    # 줄여 가면 둘의 좋은 점을 모두 갖는다.
    assert decayed[19] < 1 and np.mean(decayed[-100:]) <= np.mean(small[-100:])
    # 이론: 학습률 η에서 손실은 평균적으로 η / (2 − η) 근처에서 흔들린다(차원이 2, 잡음의 분산 1).
    # 100걸음의 평균은 그 값의 절반에서 두 배 사이에 든다.
    assert 0.3 / (2 - 0.3) == pytest.approx(0.176, abs=5e-4)
    assert 0.5 * 0.176 < np.mean(large[-100:]) < 2 * 0.176
    assert 0.01 / (2 - 0.01) == pytest.approx(0.005, abs=5e-4)
    # 본문이 인용하는 숫자.
    assert [round(float(np.mean(losses[-100:])), 4) for losses in (large, small, decayed)] == [0.1756, 0.0046, 0.004]
    assert round(float(small[19]), 1) == 32.8


def test_schedules(run_chapter):
    namespace = run_chapter("ch31")
    constant, step_decay, cosine, warmup_cosine = (namespace[name] for name in ("constant", "step_decay", "cosine", "warmup_cosine"))
    assert [step_decay(step, 500, 0.1) for step in (0, 166, 167, 333, 334, 499)] == pytest.approx([0.1, 0.1, 0.01, 0.01, 0.001, 0.001])
    # 코사인 스케줄은 PyTorch의 CosineAnnealingLR과 같다.
    for step, value in EXPECTED["cosine_at"].items():
        assert cosine(int(step), 500, 0.1) == pytest.approx(value, abs=1e-12)
    # 본문의 손 계산: 가운데(250걸음)에서 절반, 처음에 꼭대기, 끝에 거의 0.
    assert cosine(0, 500, 0.1) == 0.1
    assert cosine(250, 500, 0.1) == pytest.approx(0.05)
    assert cosine(125, 500, 0.1) == pytest.approx(0.1 * 0.5 * (1 + math.sqrt(2) / 2))
    assert round(cosine(125, 500, 0.1), 4) == 0.0854
    assert cosine(499, 500, 0.1) < 1e-5
    # 워밍업: 100걸음에 걸쳐 0.001씩 올라 100번째 걸음에 꼭대기에 닿고, 그 뒤는 코사인이다.
    assert [warmup_cosine(step, 500, 0.1) for step in (0, 49, 99)] == pytest.approx([0.001, 0.05, 0.1])
    assert warmup_cosine(100, 500, 0.1) == pytest.approx(0.1)
    assert warmup_cosine(300, 500, 0.1) == pytest.approx(0.05)
    assert constant(123, 500, 0.1) == 0.1
    # 코사인 스케줄의 평균은 꼭대기의 절반이다.
    assert np.mean([cosine(step, 500, 0.1) for step in range(500)]) == pytest.approx(0.05, abs=2e-4)


def test_clipping(run_chapter):
    clip = run_chapter("ch31")["clip"]
    assert clip(np.array([3.0, 4.0]), 1.0) == pytest.approx([0.6, 0.8])
    small = np.array([0.3, 0.4])
    assert clip(small, 1.0) is small
    # PyTorch의 clip_grad_norm_은 모든 매개변수의 그래디언트를 한 벡터로 보고 길이를 잰다.
    assert EXPECTED["length_before_clipping"] == pytest.approx(5)
    assert EXPECTED["clipped"] == [pytest.approx([0.6, 0.0], abs=1e-6), pytest.approx([0.0, 0.8], abs=1e-6)]
    # 자른 뒤에도 방향은 같다. 칸마다 따로 자르면 방향이 달라진다.
    generator = np.random.default_rng(31)
    for gradient in generator.normal(scale=5, size=(100, 4)):
        clipped = clip(gradient, 1.0)
        assert np.sqrt(np.sum(clipped**2)) <= 1 + 1e-12
        assert clipped / np.linalg.norm(clipped) == pytest.approx(gradient / np.linalg.norm(gradient))
    steep = np.array([3.0, 4.0])
    by_value = np.clip(steep, -1, 1)
    assert by_value.tolist() == [1, 1]
    assert by_value / np.linalg.norm(by_value) != pytest.approx(steep / 5)


def test_schedules_on_the_deep_network(run_chapter):
    namespace = run_chapter("ch31")
    train, cosine, warmup_cosine = namespace["train"], namespace["cosine"], namespace["warmup_cosine"]
    assert train(lambda step: 0.05) == (3.2959, 0.1378)
    assert train(lambda step: cosine(step, 500, 0.1))[1] == 0.0587
    assert train(lambda step: cosine(step, 500, 0.15))[1] == 0.0859
    assert train(lambda step: warmup_cosine(step, 500, 0.15))[1] == 0.0731


def perturbed_train(namespace, factor, rate_at):
    """train의 처음 가중치에 factor를 곱해서 실행한다. 아주 작은 차이가 결과를 바꾸는지 본다."""
    source = (Path(__file__).resolve().parent / "train_schedules.py").read_text(encoding="utf-8")
    start = source.index("def train(")
    end = source.index('print("상수 0.05')
    old = "generator.normal(size=(rows, columns)) for rows, columns in shapes]"
    assert old in source
    scope = dict(namespace)
    exec(source[start:end].replace(old, f"generator.normal(size=(rows, columns)) * {factor!r} for rows, columns in shapes]"), scope)
    return scope["train"](rate_at)[1]


def test_which_settings_are_sensitive(run_chapter):
    namespace = run_chapter("ch31")
    cosine = namespace["cosine"]
    # 본문에 싣는 설정은 처음 가중치를 1e-15만큼 흔들어도 결과가 그대로다.
    for rate_at, expected in ((lambda step: 0.05, 0.1378), (lambda step: cosine(step, 500, 0.1), 0.0587)):
        assert perturbed_train(namespace, 1 + 1e-15, rate_at) == expected
    # 상수 0.1은 아슬아슬해서, 그만큼만 흔들어도 마지막 손실이 눈에 띄게 달라진다.
    # 그래서 본문은 그 숫자를 싣지 않고 이 사실만 말한다.
    results = [perturbed_train(namespace, factor, lambda step: 0.1) for factor in (1, 1 + 1e-15, 1 - 1e-15)]
    assert max(results) - min(results) > 0.01


def test_clipping_rescues_training(run_chapter):
    train = run_chapter("ch31")["train"]
    assert train(lambda step: 2.0)[1] == 2.3026
    assert train(lambda step: 2.0, limit=0.1)[1] == 0.172
    assert train(lambda step: 0.02, deviation=0.5) == (26.7676, 2.3026)
    assert train(lambda step: 0.02, deviation=0.5, limit=1.0) == (26.7676, 6.8239)
    assert round(math.log(10), 4) == 2.3026


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch31")
    cosine, warmup_cosine, step_decay = namespace["cosine"], namespace["warmup_cosine"], namespace["step_decay"]
    # ch31_schedules는 600걸음에 꼭대기 0.3으로 같은 식을 쓴다. 대조할 값.
    assert round(cosine(150, 600, 0.3), 4) == 0.2561
    assert round(warmup_cosine(50, 600, 0.3), 4) == 0.153
    assert round(warmup_cosine(350, 600, 0.3), 4) == 0.15
    assert round(step_decay(200, 600, 0.3), 4) == 0.03


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch31")
    cosine, clip = namespace["cosine"], namespace["clip"]
    # 1. 꼭대기 0.2, 1000걸음: 0걸음 0.2, 500걸음 0.1, 750걸음 0.0293.
    assert cosine(0, 1000, 0.2) == 0.2
    assert cosine(500, 1000, 0.2) == pytest.approx(0.1)
    assert cosine(750, 1000, 0.2) == pytest.approx(0.0293, abs=5e-5)
    # 2. 워밍업 200걸음, 꼭대기 0.1: 50번째 걸음(step 49)의 학습률은 0.025.
    assert 0.1 * 50 / 200 == pytest.approx(0.025)
    # 3. (6, 8)을 길이 5로 자르면 (3, 4). (1, 2)는 그대로.
    assert clip(np.array([6.0, 8.0]), 5.0) == pytest.approx([3, 4])
    assert clip(np.array([1.0, 2.0]), 5.0).tolist() == [1, 2]
    # 4. 한 걸음에 움직이는 거리는 학습률 × 한계를 넘지 못한다: 2.0 × 0.1 = 0.2.
    assert 2.0 * 0.1 == pytest.approx(0.2)
    # 5. 학습률 0.3에서 손실이 흔들리는 높이는 0.176, 0.03이면 0.0152. 약 12분의 1.
    assert 0.03 / (2 - 0.03) == pytest.approx(0.0152, abs=5e-5)
    assert (0.3 / 1.7) / (0.03 / 1.97) == pytest.approx(11.6, abs=0.05)
