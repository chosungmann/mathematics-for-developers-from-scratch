"""19장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch19.py
출력: book/src/images/ch19/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch19"  # noqa: F405


def figure_loop():
    """경사 하강법의 네 단계가 되풀이된다."""
    steps = [
        (110, 70, "1. 예측한다", "지금의 가중치로 계산", BLUE_BACKGROUND, BLUE),
        (470, 70, "2. 손실을 잰다", "얼마나 틀렸나", RED_BACKGROUND, RED),
        (470, 210, "3. 그래디언트를 구한다", "어느 쪽이 오르막인가", ORANGE_BACKGROUND, ORANGE),
        (110, 210, "4. 가중치를 고친다", "반대 방향으로 조금", GREEN_BACKGROUND, GREEN),
    ]
    body = [text(370, 28, "이 네 단계를 손실이 충분히 줄 때까지 되풀이한다", MUTED, 13)]
    for x, y, title, subtitle, fill, stroke in steps:
        body += box(x, y, 220, 64, title, subtitle, fill, stroke)
    body.append(line(334, 102, 464, 102, MUTED, 1.5, arrow=True))
    body.append(line(580, 138, 580, 204, MUTED, 1.5, arrow=True))
    body.append(line(464, 242, 334, 242, MUTED, 1.5, arrow=True))
    body.append(line(220, 204, 220, 138, MUTED, 1.5, arrow=True))
    body.append(text(400, 176, "한 바퀴가 한 걸음", INK, 14, weight="bold"))
    save(OUTPUT / "loop.svg", 800, 300, body)


def figure_learning_rates():
    """학습률에 따라 달라지는 네 가지 걸음."""
    entries = [(0.05, "너무 작다", "제대로 가지만 느리다"), (0.3, "적당하다", "몇 걸음 만에 바닥"), (0.9, "크다", "건너뛰며 오간다"), (1.05, "너무 크다", "점점 멀어진다")]
    body = []
    for index, (learning_rate, name, note) in enumerate(entries):
        plane = Plane(34 + index * 184, 50, 150, 170, (-2.2, 2.2), (-0.4, 4.6))
        body += plane.axes(x_ticks=(-2, 2), y_ticks=(2, 4))
        body.append(plane.curve(lambda x: x * x, BLUE, width=2))
        x = 1.8
        points = [plane.point(x, x * x)]
        for _ in range(7):
            x = x - learning_rate * 2 * x
            if abs(x) > 2.15:
                break
            points.append(plane.point(x, x * x))
        body.append(polyline(points, ORANGE, 1.5))
        for px, py in points:
            body.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='3.5' fill='{ORANGE}' stroke='#ffffff' stroke-width='1'/>")
        body.append(text(plane.left + 75, 32, f"학습률 {learning_rate}: {name}", INK, 12, weight="bold"))
        body.append(text(plane.left + 75, 244, note, MUTED, 11))
    save(OUTPUT / "learning_rates.svg", 770, 260, body)


def figure_local_minimum():
    """출발점에 따라 다른 골짜기에 닿는다."""
    bumpy = lambda x: x**4 - 3 * x**2 + x
    plane = Plane(60, 30, 440, 280, (-2.2, 2.2), (-4.5, 3))
    body = plane.axes(x_ticks=(-2, -1, 1, 2), y_ticks=(-4, -2, 2))
    body.append(plane.curve(bumpy, BLUE))
    for start, end, color, name in ((-2.0, -1.3008, GREEN, "가장 낮은 곳 (전역 최솟값)"), (2.0, 1.1309, RED, "근처에서만 가장 낮은 곳 (지역 최솟값)")):
        sx, sy = plane.point(start, bumpy(start))
        ex, ey = plane.point(end, bumpy(end))
        body.append(plane.dot(start, bumpy(start), MUTED, 5))
        body.append(plane.dot(end, bumpy(end), color, 7))
        body.append(line(sx + (10 if start < 0 else -10), sy + 14, ex + (-14 if start < 0 else 14), ey - 16, color, 1.5, arrow=True, dash="5 4"))
    body.append(text(530, 110, "초록: 왼쪽에서 출발하면", GREEN, 13, anchor="start", weight="bold"))
    body.append(text(530, 130, "가장 낮은 곳에 닿는다", MUTED, 12, anchor="start"))
    body.append(text(530, 180, "빨강: 오른쪽에서 출발하면", RED, 13, anchor="start", weight="bold"))
    body.append(text(530, 200, "얕은 골짜기에 갇힌다", MUTED, 12, anchor="start"))
    body.append(text(530, 250, "둘 다 기울기가 0이라", INK, 12, anchor="start"))
    body.append(text(530, 270, "거기서 걸음이 멈춘다", INK, 12, anchor="start"))
    save(OUTPUT / "local_minimum.svg", 780, 340, body)


def descent_path(gradient, start, learning_rate, steps):
    points = [start]
    x, y = start
    for _ in range(steps):
        gx, gy = gradient(x, y)
        x, y = x - learning_rate * gx, y - learning_rate * gy
        points.append((x, y))
    return points


def figure_zigzag():
    """둥근 그릇에서는 곧장 가고, 길쭉한 골짜기에서는 지그재그로 간다."""
    entries = [
        ("둥근 그릇: 바닥으로 곧장 간다", lambda x, y: x**2 + y**2, lambda x, y: (2 * x, 2 * y), 0.2, (0.5, 1, 2, 3, 4.5, 6, 8)),
        ("길쭉한 골짜기: 벽 사이를 오가며 느리게 간다", lambda x, y: 0.5 * x**2 + 4 * y**2, lambda x, y: (x, 8 * y), 0.22, (0.3, 1, 2, 4, 7, 11, 16)),
    ]
    body = []
    for index, (name, terrain, gradient, learning_rate, levels) in enumerate(entries):
        plane = Plane(40 + index * 370, 50, 320, 220, (-2.9, 2.9), (-2, 2))
        body += contour_map(plane, terrain, levels)
        body += plane.axes(x_ticks=(-2, 2), y_ticks=(-1, 1))
        path = descent_path(gradient, (-2.5, 1.5), learning_rate, 14)
        body.append(polyline([plane.point(x, y) for x, y in path], ORANGE, 2))
        for x, y in path:
            body.append(plane.dot(x, y, ORANGE, 3.5))
        body.append(text(plane.left + 160, 32, name, INK, 13, weight="bold"))
    save(OUTPUT / "zigzag.svg", 770, 290, body)


def figure_loss_curves():
    """손실 곡선의 모양으로 학습의 상태를 읽는다."""
    entries = [
        ("잘 되고 있다", lambda t: 0.08 + 2.4 * math.exp(-t / 9), "빠르게 내려가다 완만해진다", GREEN),
        ("학습률이 너무 작다", lambda t: 0.6 + 1.9 * math.exp(-t / 70), "내려가긴 하는데 한참 걸린다", BLUE),
        ("학습률이 크다", lambda t: 0.5 + 1.2 * math.exp(-t / 20) + 0.35 * math.sin(t * 1.9) * (0.4 + 0.6 * math.exp(-t / 40)), "오르내리며 불안하다", ORANGE),
        ("발산한다", lambda t: 0.9 * math.exp(t / 9), "커지다가 nan이 된다", RED),
    ]
    body = []
    for index, (name, curve, note, color) in enumerate(entries):
        plane = Plane(34 + index * 184, 50, 150, 150, (0, 50), (0, 3))
        body.append(rectangle(plane.left, plane.top, 150, 150, "#ffffff", GRID, 4))
        body.append(plane.curve(curve, color))
        body.append(text(plane.left + 75, 32, name, INK, 13, weight="bold"))
        body.append(text(plane.left + 75, 222, note, MUTED, 11))
    body.append(text(385, 252, "가로는 걸음 수, 세로는 손실", MUTED, 12))
    save(OUTPUT / "loss_curves.svg", 770, 268, body)


if __name__ == "__main__":
    figure_loop()
    figure_learning_rates()
    figure_local_minimum()
    figure_zigzag()
    figure_loss_curves()
