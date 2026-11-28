"""3장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch03.py
출력: book/src/images/ch03/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch03"  # noqa: F405


def f(x):
    return 2 * x + 1


def figure_machine():
    """함수는 입력을 받아 출력을 내는 기계다. 표기와 코드를 나란히 놓는다."""
    body = []
    body += circle(80, 80, 28, ORANGE_BACKGROUND, ORANGE, "3", 18)
    body.append(text(80, 136, "입력 x", MUTED, 13))
    body.append(line(112, 80, 216, 80, MUTED, 1.5, arrow=True))
    body += box(220, 44, 220, 72, "f", "2를 곱하고 1을 더한다", BLUE_BACKGROUND, BLUE)
    body.append(line(440, 80, 544, 80, MUTED, 1.5, arrow=True))
    body += circle(576, 80, 28, GREEN_BACKGROUND, GREEN, "7", 18)
    body.append(text(576, 136, "출력 f(x)", MUTED, 13))
    body.append(text(180, 190, "수식", MUTED, 13))
    body.append(text(180, 216, "f(x) = 2x + 1", INK, 17, weight="bold"))
    body.append(text(180, 242, "f(3) = 7", INK, 17))
    body.append(text(480, 190, "코드", MUTED, 13))
    body.append(text(480, 216, "def f(x): return 2 * x + 1", INK, 15, monospace=True))
    body.append(text(480, 242, "f(3)  # 7", INK, 15, monospace=True))
    save(OUTPUT / "machine.svg", 660, 264, body)


def figure_graph():
    """입력과 출력의 표를 점으로 찍고 이으면 그래프가 된다."""
    body = [text(110, 30, "1. 표를 만든다", MUTED, 13), text(480, 30, "2. 점을 찍고 잇는다", MUTED, 13)]
    body.append(rectangle(40, 46, 140, 34, GRAY_BACKGROUND, MUTED, 4))
    body.append(text(75, 68, "x", weight="bold"))
    body.append(text(145, 68, "f(x)", weight="bold"))
    for index, x in enumerate([-2, -1, 0, 1, 2]):
        y = 80 + index * 34
        body.append(rectangle(40, y, 140, 34, "#ffffff", MUTED, 0))
        body.append(text(75, y + 22, format_number(x)))
        body.append(text(145, y + 22, format_number(f(x)), BLUE, weight="bold"))
    plane = Plane(280, 50, 400, 240, (-3, 3), (-4, 6))
    body += plane.axes(x_ticks=range(-3, 4), y_ticks=range(-4, 7, 2), x_label="x", y_label="f(x)")
    body.append(plane.curve(f, BLUE))
    for x in [-2, -1, 0, 1, 2]:
        body.append(plane.dot(x, f(x)))
    screen_x, screen_y = plane.point(2, f(2))
    body.append(text(screen_x + 12, screen_y + 4, "(2, 5)", ORANGE, 13, anchor="start"))
    save(OUTPUT / "graph.svg", 720, 330, body)


def figure_slope():
    """기울기는 x가 1 늘 때 y가 늘어나는 양이다."""
    plane = Plane(60, 30, 400, 280, (-1, 4), (-1, 9))
    body = plane.axes(x_ticks=range(-1, 5), y_ticks=range(0, 10, 2), x_label="x", y_label="y")
    body.append(plane.curve(f, BLUE))
    for start in (0, 2):
        x1, y1 = plane.point(start, f(start))
        x2, y2 = plane.point(start + 1, f(start))
        x3, y3 = plane.point(start + 1, f(start + 1))
        body.append(line(x1, y1, x2, y2, GREEN, 2, dash="5 4"))
        body.append(line(x2, y2, x3, y3, RED, 2, dash="5 4"))
        body.append(text((x1 + x2) / 2, y1 + 18, "+1", GREEN, 14, weight="bold"))
        body.append(text(x2 + 10, (y2 + y3) / 2 + 5, "+2", RED, 14, anchor="start", weight="bold"))
        body.append(plane.dot(start, f(start)))
        body.append(plane.dot(start + 1, f(start + 1)))
    x0, y0 = plane.point(0, 1)
    body.append(text(x0 - 12, y0 - 8, "절편 1", ORANGE, 13, anchor="end", weight="bold"))
    body.append(text(590, 110, "y = 2x + 1", BLUE, 20, weight="bold"))
    body.append(text(590, 150, "어디에서 재든", INK, 14))
    body.append(text(590, 172, "x가 1 늘면 y는 2 늘어난다", INK, 14))
    body.append(text(590, 210, "기울기 = 2", RED, 16, weight="bold"))
    body.append(text(590, 240, "x = 0일 때 y = 1", INK, 14))
    body.append(text(590, 270, "절편 = 1", ORANGE, 16, weight="bold"))
    save(OUTPUT / "slope.svg", 720, 340, body)


def figure_composition():
    """합성함수는 함수를 이어 붙인 파이프라인이다."""
    body = [text(360, 30, "square(g(3)): 안쪽의 g부터 계산한다", MUTED, 13)]
    body += circle(60, 90, 26, ORANGE_BACKGROUND, ORANGE, "3", 18)
    body.append(line(90, 90, 156, 90, MUTED, 1.5, arrow=True))
    body += box(160, 58, 150, 64, "g", "2를 곱하고 1을 더한다", BLUE_BACKGROUND, BLUE)
    body.append(line(310, 90, 366, 90, MUTED, 1.5, arrow=True))
    body += circle(396, 90, 26, GRAY_BACKGROUND, MUTED, "7", 18)
    body.append(line(426, 90, 482, 90, MUTED, 1.5, arrow=True))
    body += box(486, 58, 120, 64, "square", "제곱한다", GREEN_BACKGROUND, GREEN)
    body.append(line(606, 90, 652, 90, MUTED, 1.5, arrow=True))
    body += circle(682, 90, 26, ORANGE_BACKGROUND, ORANGE, "49", 18)
    body.append(text(360, 168, "순서를 바꾸면 g(square(3)): 3 → 9 → 19. 결과가 달라진다", INK, 14))
    save(OUTPUT / "composition.svg", 730, 190, body)


def figure_layers():
    """신경망은 층이라는 함수를 이어 붙인 합성함수다."""
    body = [text(365, 30, "신경망 = 층을 이어 붙인 합성함수", MUTED, 13)]
    names = [("입력 x", ORANGE_BACKGROUND, ORANGE), ("층 1", BLUE_BACKGROUND, BLUE), ("층 2", BLUE_BACKGROUND, BLUE), ("층 3", BLUE_BACKGROUND, BLUE), ("출력 y", GREEN_BACKGROUND, GREEN)]
    for index, (name, fill, stroke) in enumerate(names):
        x = 30 + index * 140
        body += box(x, 54, 110, 56, name, None, fill, stroke)
        if index < len(names) - 1:
            body.append(line(x + 110, 82, x + 136, 82, MUTED, 1.5, arrow=True))
    body.append(text(365, 150, "y = f₃(f₂(f₁(x)))", INK, 20, weight="bold"))
    body.append(text(365, 178, "각 층은 0장에서 본 일을 한다: 곱하고, 더하고, 꺾는다", MUTED, 13))
    save(OUTPUT / "layers.svg", 730, 196, body)


if __name__ == "__main__":
    figure_machine()
    figure_graph()
    figure_slope()
    figure_composition()
    figure_layers()
