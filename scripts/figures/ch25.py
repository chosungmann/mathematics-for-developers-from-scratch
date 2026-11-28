"""25장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch25.py
출력: book/src/images/ch25/*.svg
"""

import math
import random

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch25"  # noqa: F405


def number_line(left, y, width, minimum, maximum, ticks):
    """눈금이 있는 수직선. 값을 화면 좌표로 바꾸는 함수도 함께 돌려준다."""
    place = lambda value: left + (value - minimum) / (maximum - minimum) * width
    parts = [line(left, y, left + width, y, INK, 1.5)]
    for tick in ticks:
        parts.append(line(place(tick), y, place(tick), y + 5, INK, 1.5))
        parts.append(text(place(tick), y + 20, format_number(tick), MUTED, 12))
    return parts, place


def marker(x, y, label, color, above=True):
    """수직선 위의 한 자리를 가리키는 세모와 이름."""
    if above:
        return [f"<polygon points='{x},{y - 14} {x - 7},{y - 28} {x + 7},{y - 28}' fill='{color}'/>", text(x, y - 34, label, color, 13, weight="bold")]
    return [f"<polygon points='{x},{y + 26} {x - 7},{y + 40} {x + 7},{y + 40}' fill='{color}'/>", text(x, y + 56, label, color, 13, weight="bold")]


def figure_mean_and_median():
    """이상치 하나가 평균을 끌고 간다. 중앙값은 거의 그대로다."""
    body = []
    for row, (values, title) in enumerate((([2, 3, 3.5, 4, 4.5, 5, 6], "고르게 모인 데이터"), ([2, 3, 3.5, 4, 4.5, 5, 13], "하나가 멀리 떨어진 데이터"))):
        y = 90 + row * 150
        parts, place = number_line(60, y, 620, 0, 14, range(0, 15, 2))
        body += parts
        body.append(text(60, y - 56, title, INK, 14, anchor="start", weight="bold"))
        for value in values:
            body += circle(place(value), y, 7, BLUE_BACKGROUND, BLUE)
        mean = sum(values) / len(values)
        median = sorted(values)[len(values) // 2]
        body += marker(place(mean), y, f"평균 {format_number(mean)}", ORANGE)
        body += marker(place(median), y, f"중앙값 {format_number(median)}", GREEN, above=False)
    save(OUTPUT / "mean_and_median.svg", 740, 320, body)


def dots(values, place, y, color=BLUE, fill=BLUE_BACKGROUND):
    return [part for value in values for part in circle(place(value), y, 6, fill, color)]


def figure_standardize():
    """표준화의 두 단계: 평균을 빼서 옮기고, 표준편차로 나눠서 줄인다."""
    values = [158, 163, 166, 169, 170, 171, 174, 177, 182]
    mean = sum(values) / len(values)
    deviation = math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))
    body = []
    parts, place = number_line(190, 70, 500, 150, 190, (150, 160, 170, 180, 190))
    body += parts + dots(values, place, 70)
    body.append(text(30, 66, "원래 값 (cm)", INK, 13, anchor="start", weight="bold"))
    body.append(text(30, 86, f"평균 {mean:.0f}, 표준편차 {deviation:.1f}", MUTED, 12, anchor="start"))
    centered = [value - mean for value in values]
    parts, place = number_line(190, 170, 500, -20, 20, (-20, -10, 0, 10, 20))
    body += parts + dots(centered, place, 170, ORANGE, ORANGE_BACKGROUND)
    body.append(text(30, 166, "평균을 뺀다", INK, 13, anchor="start", weight="bold"))
    body.append(text(30, 186, f"평균 0, 표준편차 {deviation:.1f}", MUTED, 12, anchor="start"))
    scaled = [value / deviation for value in centered]
    parts, place = number_line(190, 270, 500, -3, 3, (-3, -2, -1, 0, 1, 2, 3))
    body += parts + dots(scaled, place, 270, GREEN, GREEN_BACKGROUND)
    body.append(text(30, 266, "표준편차로 나눈다", INK, 13, anchor="start", weight="bold"))
    body.append(text(30, 286, "평균 0, 표준편차 1", MUTED, 12, anchor="start"))
    body.append(line(440, 100, 440, 136, MUTED, 1.5, arrow=True))
    body.append(line(440, 200, 440, 236, MUTED, 1.5, arrow=True))
    body.append(text(450, 122, "옮긴다", MUTED, 12, anchor="start"))
    body.append(text(450, 222, "줄인다", MUTED, 12, anchor="start"))
    body.append(text(440, 320, "단위가 사라지고 '평균에서 표준편차 몇 배'만 남는다", MUTED, 13))
    save(OUTPUT / "standardize.svg", 740, 340, body)


def figure_quadrants():
    """평균을 기준으로 네 구역으로 나누면 곱의 부호가 보인다."""
    xs, ys = [1, 2, 3, 4, 5], [2, 4, 5, 4, 5]
    plane = Plane(70, 30, 360, 280, (0, 6), (0, 7))
    body = []
    cx, cy = plane.point(3, 4)
    body.append(f"<rect x='{cx}' y='{plane.top}' width='{plane.left + plane.width - cx}' height='{cy - plane.top}' fill='{BLUE_BACKGROUND}' fill-opacity='0.5'/>")
    body.append(f"<rect x='{plane.left}' y='{cy}' width='{cx - plane.left}' height='{plane.top + plane.height - cy}' fill='{BLUE_BACKGROUND}' fill-opacity='0.5'/>")
    body.append(f"<rect x='{plane.left}' y='{plane.top}' width='{cx - plane.left}' height='{cy - plane.top}' fill='{ORANGE_BACKGROUND}' fill-opacity='0.5'/>")
    body.append(f"<rect x='{cx}' y='{cy}' width='{plane.left + plane.width - cx}' height='{plane.top + plane.height - cy}' fill='{ORANGE_BACKGROUND}' fill-opacity='0.5'/>")
    body += plane.axes(x_ticks=range(1, 7), y_ticks=range(1, 8), x_label="x", y_label="y")
    body.append(line(cx, plane.top, cx, plane.top + plane.height, MUTED, 1.5, dash="6 5"))
    body.append(line(plane.left, cy, plane.left + plane.width, cy, MUTED, 1.5, dash="6 5"))
    for x, y in ((1, 2), (5, 5)):
        px, py = plane.point(x, y)
        body.append(f"<rect x='{min(px, cx)}' y='{min(py, cy)}' width='{abs(px - cx)}' height='{abs(py - cy)}' fill='{BLUE}' fill-opacity='0.25' stroke='{BLUE}' stroke-width='1.5'/>")
    for x, y in zip(xs, ys):
        body.append(plane.dot(x, y, INK, 6))
    body.append(text(cx + 90, plane.top + 22, "둘 다 평균보다 큼: 곱이 +", BLUE, 12, weight="bold"))
    body.append(text(cx - 86, plane.top + plane.height - 12, "둘 다 작음: 곱이 +", BLUE, 12, weight="bold"))
    body.append(text(cx - 86, plane.top + 22, "곱이 −", ORANGE, 12, weight="bold"))
    body.append(text(cx + 90, plane.top + plane.height - 12, "곱이 −", ORANGE, 12, weight="bold"))
    body.append(text(600, 80, "점마다 평균까지의", INK, 14))
    body.append(text(600, 102, "가로 거리 × 세로 거리", INK, 14, weight="bold"))
    body.append(text(600, 124, "= 색칠한 사각형의 넓이", INK, 14))
    body.append(text(600, 170, "(1, 2): (−2) × (−2) = 4", BLUE, 13))
    body.append(text(600, 192, "(5, 5): 2 × 1 = 2", BLUE, 13))
    body.append(text(600, 214, "나머지 셋: 0", MUTED, 13))
    body.append(text(600, 260, "공분산 = 넓이의 평균", INK, 14, weight="bold"))
    body.append(text(600, 284, "(4 + 0 + 0 + 0 + 2) / 5 = 1.2", INK, 14))
    save(OUTPUT / "quadrants.svg", 760, 350, body)


def cloud(generator, target, count=60):
    """상관계수가 target쯤인 점 구름을 만든다."""
    points = []
    for _ in range(count):
        x = generator.gauss(0, 1)
        y = target * x + math.sqrt(1 - target**2) * generator.gauss(0, 1)
        points.append((x, y))
    return points


def pearson(points):
    count = len(points)
    mean_x = sum(x for x, _ in points) / count
    mean_y = sum(y for _, y in points) / count
    covariance = sum((x - mean_x) * (y - mean_y) for x, y in points) / count
    deviation_x = math.sqrt(sum((x - mean_x) ** 2 for x, _ in points) / count)
    deviation_y = math.sqrt(sum((y - mean_y) ** 2 for _, y in points) / count)
    return covariance / (deviation_x * deviation_y)


def figure_gallery():
    """상관계수에 따라 점 구름의 모양이 달라진다. 마지막은 상관계수가 놓치는 관계."""
    generator = random.Random(25)
    panels = [cloud(generator, target) for target in (-1, -0.7, 0, 0.7, 1)]
    panels.append([(x / 10, (x / 10) ** 2 - 1.5 + generator.gauss(0, 0.15)) for x in range(-20, 21)])
    body = []
    for index, points in enumerate(panels):
        left = 20 + index * 124
        plane = Plane(left, 50, 108, 108, (-3, 3), (-3, 3))
        body.append(rectangle(left, 50, 108, 108, "#ffffff", GRID, 4))
        for x, y in points:
            if abs(x) < 2.9 and abs(y) < 2.9:
                body.append(plane.dot(x, y, ORANGE if index == 5 else BLUE, 2.5))
        value = pearson(points)
        body.append(text(left + 54, 182, f"r = {value:.2f}".replace("-", "−"), ORANGE if index == 5 else INK, 14, weight="bold"))
    body.append(text(320, 28, "상관계수 r: −1(완벽한 내리막)부터 1(완벽한 오르막)까지", INK, 14, weight="bold"))
    body.append(text(694, 28, "함정", ORANGE, 14, weight="bold"))
    body.append(text(694, 204, "관계는 뚜렷한데 r은 0", ORANGE, 11))
    save(OUTPUT / "gallery.svg", 770, 216, body)


def figure_covariance_matrix():
    """데이터 표 (N, D)에서 공분산 행렬 (D, D)를 만든다."""
    body = [text(140, 26, "데이터 표: 모양 (N, 3)", INK, 14, weight="bold")]
    names = ["키", "몸무게", "나이"]
    rows = [("170.8", "58.5", "41"), ("169.2", "64.1", "28"), ("173.8", "67.9", "53"), ("⋮", "⋮", "⋮")]
    for column, name in enumerate(names):
        body.append(text(70 + column * 70, 56, name, BLUE, 13, weight="bold"))
    for row, cells in enumerate(rows):
        for column, value in enumerate(cells):
            body.append(f"<rect x='{35 + column * 70}' y='{66 + row * 34}' width='70' height='34' fill='#ffffff' stroke='{GRID}' stroke-width='1.5'/>")
            body.append(text(70 + column * 70, 88 + row * 34, value, INK, 13))
    body.append(line(260, 134, 340, 134, MUTED, 2, arrow=True))
    body.append(text(300, 120, "열끼리 짝지어", MUTED, 12))
    body.append(text(300, 154, "공분산을 구한다", MUTED, 12))
    body.append(text(520, 26, "공분산 행렬: 모양 (3, 3)", INK, 14, weight="bold"))
    values = [["33.3", "28.4", "7.1"], ["28.4", "41.0", "3.6"], ["7.1", "3.6", "110.7"]]
    for index, name in enumerate(names):
        body.append(text(440 + index * 80, 56, name, BLUE, 13, weight="bold"))
        body.append(text(388, 92 + index * 44, name, BLUE, 13, anchor="end", weight="bold"))
    for row in range(3):
        for column in range(3):
            diagonal = row == column
            body.append(f"<rect x='{400 + column * 80}' y='{66 + row * 44}' width='80' height='44' fill='{ORANGE_BACKGROUND if diagonal else '#ffffff'}' stroke='{ORANGE if diagonal else GRID}' stroke-width='1.5'/>")
            body.append(text(440 + column * 80, 93 + row * 44, values[row][column], ORANGE if diagonal else INK, 14, weight="bold" if diagonal else "normal"))
    body.append(text(520, 224, "대각선: 각 열의 분산", ORANGE, 13, weight="bold"))
    body.append(text(520, 246, "나머지: 두 열의 공분산. 대각선을 기준으로 대칭", MUTED, 13))
    save(OUTPUT / "covariance_matrix.svg", 740, 264, body)


def figure_valley():
    """입력을 표준화하면 손실의 골짜기가 둥글어진다."""
    generator = random.Random(3)
    raw = [generator.gauss(4, 0.6) for _ in range(40)]
    targets = [2 * x - 3 + generator.gauss(0, 0.5) for x in raw]
    mean = sum(raw) / len(raw)
    deviation = math.sqrt(sum((x - mean) ** 2 for x in raw) / len(raw))
    scaled = [(x - mean) / deviation for x in raw]

    def loss(inputs):
        return lambda w, b: sum((w * x + b - y) ** 2 for x, y in zip(inputs, targets)) / len(inputs)

    body = []
    left = Plane(90, 50, 230, 230, (-10, 14), (-15, 9))
    body += contour_map(left, loss(raw), [1, 5, 20, 60, 150, 400, 1000])
    body += left.axes(x_ticks=(-8, -4, 0, 4, 8, 12), y_ticks=(-12, -8, -4, 0, 4, 8), x_label="w", y_label="b")
    body.append(text(205, 28, "입력을 그대로: 길쭉하고 기울어진 골짜기", INK, 14, weight="bold"))
    right = Plane(470, 50, 230, 230, (-3, 7), (0, 10))
    body += contour_map(right, loss(scaled), [1, 5, 10, 20, 35, 55])
    body += right.axes(x_ticks=(-2, 0, 2, 4, 6), y_ticks=(2, 4, 6, 8), x_label="w", y_label="b")
    body.append(text(585, 28, "입력을 표준화: 둥근 그릇", INK, 14, weight="bold"))
    body.append(text(390, 318, "같은 데이터, 같은 손실 함수. 둥근 그릇에서는 내리막이 곧장 바닥을 향한다", MUTED, 13))
    save(OUTPUT / "valley.svg", 780, 336, body)


if __name__ == "__main__":
    figure_mean_and_median()
    figure_standardize()
    figure_quadrants()
    figure_gallery()
    figure_covariance_matrix()
    figure_valley()
