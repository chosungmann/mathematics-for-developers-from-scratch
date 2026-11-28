"""20장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch20.py
출력: book/src/images/ch20/*.svg
"""

import math
import random

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch20"  # noqa: F405


def figure_epoch():
    """데이터를 배치로 나누고, 배치마다 한 걸음, 전부 한 번 쓰면 한 에포크."""
    body = [text(370, 28, "데이터 1000개를 20개씩 묶으면 배치 50개. 배치 하나에 한 걸음, 50걸음이 한 에포크", MUTED, 13)]
    body.append(rectangle(40, 56, 660, 34, GRAY_BACKGROUND, MUTED, 4))
    body.append(text(370, 78, "데이터 전체 (1000개, 순서를 섞는다)", INK, 13))
    for index in range(12):
        x = 40 + index * 46
        fill, stroke = (BLUE_BACKGROUND, BLUE) if index < 11 else ("#ffffff", MUTED)
        if index == 11:
            body.append(text(x + 80, 140, "…  배치 50", MUTED, 13))
            break
        body.append(rectangle(x, 118, 40, 34, fill, stroke, 4))
        body.append(text(x + 20, 140, str(index + 1), BLUE, 12, weight="bold"))
        body.append(line(x + 20, 156, x + 20, 180, ORANGE, 1.5, arrow=True))
    body.append(text(60, 204, "배치마다 그래디언트를 구해 가중치를 한 번 고친다 (한 걸음)", ORANGE, 12, anchor="start", weight="bold"))
    body.append(line(40, 228, 700, 228, GREEN, 2, arrow=True))
    body.append(text(370, 250, "여기까지가 한 에포크. 다시 섞어서 처음부터 되풀이한다", GREEN, 12, weight="bold"))
    save(OUTPUT / "epoch.svg", 740, 268, body)


def line_fit_loss(w, b):
    """y = 2x + 1 근처에 흩어진 데이터에 대한 손실(잡음을 뺀 기댓값)."""
    return (w - 2) ** 2 / 3 + (b - 1) ** 2


def figure_noisy_gradients():
    """작은 배치의 그래디언트는 흩어지지만 평균은 진짜 방향을 가리킨다."""
    generator = random.Random(3)
    body = []
    for index, (batch_size, spread) in enumerate(((10, 0.55), (100, 0.17))):
        plane = Plane(50 + index * 360, 50, 300, 240, (-0.6, 3.4), (-0.6, 2.6))
        body += contour_map(plane, line_fit_loss, levels=(0.05, 0.3, 0.8, 1.5, 2.5, 4))
        body += plane.axes(x_ticks=(1, 2, 3), y_ticks=(1, 2), x_label="w", y_label="b")
        true_x, true_y = 1.367 * 0.45, 2.133 * 0.45
        for _ in range(12):
            dx = true_x + generator.gauss(0, spread * 0.45)
            dy = true_y + generator.gauss(0, spread * 0.6)
            sx, sy = plane.point(0, 0)
            ex, ey = plane.point(dx, dy)
            body.append(line(round(sx, 1), round(sy, 1), round(ex, 1), round(ey, 1), ORANGE, 1.5, arrow=True))
        sx, sy = plane.point(0, 0)
        ex, ey = plane.point(true_x, true_y)
        body.append(line(round(sx, 1), round(sy, 1), round(ex, 1), round(ey, 1), INK, 3.5, arrow=True))
        body.append(plane.dot(0, 0, INK, 5))
        body.append(plane.dot(2, 1, GREEN, 6))
        body.append(text(plane.left + 150, 32, f"배치 크기 {batch_size}", INK, 14, weight="bold"))
    body.append(text(385, 318, "검정: 데이터 전부로 구한 내리막 방향   주황: 배치 하나로 구한 방향 12개   초록 점: 정답", MUTED, 12))
    save(OUTPUT / "noisy_gradients.svg", 770, 334, body)


def figure_momentum_bars():
    """관성: 같은 쪽을 가리키면 쌓이고, 번갈아 가리키면 지워진다."""
    cases = [("그래디언트가 늘 같은 쪽: 속도가 쌓인다", [1.0, 1.9, 2.71, 3.439, 4.095, 4.686], GREEN), ("그래디언트가 번갈아 반대쪽: 속도가 지워진다", [1.0, -0.1, 0.91, -0.181, 0.837, -0.247], RED)]
    body = []
    for index, (name, values, color) in enumerate(cases):
        left = 50 + index * 370
        baseline = 190
        body.append(text(left + 150, 32, name, INK, 13, weight="bold"))
        body.append(line(left, baseline, left + 300, baseline, INK, 1.5))
        for step, value in enumerate(values):
            x = left + 18 + step * 46
            height = value * 30
            body.append(rectangle(x, baseline - max(height, 0), 30, abs(height), GRAY_BACKGROUND if value < 0 else BLUE_BACKGROUND, color, 3))
            body.append(text(x + 15, baseline - height - 6 if value >= 0 else baseline - height + 16, f"{value:.2f}".replace("-", "−"), INK, 11))
            gradient = 1 if index == 0 or step % 2 == 0 else -1
            body.append(text(x + 15, 244, "+1" if gradient > 0 else "−1", ORANGE, 12, weight="bold"))
        body.append(text(left - 6, 248, "g", ORANGE, 12, anchor="end", weight="bold"))
        body.append(text(left - 6, baseline - 60, "속도", MUTED, 12, anchor="end"))
    body.append(text(385, 276, "속도 = 0.9 × 지난 속도 + 이번 그래디언트", MUTED, 12))
    save(OUTPUT / "momentum_bars.svg", 770, 292, body)


def valley_gradient(x, y):
    return (x, 8 * y)


def paths():
    start = (-2.5, 1.5)
    plain = [start]
    x, y = start
    for _ in range(20):
        gx, gy = valley_gradient(x, y)
        x, y = x - 0.1 * gx, y - 0.1 * gy
        plain.append((x, y))
    momentum = [start]
    x, y = start
    vx = vy = 0.0
    for _ in range(20):
        gx, gy = valley_gradient(x, y)
        vx, vy = 0.9 * vx + gx, 0.9 * vy + gy
        x, y = x - 0.02 * vx, y - 0.02 * vy
        momentum.append((x, y))
    adam = [start]
    x, y = start
    mx = my = sx = sy = 0.0
    for step in range(1, 21):
        gx, gy = valley_gradient(x, y)
        mx, my = 0.9 * mx + 0.1 * gx, 0.9 * my + 0.1 * gy
        sx, sy = 0.999 * sx + 0.001 * gx * gx, 0.999 * sy + 0.001 * gy * gy
        x -= 0.2 * (mx / (1 - 0.9**step)) / (math.sqrt(sx / (1 - 0.999**step)) + 1e-8)
        y -= 0.2 * (my / (1 - 0.9**step)) / (math.sqrt(sy / (1 - 0.999**step)) + 1e-8)
        adam.append((x, y))
    return plain, momentum, adam


def figure_three_paths():
    """같은 골짜기에서 세 방법이 20걸음 동안 간 길."""
    plane = Plane(50, 30, 520, 360, (-3, 3), (-2.1, 2.1))
    body = contour_map(plane, lambda x, y: 0.5 * x * x + 4 * y * y, levels=(0.3, 1, 2, 4, 7, 11, 16))
    body += plane.axes(x_ticks=(-2, 2), y_ticks=(-1, 1))
    entries = zip(paths(), (MUTED, ORANGE, GREEN), ("경사 하강법 (학습률 0.1)", "모멘텀 (학습률 0.02, β = 0.9)", "Adam (학습률 0.2)"))
    for index, (path, color, name) in enumerate(entries):
        body.append(polyline([plane.point(x, y) for x, y in path], color, 2))
        for x, y in path:
            body.append(plane.dot(x, y, color, 3))
        body.append(line(590, 110 + index * 56, 624, 110 + index * 56, color, 3))
        body.append(text(632, 115 + index * 56, name, INK, 12, anchor="start"))
    body.append(plane.dot(-2.5, 1.5, INK, 6))
    body.append(text(700, 300, "세 방법 모두 20걸음", MUTED, 12))
    save(OUTPUT / "three_paths.svg", 840, 410, body)


def figure_adam_parts():
    """Adam의 한 걸음을 이루는 조각들."""
    body = [text(380, 28, "Adam의 한 걸음: 평균이 방향을, 제곱의 평균이 보폭을 정한다", MUTED, 13)]
    body += box(40, 90, 150, 60, "그래디언트 g", "이번 배치에서 구한 것", ORANGE_BACKGROUND, ORANGE)
    body += box(270, 50, 220, 60, "g의 이동 평균 m", "최근에 주로 어느 쪽이었나", BLUE_BACKGROUND, BLUE)
    body += box(270, 130, 220, 60, "g²의 이동 평균 v", "이 가중치의 그래디언트가 얼마나 큰가", GREEN_BACKGROUND, GREEN)
    body += box(570, 90, 190, 60, "걸음 = η × m ÷ √v", "가중치마다 따로 계산", GRAY_BACKGROUND, MUTED)
    body.append(line(190, 110, 266, 84, MUTED, 1.5, arrow=True))
    body.append(line(190, 130, 266, 156, MUTED, 1.5, arrow=True))
    body.append(line(490, 80, 566, 110, MUTED, 1.5, arrow=True))
    body.append(line(490, 160, 566, 130, MUTED, 1.5, arrow=True))
    body.append(text(380, 222, "그래디언트가 늘 큰 가중치는 작게, 늘 작은 가중치는 크게 움직인다", INK, 13))
    save(OUTPUT / "adam_parts.svg", 800, 240, body)


if __name__ == "__main__":
    figure_epoch()
    figure_noisy_gradients()
    figure_momentum_bars()
    figure_three_paths()
    figure_adam_parts()
