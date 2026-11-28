"""14장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch14.py
출력: book/src/images/ch14/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch14"  # noqa: F405


def square(x):
    return x * x


def straight(plane, slope, through, color, width=2, dash=None):
    """plane 위에 기울기가 slope이고 점 through를 지나는 직선을 그린다."""
    x0, y0 = through
    x_minimum, x_maximum = plane.x_range
    identifier = f"line-{int(plane.left)}-{int(plane.top)}"
    x1, y1 = plane.point(x_minimum, y0 + slope * (x_minimum - x0))
    x2, y2 = plane.point(x_maximum, y0 + slope * (x_maximum - x0))
    return (
        f"<clipPath id='{identifier}'><rect x='{plane.left}' y='{plane.top}' width='{plane.width}' height='{plane.height}'/></clipPath>"
        f"<g clip-path='url(#{identifier})'>{line(round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2), color, width, dash=dash)}</g>"
    )


def figure_line_and_curve():
    """직선은 어디서나 기울기가 같고, 곡선은 자리마다 다르다."""
    body = []
    left = Plane(50, 50, 280, 220, (-2, 3), (-2, 8))
    body += left.axes(x_ticks=range(-2, 4), y_ticks=range(0, 9, 2))
    body.append(left.curve(lambda x: 2 * x + 1, BLUE))
    for start in (-1, 1):
        x1, y1 = left.point(start, 2 * start + 1)
        x2, y2 = left.point(start + 1, 2 * start + 1)
        x3, y3 = left.point(start + 1, 2 * start + 3)
        body.append(line(x1, y1, x2, y2, GREEN, 2, dash="4 3"))
        body.append(line(x2, y2, x3, y3, RED, 2, dash="4 3"))
        body.append(text(x2 + 8, (y2 + y3) / 2 + 4, "+2", RED, 12, anchor="start", weight="bold"))
    body.append(text(190, 32, "직선: 어디서 재든 기울기 2", INK, 14, weight="bold"))
    right = Plane(410, 50, 280, 220, (-2, 3), (-2, 8))
    body += right.axes(x_ticks=range(-2, 4), y_ticks=range(0, 9, 2))
    body.append(right.curve(square, BLUE))
    for point, name in ((-1.5, "내리막"), (0, "평평"), (2, "가파른 오르막")):
        body.append(straight(right, 2 * point, (point, square(point)), ORANGE, 2))
        body.append(right.dot(point, square(point)))
        x, y = right.point(point, square(point))
        body.append(text(x, y - 14 if point != 0 else y + 26, name, ORANGE, 12, weight="bold"))
    body.append(text(550, 32, "곡선: 자리마다 기울기가 다르다", INK, 14, weight="bold"))
    save(OUTPUT / "line_and_curve.svg", 740, 296, body)


def figure_secants():
    """두 번째 점을 첫 점에 가까이 붙이면, 두 점을 잇는 선이 접선에 다가간다."""
    plane = Plane(60, 30, 400, 320, (0, 2.6), (-0.5, 5))
    body = plane.axes(x_ticks=(1, 2), y_ticks=range(1, 6), x_label="x", y_label="f(x)")
    body.append(plane.curve(square, BLUE))
    shades = ["#fca5a5", "#f87171", "#ef4444"]
    for h, shade in zip((1, 0.5, 0.2), shades):
        slope = (square(1 + h) - 1) / h
        body.append(straight(plane, slope, (1, 1), shade, 2))
        body.append(plane.dot(1 + h, square(1 + h), shade, 5))
    body.append(straight(plane, 2, (1, 1), INK, 2.5, dash="6 4"))
    body.append(plane.dot(1, 1))
    entries = [("h = 1", "기울기 3", shades[0]), ("h = 0.5", "기울기 2.5", shades[1]), ("h = 0.2", "기울기 2.2", shades[2]), ("h → 0", "기울기 2 (접선)", INK)]
    for index, (name, slope, color) in enumerate(entries):
        y = 90 + index * 54
        body.append(line(500, y - 5, 536, y - 5, color, 3, dash="6 4" if index == 3 else None))
        body.append(text(548, y, name, color, 14, anchor="start", weight="bold"))
        body.append(text(548, y + 20, slope, MUTED, 13, anchor="start"))
    save(OUTPUT / "secants.svg", 740, 380, body)


def figure_zoom():
    """곡선도 충분히 확대하면 직선처럼 보인다."""
    body = [text(370, 28, "x = 1 근처를 점점 확대하면 곡선이 직선처럼 보인다", MUTED, 13)]
    widths = [1.5, 0.3, 0.05]
    for index, half in enumerate(widths):
        plane = Plane(40 + index * 240, 50, 190, 190, (1 - half, 1 + half), (1 - 2 * half, 1 + 2 * half))
        body.append(rectangle(plane.left, plane.top, 190, 190, "#ffffff", GRID, 4))
        body.append(straight(plane, 2, (1, 1), ORANGE, 2, dash="6 4"))
        body.append(plane.curve(square, BLUE))
        body.append(plane.dot(1, 1))
        body.append(text(plane.left + 95, 264, f"x가 {format_number(round(1 - half, 2))}부터 {format_number(round(1 + half, 2))}까지", MUTED, 12))
        if index < 2:
            body.append(line(plane.left + 196, 145, plane.left + 234, 145, MUTED, 1.5, arrow=True))
    body.append(text(370, 292, "파랑: 곡선 x²   주황 점선: 접선. 확대할수록 둘을 구분할 수 없게 된다", INK, 13))
    save(OUTPUT / "zoom.svg", 740, 310, body)


def figure_sign():
    """기울기의 부호가 내리막 방향을 알려 준다."""
    plane = Plane(60, 30, 420, 280, (-4.5, 0.5), (-0.5, 5))
    body = plane.axes(x_ticks=range(-4, 1), y_ticks=range(1, 6), x_label="w", y_label="오차")
    body.append(plane.curve(lambda w: (2 + w) ** 2, BLUE))
    cases = [(-3.5, "기울기 −3", "음수: 오른쪽으로 가면 내려간다", RED), (-2, "기울기 0", "바닥: 더 갈 곳이 없다", GREEN), (-0.5, "기울기 +3", "양수: 왼쪽으로 가면 내려간다", ORANGE)]
    for index, (w, slope_text, meaning, color) in enumerate(cases):
        slope = 2 * (2 + w)
        x, y = plane.point(w, (2 + w) ** 2)
        body.append(straight(plane, slope, (w, (2 + w) ** 2), color, 2))
        body.append(plane.dot(w, (2 + w) ** 2, color))
        if slope != 0:
            direction = 1 if slope < 0 else -1
            body.append(line(x + direction * 10, y + 30, x + direction * 46, y + 30, color, 2.5, arrow=True))
        body.append(text(520, 90 + index * 70, slope_text, color, 15, anchor="start", weight="bold"))
        body.append(text(520, 112 + index * 70, meaning, MUTED, 12, anchor="start"))
    save(OUTPUT / "sign.svg", 760, 340, body)


if __name__ == "__main__":
    figure_line_and_curve()
    figure_secants()
    figure_zoom()
    figure_sign()
