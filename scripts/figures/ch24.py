"""24장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch24.py
출력: book/src/images/ch24/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch24"  # noqa: F405


def bell(mean, deviation):
    return lambda x: math.exp(-((x - mean) ** 2) / (2 * deviation**2)) / (deviation * math.sqrt(2 * math.pi))


def bar(plane, center, height, width, fill=BLUE_BACKGROUND, stroke=BLUE):
    x1, y1 = plane.point(center - width / 2, height)
    x2, y2 = plane.point(center + width / 2, 0)
    return f"<rect x='{x1:.2f}' y='{y1:.2f}' width='{x2 - x1:.2f}' height='{y2 - y1:.2f}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"


def area_under(plane, function, start, end, fill, samples=80):
    points = [plane.point(start, 0)]
    for index in range(samples + 1):
        x = start + (end - start) * index / samples
        points.append(plane.point(x, function(x)))
    points.append(plane.point(end, 0))
    joined = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f"<polygon points='{joined}' fill='{fill}' fill-opacity='0.8'/>"


def baseline(plane, ticks):
    """세로축 없이 바닥 선과 눈금 이름만 그린다. ticks는 {값: 이름}."""
    x_minimum, x_maximum = plane.x_range
    x1, y = plane.point(x_minimum, 0)
    x2, _ = plane.point(x_maximum, 0)
    parts = [line(x1, y, x2, y, INK, 1.5)]
    for tick, name in ticks.items():
        x, _ = plane.point(tick, 0)
        parts.append(line(x, y, x, y + 5, INK, 1.5))
        parts.append(text(x, y + 20, name, MUTED, 12))
    return parts


def height_label(plane, center, height):
    x, y = plane.point(center, height)
    return text(x, y - 6, format_number(height), BLUE, 12, weight="bold")


def fulcrum(plane, x, color=ORANGE):
    """가로축 아래에 받침점 세모를 그린다."""
    px, py = plane.point(x, 0)
    return f"<polygon points='{px:.2f},{py + 2:.2f} {px - 10:.2f},{py + 20:.2f} {px + 10:.2f},{py + 20:.2f}' fill='{color}'/>"


def figure_random_variable():
    """확률변수는 결과에 숫자를 붙인다. 분포는 숫자마다의 확률이다."""
    body = [text(190, 26, "확률변수: 결과에 숫자를 붙인다", INK, 14, weight="bold")]
    body += box(40, 50, 120, 44, "앞면")
    body += box(40, 110, 120, 44, "뒷면")
    body.append(line(164, 72, 236, 72, MUTED, 1.5, arrow=True))
    body.append(line(164, 132, 236, 132, MUTED, 1.5, arrow=True))
    body += box(240, 50, 100, 44, "X = 1", fill=BLUE_BACKGROUND, stroke=BLUE)
    body += box(240, 110, 100, 44, "X = 0", fill=BLUE_BACKGROUND, stroke=BLUE)
    body.append(text(190, 186, "동전을 던질 때마다 X의 값이 정해진다", MUTED, 12))
    body.append(text(570, 26, "분포: 값마다의 확률", INK, 14, weight="bold"))
    plane = Plane(470, 50, 200, 110, (-0.8, 1.8), (0, 1))
    for value in (0, 1):
        body.append(bar(plane, value, 0.5, 0.6))
        body.append(height_label(plane, value, 0.5))
    body += baseline(plane, {0: "0", 1: "1"})
    body.append(text(570, 196, "P(X = 0) = 0.5, P(X = 1) = 0.5", MUTED, 12))
    save(OUTPUT / "random_variable.svg", 740, 212, body)


def figure_balance():
    """기댓값은 분포의 무게중심이다."""
    body = []
    cases = [
        ("공정한 주사위", [1 / 6] * 6, 60),
        ("6이 잘 나오는 주사위", [0.1, 0.1, 0.1, 0.1, 0.1, 0.5], 420),
    ]
    for title, probabilities, left in cases:
        plane = Plane(left, 50, 280, 150, (0.3, 6.7), (0, 0.6))
        for face, probability in enumerate(probabilities, start=1):
            body.append(bar(plane, face, probability, 0.7))
        body += plane.axes(x_ticks=range(1, 7), y_ticks=(0.2, 0.4))
        center = sum(face * probability for face, probability in enumerate(probabilities, start=1))
        body.append(fulcrum(plane, center))
        px, py = plane.point(center, 0)
        body.append(text(px, py + 56, f"기댓값 {center:.1f}", ORANGE, 14, weight="bold"))
        body.append(text(left + 140, 30, title, INK, 14, weight="bold"))
    body.append(text(380, 284, "막대를 추라고 생각하면, 시소가 수평을 이루는 받침점이 기댓값이다", MUTED, 13))
    save(OUTPUT / "balance.svg", 760, 300, body)


def figure_spread():
    """평균은 같고 퍼진 정도가 다른 두 분포."""
    body = []
    cases = [
        ("좁게 모인 분포", [0, 0.05, 0.45, 0.45, 0.05, 0], 60),
        ("넓게 퍼진 분포", [0.3, 0.15, 0.05, 0.05, 0.15, 0.3], 420),
    ]
    for title, probabilities, left in cases:
        plane = Plane(left, 50, 280, 150, (0.3, 6.7), (0, 0.6))
        for face, probability in enumerate(probabilities, start=1):
            if probability > 0:
                body.append(bar(plane, face, probability, 0.7))
        body += plane.axes(x_ticks=range(1, 7), y_ticks=(0.2, 0.4))
        center = sum(face * probability for face, probability in enumerate(probabilities, start=1))
        spread = math.sqrt(sum((face - center) ** 2 * probability for face, probability in enumerate(probabilities, start=1)))
        caption = f"표준편차 {spread:.2f}"
        body.append(fulcrum(plane, center))
        x1, y = plane.point(center - spread, 0.55)
        x2, _ = plane.point(center + spread, 0.55)
        body.append(line(x1, y, x2, y, RED, 3))
        body.append(text((x1 + x2) / 2, y - 8, caption, RED, 13, weight="bold"))
        body.append(text(left + 140, 26, title, INK, 14, weight="bold"))
    body.append(text(380, 262, "두 분포의 기댓값은 똑같이 3.5. 빨간 선의 길이가 평균에서 벗어나는 정도", MUTED, 13))
    save(OUTPUT / "spread.svg", 760, 280, body)


def figure_discrete_and_continuous():
    """이산은 막대의 높이가 확률, 연속은 곡선 아래의 넓이가 확률."""
    body = [text(200, 26, "이산: 막대의 높이가 확률", INK, 14, weight="bold")]
    left = Plane(60, 50, 280, 160, (0.3, 6.7), (0, 0.35))
    for face in range(1, 7):
        body.append(bar(left, face, 1 / 6, 0.7))
    body += left.axes(x_ticks=range(1, 7), y_ticks=(0.1, 0.2, 0.3))
    body.append(text(200, 246, "높이를 모두 더하면 1", BLUE, 13, weight="bold"))
    body.append(text(560, 26, "연속: 곡선 아래의 넓이가 확률", INK, 14, weight="bold"))
    right = Plane(420, 50, 280, 160, (150, 190), (0, 0.08))
    density = bell(170, 6)
    body.append(area_under(right, density, 150, 190, GRAY_BACKGROUND))
    body.append(area_under(right, density, 172, 180, ORANGE_BACKGROUND))
    body += right.axes(x_ticks=(150, 160, 170, 180, 190), y_ticks=(0.02, 0.04, 0.06))
    body.append(right.curve(density, INK))
    px, py = right.point(183, 0.05)
    body.append(text(px, py, "P(172 ≤ X ≤ 180)", ORANGE, 13, anchor="start", weight="bold"))
    tx, ty = right.point(176, 0.02)
    body.append(line(px + 20, py + 6, tx, ty, ORANGE, 1.5, arrow=True))
    body.append(text(560, 246, "전체 넓이가 1", MUTED, 13, weight="bold"))
    save(OUTPUT / "discrete_and_continuous.svg", 780, 264, body)


def figure_normal_rule():
    """정규분포의 68, 95, 99.7 규칙."""
    density = bell(0, 1)
    plane = Plane(60, 40, 520, 230, (-4, 4), (0, 0.46))
    body = [area_under(plane, density, -4, 4, GRAY_BACKGROUND)]
    body.append(area_under(plane, density, -3, 3, "#dbeafe"))
    body.append(area_under(plane, density, -2, 2, "#93c5fd"))
    body.append(area_under(plane, density, -1, 1, "#3b82f6"))
    body.append(plane.curve(density, INK))
    body += baseline(plane, {-3: "μ − 3σ", -2: "μ − 2σ", -1: "μ − σ", 0: "μ", 1: "μ + σ", 2: "μ + 2σ", 3: "μ + 3σ"})
    for reach, share, color, height in ((1, "68.3%", "#1d4ed8", 0.5), (2, "95.4%", "#2563eb", 0.3), (3, "99.7%", "#60a5fa", 0.12)):
        x, y = 690, 70 + (reach - 1) * 56
        body.append(f"<rect x='{x - 80}' y='{y - 16}' width='18' height='18' fill='{('#3b82f6', '#93c5fd', '#dbeafe')[reach - 1]}' stroke='{MUTED}' stroke-width='1'/>")
        body.append(text(x - 54, y - 2, f"표준편차 {reach}배 안", INK, 13, anchor="start"))
        body.append(text(x - 54, y + 18, share, BLUE, 15, anchor="start", weight="bold"))
    save(OUTPUT / "normal_rule.svg", 780, 310, body)


def figure_three_distributions():
    """딥러닝에서 자주 만나는 세 분포."""
    body = []
    first = Plane(50, 60, 180, 130, (-0.8, 1.8), (0, 1))
    for value, probability in ((0, 0.7), (1, 0.3)):
        body.append(bar(first, value, probability, 0.6))
        body.append(height_label(first, value, probability))
    body += baseline(first, {0: "0", 1: "1"})
    body.append(text(140, 30, "베르누이", INK, 15, weight="bold"))
    body.append(text(140, 226, "둘 중 하나", MUTED, 13))
    body.append(text(140, 248, "드롭아웃, 예/아니오 분류", BLUE, 12))
    second = Plane(300, 60, 180, 130, (-0.7, 3.7), (0, 1))
    for index, probability in enumerate((0.1, 0.6, 0.25, 0.05)):
        body.append(bar(second, index, probability, 0.7))
        body.append(height_label(second, index, probability))
    body += baseline(second, {0: "cat", 1: "dog", 2: "fox", 3: "owl"})
    body.append(text(390, 30, "범주형", INK, 15, weight="bold"))
    body.append(text(390, 226, "여럿 중 하나", MUTED, 13))
    body.append(text(390, 248, "소프트맥스의 출력, 다음 토큰", BLUE, 12))
    third = Plane(550, 60, 180, 130, (-3.5, 3.5), (0, 0.5))
    density = bell(0, 1)
    body.append(area_under(third, density, -3.5, 3.5, BLUE_BACKGROUND))
    body += baseline(third, {-2: "−2", 0: "0", 2: "2"})
    body.append(third.curve(density, BLUE))
    body.append(text(640, 30, "정규분포", INK, 15, weight="bold"))
    body.append(text(640, 226, "가운데에 몰린 실수", MUTED, 13))
    body.append(text(640, 248, "가중치 초기화, 잡음", BLUE, 12))
    save(OUTPUT / "three_distributions.svg", 780, 268, body)


if __name__ == "__main__":
    figure_random_variable()
    figure_balance()
    figure_spread()
    figure_discrete_and_continuous()
    figure_normal_rule()
    figure_three_distributions()
