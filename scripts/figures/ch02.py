"""2장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch02.py
출력: book/src/images/ch02/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch02"  # noqa: F405


def figure_number_kinds():
    """수의 종류가 서로를 품는 모습."""
    body = [
        rectangle(20, 20, 700, 250, RED_BACKGROUND, RED),
        text(40, 48, "실수 ℝ: 수직선 위의 모든 점", RED, 15, anchor="start", weight="bold"),
        text(700, 48, "√2 = 1.41421…   π = 3.14159…", INK, 14, anchor="end"),
        rectangle(40, 64, 560, 190, GREEN_BACKGROUND, GREEN),
        text(60, 92, "유리수 ℚ: 분수로 쓸 수 있는 수", GREEN, 15, anchor="start", weight="bold"),
        text(580, 92, "1/2 = 0.5   1/3 = 0.333…   −2.75", INK, 14, anchor="end"),
        rectangle(60, 108, 400, 130, BLUE_BACKGROUND, BLUE),
        text(80, 136, "정수 ℤ: 음수까지", BLUE, 15, anchor="start", weight="bold"),
        text(440, 136, "−3   −2   −1", INK, 14, anchor="end"),
        rectangle(80, 152, 250, 70, ORANGE_BACKGROUND, ORANGE),
        text(100, 180, "자연수 ℕ: 세는 수", ORANGE, 15, anchor="start", weight="bold"),
        text(100, 204, "1   2   3   4   …", INK, 14, anchor="start"),
    ]
    save(OUTPUT / "number_kinds.svg", 740, 290, body)


def figure_float_layout():
    """float16의 16비트가 세 칸으로 나뉘는 모습. 예는 5.5."""
    bits = "0100010110000000"
    fields = [(0, 1, "부호", RED, RED_BACKGROUND), (1, 6, "지수", GREEN, GREEN_BACKGROUND), (6, 16, "가수", BLUE, BLUE_BACKGROUND)]
    body = [text(370, 30, "5.5를 float16으로 담으면", MUTED, 13)]
    left, width = 62, 38
    for start, end, name, color, background in fields:
        for index in range(start, end):
            x = left + index * width + (8 if index >= 1 else 0) + (8 if index >= 6 else 0)
            body.append(rectangle(x, 48, width - 4, 44, background, color, 4))
            body.append(text(x + (width - 4) / 2, 77, bits[index], INK, 18, monospace=True))
        first = left + start * width + (8 if start >= 1 else 0) + (8 if start >= 6 else 0)
        last = left + (end - 1) * width + (8 if end - 1 >= 1 else 0) + (8 if end - 1 >= 6 else 0) + width - 4
        middle = (first + last) / 2
        body.append(line(first, 102, last, 102, color, 2))
        body.append(text(middle, 124, f"{name} {end - start}비트", color, 14, weight="bold"))
    body.append(text(79, 150, "0이면 +", INK, 12))
    body.append(text(79, 166, "1이면 −", INK, 12))
    body.append(text(203, 150, "10001 = 17", INK, 12))
    body.append(text(203, 166, "17 − 15 = 2", INK, 12))
    body.append(text(501, 150, "0110000000 = 384", INK, 12))
    body.append(text(501, 166, "1 + 384/1024 = 1.375", INK, 12))
    body.append(text(370, 210, "값 = (+1) × 1.375 × 2² = 5.5", INK, 17, weight="bold"))
    save(OUTPUT / "float_layout.svg", 740, 232, body)


def figure_spacing():
    """표현할 수 있는 수는 0에서 멀어질수록 듬성듬성해진다(가수 3비트짜리 장난감 형식)."""
    plane = Plane(40, 60, 660, 60, (0, 8), (0, 1))
    body = [text(370, 30, "표현할 수 있는 수만 세로줄로 그린 수직선 (가수가 3비트뿐인 장난감 형식)", MUTED, 13)]
    x1, y1 = plane.point(0, 0)
    x2, _ = plane.point(8, 0)
    body.append(line(x1, y1, x2, y1, INK, 1.5))
    colors = {-1: RED, 0: ORANGE, 1: GREEN, 2: BLUE}
    for exponent in range(-1, 3):
        for fraction in range(8):
            value = (1 + fraction / 8) * 2.0**exponent
            x, _ = plane.point(value, 0)
            body.append(line(x, y1 - 26, x, y1, colors[exponent], 2))
    for tick in (0, 0.5, 1, 2, 4, 8):
        x, _ = plane.point(tick, 0)
        body.append(text(x, y1 + 20, format_number(tick), MUTED, 12))
    for start, end, gap, exponent in ((0.5, 1, "1/16", -1), (1, 2, "1/8", 0), (2, 4, "1/4", 1), (4, 8, "1/2", 2)):
        xa, _ = plane.point(start, 0)
        xb, _ = plane.point(end, 0)
        body.append(text((xa + xb) / 2, y1 + 46, f"간격 {gap}", colors[exponent], 13, weight="bold"))
    body.append(text(370, y1 + 76, "어느 구간에나 수는 8개씩. 구간이 두 배로 넓어지면 간격도 두 배가 된다.", INK, 13))
    save(OUTPUT / "spacing.svg", 740, 210, body)


if __name__ == "__main__":
    figure_number_kinds()
    figure_float_layout()
    figure_spacing()
