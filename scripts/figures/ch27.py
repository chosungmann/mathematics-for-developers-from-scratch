"""27장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch27.py
출력: book/src/images/ch27/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch27"  # noqa: F405


def entropy(distribution):
    return -sum(chance * math.log2(chance) for chance in distribution if chance > 0) + 0


def bars(left, top, width, height, names, values, color=BLUE, fill=BLUE_BACKGROUND, maximum=1.0):
    """세로축 없는 막대그래프. 막대 위에 값을, 아래에 이름을 적는다."""
    parts = [line(left, top + height, left + width, top + height, INK, 1.5)]
    slot = width / len(values)
    for index, (name, value) in enumerate(zip(names, values)):
        tall = height * value / maximum
        x = left + index * slot + slot * 0.15
        parts.append(f"<rect x='{x:.2f}' y='{top + height - tall:.2f}' width='{slot * 0.7:.2f}' height='{tall:.2f}' fill='{fill}' stroke='{color}' stroke-width='1.5'/>")
        parts.append(text(x + slot * 0.35, top + height - tall - 6, format_number(round(value, 3)), color, 12, weight="bold"))
        parts.append(text(x + slot * 0.35, top + height + 18, name, MUTED, 12))
    return parts


def figure_surprise():
    """드문 일일수록 정보량이 크다."""
    plane = Plane(70, 30, 420, 250, (0, 1), (0, 7))
    body = plane.axes(x_ticks=(0.25, 0.5, 0.75, 1.0), y_ticks=(1, 2, 3, 4, 5, 6), x_label="확률 p", y_label="정보량 −log₂ p (비트)")
    chances = [0.0079 + (1 - 0.0079) * (index / 300) ** 2 for index in range(301)]
    body.append(polyline([plane.point(chance, -math.log2(chance)) for chance in chances], BLUE))
    notes = ((1.0, "확률 1 → 0비트", "뻔한 일. 알려 줘도 새로울 게 없다"), (0.5, "확률 1/2 → 1비트", "동전 한 번"), (0.125, "확률 1/8 → 3비트", "동전 세 번이 모두 앞면"), (1 / 64, "확률 1/64 → 6비트", "드문 일. 큰 소식이다"))
    for index, (chance, title, caption) in enumerate(notes):
        body.append(plane.dot(chance, -math.log2(chance), ORANGE))
        body.append(text(540, 70 + index * 56, title, ORANGE, 14, anchor="start", weight="bold"))
        body.append(text(540, 90 + index * 56, caption, MUTED, 12, anchor="start"))
    save(OUTPUT / "surprise.svg", 790, 320, body)


def figure_halving():
    """여덟 칸 중 하나를 찾는 데는 예/아니오 질문 세 번이면 된다."""
    body = [text(380, 26, "여덟 칸 중 어디에 있을까? 절반씩 줄이면 질문 세 번", INK, 14, weight="bold")]
    rows = [(0, 8, "처음: 8칸"), (4, 8, "질문 1: 오른쪽 절반인가? 예 → 4칸"), (4, 6, "질문 2: 그중 오른쪽 절반인가? 아니오 → 2칸"), (5, 6, "질문 3: 오른쪽인가? 예 → 1칸")]
    for row, (start, end, caption) in enumerate(rows):
        y = 50 + row * 56
        for index in range(8):
            active = start <= index < end
            body.append(f"<rect x='{60 + index * 44}' y='{y}' width='44' height='36' fill='{ORANGE_BACKGROUND if active else '#f8fafc'}' stroke='{ORANGE if active else GRID}' stroke-width='1.5'/>")
        body.append(text(440, y + 23, caption, INK if row else MUTED, 13, anchor="start"))
    body.append(text(380, 296, "칸 하나의 확률은 1/8. 정보량은 −log₂(1/8) = 3비트 = 질문 세 번", ORANGE, 14, weight="bold"))
    save(OUTPUT / "halving.svg", 780, 316, body)


def figure_coin_entropy():
    """동전 세 개의 엔트로피: 반반일 때 가장 크다."""
    body = []
    cases = [("공정한 동전", (0.5, 0.5)), ("찌그러진 동전", (0.9, 0.1)), ("늘 앞면인 동전", (1.0, 0.0))]
    for index, (title, distribution) in enumerate(cases):
        left = 50 + index * 240
        body += bars(left, 60, 180, 120, ("앞", "뒤"), distribution)
        body.append(text(left + 90, 30, title, INK, 14, weight="bold"))
        body.append(text(left + 90, 228, f"엔트로피 {entropy(distribution):.3f}비트".replace("0.000", "0").replace("1.000", "1"), ORANGE, 14, weight="bold"))
    body.append(text(380, 262, "결과를 짐작하기 어려울수록 엔트로피가 크다", MUTED, 13))
    save(OUTPUT / "coin_entropy.svg", 760, 280, body)


def figure_code_tree():
    """자주 나오는 글자에 짧은 부호를 준다."""
    body = [text(250, 26, "예/아니오로 갈라지는 나무", INK, 14, weight="bold")]
    nodes = {"root": (250, 60), "A": (140, 130), "n1": (360, 130), "B": (270, 200), "n2": (450, 200), "C": (380, 270), "D": (520, 270)}
    for start, end, label in (("root", "A", "0"), ("root", "n1", "1"), ("n1", "B", "0"), ("n1", "n2", "1"), ("n2", "C", "0"), ("n2", "D", "1")):
        (x1, y1), (x2, y2) = nodes[start], nodes[end]
        body.append(line(x1, y1, x2, y2, MUTED, 1.5))
        body.append(text((x1 + x2) / 2 + (-12 if x2 < x1 else 12), (y1 + y2) / 2, label, BLUE, 14, weight="bold"))
    for name, (x, y) in nodes.items():
        if name in "ABCD":
            body += circle(x, y, 20, ORANGE_BACKGROUND, ORANGE, name, 16)
        else:
            body += circle(x, y, 8, "#ffffff", MUTED)
    table = [("글자", "확률", "부호", "길이"), ("A", "1/2", "0", "1"), ("B", "1/4", "10", "2"), ("C", "1/8", "110", "3"), ("D", "1/8", "111", "3")]
    for row, cells in enumerate(table):
        for column, value in enumerate(cells):
            body.append(text(600 + column * 50, 80 + row * 30, value, MUTED if row == 0 else INK, 13, weight="bold" if row == 0 or column == 0 else "normal", monospace=column == 2 and row > 0))
    body.append(line(580, 90, 770, 90, GRID, 1.5))
    body.append(text(675, 248, "평균 길이", MUTED, 12))
    body.append(text(675, 270, "1/2×1 + 1/4×2 + 1/8×3 + 1/8×3", INK, 12))
    body.append(text(675, 294, "= 1.75비트 = 엔트로피", ORANGE, 14, weight="bold"))
    save(OUTPUT / "code_tree.svg", 790, 312, body)


def figure_three_quantities():
    """교차 엔트로피 = 엔트로피 + KL 발산."""
    body = [text(380, 26, "진짜 분포는 p인데 q라고 믿고 부호를 만들면", MUTED, 13)]
    scale = 240
    body.append(rectangle(80, 50, 1.75 * scale, 50, BLUE_BACKGROUND, BLUE, 4))
    body.append(rectangle(80 + 1.75 * scale, 50, 0.25 * scale, 50, RED_BACKGROUND, RED, 4))
    body.append(text(80 + 0.875 * scale, 72, "엔트로피 H(p) = 1.75", BLUE, 15, weight="bold"))
    body.append(text(80 + 0.875 * scale, 90, "아무리 잘해도 드는 양", BLUE, 12))
    body.append(text(80 + 1.875 * scale, 80, "0.25", RED, 14, weight="bold"))
    body.append(line(80, 120, 80 + 2 * scale, 120, INK, 1.5))
    body.append(line(80, 114, 80, 126, INK, 1.5))
    body.append(line(80 + 2 * scale, 114, 80 + 2 * scale, 126, INK, 1.5))
    body.append(text(80 + scale, 144, "교차 엔트로피 H(p, q) = 2.00: 실제로 드는 양", INK, 15, weight="bold"))
    body.append(line(80 + 1.875 * scale, 44, 80 + 1.875 * scale + 40, 20, RED, 1.5))
    body.append(text(80 + 1.875 * scale + 46, 22, "KL 발산: 잘못 믿어서 낭비한 양", RED, 13, anchor="start", weight="bold"))
    body.append(text(380, 184, "H(p, q) = H(p) + KL(p ‖ q)", INK, 18, weight="bold"))
    body.append(text(380, 210, "q가 p와 같아지면 빨간 조각이 사라지고 교차 엔트로피가 엔트로피와 같아진다", MUTED, 13))
    save(OUTPUT / "three_quantities.svg", 860, 228, body)


def figure_temperature():
    """같은 점수에 온도를 바꿔 소프트맥스를 적용한다."""
    scores = (2.0, 1.0, 0.5, 0.0)
    body = []
    for index, temperature in enumerate((0.5, 1.0, 2.0)):
        scaled = [math.exp(score / temperature) for score in scores]
        distribution = [value / sum(scaled) for value in scaled]
        left = 40 + index * 245
        body += bars(left, 64, 200, 120, ("a", "b", "c", "d"), distribution)
        body.append(text(left + 100, 30, f"T = {temperature}", INK, 15, weight="bold"))
        body.append(text(left + 100, 230, f"엔트로피 {entropy(distribution):.2f}비트", ORANGE, 14, weight="bold"))
    body.append(text(140, 258, "낮은 온도: 뾰족하다", MUTED, 13))
    body.append(text(630, 258, "높은 온도: 평평하다", MUTED, 13))
    save(OUTPUT / "temperature.svg", 780, 276, body)


if __name__ == "__main__":
    figure_surprise()
    figure_halving()
    figure_coin_entropy()
    figure_code_tree()
    figure_three_quantities()
    figure_temperature()
