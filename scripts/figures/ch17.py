"""17장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch17.py
출력: book/src/images/ch17/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch17"  # noqa: F405


def area_under(plane, function, start, end, fill, samples=80):
    """곡선과 가로축 사이를 색칠한다."""
    points = [plane.point(start, 0)]
    for index in range(samples + 1):
        x = start + (end - start) * index / samples
        points.append(plane.point(x, function(x)))
    points.append(plane.point(end, 0))
    joined = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f"<polygon points='{joined}' fill='{fill}' fill-opacity='0.75'/>"


def bars(plane, function, start, end, pieces, fill, stroke):
    """가운데 높이로 세운 막대들."""
    parts = []
    width = (end - start) / pieces
    for index in range(pieces):
        left = start + index * width
        height = function(left + width / 2)
        x1, y1 = plane.point(left, height)
        x2, y2 = plane.point(left + width, 0)
        parts.append(f"<rect x='{x1:.2f}' y='{y1:.2f}' width='{x2 - x1:.2f}' height='{y2 - y1:.2f}' fill='{fill}' stroke='{stroke}' stroke-width='1'/>")
    return parts


def figure_speed():
    """속도 그래프 아래의 넓이가 간 거리다."""
    body = []
    left = Plane(60, 60, 270, 190, (0, 3.4), (0, 100))
    body.append(area_under(left, lambda t: 60, 0, 3, BLUE_BACKGROUND))
    body += left.axes(x_ticks=(1, 2, 3), y_ticks=(30, 60, 90), x_label="시간", y_label="속도 (km/h)")
    x1, y1 = left.point(0, 60)
    x2, _ = left.point(3, 60)
    body.append(line(x1, y1, x2, y1, BLUE, 2.5))
    cx, cy = left.point(1.5, 30)
    body.append(text(cx, cy, "60 × 3 = 180 km", BLUE, 14, weight="bold"))
    body.append(text(195, 20, "속도가 일정할 때: 직사각형의 넓이", INK, 13, weight="bold"))
    speed = lambda t: 30 + 50 * math.sin(t * 0.9) ** 2
    right = Plane(430, 60, 270, 190, (0, 3.4), (0, 100))
    body.append(area_under(right, speed, 0, 3, ORANGE_BACKGROUND))
    body += right.axes(x_ticks=(1, 2, 3), y_ticks=(30, 60, 90), x_label="시간", y_label="속도 (km/h)")
    body.append(polyline([right.point(3 * index / 80, speed(3 * index / 80)) for index in range(81)], ORANGE))
    cx, cy = right.point(1.6, 22)
    body.append(text(cx, cy, "이 넓이가 간 거리", ORANGE, 14, weight="bold"))
    body.append(text(565, 20, "속도가 변할 때: 곡선 아래의 넓이", INK, 13, weight="bold"))
    save(OUTPUT / "speed.svg", 760, 300, body)


def figure_bars():
    """막대를 잘게 쪼갤수록 곡선 아래의 넓이에 다가간다."""
    square = lambda x: x * x
    body = []
    for index, (pieces, total) in enumerate(((4, None), (16, None), (64, None))):
        plane = Plane(40 + index * 240, 50, 200, 200, (0, 2.2), (0, 4.4))
        body += bars(plane, square, 0, 2, pieces, BLUE_BACKGROUND, BLUE)
        body += plane.axes(x_ticks=(1, 2), y_ticks=(2, 4))
        body.append(plane.curve(square, ORANGE))
        width = 2 / pieces
        value = sum(square(i * width + width / 2) * width for i in range(pieces))
        body.append(text(plane.left + 100, 32, f"막대 {pieces}개", INK, 14, weight="bold"))
        body.append(text(plane.left + 100, 284, f"넓이의 합 {value:.4f}", BLUE, 13, weight="bold"))
    body.append(text(370, 314, "진짜 넓이는 8/3 = 2.6667. 막대가 많아질수록 틈과 삐져나온 부분이 사라진다", MUTED, 13))
    save(OUTPUT / "bars.svg", 740, 332, body)


def figure_notation():
    """적분 기호의 조각들과 반복문의 조각들."""
    body = [text(370, 28, "적분 기호는 합 기호의 매끄러운 판", MUTED, 13)]
    body.append(f"<text x='120' y='150' font-size='96' fill='{INK}' text-anchor='middle' font-family='Times New Roman, serif' font-style='italic'>∫</text>")
    body.append(text(152, 86, "b", GREEN, 22, weight="bold"))
    body.append(text(140, 176, "a", ORANGE, 22, weight="bold"))
    body.append(text(222, 136, "f(x)", BLUE, 34, weight="bold"))
    body.append(text(300, 136, "dx", RED, 34, weight="bold"))
    body.append(text(60, 196, "어디서부터", ORANGE, 12))
    body.append(text(196, 70, "어디까지", GREEN, 12))
    body.append(text(222, 172, "막대의 높이", BLUE, 12))
    body.append(text(308, 172, "막대의 폭", RED, 12))
    body.append(text(380, 130, "≈", MUTED, 34))
    body.append(rectangle(420, 70, 300, 116, GRAY_BACKGROUND, MUTED))
    body.append(text(436, 100, "total = 0", INK, 15, anchor="start", monospace=True))
    body.append(text(436, 126, f"for x in <tspan fill='{ORANGE}' font-weight='bold'>a</tspan>부터 <tspan fill='{GREEN}' font-weight='bold'>b</tspan>까지 잘게:", INK, 15, anchor="start", monospace=True))
    body.append(text(436, 152, f"    total += <tspan fill='{BLUE}' font-weight='bold'>f(x)</tspan> * <tspan fill='{RED}' font-weight='bold'>dx</tspan>", INK, 15, anchor="start", monospace=True))
    body.append(text(570, 214, "높이 × 폭 = 막대 하나의 넓이. 그걸 전부 더한다", MUTED, 12))
    save(OUTPUT / "notation.svg", 740, 232, body)


def figure_one_more_bar():
    """넓이를 쌓아 가는 함수의 기울기는 원래 함수의 높이다."""
    square = lambda x: x * x
    plane = Plane(60, 30, 380, 280, (0, 2.3), (0, 4.6))
    body = [area_under(plane, square, 0, 1.5, BLUE_BACKGROUND)]
    x1, y1 = plane.point(1.5, square(1.5))
    x2, y2 = plane.point(1.65, 0)
    body.append(f"<rect x='{x1:.2f}' y='{y1:.2f}' width='{x2 - x1:.2f}' height='{y2 - y1:.2f}' fill='{ORANGE_BACKGROUND}' stroke='{ORANGE}' stroke-width='1.5'/>")
    body += plane.axes(x_ticks=(1, 2), y_ticks=(1, 2, 3, 4), x_label="x")
    body.append(plane.curve(square, INK))
    cx, cy = plane.point(0.95, 0.35)
    body.append(text(cx, cy, "지금까지 쌓은 넓이 F(x)", BLUE, 13, weight="bold"))
    body.append(line(x2 + 60, y1 + 40, x2 + 6, y1 + 60, ORANGE, 1.5, arrow=True))
    body.append(text(x2 + 66, y1 + 36, "새로 붙은 막대", ORANGE, 13, anchor="start", weight="bold"))
    body.append(text(590, 96, "x를 dx만큼 더 가면", MUTED, 13))
    body.append(text(590, 120, "넓이가 막대 하나만큼 는다", MUTED, 13))
    body.append(text(590, 164, "늘어난 넓이 = f(x) × dx", ORANGE, 16, weight="bold"))
    body.append(text(590, 212, "양쪽을 dx로 나누면", MUTED, 13))
    body.append(text(590, 244, "dF/dx = f(x)", INK, 19, weight="bold"))
    body.append(text(590, 276, "넓이 함수를 미분하면 원래 함수", MUTED, 13))
    save(OUTPUT / "one_more_bar.svg", 760, 340, body)


def figure_bell():
    """종 모양 곡선 아래의 넓이가 확률이다."""
    bell = lambda x: math.exp(-(x**2) / 2) / math.sqrt(2 * math.pi)
    plane = Plane(60, 30, 440, 240, (-4, 4), (0, 0.46))
    body = [area_under(plane, bell, -4, 4, GRAY_BACKGROUND), area_under(plane, bell, -1, 1, BLUE_BACKGROUND)]
    body += plane.axes(x_ticks=range(-4, 5), y_ticks=(0.2, 0.4))
    body.append(plane.curve(bell, INK))
    cx, cy = plane.point(0, 0.15)
    body.append(text(cx, cy, "0.6827", BLUE, 18, weight="bold"))
    body.append(text(640, 90, "곡선 아래 전체 넓이 = 1", INK, 14, weight="bold"))
    body.append(text(640, 140, "−1부터 1까지의 넓이", BLUE, 14, weight="bold"))
    body.append(text(640, 162, "= 값이 그 사이에 있을 확률", MUTED, 13))
    body.append(text(640, 184, "≈ 68%", BLUE, 16, weight="bold"))
    save(OUTPUT / "bell.svg", 780, 300, body)


if __name__ == "__main__":
    figure_speed()
    figure_bars()
    figure_notation()
    figure_one_more_bar()
    figure_bell()
