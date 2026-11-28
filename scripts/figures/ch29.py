"""29장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch29.py
출력: book/src/images/ch29/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch29"  # noqa: F405


def figure_symmetry():
    """가중치가 모두 같으면 가운데 칸들이 영원히 같은 값을 낸다."""
    body = [text(190, 26, "가중치가 모두 같을 때", INK, 14, weight="bold")]
    for column, (left, same) in enumerate(((60, True), (440, False))):
        inputs = [(left, 80 + index * 60) for index in range(3)]
        hidden = [(left + 130, 60 + index * 50) for index in range(4)]
        output = (left + 260, 135)
        colors = [BLUE, BLUE, BLUE, BLUE] if same else [BLUE, ORANGE, GREEN, RED]
        for x1, y1 in inputs:
            for (x2, y2), color in zip(hidden, colors):
                body.append(line(x1 + 16, y1, x2 - 18, y2, color if not same else MUTED, 1))
        for (x2, y2), color in zip(hidden, colors):
            body.append(line(x2 + 18, y2, output[0] - 18, output[1], color if not same else MUTED, 1))
        for x, y in inputs:
            body += circle(x, y, 16, GRAY_BACKGROUND, MUTED)
        fills = {BLUE: BLUE_BACKGROUND, ORANGE: ORANGE_BACKGROUND, GREEN: GREEN_BACKGROUND, RED: RED_BACKGROUND}
        values = ["0.45"] * 4 if same else ["0.12", "0.80", "0", "0.33"]
        for (x, y), color, value in zip(hidden, colors, values):
            body += circle(x, y, 18, fills[color], color, value, 11)
        body += circle(output[0], output[1], 18, GRAY_BACKGROUND, MUTED)
    body.append(text(570, 26, "가중치가 제각각일 때", INK, 14, weight="bold"))
    body.append(text(190, 262, "네 칸이 같은 값, 같은 그래디언트", BLUE, 13, weight="bold"))
    body.append(text(190, 282, "→ 똑같이 고쳐진다. 칸 하나와 다를 바 없다", MUTED, 12))
    body.append(text(570, 262, "칸마다 다른 것을 본다", INK, 13, weight="bold"))
    body.append(text(570, 282, "→ 난수로 시작해야 하는 까닭", MUTED, 12))
    save(OUTPUT / "symmetry.svg", 760, 300, body)


def figure_vanish_explode():
    """층을 지날 때마다 값의 크기가 몇 배가 되는가."""
    body = [text(380, 26, "층을 지날 때마다 값의 크기에 같은 수가 곱해진다", INK, 14, weight="bold")]
    rows = [("0.7배씩", 0.7071, BLUE, "스무 층 뒤 0.001배: 사라진다"), ("1배씩", 1.0, GREEN, "그대로 유지된다"), ("1.4배씩", 1.4142, RED, "스무 층 뒤 1,024배: 폭발한다")]
    for row, (name, factor, color, caption) in enumerate(rows):
        base = 110 + row * 90
        body.append(text(70, base - 22, name, color, 14, anchor="end", weight="bold"))
        for layer in range(20):
            height = min(60, 14 * factor ** (layer + 1))
            clipped = 14 * factor ** (layer + 1) > 60
            x = 90 + layer * 24
            body.append(f"<rect x='{x}' y='{base - height:.2f}' width='16' height='{max(height, 0.6):.2f}' fill='{color}' fill-opacity='{0.35 if clipped else 0.8}'/>")
        body.append(line(86, base, 574, base, INK, 1))
        body.append(text(590, base - 22, caption, MUTED, 13, anchor="start"))
    body.append(text(98, 310, "1층", MUTED, 11))
    body.append(text(554, 310, "20층", MUTED, 11))
    body.append(text(330, 310, "(막대가 그림 밖으로 나가는 곳은 흐리게 잘랐다)", MUTED, 11))
    save(OUTPUT / "vanish_explode.svg", 800, 326, body)


def term(index):
    """아래 첨자가 붙은 w와 x의 곱. 글꼴에 없는 첨자 글자를 피하려고 tspan으로 내려 쓴다."""
    lowered = f"<tspan dy='5' font-size='70%'>{index}</tspan>"
    # 내려 쓴 뒤에는 다음 글자에서 줄을 다시 올린다. 맨 끝은 폭이 없는 빈칸이 그 일을 한다.
    return f"w{lowered}<tspan dy='-5'>x</tspan>{lowered}<tspan dy='-5'>&#8203;</tspan>"


def figure_variance_sum():
    """합의 분산은 항의 수만큼 불어난다."""
    body = [text(380, 30, f"z = {term(1)} + {term(2)} + ⋯ + {term('n')}", INK, 22, weight="bold")]
    body.append(text(380, 58, "독립이고 평균이 0인 것 n개를 더한다", MUTED, 13))
    for index in range(6):
        x = 80 + index * 70
        body.append(rectangle(x, 84, 56, 40, BLUE_BACKGROUND, BLUE, 4))
        body.append(text(x + 28, 109, "⋯" if index == 4 else term("n" if index == 5 else index + 1), BLUE, 14))
    body.append(text(290, 150, "항 하나의 분산: (가중치의 분산) × (입력의 제곱의 평균)", BLUE, 13))
    body.append(line(520, 104, 570, 104, MUTED, 2, arrow=True))
    body.append(rectangle(580, 76, 150, 56, ORANGE_BACKGROUND, ORANGE, 4))
    body.append(text(655, 100, "z의 분산", ORANGE, 14, weight="bold"))
    body.append(text(655, 120, "= n × 항 하나의 분산", ORANGE, 12))
    body.append(text(380, 196, "n × (가중치의 분산) = 1 이면 크기가 그대로", INK, 15, weight="bold"))
    body.append(text(380, 222, "ReLU가 절반을 0으로 만들므로, ReLU를 쓸 때는 n × (가중치의 분산) = 2", GREEN, 14, weight="bold"))
    save(OUTPUT / "variance_sum.svg", 760, 240, body)


def figure_relu_half():
    """ReLU는 종 모양의 왼쪽 절반을 0으로 보낸다."""
    density = lambda x: math.exp(-(x**2) / 2) / math.sqrt(2 * math.pi)
    body = []
    for index, title in enumerate(("ReLU 앞: z", "ReLU 뒤: max(0, z)")):
        plane = Plane(60 + index * 370, 50, 300, 170, (-3.2, 3.2), (0, 0.5))
        x1, y = plane.point(-3.2, 0)
        x2, _ = plane.point(3.2, 0)
        start = -3.2 if index == 0 else 0
        points = [plane.point(start, 0)] + [plane.point(start + (3.2 - start) * step / 60, density(start + (3.2 - start) * step / 60)) for step in range(61)] + [plane.point(3.2, 0)]
        joined = " ".join(f"{px:.2f},{py:.2f}" for px, py in points)
        body.append(f"<polygon points='{joined}' fill='{BLUE_BACKGROUND}' stroke='{BLUE}' stroke-width='2'/>")
        body.append(line(x1, y, x2, y, INK, 1.5))
        zx, _ = plane.point(0, 0)
        body.append(text(zx, y + 18, "0", MUTED, 12))
        if index == 1:
            _, top = plane.point(0, 0.48)
            body.append(line(zx, y, zx, top, ORANGE, 5))
            body.append(text(zx - 10, top + 6, "절반이 0에 몰린다", ORANGE, 12, anchor="end", weight="bold"))
        body.append(text(plane.left + 150, 30, title, INK, 14, weight="bold"))
    body.append(text(210, 252, "제곱의 평균 = z의 분산", BLUE, 13, weight="bold"))
    body.append(text(580, 252, "제곱의 평균 = z의 분산의 절반", ORANGE, 13, weight="bold"))
    save(OUTPUT / "relu_half.svg", 760, 270, body)


def figure_norm_axes():
    """배치 정규화는 열마다, 층 정규화는 줄마다."""
    body = []
    values = [["1", "2", "3"], ["4", "6", "8"], ["7", "4", "13"], ["0", "0", "12"]]
    for index, (title, caption, color, fill) in enumerate((("배치 정규화", "열마다: 같은 칸을 여러 샘플에 걸쳐", BLUE, BLUE_BACKGROUND), ("층 정규화", "줄마다: 한 샘플 안의 여러 칸에 걸쳐", ORANGE, ORANGE_BACKGROUND))):
        left = 110 + index * 380
        body.append(text(left + 90, 28, title, color, 15, weight="bold"))
        for row in range(4):
            body.append(text(left - 14, 82 + row * 40, f"샘플 {row + 1}", MUTED, 11, anchor="end"))
            for column in range(3):
                picked = column == 0 if index == 0 else row == 0
                body.append(f"<rect x='{left + column * 60}' y='{56 + row * 40}' width='60' height='40' fill='{fill if picked else '#ffffff'}' stroke='{GRID}' stroke-width='1.5'/>")
                body.append(text(left + column * 60 + 30, 82 + row * 40, values[row][column], INK, 14))
        for column in range(3):
            body.append(text(left + column * 60 + 30, 50, f"칸 {column + 1}", MUTED, 11))
        if index == 0:
            body.append(f"<rect x='{left}' y='56' width='60' height='160' fill='none' stroke='{color}' stroke-width='3'/>")
            body.append(line(left + 30, 226, left + 30, 244, color, 2, arrow=True))
        else:
            body.append(f"<rect x='{left}' y='56' width='180' height='40' fill='none' stroke='{color}' stroke-width='3'/>")
            body.append(line(left + 190, 76, left + 210, 76, color, 2, arrow=True))
        body.append(text(left + 90, 292, caption, MUTED, 12))
    body.append(text(140, 262, "평균 3, 분산 7.5", BLUE, 12, weight="bold"))
    body.append(text(712, 72, "평균 2", ORANGE, 12, anchor="start", weight="bold"))
    body.append(text(712, 90, "분산 0.67", ORANGE, 12, anchor="start", weight="bold"))
    body.append(text(390, 322, "표의 모양은 (N, D). 배치 정규화는 axis=0, 층 정규화는 axis=1", INK, 13))
    save(OUTPUT / "norm_axes.svg", 800, 340, body)


if __name__ == "__main__":
    figure_symmetry()
    figure_vanish_explode()
    figure_variance_sum()
    figure_relu_half()
    figure_norm_axes()
