"""5장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch05.py
출력: book/src/images/ch05/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch05"  # noqa: F405


def arc(center_x, center_y, radius, start_degrees, end_degrees, stroke, width=3):
    """반시계 방향으로 도는 호. 그림 좌표는 세로가 뒤집혀 있어서 부호를 바꾼다."""
    points = []
    steps = max(2, int(abs(end_degrees - start_degrees) / 3))
    for index in range(steps + 1):
        angle = math.radians(start_degrees + (end_degrees - start_degrees) * index / steps)
        points.append((center_x + radius * math.cos(angle), center_y - radius * math.sin(angle)))
    return polyline(points, stroke, width)


def figure_radians():
    """라디안은 반지름이 1인 원 위를 걸어간 거리다."""
    body = [text(370, 28, "반지름이 1인 원 위를 걸어간 거리가 곧 각도(라디안)", MUTED, 13)]
    cases = [(90, "90도", "π/2 ≈ 1.57", "원의 1/4"), (180, "180도", "π ≈ 3.14", "반 바퀴"), (360, "360도", "2π ≈ 6.28", "한 바퀴")]
    for index, (degrees, name, radians, note) in enumerate(cases):
        center_x, center_y, radius = 130 + index * 240, 150, 80
        body.append(f"<circle cx='{center_x}' cy='{center_y}' r='{radius}' fill='none' stroke='{GRID}' stroke-width='2'/>")
        body.append(arc(center_x, center_y, radius, 0, degrees, ORANGE, 4))
        body.append(line(center_x, center_y, center_x + radius, center_y, MUTED, 1.5))
        end = math.radians(degrees)
        if degrees != 360:
            body.append(line(center_x, center_y, center_x + radius * math.cos(end), center_y - radius * math.sin(end), MUTED, 1.5))
        body.append(text(center_x + radius / 2, center_y + 18, "1", MUTED, 12))
        body.append(text(center_x, center_y + radius + 30, name, INK, 15, weight="bold"))
        body.append(text(center_x, center_y + radius + 52, radians, ORANGE, 15, weight="bold"))
        body.append(text(center_x, center_y + radius + 72, note, MUTED, 12))
    save(OUTPUT / "radians.svg", 740, 320, body)


def figure_unit_circle():
    """원 위의 점의 가로 위치가 코사인, 세로 위치가 사인이다."""
    plane = Plane(60, 30, 380, 380, (-1.3, 1.3), (-1.3, 1.3))
    body = plane.axes(x_ticks=(-1, 1), y_ticks=(-1, 1))
    center_x, center_y = plane.point(0, 0)
    edge_x, _ = plane.point(1, 0)
    radius = edge_x - center_x
    body.append(f"<circle cx='{center_x}' cy='{center_y}' r='{radius}' fill='none' stroke='{MUTED}' stroke-width='1.5'/>")
    angle = math.radians(60)
    x, y = math.cos(angle), math.sin(angle)
    point_x, point_y = plane.point(x, y)
    foot_x, foot_y = plane.point(x, 0)
    body.append(line(center_x, center_y, point_x, point_y, INK, 2))
    body.append(line(center_x, center_y, foot_x, foot_y, BLUE, 4))
    body.append(line(foot_x, foot_y, point_x, point_y, RED, 4))
    body.append(arc(center_x, center_y, 34, 0, 60, ORANGE, 2.5))
    body.append(text(center_x + 46, center_y - 14, "θ", ORANGE, 16, weight="bold"))
    body.append(text((center_x + foot_x) / 2, center_y + 22, "cos θ", BLUE, 15, weight="bold"))
    body.append(text(foot_x + 12, (foot_y + point_y) / 2, "sin θ", RED, 15, anchor="start", weight="bold"))
    body.append(text((center_x + point_x) / 2 - 16, (center_y + point_y) / 2 - 8, "1", INK, 14))
    body.append(plane.dot(x, y))
    body.append(text(point_x + 12, point_y - 8, "(cos θ, sin θ)", ORANGE, 14, anchor="start", weight="bold"))
    body.append(text(600, 110, "θ = 60도일 때", MUTED, 13))
    body.append(text(600, 142, "가로 cos θ = 0.5", BLUE, 16, weight="bold"))
    body.append(text(600, 172, "세로 sin θ ≈ 0.866", RED, 16, weight="bold"))
    body.append(text(600, 230, "빗변의 길이가 1이므로", MUTED, 13))
    body.append(text(600, 256, "cos² θ + sin² θ = 1", INK, 16, weight="bold"))
    body.append(text(600, 282, "(피타고라스의 정리)", MUTED, 12))
    save(OUTPUT / "unit_circle.svg", 740, 440, body)


def figure_wave():
    """각도를 가로축에 펼치면 사인은 물결이 된다."""
    plane = Plane(60, 40, 620, 200, (0, 4 * math.pi), (-1.4, 1.4))
    ticks = [math.pi / 2 * k for k in range(9)]
    names = ["0", "π/2", "π", "3π/2", "2π", "5π/2", "3π", "7π/2", "4π"]
    body = plane.axes(x_ticks=(), y_ticks=(-1, 1), x_label="θ")
    for tick, name in zip(ticks, names):
        x, y = plane.point(tick, 0)
        body.append(line(x, plane.top, x, plane.top + plane.height, GRID, 1))
        body.append(text(x, y + 18, name, MUTED, 12))
    body.append(plane.curve(math.sin, RED))
    body.append(plane.curve(math.cos, BLUE))
    for tick, value in ((math.pi / 2, 1), (3 * math.pi / 2, -1)):
        body.append(plane.dot(tick, value, RED))
    x1, y1 = plane.point(0, -1.25)
    x2, _ = plane.point(2 * math.pi, -1.25)
    body.append(line(x1, y1, x2, y1, ORANGE, 2))
    body.append(text((x1 + x2) / 2, y1 + 20, "한 주기 = 2π. 한 바퀴 돌면 처음으로 돌아온다", ORANGE, 13, weight="bold"))
    body.append(text(plane.left + 8, plane.top - 14, "sin θ", RED, 14, anchor="start", weight="bold"))
    body.append(text(plane.left + 70, plane.top - 14, "cos θ", BLUE, 14, anchor="start", weight="bold"))
    save(OUTPUT / "wave.svg", 740, 290, body)


def figure_directions():
    """두 방향 사이 각도의 코사인은 방향이 얼마나 일치하는지를 말해 준다."""
    cases = [(0, "0도", "cos = 1", "같은 방향"), (60, "60도", "cos = 0.5", "어느 정도 비슷"), (90, "90도", "cos = 0", "무관"), (180, "180도", "cos = −1", "정반대")]
    body = [text(370, 28, "두 화살표 사이 각도의 코사인 = 방향이 얼마나 같은가", MUTED, 13)]
    for index, (degrees, name, value, meaning) in enumerate(cases):
        center_x, center_y, length = 100 + index * 180, 130, 62
        angle = math.radians(degrees)
        offset = 5 if degrees == 0 else 0
        body.append(line(center_x, center_y + offset, center_x + length, center_y + offset, BLUE, 3, arrow=True))
        body.append(line(center_x, center_y - offset, center_x + length * math.cos(angle), center_y - offset - length * math.sin(angle), ORANGE, 3, arrow=True))
        if 0 < degrees:
            body.append(arc(center_x, center_y, 20, 0, degrees, MUTED, 1.5))
        body.append(text(center_x + 10, center_y + 46, name, MUTED, 13))
        body.append(text(center_x + 10, center_y + 70, value, INK, 16, weight="bold"))
        body.append(text(center_x + 10, center_y + 92, meaning, MUTED, 13))
    save(OUTPUT / "directions.svg", 740, 240, body)


if __name__ == "__main__":
    figure_radians()
    figure_unit_circle()
    figure_wave()
    figure_directions()
