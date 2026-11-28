"""23장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch23.py
출력: book/src/images/ch23/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch23"  # noqa: F405


def cell(x, y, width, height, fill, stroke=MUTED, stroke_width=1):
    return f"<rect x='{x}' y='{y}' width='{width}' height='{height}' fill='{fill}' stroke='{stroke}' stroke-width='{stroke_width}'/>"


def figure_events():
    """주사위의 여섯 결과와 사건 '짝수'."""
    body = [text(370, 26, "가능한 결과 전체를 넓이 1인 띠로 그린다. 칸 하나의 넓이는 1/6", MUTED, 13)]
    for face in range(1, 7):
        even = face % 2 == 0
        x = 70 + (face - 1) * 100
        body.append(cell(x, 50, 100, 80, BLUE_BACKGROUND if even else "#ffffff", BLUE if even else MUTED, 2 if even else 1))
        body.append(text(x + 50, 100, str(face), BLUE if even else INK, 28, weight="bold"))
    body.append(text(370, 164, "사건 '짝수가 나온다' = 파란 칸 셋", BLUE, 15, weight="bold"))
    body.append(text(370, 192, "P(짝수) = 파란 넓이 / 전체 넓이 = 3/6 = 0.5", INK, 15))
    save(OUTPUT / "events.svg", 740, 212, body)


def dice_grid(left, top, size, rows, title, caption):
    """두 주사위의 결과 격자. rows에 든 첫째 주사위의 줄만 진하게 그린다."""
    body = [text(left + 3 * size, top - 34, title, INK, 14, weight="bold")]
    for second in range(1, 7):
        body.append(text(left + (second - 0.5) * size, top - 8, str(second), MUTED, 12))
    for first in range(1, 7):
        body.append(text(left - 12, top + (first - 0.5) * size + 5, str(first), MUTED, 12))
        for second in range(1, 7):
            active = first in rows
            eight = first + second == 8
            fill = (ORANGE_BACKGROUND if eight else "#ffffff") if active else "#f8fafc"
            x, y = left + (second - 1) * size, top + (first - 1) * size
            body.append(cell(x, y, size, size, fill, ORANGE if eight and active else GRID, 2 if eight and active else 1))
            color = (ORANGE if eight else INK) if active else "#cbd5e1"
            body.append(text(x + size / 2, y + size / 2 + 5, str(first + second), color, 13, weight="bold" if eight and active else "normal"))
    body.append(text(left + 3 * size, top + 6 * size + 26, caption, ORANGE, 14, weight="bold"))
    return body


def figure_two_dice():
    """조건을 걸면 세계가 한 줄로 좁아진다."""
    body = []
    body += dice_grid(70, 70, 40, range(1, 7), "모든 결과 36칸 (세로 첫째, 가로 둘째, 칸은 합)", "합이 8인 칸: 36칸 중 5칸")
    body += dice_grid(450, 70, 40, [6], "첫째 주사위가 6이라는 걸 알았다", "남은 6칸 중 1칸")
    body.append(line(330, 190, 410, 190, MUTED, 2, arrow=True))
    body.append(text(370, 178, "세계를 좁힌다", MUTED, 12))
    save(OUTPUT / "two_dice.svg", 740, 356, body)


def figure_conditional():
    """조건부 확률은 B 안에서 A가 차지하는 비율."""
    body = [text(160, 26, "전체 세계 (넓이 1)", INK, 14, weight="bold")]
    body.append(cell(40, 40, 240, 240, "#ffffff", INK, 1.5))
    body.append(cell(40, 40, 110, 240, BLUE_BACKGROUND, BLUE, 1.5))
    body.append(f"<rect x='100' y='130' width='130' height='110' fill='{ORANGE_BACKGROUND}' fill-opacity='0.8' stroke='{ORANGE}' stroke-width='1.5'/>")
    body.append(cell(100, 130, 50, 110, GREEN_BACKGROUND, GREEN, 2))
    body.append(text(70, 70, "B", BLUE, 20, weight="bold"))
    body.append(text(205, 160, "A", ORANGE, 20, weight="bold"))
    body.append(text(125, 190, "A, B", GREEN, 13, weight="bold"))
    body.append(line(300, 160, 380, 160, MUTED, 2, arrow=True))
    body.append(text(340, 146, "B가 일어났다", MUTED, 12))
    body.append(text(340, 180, "B만 남긴다", MUTED, 12))
    body.append(text(455, 26, "좁아진 세계", INK, 14, weight="bold"))
    body.append(cell(400, 40, 110, 240, BLUE_BACKGROUND, BLUE, 1.5))
    body.append(cell(460, 130, 50, 110, GREEN_BACKGROUND, GREEN, 2))
    body.append(text(430, 70, "B", BLUE, 20, weight="bold"))
    body.append(text(485, 190, "A, B", GREEN, 13, weight="bold"))
    body.append(text(640, 110, "P(A | B)", INK, 20, weight="bold"))
    body.append(text(640, 150, "= 초록 넓이 / 파란 넓이", MUTED, 14))
    body.append(text(640, 190, "= P(A, B) / P(B)", INK, 17, weight="bold"))
    save(OUTPUT / "conditional.svg", 760, 300, body)


def split_square(left, top, size, prior, left_height, right_height, title, caption):
    """세로로 B와 B 아님을 가르고, 각 기둥에서 A가 차지하는 높이를 칠한다."""
    column = size * prior
    body = [text(left + size / 2, top - 30, title, INK, 14, weight="bold")]
    body.append(cell(left, top, size, size, "#ffffff", INK, 1.5))
    body.append(cell(left, top + size * (1 - left_height), column, size * left_height, ORANGE_BACKGROUND, ORANGE, 1.5))
    body.append(cell(left + column, top + size * (1 - right_height), size - column, size * right_height, ORANGE_BACKGROUND, ORANGE, 1.5))
    body.append(line(left + column, top, left + column, top + size, INK, 1.5))
    body.append(text(left + column / 2, top - 8, "B", BLUE, 14, weight="bold"))
    body.append(text(left + column + (size - column) / 2, top - 8, "B가 아님", MUTED, 13))
    body.append(text(left + column / 2, top + size - 14, f"A {left_height:.0%}", ORANGE, 13, weight="bold"))
    body.append(text(left + column + (size - column) / 2, top + size - 14, f"A {right_height:.0%}", ORANGE, 13, weight="bold"))
    body.append(text(left + size / 2, top + size + 26, caption, MUTED, 13))
    return body


def figure_independent():
    """독립이면 B이든 아니든 A의 비율이 같다."""
    body = []
    body += split_square(60, 60, 230, 0.4, 0.3, 0.3, "독립", "B를 알아도 A의 확률은 그대로 30%")
    body += split_square(440, 60, 230, 0.4, 0.7, 0.2, "독립이 아님", "B를 알면 A의 확률이 달라진다")
    save(OUTPUT / "independent.svg", 740, 336, body)


def figure_bayes_counting():
    """만 명을 세어 보는 베이즈 정리."""
    body = []
    body += box(280, 20, 200, 50, "10,000명", "검사를 받은 사람")
    body += box(100, 120, 200, 50, "100명", "병이 있다 (1%)", RED_BACKGROUND, RED)
    body += box(460, 120, 200, 50, "9,900명", "병이 없다 (99%)", GRAY_BACKGROUND, MUTED)
    body.append(line(340, 70, 220, 116, MUTED, 1.5, arrow=True))
    body.append(line(420, 70, 540, 116, MUTED, 1.5, arrow=True))
    body += box(30, 230, 150, 50, "99명", "양성 (99%)", ORANGE_BACKGROUND, ORANGE)
    body += box(210, 230, 150, 50, "1명", "음성 (1%)", "#ffffff", GRID)
    body += box(400, 230, 150, 50, "495명", "양성 (5%)", ORANGE_BACKGROUND, ORANGE)
    body += box(580, 230, 150, 50, "9,405명", "음성 (95%)", "#ffffff", GRID)
    body.append(line(170, 170, 115, 226, MUTED, 1.5, arrow=True))
    body.append(line(230, 170, 280, 226, MUTED, 1.5, arrow=True))
    body.append(line(530, 170, 480, 226, MUTED, 1.5, arrow=True))
    body.append(line(590, 170, 650, 226, MUTED, 1.5, arrow=True))
    body.append(line(105, 284, 105, 312, ORANGE, 1.5))
    body.append(line(475, 284, 475, 312, ORANGE, 1.5))
    body.append(line(105, 312, 475, 312, ORANGE, 1.5))
    body.append(text(380, 340, "양성은 모두 99 + 495 = 594명. 그중 병이 있는 사람은 99명", ORANGE, 15, weight="bold"))
    body.append(text(380, 368, "P(병 | 양성) = 99 / 594 = 1/6 ≈ 17%", INK, 16, weight="bold"))
    save(OUTPUT / "bayes_counting.svg", 760, 388, body)


def figure_bayes_terms():
    """베이즈 정리의 네 조각과 이름."""
    body = [text(380, 26, "베이즈 정리의 네 조각", MUTED, 13)]
    body.append(text(150, 118, "P(B | A)", GREEN, 28, weight="bold"))
    body.append(text(262, 118, "=", INK, 28))
    body.append(text(345, 96, "P(A | B)", ORANGE, 26, weight="bold"))
    body.append(text(480, 96, "× P(B)", BLUE, 26, weight="bold"))
    body.append(line(290, 108, 530, 108, INK, 2))
    body.append(text(410, 140, "P(A)", RED, 26, weight="bold"))
    body.append(text(150, 160, "사후 확률", GREEN, 13, weight="bold"))
    body.append(text(150, 180, "증거를 본 뒤의 믿음", MUTED, 12))
    body.append(text(320, 56, "가능도: B일 때 이 증거가 나올 확률", ORANGE, 12))
    body.append(text(600, 76, "사전 확률", BLUE, 13, weight="bold"))
    body.append(text(600, 96, "증거를 보기 전의 믿음", MUTED, 12))
    body.append(text(410, 168, "증거가 나올 전체 확률 (B이든 아니든)", RED, 12))
    body.append(text(230, 214, "B = 알고 싶은 것 (병이 있다)", INK, 13))
    body.append(text(530, 214, "A = 본 것, 증거 (양성이 나왔다)", INK, 13))
    save(OUTPUT / "bayes_terms.svg", 760, 232, body)


if __name__ == "__main__":
    figure_events()
    figure_two_dice()
    figure_conditional()
    figure_independent()
    figure_bayes_counting()
    figure_bayes_terms()
