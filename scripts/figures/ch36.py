"""36장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch36.py
출력: book/src/images/ch36/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch36"  # noqa: F405


def figure_sizes():
    """숫자 하나에 쓰는 비트 수에 따라 모델의 크기가 달라진다."""
    body = [text(380, 26, "매개변수 70억 개인 모델을 메모리에 올리려면", INK, 14, weight="bold")]
    rows = [("float32", 32, 28.0, BLUE), ("float16", 16, 14.0, BLUE), ("int8", 8, 7.0, ORANGE), ("4비트", 4, 3.5, ORANGE)]
    for index, (name, bits, size, color) in enumerate(rows):
        y = 56 + index * 46
        body.append(text(110, y + 20, name, INK, 14, anchor="end", weight="bold"))
        body.append(f"<rect x='126' y='{y}' width='{size * 18:.1f}' height='30' fill='{color}' fill-opacity='0.75'/>")
        body.append(text(136 + size * 18, y + 20, f"{format_number(size)} GB  (숫자 하나에 {bits}비트)", color, 13, anchor="start", weight="bold"))
    body.append(text(380, 262, "비트 수를 절반으로 줄이면 크기도 절반. 대신 숫자가 거칠어진다", MUTED, 13))
    save(OUTPUT / "sizes.svg", 760, 278, body)


def figure_grid():
    """실수를 가장 가까운 눈금으로 옮긴다."""
    body = [text(380, 24, "양자화: 실수를 가장 가까운 눈금에 맞춘다 (간격 0.25의 예)", INK, 14, weight="bold")]
    place = lambda value: 380 + value * 280
    body.append(line(place(-1.15), 120, place(1.15), 120, INK, 1.5))
    for number in range(-4, 5):
        x = place(number * 0.25)
        body.append(line(x, 104, x, 136, ORANGE, 2))
        body.append(text(x, 156, str(number).replace("-", "−"), ORANGE, 13, weight="bold"))
        body.append(text(x, 176, format_number(number * 0.25), MUTED, 11))
    for value in (-0.72, -0.31, 0.07, 0.3, 0.9):
        x = place(value)
        target = place(round(value / 0.25) * 0.25)
        body += circle(x, 78, 6, BLUE_BACKGROUND, BLUE)
        body.append(text(x, 62, format_number(value), BLUE, 12, weight="bold"))
        body.append(line(x, 86, target, 112, BLUE, 1.5, arrow=True))
    body.append(text(40, 82, "실수", BLUE, 13, anchor="start", weight="bold"))
    body.append(text(40, 160, "칸 번호", ORANGE, 13, anchor="start", weight="bold"))
    body.append(text(40, 180, "되돌린 값", MUTED, 11, anchor="start"))
    body.append(text(380, 212, "저장하는 것은 주황색 칸 번호(정수)와 눈금 간격 하나뿐이다", MUTED, 13))
    save(OUTPUT / "grid.svg", 760, 228, body)


def figure_affine():
    """영점: 실수 0이 몇 번 칸인지를 따로 적어 둔다."""
    body = [text(380, 24, "범위가 한쪽으로 치우쳤으면 눈금을 통째로 민다", INK, 14, weight="bold")]
    for row, (title, low, high, zero, note) in enumerate((("대칭: 0이 0번 칸", -6, 6, 0, "음수 쪽 칸 128개가 비어 있다"), ("영점을 −128로", 0, 6, -128, "256칸을 모두 쓴다. 눈금 간격이 절반"))):
        y = 80 + row * 100
        body.append(text(40, y - 26, title, INK, 13, anchor="start", weight="bold"))
        body.append(line(120, y, 640, y, INK, 1.5))
        place = lambda value: 120 + (value - low) / (high - low) * 520
        used_left, used_right = place(0), place(6)
        body.append(f"<rect x='{used_left}' y='{y - 10}' width='{used_right - used_left}' height='20' fill='{BLUE_BACKGROUND}' stroke='{BLUE}' stroke-width='1.5'/>")
        if low < 0:
            body.append(f"<rect x='{place(low)}' y='{y - 10}' width='{used_left - place(low)}' height='20' fill='#f3f4f6' stroke='{GRID}' stroke-width='1.5'/>")
        marks = ((low, -128), (0, zero), (high, 127)) if low < 0 else ((0, zero), (high, 127))
        for value, number in marks:
            x = place(value)
            body.append(line(x, y - 14, x, y + 14, INK, 1.5))
            body.append(text(x, y + 30, f"실수 {format_number(value)}", MUTED, 11))
            body.append(text(x, y + 46, f"칸 {str(number).replace('-', '−')}", ORANGE, 12, weight="bold"))
        body.append(text(660, y + 4, note, BLUE, 12, anchor="start"))
    save(OUTPUT / "affine.svg", 900, 250, body)


def figure_error():
    """한 눈금 안에서 오차는 고르게 퍼진다."""
    body = [text(380, 24, "눈금 하나를 확대하면: 오차는 −간격/2부터 간격/2까지 고르게 퍼진다", INK, 14, weight="bold")]
    body.append(line(120, 150, 640, 150, INK, 1.5))
    for x, label in ((180, "눈금"), (380, "눈금"), (580, "눈금")):
        body.append(line(x, 110, x, 170, ORANGE, 2.5))
        body.append(text(x, 190, label, ORANGE, 12, weight="bold"))
    body.append(f"<rect x='280' y='70' width='200' height='60' fill='{RED_BACKGROUND}' stroke='{RED}' stroke-width='1.5'/>")
    body.append(text(380, 104, "가운데 눈금으로 가는 값들", RED, 12, weight="bold"))
    body.append(line(280, 150, 280, 132, RED, 1.5, dash="4 3"))
    body.append(line(480, 150, 480, 132, RED, 1.5, dash="4 3"))
    body.append(text(280, 222, "오차 −간격/2", RED, 12))
    body.append(text(480, 222, "오차 +간격/2", RED, 12))
    body.append(text(380, 222, "오차 0", MUTED, 12))
    body.append(text(380, 258, "고르게 퍼진 값의 표준편차는 폭 / √12. 그래서 오차의 크기 ≈ 눈금 간격 / √12 ≈ 간격의 29%", INK, 13))
    save(OUTPUT / "error.svg", 760, 276, body)


def figure_outlier():
    """유난히 큰 값 하나가 눈금을 다 가져간다."""
    bell = lambda x: math.exp(-x * x / 2)
    body = []
    for row, (title, limit, note) in enumerate((("가장 큰 값에 범위를 맞추면", 9.0, "눈금 15개 중 값이 몰린 곳에는 한두 개뿐"), ("범위를 잘라 내면", 3.0, "눈금이 값이 있는 곳에 촘촘히 놓인다"))):
        top = 46 + row * 150
        plane = Plane(60, top, 560, 90, (-9.6, 9.6), (0, 1.15))
        points = [plane.point(-9.6, 0)] + [plane.point(-9.6 + 19.2 * step / 200, bell(-9.6 + 19.2 * step / 200)) for step in range(201)] + [plane.point(9.6, 0)]
        joined = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        body.append(f"<polygon points='{joined}' fill='{BLUE_BACKGROUND}' stroke='{BLUE}' stroke-width='1.5'/>")
        x1, y = plane.point(-9.6, 0)
        x2, _ = plane.point(9.6, 0)
        body.append(line(x1, y, x2, y, INK, 1.5))
        for number in range(-7, 8):
            x, _ = plane.point(number * limit / 7, 0)
            body.append(line(x, y - 34, x, y + 6, ORANGE, 1.5))
        ox, _ = plane.point(9.0, 0)
        body += circle(ox, y - 8, 5, RED_BACKGROUND, RED)
        body.append(text(ox, y - 20, "큰 값 하나", RED, 11))
        body.append(text(60, top - 12, title, INK, 13, anchor="start", weight="bold"))
        body.append(text(640, top + 50, note, MUTED, 12, anchor="start"))
    save(OUTPUT / "outlier.svg", 940, 320, body)


if __name__ == "__main__":
    figure_sizes()
    figure_grid()
    figure_affine()
    figure_error()
    figure_outlier()
