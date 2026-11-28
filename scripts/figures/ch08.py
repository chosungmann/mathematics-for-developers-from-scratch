"""8장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch08.py
출력: book/src/images/ch08/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch08"  # noqa: F405


def arrow(plane, x1, y1, x2, y2, color, width=3):
    start_x, start_y = plane.point(x1, y1)
    end_x, end_y = plane.point(x2, y2)
    return line(start_x, start_y, end_x, end_y, color, width, arrow=True)


def figure_pairing():
    """내적: 같은 자리끼리 곱해서 전부 더한다."""
    body = [text(360, 28, "같은 자리끼리 곱하고, 전부 더한다", MUTED, 13)]
    first, second = [2, 1], [1, 3]
    for index in range(2):
        x = 150 + index * 220
        body.append(rectangle(x, 50, 70, 44, BLUE_BACKGROUND, BLUE, 6))
        body.append(text(x + 35, 79, str(first[index]), INK, 20))
        body.append(text(x + 35, 122, "×", MUTED, 18))
        body.append(rectangle(x, 134, 70, 44, ORANGE_BACKGROUND, ORANGE, 6))
        body.append(text(x + 35, 163, str(second[index]), INK, 20))
        body.append(line(x + 35, 182, x + 35, 208, MUTED, 1.5, arrow=True))
        body.append(rectangle(x, 212, 70, 44, GREEN_BACKGROUND, GREEN, 6))
        body.append(text(x + 35, 241, str(first[index] * second[index]), INK, 20))
    body.append(text(100, 79, "a", BLUE, 18, weight="bold"))
    body.append(text(100, 163, "b", ORANGE, 18, weight="bold"))
    body.append(text(295, 241, "+", MUTED, 22))
    body.append(text(480, 241, "=", MUTED, 22))
    body.append(rectangle(520, 212, 70, 44, GREEN, GREEN, 6))
    body.append(text(555, 242, "5", "#ffffff", 22, weight="bold"))
    body.append(text(555, 280, "숫자 하나", MUTED, 12))
    save(OUTPUT / "pairing.svg", 720, 296, body)


def figure_sign():
    """내적의 부호는 두 화살표가 같은 쪽을 향하는지 알려 준다."""
    cases = [((2, 2), "같은 쪽을 향한다", "내적 = 6 &gt; 0", GREEN), ((0, 2), "직각이다", "내적 = 0", MUTED), ((-2, 2), "반대쪽을 향한다", "내적 = −6 &lt; 0", RED)]
    body = []
    for index, ((bx, by), meaning, value, color) in enumerate(cases):
        plane = Plane(30 + index * 240, 30, 210, 150, (-3.5, 3.5), (-1, 4))
        body.append(arrow(plane, 0, 0, 3, 0, BLUE))
        body.append(arrow(plane, 0, 0, bx, by, ORANGE))
        x, y = plane.point(3, 0)
        body.append(text(x, y + 20, "a", BLUE, 14, weight="bold"))
        x, y = plane.point(bx, by)
        body.append(text(x + 12, y, "b", ORANGE, 14, weight="bold"))
        center = plane.left + 105
        body.append(text(center, 214, meaning, INK, 14))
        body.append(text(center, 240, value, color, 16, weight="bold"))
    save(OUTPUT / "sign.svg", 740, 260, body)


def figure_projection():
    """정사영: 한 벡터가 다른 벡터의 방향에 드리우는 그림자."""
    plane = Plane(60, 30, 360, 300, (-1, 5), (-1, 4))
    body = plane.axes(x_ticks=range(1, 6), y_ticks=range(1, 5))
    body.append(arrow(plane, 0, 0, 4, 4, "#bfdbfe", 6))
    body.append(arrow(plane, 0, 0, 2, 2, GREEN, 5))
    x1, y1 = plane.point(1, 3)
    x2, y2 = plane.point(2, 2)
    body.append(line(x1, y1, x2, y2, MUTED, 1.5, dash="5 4"))
    body.append(arrow(plane, 0, 0, 1, 3, ORANGE))
    body.append(text(x1, y1 - 14, "a = (1, 3)", ORANGE, 14, weight="bold"))
    x, y = plane.point(4, 4)
    body.append(text(x + 4, y + 22, "b의 방향", "#3b82f6", 13, anchor="start", weight="bold"))
    body.append(text(x2 + 14, y2 + 16, "그림자 (2, 2)", GREEN, 14, anchor="start", weight="bold"))
    body.append(text(590, 100, "b의 방향 위로", MUTED, 13))
    body.append(text(590, 122, "수직으로 빛을 비췄을 때", MUTED, 13))
    body.append(text(590, 144, "a가 드리우는 그림자", MUTED, 13))
    body.append(text(590, 200, "그림자의 길이", INK, 14))
    body.append(text(590, 228, "= a와 (길이 1로 줄인 b)의 내적", INK, 14))
    body.append(text(590, 262, "≈ 2.83", GREEN, 18, weight="bold"))
    save(OUTPUT / "projection.svg", 760, 360, body)


def figure_pattern_detector():
    """가중치와 닮은 입력일수록 내적이 크다."""
    def grid(x, y, values, size=26):
        parts = []
        for index, value in enumerate(values):
            row, column = divmod(index, 3)
            parts.append(rectangle(x + column * size, y + row * size, size, size, INK if value else "#ffffff", MUTED, 0))
        return parts

    cross = [0, 1, 0, 1, 1, 1, 0, 1, 0]
    pictures = [("십자", [0, 1, 0, 1, 1, 1, 0, 1, 0]), ("가로줄", [0, 0, 0, 1, 1, 1, 0, 0, 0]), ("네 귀퉁이", [1, 0, 1, 0, 0, 0, 1, 0, 1])]
    body = [text(90, 30, "가중치", MUTED, 13), text(450, 30, "입력 그림과, 가중치와의 내적", MUTED, 13)]
    body += grid(51, 56, cross)
    body.append(text(90, 160, "십자를 찾는 칸", BLUE, 13, weight="bold"))
    for index, (name, values) in enumerate(pictures):
        x = 250 + index * 160
        body += grid(x, 56, values)
        score = sum(w * v for w, v in zip(cross, values))
        body.append(text(x + 39, 160, name, INK, 13))
        body.append(text(x + 39, 190, f"내적 {score}", GREEN if score == 5 else MUTED, 17, weight="bold"))
    body.append(text(450, 224, "겹치는 칸이 많을수록 내적이 크다", MUTED, 13))
    save(OUTPUT / "pattern_detector.svg", 740, 244, body)


if __name__ == "__main__":
    figure_pairing()
    figure_sign()
    figure_projection()
    figure_pattern_detector()
