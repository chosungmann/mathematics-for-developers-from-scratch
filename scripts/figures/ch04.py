"""4장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch04.py
출력: book/src/images/ch04/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch04"  # noqa: F405


def figure_power_ladder():
    """지수를 하나 줄이면 값이 반이 된다. 그 규칙을 0과 음수까지 이어 간다."""
    entries = [("2³", "8"), ("2²", "4"), ("2¹", "2"), ("2⁰", "1"), ("2⁻¹", "1/2"), ("2⁻²", "1/4"), ("2⁻³", "1/8")]
    body = [text(370, 28, "지수가 1 줄 때마다 값은 반이 된다. 이 규칙을 멈추지 않고 이어 가면", MUTED, 13)]
    for index, (power, value) in enumerate(entries):
        x = 30 + index * 100
        extended = index >= 3
        body.append(rectangle(x, 50, 80, 72, GREEN_BACKGROUND if extended else BLUE_BACKGROUND, GREEN if extended else BLUE))
        body.append(text(x + 40, 80, power, INK, 20, weight="bold"))
        body.append(text(x + 40, 108, value, INK, 16))
        if index < len(entries) - 1:
            body.append(line(x + 82, 86, x + 98, 86, MUTED, 1.5, arrow=True))
            body.append(text(x + 90, 142, "÷2", ORANGE, 13, weight="bold"))
    body.append(text(180, 176, "여러 번 곱한 것", BLUE, 13))
    body.append(text(530, 176, "규칙을 이어서 정한 것: 0제곱은 1, 음수 제곱은 나누기", GREEN, 13))
    save(OUTPUT / "power_ladder.svg", 740, 196, body)


def figure_exponential_and_logarithm():
    """지수 함수와 로그 함수는 대각선을 사이에 둔 거울상이다."""
    plane = Plane(60, 30, 420, 420, (-3, 9), (-3, 9))
    body = plane.axes(x_ticks=range(-2, 10, 2), y_ticks=range(-2, 10, 2), x_label="x", y_label="y")
    x1, y1 = plane.point(-3, -3)
    x2, y2 = plane.point(9, 9)
    body.append(line(x1, y1, x2, y2, MUTED, 1.5, dash="6 5"))
    body.append(plane.curve(lambda x: 2**x, BLUE))
    body.append(
        f"<clipPath id='log-clip'><rect x='60' y='30' width='420' height='420'/></clipPath>"
        f"<g clip-path='url(#log-clip)'>"
        + polyline([plane.point(x, math.log2(x)) for x in [0.05 + 0.05 * i for i in range(180)]], GREEN)
        + "</g>"
    )
    for x, y, color in ((3, 8, BLUE), (8, 3, GREEN), (0, 1, BLUE), (1, 0, GREEN)):
        body.append(plane.dot(x, y, color))
    px, py = plane.point(3, 8)
    body.append(text(px + 12, py + 4, "(3, 8)", BLUE, 13, anchor="start", weight="bold"))
    px, py = plane.point(8, 3)
    body.append(text(px, py - 12, "(8, 3)", GREEN, 13, weight="bold"))
    body.append(text(600, 110, "y = 2ˣ", BLUE, 20, weight="bold"))
    body.append(text(600, 136, "3을 넣으면 8", INK, 13))
    body.append(text(600, 200, "y = log₂ x", GREEN, 20, weight="bold"))
    body.append(text(600, 226, "8을 넣으면 3", INK, 13))
    body.append(text(600, 300, "점선 y = x를 거울 삼아", MUTED, 13))
    body.append(text(600, 320, "서로를 비춘다", MUTED, 13))
    body.append(text(600, 360, "입력과 출력이 뒤바뀐다", MUTED, 13))
    save(OUTPUT / "exponential_and_logarithm.svg", 720, 480, body)


def figure_product_to_sum():
    """로그는 곱셈을 덧셈으로 바꾼다."""
    body = [text(360, 28, "로그를 씌우면 곱셈이 덧셈이 된다", MUTED, 13)]
    top = [(110, "8"), (250, "×"), (390, "4"), (530, "="), (640, "32")]
    bottom = [(110, "3"), (250, "+"), (390, "2"), (530, "="), (640, "5")]
    for (x, label), (_, lower) in zip(top, bottom):
        operator = label in "×="
        if not operator:
            body.append(rectangle(x - 45, 48, 90, 50, BLUE_BACKGROUND, BLUE))
            body.append(rectangle(x - 45, 160, 90, 50, GREEN_BACKGROUND, GREEN))
            body.append(line(x, 102, x, 154, MUTED, 1.5, arrow=True))
            body.append(text(x + 8, 134, "log₂", MUTED, 13, anchor="start"))
        body.append(text(x, 82, label, INK, 24 if operator else 22, weight="bold"))
        body.append(text(x, 194, lower, ORANGE if lower == "+" else INK, 24 if operator else 22, weight="bold"))
    body.append(text(40, 78, "원래 수", BLUE, 13, anchor="start"))
    body.append(text(40, 190, "로그", GREEN, 13, anchor="start"))
    save(OUTPUT / "product_to_sum.svg", 720, 232, body)


def figure_log_scale():
    """같은 값을 보통 눈금과 로그 눈금에 놓는다."""
    values = [0.0001, 0.001, 0.01, 0.1, 1]
    labels = ["0.0001", "0.001", "0.01", "0.1", "1"]
    body = [text(40, 34, "보통 눈금: 같은 간격이 같은 차이", MUTED, 13, anchor="start")]
    left, width = 60, 620
    body.append(line(left, 70, left + width, 70, INK, 1.5))
    for value, label in zip(values, labels):
        x = left + value * width
        body.append(line(x, 58, x, 82, BLUE, 2))
    body.append(text(left + 0.1 * width, 104, "0.1", MUTED, 12))
    body.append(text(left + width, 104, "1", MUTED, 12))
    body.append(text(left + 4, 124, "↑ 0.0001, 0.001, 0.01은 한곳에 뭉친다", RED, 12, anchor="start"))
    body.append(text(40, 160, "로그 눈금: 같은 간격이 같은 배수", MUTED, 13, anchor="start"))
    body.append(line(left, 200, left + width, 200, INK, 1.5))
    for value, label in zip(values, labels):
        x = left + (math.log10(value) + 4) / 4 * width
        body.append(line(x, 188, x, 212, GREEN, 2))
        body.append(text(x, 234, label, MUTED, 12))
    for index in range(4):
        x = left + (index + 0.5) / 4 * width
        body.append(text(x, 182, "×10", ORANGE, 12, weight="bold"))
    save(OUTPUT / "log_scale.svg", 740, 254, body)


if __name__ == "__main__":
    figure_power_ladder()
    figure_exponential_and_logarithm()
    figure_product_to_sum()
    figure_log_scale()
