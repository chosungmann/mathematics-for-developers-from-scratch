"""15장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch15.py
출력: book/src/images/ch15/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch15"  # noqa: F405


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def figure_product_rectangle():
    """곱의 법칙: 가로와 세로가 조금씩 늘 때 넓이가 느는 양."""
    body = [text(250, 28, "가로 f, 세로 g인 직사각형의 넓이는 f × g", MUTED, 13)]
    left, top, width, height, extra_width, extra_height = 80, 60, 240, 150, 46, 34
    body.append(rectangle(left, top + extra_height, width, height, BLUE_BACKGROUND, BLUE, 0))
    body.append(rectangle(left + width, top + extra_height, extra_width, height, GREEN_BACKGROUND, GREEN, 0))
    body.append(rectangle(left, top, width, extra_height, ORANGE_BACKGROUND, ORANGE, 0))
    body.append(rectangle(left + width, top, extra_width, extra_height, GRAY_BACKGROUND, MUTED, 0))
    body.append(text(left + width / 2, top + extra_height + height / 2 + 6, "f × g", BLUE, 20, weight="bold"))
    body.append(text(left + width + extra_width / 2, top + extra_height + height / 2 + 5, "g·df", GREEN, 13, weight="bold"))
    body.append(text(left + width / 2, top + extra_height / 2 + 5, "f·dg", ORANGE, 13, weight="bold"))
    body.append(text(left + width / 2, top + extra_height + height + 24, "f", INK, 16, weight="bold"))
    body.append(text(left + width + extra_width / 2, top + extra_height + height + 24, "df", GREEN, 14, weight="bold"))
    body.append(text(left - 16, top + extra_height + height / 2 + 5, "g", INK, 16, anchor="end", weight="bold"))
    body.append(text(left - 16, top + extra_height / 2 + 5, "dg", ORANGE, 14, anchor="end", weight="bold"))
    body.append(text(560, 96, "늘어난 넓이", MUTED, 13))
    body.append(text(560, 126, "f·dg  +  g·df", INK, 19, weight="bold"))
    body.append(text(560, 156, "+ 회색 귀퉁이 (df·dg)", MUTED, 13))
    body.append(text(560, 204, "귀퉁이는 작은 것 곱하기 작은 것이라", MUTED, 12))
    body.append(text(560, 224, "나머지에 비해 무시할 만큼 작다", MUTED, 12))
    save(OUTPUT / "product_rectangle.svg", 740, 280, body)


def figure_function_and_derivative():
    """함수가 오르내리는 모양과 도함수의 부호가 어떻게 맞물리는지 보여 준다."""
    function = lambda x: x**3 - 3 * x
    derivative = lambda x: 3 * x**2 - 3
    top = Plane(70, 30, 420, 170, (-2.4, 2.4), (-3.2, 3.2))
    bottom = Plane(70, 230, 420, 170, (-2.4, 2.4), (-4, 10))
    body = []
    for a, b, color in ((-2.4, -1, GREEN_BACKGROUND), (-1, 1, RED_BACKGROUND), (1, 2.4, GREEN_BACKGROUND)):
        for plane in (top, bottom):
            x1, _ = plane.point(a, 0)
            x2, _ = plane.point(b, 0)
            body.append(f"<rect x='{x1:.1f}' y='{plane.top}' width='{x2 - x1:.1f}' height='{plane.height}' fill='{color}' fill-opacity='0.55'/>")
    body += top.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(-2, 2))
    body += bottom.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(3, 6, 9))
    body.append(top.curve(function, BLUE))
    body.append(bottom.curve(derivative, ORANGE))
    for x in (-1, 1):
        body.append(top.dot(x, function(x), BLUE))
        body.append(bottom.dot(x, 0, ORANGE))
        x1, y1 = top.point(x, function(x))
        _, y2 = bottom.point(x, 0)
        body.append(line(x1, y1, x1, y2, MUTED, 1, dash="4 4"))
    body.append(text(80, 48, "f(x) = x³ − 3x", BLUE, 14, anchor="start", weight="bold"))
    body.append(text(80, 248, "f′(x) = 3x² − 3", ORANGE, 14, anchor="start", weight="bold"))
    body.append(text(620, 90, "초록 구간: f가 올라간다", GREEN, 13, weight="bold"))
    body.append(text(620, 112, "→ f′가 양수", MUTED, 13))
    body.append(text(620, 160, "빨강 구간: f가 내려간다", RED, 13, weight="bold"))
    body.append(text(620, 182, "→ f′가 음수", MUTED, 13))
    body.append(text(620, 250, "꼭대기와 바닥에서는", INK, 13, weight="bold"))
    body.append(text(620, 272, "f′가 정확히 0", MUTED, 13))
    save(OUTPUT / "function_and_derivative.svg", 760, 430, body)


def figure_exponential():
    """e의 x제곱은 어느 자리에서나 높이와 기울기가 같다."""
    plane = Plane(60, 30, 400, 300, (-2, 2.2), (-0.5, 8))
    body = plane.axes(x_ticks=(-2, -1, 1, 2), y_ticks=range(1, 9))
    body.append(plane.curve(math.exp, BLUE))
    for index, x in enumerate((0, 1, 1.8)):
        value = math.exp(x)
        x1, y1 = plane.point(x - 0.6, value - 0.6 * value)
        x2, y2 = plane.point(x + 0.6, value + 0.6 * value)
        body.append(f"<clipPath id='exp-{index}'><rect x='60' y='30' width='400' height='300'/></clipPath><g clip-path='url(#exp-{index})'>{line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), ORANGE, 2)}</g>")
        body.append(plane.dot(x, value))
        body.append(text(520, 100 + index * 60, f"x = {format_number(x)}", INK, 14, anchor="start", weight="bold"))
        body.append(text(520, 120 + index * 60, f"높이 {value:.2f}, 기울기 {value:.2f}", MUTED, 13, anchor="start"))
    body.append(text(520, 56, "y = eˣ", BLUE, 18, anchor="start", weight="bold"))
    save(OUTPUT / "exponential.svg", 740, 360, body)


def figure_activation_derivatives():
    """활성화 함수 셋과 그 도함수."""
    entries = [
        ("시그모이드", sigmoid, lambda x: sigmoid(x) * (1 - sigmoid(x)), "최대 0.25"),
        ("tanh", math.tanh, lambda x: 1 - math.tanh(x) ** 2, "최대 1"),
        ("ReLU", lambda x: max(0.0, x), lambda x: 1.0 if x > 0 else 0.0, "0 아니면 1"),
    ]
    body = [text(24, 120, "함수", BLUE, 13, anchor="start", weight="bold"), text(24, 300, "도함수", ORANGE, 13, anchor="start", weight="bold")]
    for index, (name, function, derivative, note) in enumerate(entries):
        left = 90 + index * 216
        top = Plane(left, 40, 180, 150, (-4, 4), (-1.3, 2.2))
        bottom = Plane(left, 220, 180, 150, (-4, 4), (-0.3, 1.3))
        body.append(text(left + 90, 26, name, INK, 14, weight="bold"))
        body += top.axes(x_ticks=(-4, -2, 2, 4), y_ticks=(-1, 1, 2))
        body += bottom.axes(x_ticks=(-4, -2, 2, 4), y_ticks=(0.5, 1))
        body.append(top.curve(function, BLUE))
        if name == "ReLU":
            x0, y0 = bottom.point(-4, 0)
            x1, _ = bottom.point(0, 0)
            x2, y1 = bottom.point(0, 1)
            x3, _ = bottom.point(4, 1)
            body.append(line(x0, y0, x1, y0, ORANGE, 2.5))
            body.append(line(x2, y1, x3, y1, ORANGE, 2.5))
        else:
            body.append(bottom.curve(derivative, ORANGE))
        body.append(text(left + 90, 394, note, MUTED, 12))
    save(OUTPUT / "activation_derivatives.svg", 760, 410, body)


if __name__ == "__main__":
    figure_product_rectangle()
    figure_function_and_derivative()
    figure_exponential()
    figure_activation_derivatives()
