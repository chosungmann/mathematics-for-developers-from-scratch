"""16장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch16.py
출력: book/src/images/ch16/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch16"  # noqa: F405


def gear(center_x, center_y, radius, teeth, fill, stroke):
    """톱니가 달린 바퀴."""
    points = []
    for index in range(teeth * 4):
        angle = 2 * math.pi * index / (teeth * 4)
        reach = radius + 6 if index % 4 in (0, 1) else radius - 2
        points.append(f"{center_x + reach * math.cos(angle):.1f},{center_y + reach * math.sin(angle):.1f}")
    return [
        f"<polygon points='{' '.join(points)}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
    ]


def figure_gears():
    """맞물린 바퀴 셋. 앞 바퀴가 한 바퀴 돌 때 뒤 바퀴가 도는 횟수는 곱해진다."""
    body = [text(370, 28, "앞 바퀴가 한 바퀴 돌 때 뒤 바퀴가 도는 횟수는 곱해진다", MUTED, 13)]
    wheels = [(110, "A", "1바퀴", ORANGE_BACKGROUND, ORANGE), (370, "B", "2바퀴", BLUE_BACKGROUND, BLUE), (630, "C", "6바퀴", GREEN_BACKGROUND, GREEN)]
    for x, name, turns, fill, stroke in wheels:
        body += gear(x, 120, 44, 14, fill, stroke)
        body.append(text(x, 126, name, stroke, 18, weight="bold"))
        body.append(text(x, 200, turns, INK, 15, weight="bold"))
    body.append(line(176, 120, 300, 120, MUTED, 1.5, arrow=True))
    body.append(text(238, 108, "× 2", BLUE, 16, weight="bold"))
    body.append(line(436, 120, 560, 120, MUTED, 1.5, arrow=True))
    body.append(text(498, 108, "× 3", GREEN, 16, weight="bold"))
    body.append(polyline([(110, 222), (110, 244), (630, 244), (630, 222)], INK, 1.5))
    body.append(text(370, 266, "A에서 C까지: 2 × 3 = × 6", INK, 16, weight="bold"))
    save(OUTPUT / "gears.svg", 740, 284, body)


def figure_chain():
    """합성함수의 기울기는 단계마다의 기울기를 곱한 것이다."""
    body = [text(370, 28, "y = (3x + 1)²을 두 단계로 나눈다", MUTED, 13)]
    body += circle(80, 100, 28, ORANGE_BACKGROUND, ORANGE, "x = 1", 14)
    body.append(line(112, 100, 206, 100, MUTED, 1.5, arrow=True))
    body += box(210, 70, 150, 60, "u = 3x + 1", "안쪽", BLUE_BACKGROUND, BLUE)
    body.append(line(360, 100, 406, 100, MUTED, 1.5, arrow=True))
    body += circle(438, 100, 28, GRAY_BACKGROUND, MUTED, "u = 4", 14)
    body.append(line(470, 100, 516, 100, MUTED, 1.5, arrow=True))
    body += box(520, 70, 110, 60, "y = u²", "바깥", GREEN_BACKGROUND, GREEN)
    body.append(line(630, 100, 666, 100, MUTED, 1.5, arrow=True))
    body += circle(696, 100, 26, ORANGE_BACKGROUND, ORANGE, "16", 14)
    body.append(text(285, 164, "x가 1 늘면 u는 3 는다", BLUE, 13, weight="bold"))
    body.append(text(285, 186, "du/dx = 3", BLUE, 15, weight="bold"))
    body.append(text(575, 164, "u가 1 늘면 y는 2u = 8 는다", GREEN, 13, weight="bold"))
    body.append(text(575, 186, "dy/du = 8", GREEN, 15, weight="bold"))
    body.append(text(370, 236, "x가 1 늘면 y는 3 × 8 = 24 는다:  dy/dx = dy/du × du/dx", INK, 16, weight="bold"))
    save(OUTPUT / "chain.svg", 760, 260, body)


def figure_neuron_chain():
    """칸 하나의 손실을 가중치로 미분한다. 위는 앞으로 계산한 값, 아래는 거슬러 올라가며 곱하는 기울기."""
    nodes = [(70, "w", "0.5", ORANGE_BACKGROUND, ORANGE), (270, "z", "1.0", BLUE_BACKGROUND, BLUE), (470, "a", "0.7311", BLUE_BACKGROUND, BLUE), (670, "L", "0.0723", RED_BACKGROUND, RED)]
    steps = [("z = w × 2 + 0", "dz/dw = x = 2"), ("a = σ(z)", "da/dz = a(1 − a) = 0.1966"), ("L = (a − 1)²", "dL/da = 2(a − 1) = −0.5379")]
    body = [text(370, 28, "위: 앞으로 계산한다.   아래: 단계마다의 기울기를 거꾸로 곱해 온다", MUTED, 13)]
    for x, name, value, fill, stroke in nodes:
        body += circle(x, 110, 34, fill, stroke)
        body.append(text(x, 104, name, stroke, 15, weight="bold"))
        body.append(text(x, 124, value, INK, 13))
    for index, (forward, backward) in enumerate(steps):
        x = 104 + index * 200
        body.append(line(x + 2, 100, x + 130, 100, MUTED, 1.5, arrow=True))
        body.append(text(x + 66, 88, forward, MUTED, 12))
        body.append(line(x + 130, 124, x + 2, 124, GREEN, 1.5, arrow=True))
        body.append(text(x + 66, 146, backward, GREEN, 11, weight="bold"))
    body.append(text(370, 200, "dL/dw = dL/da × da/dz × dz/dw", INK, 16, weight="bold"))
    body.append(text(370, 228, "= (−0.5379) × 0.1966 × 2 = −0.2115", GREEN, 16, weight="bold"))
    save(OUTPUT / "neuron_chain.svg", 740, 250, body)


def figure_vanishing():
    """층을 거슬러 올라갈수록 기울기가 줄어드는 모습."""
    body = [text(370, 28, "층마다 0.25가 곱해지면: 뒤(출력)에서 앞(입력)으로 올수록 기울기가 사라진다", MUTED, 13)]
    for index in range(8):
        value = 0.25 ** (7 - index)
        x = 60 + index * 82
        height = max(2, 130 * (value ** 0.25))
        body.append(rectangle(x, 190 - height, 56, height, BLUE_BACKGROUND, BLUE, 3))
        body.append(text(x + 28, 210, f"층 {index + 1}", MUTED, 12))
        body.append(text(x + 28, 182 - height, f"{value:.0e}" if value < 0.01 else f"{value:.2g}", INK, 11))
    body.append(line(690, 236, 80, 236, GREEN, 1.5, arrow=True))
    body.append(text(385, 256, "기울기는 이 방향으로 전해진다. 막대의 높이는 보기 좋게 눌러 그렸다", MUTED, 12))
    save(OUTPUT / "vanishing.svg", 740, 272, body)


if __name__ == "__main__":
    figure_gears()
    figure_chain()
    figure_neuron_chain()
    figure_vanishing()
