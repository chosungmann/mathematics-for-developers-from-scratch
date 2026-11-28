"""18장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch18.py
출력: book/src/images/ch18/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch18"  # noqa: F405


def bowl(x, y):
    return x**2 + 2 * y**2


def project(x, y, z, origin_x, origin_y, scale=46, height_scale=20):
    """3차원의 점을 비스듬히 내려다본 그림 위의 점으로 옮긴다."""
    return (origin_x + scale * (x - 0.55 * y), origin_y - height_scale * z + scale * 0.38 * y)


def arrow(plane, x1, y1, x2, y2, color, width=2.5):
    start_x, start_y = plane.point(x1, y1)
    end_x, end_y = plane.point(x2, y2)
    return line(round(start_x, 1), round(start_y, 1), round(end_x, 1), round(end_y, 1), color, width, arrow=True)


def figure_surface_and_map():
    """같은 함수를 옆에서 본 곡면과 위에서 내려다본 등고선 지도."""
    body = [text(190, 28, "옆에서 본 모습: 그릇 모양의 곡면", MUTED, 13), text(560, 28, "위에서 내려다본 모습: 등고선 지도", MUTED, 13)]
    steps = [index / 4 for index in range(-6, 7)]
    for fixed in steps:
        along_x = [project(x, fixed, bowl(x, fixed), 190, 290, 62, 30) for x in steps]
        along_y = [project(fixed, y, bowl(fixed, y), 190, 290, 62, 30) for y in steps]
        body.append(polyline(along_x, BLUE, 1))
        body.append(polyline(along_y, "#93c5fd", 1))
    base_x, base_y = project(0, 0, 0, 190, 290, 62, 30)
    body.append(f"<circle cx='{base_x:.1f}' cy='{base_y:.1f}' r='5' fill='{ORANGE}' stroke='#ffffff' stroke-width='2'/>")
    body.append(text(base_x + 12, base_y + 16, "가장 낮은 곳", ORANGE, 12, anchor="start", weight="bold"))
    plane = Plane(420, 50, 280, 280, (-2, 2), (-2, 2))
    body += contour_map(plane, bowl, levels=(0.5, 1, 2, 3, 4, 6, 8))
    body += plane.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(-2, -1, 1, 2), x_label="x", y_label="y")
    body.append(plane.dot(0, 0))
    body.append(text(560, 352, "선 하나가 같은 높이. 짙을수록 낮다", MUTED, 12))
    save(OUTPUT / "surface_and_map.svg", 740, 366, body)


def figure_slices():
    """편미분은 곡면을 한 방향으로 자른 단면의 기울기다."""
    plane = Plane(40, 50, 250, 250, (-2, 2), (-2, 2))
    body = contour_map(plane, bowl, levels=(0.5, 1, 2, 3, 4, 6, 8))
    body += plane.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(-2, -1, 1, 2), x_label="x", y_label="y")
    x1, y1 = plane.point(-2, 1)
    x2, _ = plane.point(2, 1)
    body.append(line(x1, y1, x2, y1, GREEN, 2.5))
    x3, y3 = plane.point(1, -2)
    _, y4 = plane.point(1, 2)
    body.append(line(x3, y3, x3, y4, RED, 2.5))
    body.append(plane.dot(1, 1))
    body.append(text(165, 32, "점 (1, 1)을 지나는 두 방향", INK, 13, weight="bold"))
    for index, (name, function, slope, color, label) in enumerate(
        [
            ("y = 1에 멈춰 두고 x만 움직인다", lambda x: bowl(x, 1), 2, GREEN, "∂f/∂x = 2"),
            ("x = 1에 멈춰 두고 y만 움직인다", lambda y: bowl(1, y), 4, RED, "∂f/∂y = 4"),
        ]
    ):
        section = Plane(360 + index * 200, 80, 160, 190, (-2, 2), (0, 9))
        body += section.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(3, 6, 9))
        body.append(section.curve(function, color))
        tx1, ty1 = section.point(0.2, 3 - slope * 0.8)
        tx2, ty2 = section.point(1.8, 3 + slope * 0.8)
        body.append(f"<clipPath id='slice-{index}'><rect x='{section.left}' y='{section.top}' width='160' height='190'/></clipPath><g clip-path='url(#slice-{index})'>{line(round(tx1, 1), round(ty1, 1), round(tx2, 1), round(ty2, 1), INK, 1.5, dash='5 4')}</g>")
        body.append(section.dot(1, 3))
        body.append(text(section.left + 80, 56, name, color, 11, weight="bold"))
        body.append(text(section.left + 80, 312, label, INK, 15, weight="bold"))
    save(OUTPUT / "slices.svg", 760, 332, body)


def figure_gradient_field():
    """그래디언트는 등고선에 수직이고, 오르막 쪽을 가리킨다."""
    plane = Plane(60, 30, 340, 340, (-2, 2), (-2, 2))
    body = contour_map(plane, bowl, levels=(0.5, 1, 2, 3, 4, 6, 8))
    body += plane.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(-2, -1, 1, 2), x_label="x", y_label="y")
    for x, y in [(1, 1), (-1.2, 0.6), (0.5, -1), (-0.8, -0.9), (1.5, -0.2), (0, 1.3)]:
        gx, gy = 2 * x, 4 * y
        body.append(arrow(plane, x, y, x + 0.18 * gx, y + 0.18 * gy, ORANGE))
        body.append(plane.dot(x, y, ORANGE, 4))
    body.append(text(580, 110, "주황 화살표: 그래디언트", ORANGE, 14, weight="bold"))
    body.append(text(580, 150, "1. 가장 가파른 오르막을 가리킨다", INK, 13))
    body.append(text(580, 176, "2. 길수록 가파르다", INK, 13))
    body.append(text(580, 202, "3. 등고선과 직각으로 만난다", INK, 13))
    body.append(text(580, 256, "내려가려면 화살표의 반대로", GREEN, 14, weight="bold"))
    save(OUTPUT / "gradient_field.svg", 760, 400, body)


def figure_directions():
    """한 점에서 여러 방향으로 한 걸음 갈 때의 기울기."""
    plane = Plane(60, 30, 340, 340, (-0.2, 2.2), (-0.2, 2.2))
    body = contour_map(plane, bowl, levels=(1, 2, 3, 4, 5, 6, 8, 10, 12), minimum=0, maximum=14)
    body += plane.axes(x_ticks=(1, 2), y_ticks=(1, 2), x_label="x", y_label="y")
    entries = [(63.43, "그래디언트 방향: 4.47 (가장 가파른 오르막)", ORANGE), (0, "오른쪽: 2.00", MUTED), (153.43, "등고선을 따라: 0", GREEN), (243.43, "반대 방향: −4.47 (가장 가파른 내리막)", RED)]
    for index, (degrees, label, color) in enumerate(entries):
        angle = math.radians(degrees)
        body.append(arrow(plane, 1, 1, 1 + 0.6 * math.cos(angle), 1 + 0.6 * math.sin(angle), color, 3))
        body.append(line(440, 104 + index * 46, 474, 104 + index * 46, color, 3))
        body.append(text(484, 109 + index * 46, label, INK, 13, anchor="start"))
    body.append(plane.dot(1, 1))
    body.append(text(590, 60, "점 (1, 1)에서 한 걸음 갈 때의 기울기", MUTED, 13))
    body.append(text(590, 310, "기울기 = 그래디언트와 방향의 내적", INK, 13, weight="bold"))
    save(OUTPUT / "directions.svg", 780, 400, body)


def figure_saddle():
    """그래디언트가 0인 곳이 모두 바닥은 아니다: 바닥, 꼭대기, 안장점."""
    entries = [
        ("바닥", lambda x, y: x**2 + y**2, "어느 쪽으로 가도 올라간다"),
        ("꼭대기", lambda x, y: -(x**2) - y**2, "어느 쪽으로 가도 내려간다"),
        ("안장점", lambda x, y: x**2 - y**2, "좌우로는 올라가고 위아래로는 내려간다"),
    ]
    body = []
    for index, (name, surface, note) in enumerate(entries):
        plane = Plane(40 + index * 240, 50, 190, 190, (-1.5, 1.5), (-1.5, 1.5))
        body += contour_map(plane, surface, levels=(-1.5, -1, -0.5, -0.1, 0.1, 0.5, 1, 1.5), columns=30, rows=30)
        body.append(plane.dot(0, 0))
        body.append(text(plane.left + 95, 32, name, INK, 14, weight="bold"))
        body.append(text(plane.left + 95, 262, note, MUTED, 11))
    body.append(text(370, 292, "세 곳 모두 가운데에서 그래디언트가 (0, 0)이다. 짙을수록 낮다", INK, 13))
    save(OUTPUT / "saddle.svg", 740, 310, body)


def figure_loss_landscape():
    """직선을 데이터에 맞출 때의 손실 지형과, 한 점에서의 내리막 방향."""
    xs, ys = [1.0, 2.0, 3.0], [2.0, 4.0, 6.0]

    def loss(w, b):
        return sum((w * x + b - y) ** 2 for x, y in zip(xs, ys)) / 3

    data = Plane(50, 60, 220, 220, (0, 4), (0, 8))
    body = data.axes(x_ticks=(1, 2, 3, 4), y_ticks=(2, 4, 6, 8), x_label="x", y_label="y")
    body.append(data.curve(lambda x: 0.0, RED))
    body.append(data.curve(lambda x: 2 * x, GREEN))
    for x, y in zip(xs, ys):
        body.append(data.dot(x, y))
    body.append(text(160, 34, "데이터와 두 직선", INK, 13, weight="bold"))
    body.append(text(160, 310, "빨강: w = 0, b = 0   초록: w = 2, b = 0", MUTED, 11))
    plane = Plane(390, 60, 300, 220, (-1, 4), (-3, 3))
    body += contour_map(plane, loss, levels=(0.2, 1, 3, 7, 12, 20, 30, 45), maximum=60)
    body += plane.axes(x_ticks=(1, 2, 3, 4), y_ticks=(-2, 2), x_label="w", y_label="b")
    body.append(plane.dot(0, 0, RED))
    body.append(plane.dot(2, 0, GREEN))
    body.append(arrow(plane, 0, 0, 0 + 0.05 * 18.67, 0 + 0.05 * 8, ORANGE, 3))
    body.append(text(540, 34, "손실의 지형 (가로 w, 세로 b)", INK, 13, weight="bold"))
    body.append(text(540, 310, "주황 화살표: 빨간 점에서의 내리막 방향 (−그래디언트)", MUTED, 11))
    save(OUTPUT / "loss_landscape.svg", 740, 326, body)


if __name__ == "__main__":
    figure_surface_and_map()
    figure_slices()
    figure_gradient_field()
    figure_directions()
    figure_saddle()
    figure_loss_landscape()
