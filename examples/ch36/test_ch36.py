"""36장: 정밀도와 양자화에 관한 본문의 숫자, 그림이 쓰는 식, 연습 문제 풀이를 확인한다."""

import json
import math
from pathlib import Path

import numpy as np
import pytest

# 2비트로 줄였을 때 첫째 층의 가중치 가운데 0이 되는 비율.
ZERO_SHARE = 0.975
EXPECTED = json.loads((Path(__file__).resolve().parents[2] / "reference" / "ch36_expected.json").read_text())


def test_model_size():
    # 본문의 손 계산: 70억 × 4바이트 = 28GB, 절반씩 줄어든다.
    assert 7_000_000_000 * 32 / 8 / 1e9 == 28
    assert [7_000_000_000 * bits / 8 / 1e9 for bits in (16, 8, 4)] == [14, 7, 3.5]
    assert (np.dtype(np.float32).itemsize, np.dtype(np.float16).itemsize, np.dtype(np.int8).itemsize) == (4, 2, 1)


def test_float16():
    assert float(np.float16(1 / 3)) == EXPECTED["float16_of_one_third"]
    assert float(np.finfo(np.float16).max) == EXPECTED["float16_maximum"] == 65504
    # 2장: float16의 가수는 10비트라 1 근처의 간격이 2^-10이다. float32는 2^-23.
    assert np.finfo(np.float16).eps == 2**-10
    assert np.finfo(np.float32).eps == 2**-23
    assert round(2**-10, 6) == 0.000977
    # 1000 근처에서는 간격이 0.5라서 1000.123이 1000이 된다.
    assert float(np.float16(1000.123)) == 1000
    assert float(np.spacing(np.float16(1000))) == 0.5
    # 상대 오차는 간격의 절반(2^-11 = 0.00049)을 넘지 않는다.
    for value in (0.1, 1 / 3, 1000.123, 12345.678):
        assert abs(float(np.float16(value)) - value) / value <= 2**-11


def test_symmetric_quantization(run_chapter):
    namespace = run_chapter("ch36")
    quantize, dequantize = namespace["quantize"], namespace["dequantize"]
    weights = np.array([0.3, -0.72, 0.004, 1.0, -1.0])
    numbers = quantize(weights, 1 / 127)
    assert numbers.tolist() == EXPECTED["symmetric_numbers"] == [38, -91, 1, 127, -127]
    assert dequantize(numbers, 1 / 127) == pytest.approx(EXPECTED["symmetric_restored"], abs=1e-6)
    # 본문의 손 계산: 0.3 × 127 = 38.1 → 38, 38 / 127 = 0.2992, 오차 −0.0008.
    assert 0.3 * 127 == pytest.approx(38.1)
    assert 38 / 127 == pytest.approx(0.2992, abs=5e-5)
    assert 38 / 127 - 0.3 == pytest.approx(-0.0008, abs=5e-5)
    assert 1 / 127 == pytest.approx(0.00787, abs=5e-6)
    # 범위를 벗어난 값은 양 끝 칸으로 잘린다.
    assert quantize(np.array([5.0, -5.0]), 1 / 127).tolist() == [127, -128]


def test_affine_quantization(run_chapter):
    namespace = run_chapter("ch36")
    quantize, dequantize, choose = namespace["quantize"], namespace["dequantize"], namespace["choose"]
    activations = np.array([0.0, 0.5, 1.7, 3.2, 6.0])
    scale, zero_point = choose(activations)
    # 본문의 손 계산: 6 / 255 = 0.02353, 영점은 −128.
    assert scale == pytest.approx(6 / 255) and zero_point == -128
    assert 6 / 255 == pytest.approx(0.02353, abs=5e-6)
    numbers = quantize(activations, scale, zero_point)
    assert numbers.tolist() == EXPECTED["affine_numbers"] == [-128, -107, -56, 8, 127]
    assert dequantize(numbers, scale, zero_point) == pytest.approx(EXPECTED["affine_restored"], abs=1e-6)
    # 0.5 / 0.02353 = 21.25 → 21, 21 − 128 = −107.
    assert round(0.5 / (6 / 255)) - 128 == -107
    # 영점 덕분에 0.0은 오차 없이 되돌아온다. 음수가 섞인 범위에서도 그렇다.
    generator = np.random.default_rng(36)
    for _ in range(200):
        values = generator.uniform(-3, 7, size=50)
        scale, zero_point = choose(values)
        assert dequantize(quantize(np.array([0.0]), scale, zero_point), scale, zero_point)[0] == 0
    # 대칭으로 했다면 256칸 중 절반(음수 쪽)을 버리는 셈이다.
    assert np.all(quantize(activations, 6 / 127) >= 0)


def test_rounding_error(run_chapter):
    namespace = run_chapter("ch36")
    quantize, dequantize, samples = namespace["quantize"], namespace["dequantize"], namespace["samples"]
    measured = {}
    for bits in (8, 6, 4, 2):
        scale = np.max(np.abs(samples)) / (2 ** (bits - 1) - 1)
        errors = dequantize(quantize(samples, scale, bits=bits), scale) - samples
        assert np.max(np.abs(errors)) <= scale / 2 + 1e-12
        measured[bits] = np.sqrt(np.mean(errors**2))
        if bits >= 4:
            # 오차가 −간격/2부터 간격/2까지 고르게 퍼지면 표준편차는 간격 / √12이다(24장).
            assert measured[bits] == pytest.approx(scale / math.sqrt(12), rel=0.01)
    assert [round(float(measured[bits]), 4) for bits in (8, 6, 4, 2)] == [0.0108, 0.044, 0.1951, 0.9699]
    # 2비트에서는 칸이 너무 적어 공식이 맞지 않는다: 대부분의 값이 0번 칸으로 간다.
    scale = np.max(np.abs(samples))
    assert np.mean(quantize(samples, scale, bits=2) == 0) > 0.95
    # 고른 분포의 분산이 폭² / 12라는 것.
    uniform = np.random.default_rng(1).uniform(-0.5, 0.5, size=1_000_000)
    assert np.var(uniform) == pytest.approx(1 / 12, rel=0.01)
    # 본문: 2비트를 줄이면 오차가 약 4배.
    assert measured[6] / measured[8] == pytest.approx(4.07, abs=0.05)


def test_outlier(run_chapter):
    namespace = run_chapter("ch36")
    error_at, spoiled = namespace["error_at"], namespace["spoiled"]
    assert np.max(np.abs(spoiled)) == 40
    errors = [error_at(limit) for limit in (40.0, 4.0, 3.0, 2.0, 1.0)]
    assert [round(float(error), 4) for error in errors] == [0.9924, 0.2006, 0.1712, 0.1718, 0.3837]
    # 가장 큰 값에 맞추면 눈금 간격이 5.7이라 값의 대부분이 0번 칸에 들어간다.
    assert 40 / 7 == pytest.approx(5.71, abs=5e-3)
    assert np.mean(namespace["quantize"](spoiled, 40 / 7, bits=4) == 0) > 0.99
    # 너무 많이 자르면 다시 나빠진다.
    assert errors[2] < errors[1] < errors[0] and errors[4] > errors[3]


def test_quantized_classifier(run_chapter):
    namespace = run_chapter("ch36")
    accuracy, squeeze, first, second = namespace["accuracy"], namespace["squeeze"], namespace["first"], namespace["second"]
    results = [accuracy(first, second)] + [accuracy(squeeze(first, bits), squeeze(second, bits)) for bits in (8, 6, 4, 3)]
    assert [round(float(value), 3) for value in results] == [0.98, 0.98, 0.98, 0.96, 0.906]
    # 2비트의 정확도는 실행 칸에서 찍지 않는다. 가중치가 −s, 0, s 셋뿐이라 점수가 똑같은
    # 클래스가 생기고, 그 동점을 어떻게 가르느냐가 계산 순서의 아주 작은 차이에 달려서
    # 기계마다 숫자가 달라진다(맥에서 0.330, 브라우저에서 0.333).
    collapsed = accuracy(squeeze(first, 2), squeeze(second, 2))
    assert 0.25 < collapsed < 0.45
    hidden = np.maximum(0, namespace["images"][1500:] @ squeeze(first, 2).T)
    top = np.sort(hidden @ squeeze(second, 2).T, axis=1)[:, -2:]
    assert np.sum(top[:, 1] - top[:, 0] < 1e-9) > 0
    # 다른 비트 수에서는 1등과 2등의 점수 차이가 넉넉해서 그런 일이 없다.
    for bits in (8, 6, 4, 3):
        hidden = np.maximum(0, namespace["images"][1500:] @ squeeze(first, bits).T)
        top = np.sort(hidden @ squeeze(second, bits).T, axis=1)[:, -2:]
        assert np.min(top[:, 1] - top[:, 0]) > 1e-3
    assert round(float(np.mean(squeeze(first, 2) == 0)), 3) == ZERO_SHARE
    # 본문의 손 계산: 가중치 2,368개. float32면 9,472바이트, int8이면 2,368바이트, 4비트면 1,184바이트.
    count = first.size + second.size
    assert count == 32 * 64 + 10 * 32 == 2368
    assert (count * 4, count * 1, count // 2) == (9472, 2368, 1184)


def test_integer_dot_product(run_chapter):
    # 본문: 눈금 간격을 밖으로 빼면 내적을 정수끼리의 곱으로 계산할 수 있다.
    namespace = run_chapter("ch36")
    quantize = namespace["quantize"]
    generator = np.random.default_rng(36)
    weights, inputs = generator.normal(size=64), generator.normal(size=64)
    weight_scale, input_scale = np.max(np.abs(weights)) / 127, np.max(np.abs(inputs)) / 127
    integers = int(np.sum(quantize(weights, weight_scale) * quantize(inputs, input_scale)))
    approximate = weight_scale * input_scale * integers
    assert isinstance(integers, int)
    assert approximate == pytest.approx(weights @ inputs, abs=0.1)


def test_interactive_figure_formulas(run_chapter):
    namespace = run_chapter("ch36")
    quantize, dequantize = namespace["quantize"], namespace["dequantize"]
    # ch36_quantization은 범위 ±4에서 시작한다. 4비트의 눈금 간격과, 값 1.0의 칸 번호·되돌린 값.
    scale = 4 / 7
    assert round(scale, 4) == 0.5714
    assert quantize(np.array([1.0]), scale, bits=4).tolist() == [2]
    assert round(float(dequantize(quantize(np.array([1.0]), scale, bits=4), scale)[0]), 4) == 1.1429
    assert round(scale / math.sqrt(12), 4) == 0.165
    # 그림은 JS의 반올림을 NumPy처럼 짝수 쪽으로 맞춘다.
    assert quantize(np.array([2.5, 3.5, -2.5]), 1.0).tolist() == [2, 4, -2]


def test_exercise_solutions(run_chapter):
    namespace = run_chapter("ch36")
    quantize, dequantize, choose = namespace["quantize"], namespace["dequantize"], namespace["choose"]
    # 1. 범위 ±2를 int8로: 눈금 간격 2/127 = 0.01575. 0.5 → 32번 칸 → 0.5039.
    scale = 2 / 127
    assert scale == pytest.approx(0.01575, abs=5e-6)
    assert quantize(np.array([0.5]), scale).tolist() == [32]
    assert dequantize(np.array([32]), scale)[0] == pytest.approx(0.5039, abs=5e-5)
    # 2. [0, 10]을 8비트로: 간격 10/255 = 0.0392, 영점 −128, 5.0 → 0번 칸(반올림 127.5 → 128, −128을 더해 0).
    scale, zero_point = choose(np.array([0.0, 10.0]))
    assert (round(scale, 4), zero_point) == (0.0392, -128)
    assert quantize(np.array([5.0]), scale, zero_point).tolist() == [0]
    # 3. 8비트에서 4비트로 줄이면 칸이 256개에서 16개로, 눈금 간격과 오차는 127/7 = 18배.
    assert 127 / 7 == pytest.approx(18.1, abs=0.05)
    # 4. 130억 개를 4비트로: 6.5GB.
    assert 13_000_000_000 * 4 / 8 / 1e9 == 6.5
    # 5. float16의 가장 큰 수는 65504라서 70000은 담지 못한다.
    assert 70000 > 65504
