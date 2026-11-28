"""30장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch30.py
출력: book/src/images/ch30/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch30"  # noqa: F405


def figure_gap():
    """모델이 복잡해질수록 학습 오차는 줄지만 시험 오차는 다시 커진다."""
    plane = Plane(70, 40, 520, 240, (0, 10), (0, 1))
    training = lambda x: 0.05 + 0.85 * math.exp(-0.55 * x)
    testing = lambda x: 0.22 + 0.7 * math.exp(-0.8 * x) + 0.006 * max(0, x - 2) ** 2.1
    body = []
    for start, end, fill, name in ((0, 2.6, "#f3f4f6", "과소적합"), (2.6, 5.4, GREEN_BACKGROUND, "알맞음"), (5.4, 10, RED_BACKGROUND, "과적합")):
        x1, y1 = plane.point(start, 1)
        x2, y2 = plane.point(end, 0)
        body.append(f"<rect x='{x1:.1f}' y='{y1:.1f}' width='{x2 - x1:.1f}' height='{y2 - y1:.1f}' fill='{fill}' fill-opacity='0.6'/>")
        body.append(text((x1 + x2) / 2, y1 + 20, name, INK, 14, weight="bold"))
    x1, y = plane.point(0, 0)
    x2, _ = plane.point(10, 0)
    _, top = plane.point(0, 1)
    body.append(line(x1, y, x2, y, INK, 1.5, arrow=True))
    body.append(line(x1, y, x1, top, INK, 1.5, arrow=True))
    body.append(plane.curve(training, BLUE))
    body.append(plane.curve(testing, ORANGE))
    body.append(text((x1 + x2) / 2, y + 26, "모델이 얼마나 자유로운가 (차수, 매개변수의 수, 학습한 걸음 수)", MUTED, 13))
    body.append(text(x1 - 8, top + 4, "오차", MUTED, 13, anchor="end"))
    px, py = plane.point(9.2, training(9.2))
    body.append(text(px, py - 10, "학습 오차", BLUE, 13, weight="bold"))
    px, py = plane.point(9.0, testing(9.0))
    body.append(text(px - 8, py - 12, "시험 오차", ORANGE, 13, weight="bold"))
    gx, gy1 = plane.point(8, training(8))
    _, gy2 = plane.point(8, testing(8))
    body.append(line(gx, gy1 - 4, gx, gy2 + 4, RED, 1.5, dash="4 3"))
    body.append(text(gx - 8, (gy1 + gy2) / 2 + 4, "이 틈이 과적합", RED, 12, anchor="end"))
    save(OUTPUT / "gap.svg", 640, 320, body)


def figure_penalties():
    """L2 벌점과 L1 벌점: 0으로 당기는 힘이 다르다."""
    body = []
    cases = [("L2 벌점: λw²", lambda w: w * w, BLUE, "당기는 힘 = 기울기 2λw", "0에 가까워지면 힘이 약해진다"), ("L1 벌점: λ|w|", abs, ORANGE, "당기는 힘 = 기울기 ±λ", "끝까지 같은 힘으로 당긴다")]
    for index, (title, function, color, first, second) in enumerate(cases):
        plane = Plane(60 + index * 370, 50, 300, 180, (-2.2, 2.2), (0, 4.4))
        body += plane.axes(x_ticks=(-2, -1, 1, 2), x_label="w")
        body.append(plane.curve(function, color))
        body.append(text(plane.left + 150, 30, title, INK, 15, weight="bold"))
        for start, length in ((1.8, 0.9 if index == 0 else 0.5), (0.6, 0.3 if index == 0 else 0.5)):
            x1, y = plane.point(start, function(start))
            x2, _ = plane.point(start - length, 0)
            body.append(line(x1, y - 14, x2, y - 14, RED, 2.5, arrow=True))
        body.append(text(plane.left + 150, 262, first, color, 13, weight="bold"))
        body.append(text(plane.left + 150, 282, second, MUTED, 12))
    save(OUTPUT / "penalties.svg", 780, 300, body)


def figure_shrink():
    """같은 가중치에 L2와 L1을 한 걸음씩 적용한다."""
    weights = [3.0, 1.0, 0.3, -0.2, -2.0]
    rows = [("처음", weights, INK), ("L2: 모두 0.8배", [weight * 0.8 for weight in weights], BLUE), ("L1: 모두 0.4씩 0 쪽으로", [math.copysign(max(abs(weight) - 0.4, 0), weight) for weight in weights], ORANGE)]
    body = []
    place = lambda value: 400 + value * 100
    for row, (name, values, color) in enumerate(rows):
        y = 60 + row * 80
        body.append(line(place(-3.3), y, place(3.3), y, INK, 1.5))
        for tick in range(-3, 4):
            body.append(line(place(tick), y, place(tick), y + 5, INK, 1.5))
            body.append(text(place(tick), y + 20, format_number(tick), MUTED, 11))
        zeros = sum(1 for value in values if value == 0)
        for value in values:
            body += circle(place(value), y, 7, "#ffffff" if value == 0 else color, color)
        body.append(text(40, y - 16, name, color, 14, anchor="start", weight="bold"))
        if row > 0:
            body.append(text(760, y - 16, f"정확히 0이 된 것: {zeros}개", MUTED, 12, anchor="end"))
    body.append(text(400, 268, "L2는 큰 것을 많이, 작은 것을 조금 줄인다. L1은 똑같이 줄여서 작은 것부터 0에 닿는다", MUTED, 13))
    save(OUTPUT / "shrink.svg", 800, 286, body)


def network(left, top, off, title, caption):
    """가운데 층의 몇 칸이 꺼진 작은 신경망."""
    parts = [text(left + 100, top - 14, title, INK, 13, weight="bold")]
    inputs = [(left, top + 40 + index * 50) for index in range(3)]
    hidden = [(left + 100, top + 15 + index * 40) for index in range(5)]
    outputs = [(left + 200, top + 65 + index * 50) for index in range(2)]
    for index, (hx, hy) in enumerate(hidden):
        dropped = index in off
        for x, y in inputs:
            parts.append(line(x + 12, y, hx - 14, hy, GRID if dropped else MUTED, 1))
        for x, y in outputs:
            parts.append(line(hx + 14, hy, x - 12, y, GRID if dropped else MUTED, 1))
    for x, y in inputs + outputs:
        parts += circle(x, y, 12, GRAY_BACKGROUND, MUTED)
    for index, (hx, hy) in enumerate(hidden):
        if index in off:
            parts += circle(hx, hy, 14, "#ffffff", GRID)
            parts.append(line(hx - 8, hy - 8, hx + 8, hy + 8, RED, 2))
            parts.append(line(hx - 8, hy + 8, hx + 8, hy - 8, RED, 2))
        else:
            parts += circle(hx, hy, 14, BLUE_BACKGROUND, BLUE)
    parts.append(text(left + 100, top + 222, caption, MUTED, 12))
    return parts


def figure_dropout():
    """드롭아웃: 걸음마다 다른 칸을 끄고, 쓸 때는 모두 켠다."""
    body = []
    body += network(40, 50, {1, 3}, "학습: 이번 걸음", "2번과 4번 칸이 꺼졌다")
    body += network(300, 50, {0, 3, 4}, "학습: 다음 걸음", "이번에는 1, 4, 5번 칸")
    body += network(560, 50, set(), "쓸 때", "모든 칸을 켠다")
    save(OUTPUT / "dropout.svg", 800, 290, body)


if __name__ == "__main__":
    figure_gap()
    figure_penalties()
    figure_shrink()
    figure_dropout()
