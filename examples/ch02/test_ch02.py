"""2장: 부동소수점에 관한 본문의 숫자와, 움직이는 그림이 쓰는 해석 규칙을 확인한다."""

import math

import numpy as np
import pytest


def decode_float16(bits):
    """움직이는 그림 ch02_float16이 16비트를 값으로 바꾸는 규칙."""
    sign = -1.0 if bits >> 15 else 1.0
    exponent = (bits >> 10) & 0b11111
    fraction = bits & 0b1111111111
    if exponent == 31:
        return sign * math.inf if fraction == 0 else math.nan
    if exponent == 0:
        return sign * (fraction / 1024) * 2.0**-14
    return sign * (1 + fraction / 1024) * 2.0 ** (exponent - 15)


def numpy_float16(bits):
    return float(np.array([bits], dtype=np.uint16).view(np.float16)[0])


@pytest.mark.parametrize("bits", [0x0000, 0x0001, 0x03FF, 0x0400, 0x2E66, 0x3C00, 0x3C01, 0x4580, 0x7BFF, 0x7C00, 0x8000, 0xC580, 0xFC00])
def test_figure_decoding_matches_numpy(bits):
    assert decode_float16(bits) == numpy_float16(bits)


def test_figure_decoding_of_not_a_number():
    assert math.isnan(decode_float16(0x7E00)) and math.isnan(numpy_float16(0x7E00))


def test_presets_of_the_figure():
    # 그림의 버튼이 고르는 비트.
    assert numpy_float16(0x4580) == 5.5
    assert np.float16(0.1).view(np.uint16) == 0x2E66
    assert numpy_float16(0x2E66) == 0.0999755859375
    assert numpy_float16(0x7BFF) == 65504.0
    assert numpy_float16(0x0001) == 2.0**-24


def test_hand_calculation_of_five_and_a_half(run_chapter):
    # 본문의 손 계산: 5.5 = 1.375 * 2^2, 지수 칸 17, 가수 칸 384.
    namespace = run_chapter("ch02")
    assert namespace["bits"] == "0100010110000000"
    assert int(namespace["exponent"], 2) == 17
    assert int(namespace["fraction"], 2) == 384
    assert (1 + 384 / 1024) * 2**2 == 5.5 == 0b1011 / 2


def test_facts_stated_in_the_text(run_chapter):
    namespace = run_chapter("ch02")
    assert 0.1 + 0.2 != 0.3
    assert f"{0.1:.20f}" == "0.10000000000000000555"
    # 유효 숫자: 가수의 비트 수.
    assert np.finfo(np.float16).nmant + 1 == 11
    assert np.finfo(np.float32).nmant + 1 == 24
    assert np.finfo(np.float64).nmant + 1 == 53
    # float32는 2^24 = 16,777,216부터 정수를 하나씩 세지 못한다.
    assert 2**24 == 16_777_216
    assert np.float32(16_777_216) + np.float32(1) == np.float32(16_777_216)
    assert np.float32(16_777_215) + np.float32(1) == np.float32(16_777_216)
    # 가장 큰 값.
    assert float(np.finfo(np.float16).max) == 65504.0
    assert 3.4e38 < float(np.finfo(np.float32).max) < 3.5e38
    assert 1.7e308 < float(np.finfo(np.float64).max) < 1.8e308
    assert math.isinf(namespace["infinity"]) and math.isnan(namespace["not_a_number"])
    assert namespace["total"] == 0.9999999999999999
    assert math.log(1e-7) == pytest.approx(-16.118, abs=1e-3)


def test_spacing_figure_and_exercises():
    # 간격 그림: 가수가 3비트인 장난감 형식에서 [1, 2)의 간격은 1/8, [4, 8)은 1/2.
    values = sorted((1 + f / 8) * 2.0**e for e in range(-1, 3) for f in range(8))
    assert values[8] == 1.0 and values[9] - values[8] == 1 / 8
    assert values[24] == 4.0 and values[25] - values[24] == 1 / 2
    # 연습 문제 1: 0.75 = 1.5 * 2^-1 -> 지수 칸 14, 가수 칸 512.
    assert np.float16(0.75).view(np.uint16) == (14 << 10) | 512
    # 연습 문제 2: float16에서 2048 + 1은 2048이다. 간격이 2이기 때문이다.
    assert np.float16(2048) + np.float16(1) == np.float16(2048)
    assert np.float16(2048) + np.float16(2) == np.float16(2050)
    # 연습 문제 3: 0.5, 0.25, 0.125는 2의 거듭제곱이라 오차 없이 더해진다.
    assert 0.5 + 0.25 + 0.125 == 0.875
