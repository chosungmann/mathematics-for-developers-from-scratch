"""31장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch31.py
출력: book/src/images/ch31/*.svg
"""

import math
import random

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch31"  # noqa: F405


def walk(rate, steps, seed=3):
    """잡음 섞인 그래디언트로 그릇을 내려가는 길."""
    generator = random.Random(seed)
    x, y = -2.6, 2.2
    points = [(x, y)]
    for _ in range(steps):
        x -= rate * (x + 1.5 * generator.gauss(0, 1))
        y -= rate * (y + 1.5 * generator.gauss(0, 1))
        points.append((x, y))
    return points


def figure_tradeoff():
    """큰 걸음은 빨리 가지만 바닥에서 흔들리고, 작은 걸음은 조용하지만 느리다."""
    bowl = lambda x, y: 0.5 * (x * x + y * y)
    body = []
    cases = [("큰 학습률", 0.5, 30, "빨리 도착하지만 바닥 근처에서 계속 튄다"), ("작은 학습률", 0.03, 30, "조용하지만 같은 걸음 수에 아직 멀었다")]
    for index, (title, rate, steps, caption) in enumerate(cases):
        plane = Plane(60 + index * 370, 50, 280, 220, (-3.3, 3.3), (-2.6, 2.6))
        body += contour_map(plane, bowl, [0.2, 0.8, 1.8, 3.2, 5])
        points = [plane.point(x, y) for x, y in walk(rate, steps)]
        body.append(polyline(points, ORANGE, 1.8))
        for px, py in points:
            body.append(f"<circle cx='{px:.1f}' cy='{py:.1f}' r='2.6' fill='{ORANGE}'/>")
        cx, cy = plane.point(0, 0)
        body.append(f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='4' fill='{INK}'/>")
        body.append(text(plane.left + 140, 30, title, INK, 14, weight="bold"))
        body.append(text(plane.left + 140, 296, caption, MUTED, 12))
    save(OUTPUT / "tradeoff.svg", 760, 314, body)


def figure_schedules():
    """네 가지 스케줄의 모양."""
    cosine = lambda step: 0.5 * (1 + math.cos(math.pi * step))
    shapes = [
        ("상수", lambda step: 1.0),
        ("계단", lambda step: 0.1 ** math.floor(3 * step) if step < 1 else 0.01),
        ("코사인", cosine),
        ("워밍업 + 코사인", lambda step: step / 0.2 if step < 0.2 else cosine((step - 0.2) / 0.8)),
    ]
    body = []
    for index, (title, shape) in enumerate(shapes):
        plane = Plane(40 + index * 190, 50, 150, 110, (0, 1), (0, 1.15))
        x1, y = plane.point(0, 0)
        x2, _ = plane.point(1, 0)
        _, top = plane.point(0, 1.15)
        body.append(line(x1, y, x2, y, INK, 1.5))
        body.append(line(x1, y, x1, top, INK, 1.5))
        body.append(polyline([plane.point(step / 300, shape(step / 300)) for step in range(301)], BLUE))
        body.append(text(plane.left + 75, 30, title, INK, 14, weight="bold"))
        body.append(text(plane.left + 75, 184, "걸음 →", MUTED, 11))
    body.append(text(46, 46, "학습률", MUTED, 11, anchor="start"))
    save(OUTPUT / "schedules.svg", 800, 198, body)


def figure_cosine():
    """코사인 스케줄: 처음과 끝은 천천히, 가운데는 빨리 줄어든다."""
    plane = Plane(70, 30, 420, 220, (0, 500), (0, 0.115))
    body = plane.axes(x_ticks=(125, 250, 375, 500), y_ticks=(0.05, 0.1), x_label="걸음", y_label="학습률")
    body.append(plane.curve(lambda step: 0.1 * 0.5 * (1 + math.cos(math.pi * step / 500)), BLUE))
    for step, note in ((0, "꼭대기 0.1"), (125, "0.0854"), (250, "절반 0.05"), (375, "0.0146"), (500, "0")):
        value = 0.1 * 0.5 * (1 + math.cos(math.pi * step / 500))
        body.append(plane.dot(step, value, ORANGE, 5))
        px, py = plane.point(step, value)
        body.append(text(px + 10, py - 8, note, ORANGE, 12, anchor="start", weight="bold"))
    body.append(text(640, 80, "처음: 천천히 줄어든다", INK, 13))
    body.append(text(640, 104, "큰 걸음으로 멀리 간다", MUTED, 12))
    body.append(text(640, 148, "가운데: 빠르게 줄어든다", INK, 13))
    body.append(text(640, 192, "끝: 다시 천천히", INK, 13))
    body.append(text(640, 216, "작은 걸음으로 다듬는다", MUTED, 12))
    save(OUTPUT / "cosine.svg", 780, 290, body)


def figure_clip():
    """노름으로 자르면 방향이 유지되고, 칸마다 자르면 방향이 바뀐다."""
    body = []
    for index, title in enumerate(("길이로 자르기 (방향은 그대로)", "칸마다 자르기 (방향이 바뀐다)")):
        plane = Plane(70 + index * 370, 50, 280, 280, (-0.6, 4.6), (-0.6, 4.6))
        body += plane.axes(x_ticks=(1, 2, 3, 4), y_ticks=(1, 2, 3, 4))
        ox, oy = plane.point(0, 0)
        gx, gy = plane.point(3, 4)
        body.append(line(ox, oy, gx, gy, MUTED, 2.5, arrow=True))
        body.append(text(gx + 8, gy + 4, "(3, 4) 길이 5", MUTED, 12, anchor="start"))
        if index == 0:
            radius = plane.point(1, 0)[0] - ox
            body.append(f"<circle cx='{ox}' cy='{oy}' r='{radius:.1f}' fill='{BLUE_BACKGROUND}' fill-opacity='0.5' stroke='{BLUE}' stroke-width='1.5' stroke-dasharray='5 4'/>")
            cx, cy = plane.point(0.6, 0.8)
            body.append(line(ox, oy, cx, cy, ORANGE, 3.5, arrow=True))
            body.append(text(cx + 30, cy - 6, "(0.6, 0.8) 길이 1", ORANGE, 12, anchor="start", weight="bold"))
        else:
            x1, y1 = plane.point(-1, 1)
            x2, y2 = plane.point(1, -1)
            left, top = plane.point(0, 1)
            right, _ = plane.point(1, 0)
            body.append(f"<rect x='{ox}' y='{top}' width='{right - ox:.1f}' height='{oy - top:.1f}' fill='{BLUE_BACKGROUND}' fill-opacity='0.5' stroke='{BLUE}' stroke-width='1.5' stroke-dasharray='5 4'/>")
            cx, cy = plane.point(1, 1)
            body.append(line(ox, oy, cx, cy, RED, 3.5, arrow=True))
            body.append(text(cx + 12, cy + 4, "(1, 1)", RED, 12, anchor="start", weight="bold"))
        body.append(text(plane.left + 140, 30, title, INK, 14, weight="bold"))
    save(OUTPUT / "clip.svg", 780, 356, body)


def figure_cliff():
    """절벽을 만나면 한 걸음에 멀리 날아간다. 클리핑은 걸음의 길이를 묶어 둔다."""
    plane = Plane(60, 40, 480, 240, (0, 10), (0, 6))
    loss = lambda x: 0.4 + 0.02 * (x - 6.5) ** 2 + 5 / (1 + math.exp(4 * (x - 2.2)))
    body = [plane.curve(loss, INK)]
    x1, y = plane.point(0, 0)
    x2, _ = plane.point(10, 0)
    body.append(line(x1, y, x2, y, INK, 1.5))
    body.append(text((x1 + x2) / 2, y + 22, "가중치", MUTED, 12))
    body.append(text(x1 + 6, plane.top + 6, "손실", MUTED, 12, anchor="start"))
    sx, sy = plane.point(2.4, loss(2.4))
    body.append(plane.dot(2.4, loss(2.4), INK, 6))
    fx, fy = plane.point(9.7, loss(2.4))
    body.append(line(sx + 6, sy, fx, fy, RED, 2.5, arrow=True, dash="7 5"))
    body.append(text((sx + fx) / 2 + 30, sy - 10, "클리핑 없음: 기울기가 커서 멀리 날아간다", RED, 12, weight="bold"))
    cx, cy = plane.point(3.5, loss(3.5))
    body.append(line(sx + 5, sy + 4, cx, cy - 4, ORANGE, 3, arrow=True))
    body.append(text(cx + 16, cy - 16, "클리핑: 방향은 같고 걸음은 짧다", ORANGE, 12, anchor="start", weight="bold"))
    body.append(text(sx - 10, sy - 16, "절벽", INK, 13, anchor="end", weight="bold"))
    save(OUTPUT / "cliff.svg", 640, 310, body)


if __name__ == "__main__":
    figure_tradeoff()
    figure_schedules()
    figure_cosine()
    figure_clip()
    figure_cliff()
