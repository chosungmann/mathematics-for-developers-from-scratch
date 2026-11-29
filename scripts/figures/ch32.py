"""32장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch32.py
출력: book/src/images/ch32/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch32"  # noqa: F405


def cells(left, top, values, size=34, fill="#ffffff", stroke=GRID, color=INK, digits=None):
    """숫자가 든 칸을 가로로 늘어놓는다."""
    parts = []
    for index, value in enumerate(values):
        shown = value if isinstance(value, str) else (f"{value:.{digits}f}" if digits is not None else format_number(value))
        parts.append(f"<rect x='{left + index * size}' y='{top}' width='{size}' height='{size}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>")
        parts.append(text(left + index * size + size / 2, top + size / 2 + 5, shown, color, 12))
    return parts


def figure_lookup():
    """토큰 → 번호 → 임베딩 표의 한 줄."""
    body = [text(90, 30, "문장", INK, 14, weight="bold")]
    words = [("나는", 0), ("배를", 1), ("먹었다", 4)]
    table = [("나는", [0, 0, 0, 0, 1]), ("배를", [1, 1, 0, 0, 0]), ("사과를", [1, 0, 0, 0, 0]), ("버스를", [0, 1, 0, 0, 0]), ("먹었다", [0, 0, 1, 0, 0]), ("탔다", [0, 0, 0, 1, 0])]
    for index, (word, number) in enumerate(words):
        y = 60 + index * 70
        body += box(40, y, 100, 40, word)
        body.append(line(144, y + 20, 184, y + 20, MUTED, 1.5, arrow=True))
        body += circle(206, y + 20, 18, BLUE_BACKGROUND, BLUE, str(number), 14)
    body.append(text(206, 30, "번호", INK, 14, weight="bold"))
    body.append(text(480, 30, "임베딩 표: 모양 (6, 5)", INK, 14, weight="bold"))
    for column, name in enumerate(("과일", "탈것", "먹기", "타기", "사람")):
        body.append(text(397 + column * 34, 54, name, MUTED, 10))
    for row, (word, values) in enumerate(table):
        picked = row in (0, 1, 4)
        y = 62 + row * 36
        body.append(text(366, y + 22, f"{row}  {word}", BLUE if picked else MUTED, 12, anchor="end", weight="bold" if picked else "normal"))
        body += cells(380, y, values, fill=ORANGE_BACKGROUND if picked else "#ffffff", stroke=ORANGE if picked else GRID)
    for index, (word, number) in enumerate(words):
        body.append(line(226, 80 + index * 70, 300, 80 + number * 36, ORANGE, 1.5, arrow=True))
    body.append(text(680, 120, "번호가 가리키는", MUTED, 12))
    body.append(text(680, 140, "줄을 꺼낸다", MUTED, 12))
    body.append(text(680, 180, "결과: 모양 (3, 5)", ORANGE, 13, weight="bold"))
    body.append(text(400, 296, "표의 숫자는 학습으로 정해진다. 이 장에서는 뜻이 보이도록 손으로 지었다", MUTED, 12))
    save(OUTPUT / "lookup.svg", 780, 312, body)


def figure_ambiguous():
    """같은 '배를'의 뜻이 옆의 단어에 따라 달라진다."""
    body = []
    for row, (sentence, verb, meaning, color) in enumerate((("나는 배를 먹었다", "먹었다", "과일", GREEN), ("나는 배를 탔다", "탔다", "탈것", BLUE))):
        y = 50 + row * 110
        for index, word in enumerate(sentence.split()):
            highlighted = word == "배를"
            body += box(60 + index * 130, y, 110, 44, word, fill=ORANGE_BACKGROUND if highlighted else GRAY_BACKGROUND, stroke=ORANGE if highlighted else MUTED)
        body.append(f"<path d='M 250 {y - 4} Q 312 {y - 34} 375 {y - 4}' fill='none' stroke='{color}' stroke-width='2' marker-end='url(#arrow-{color[1:]})'/>")
        body.append(text(312, y - 26, "옆의 단어를 본다", color, 12))
        body.append(line(450, y + 22, 520, y + 22, MUTED, 1.5, arrow=True))
        body += box(530, y, 170, 44, f"'배를' = {meaning}", fill="#ffffff", stroke=color)
    body.append(text(380, 250, "임베딩 표에는 '배를'의 벡터가 하나뿐이다. 뜻을 가르는 것은 문맥이다", MUTED, 13))
    save(OUTPUT / "ambiguous.svg", 760, 268, body)


def figure_steps():
    """어텐션의 다섯 단계와 모양."""
    body = [text(400, 26, "어텐션: 토큰 T개가 서로를 보고 벡터를 고친다", INK, 14, weight="bold")]
    stages = [
        (20, 120, "쿼리, 키, 값", "(T, d) 셋", BLUE_BACKGROUND, BLUE),
        (170, 110, "점수 QKᵀ", "(T, T)", ORANGE_BACKGROUND, ORANGE),
        (310, 110, "÷ √d", "(T, T)", ORANGE_BACKGROUND, ORANGE),
        (450, 130, "소프트맥스", "(T, T), 줄의 합 1", GREEN_BACKGROUND, GREEN),
        (610, 170, "가중치 × 값", "(T, d)", BLUE_BACKGROUND, BLUE),
    ]
    for index, (x, width, title, shape, fill, stroke) in enumerate(stages):
        body.append(rectangle(x, 50, width, 60, fill, stroke))
        body.append(text(x + width / 2, 76, title, INK, 14, weight="bold"))
        body.append(text(x + width / 2, 96, shape, stroke, 12))
        if index > 0:
            body.append(line(x - 26, 80, x - 4, 80, MUTED, 2, arrow=True))
    notes = [(80, "토큰마다 세 벡터"), (225, "모든 쌍의 내적"), (365, "크기를 맞춘다"), (515, "점수 → 비율"), (695, "가중 평균")]
    for x, note in notes:
        body.append(text(x, 134, note, MUTED, 12))
    body.append(text(80, 154, "8장: 벡터", BLUE, 11))
    body.append(text(225, 154, "8장: 내적, 11장: 행렬곱", ORANGE, 11))
    body.append(text(365, 154, "24장: 분산", ORANGE, 11))
    body.append(text(515, 154, "6장: 소프트맥스", GREEN, 11))
    body.append(text(695, 154, "24장: 기댓값", BLUE, 11))
    save(OUTPUT / "steps.svg", 800, 172, body)


def figure_query_key_value():
    """쿼리는 묻고, 키는 손을 들고, 값은 내용을 준다."""
    body = []
    tokens = [("나는", 0.00247), ("배를", 0.00247), ("먹었다", 0.995)]
    body += box(40, 110, 110, 44, "배를", fill=ORANGE_BACKGROUND, stroke=ORANGE)
    body.append(text(95, 180, "쿼리:", ORANGE, 12, weight="bold"))
    body.append(text(95, 198, "\"나를 설명해 줄", ORANGE, 12))
    body.append(text(95, 216, "동사가 있나?\"", ORANGE, 12))
    for index, (word, weight) in enumerate(tokens):
        y = 40 + index * 80
        body += box(330, y, 110, 44, word)
        body.append(text(470, y + 16, "키: 동사인가?", BLUE, 12, anchor="start"))
        body.append(text(470, y + 34, "예" if index == 2 else "아니오", BLUE, 12, anchor="start", weight="bold"))
        width = 1 + 2.5 * weight
        body.append(line(154, 132, 326, y + 22, GREEN if index == 2 else GRID, width, arrow=index == 2))
        body.append(text(240, (132 + y + 22) / 2 - 6, f"{weight:.3f}", GREEN if index == 2 else MUTED, 12, weight="bold" if index == 2 else "normal"))
    body.append(text(650, 196, "값: \"과일 쪽으로\"", GREEN, 13, weight="bold"))
    body.append(line(575, 222, 575, 250, GREEN, 2))
    body.append(line(575, 250, 95, 250, GREEN, 2))
    body.append(line(95, 250, 95, 232, GREEN, 2, arrow=True))
    body.append(text(335, 270, "가중치 0.995만큼 그 값을 받아 온다", GREEN, 12))
    save(OUTPUT / "query_key_value.svg", 760, 286, body)


def figure_mask():
    """언어 모델은 앞의 토큰만 본다."""
    body = [text(190, 26, "가리지 않을 때", INK, 14, weight="bold"), text(570, 26, "미래를 가릴 때", INK, 14, weight="bold")]
    words = ["나는", "어제", "배를", "탔다"]
    for panel, causal in enumerate((False, True)):
        left = 110 + panel * 380
        for index, word in enumerate(words):
            body.append(text(left + index * 44 + 22, 56, word, MUTED, 11))
            body.append(text(left - 10, 84 + index * 44, word, MUTED, 11, anchor="end"))
            for column in range(4):
                visible = not causal or column <= index
                body.append(f"<rect x='{left + column * 44}' y='{62 + index * 44}' width='44' height='44' fill='{BLUE_BACKGROUND if visible else '#f3f4f6'}' stroke='{GRID}' stroke-width='1.5'/>")
                body.append(text(left + column * 44 + 22, 89 + index * 44, "본다" if visible else "✕", BLUE if visible else MUTED, 11))
    body.append(text(380, 268, "줄이 보는 쪽, 칸이 보이는 쪽. 가린 자리는 점수를 −∞로 두어 가중치가 0이 되게 한다", MUTED, 12))
    save(OUTPUT / "mask.svg", 760, 284, body)


if __name__ == "__main__":
    figure_lookup()
    figure_ambiguous()
    figure_steps()
    figure_query_key_value()
    figure_mask()
