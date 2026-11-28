"""28장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch28.py
출력: book/src/images/ch28/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch28"  # noqa: F405

# 직접 그린 숫자 3. 값은 0(흰색)부터 16(검정)까지.
DIGIT = [
    [0, 0, 6, 14, 16, 10, 0, 0],
    [0, 4, 14, 6, 6, 16, 2, 0],
    [0, 0, 0, 0, 6, 16, 2, 0],
    [0, 0, 2, 12, 16, 8, 0, 0],
    [0, 0, 0, 4, 10, 16, 4, 0],
    [0, 0, 0, 0, 0, 14, 8, 0],
    [0, 4, 10, 6, 8, 16, 4, 0],
    [0, 0, 8, 14, 14, 6, 0, 0],
]


def gray(value):
    shade = round(255 - value / 16 * 225)
    return f"rgb({shade},{shade},{shade})"


def pixel_grid(left, top, size, numbers=False):
    parts = []
    for row, values in enumerate(DIGIT):
        for column, value in enumerate(values):
            x, y = left + column * size, top + row * size
            parts.append(f"<rect x='{x}' y='{y}' width='{size}' height='{size}' fill='{gray(value)}' stroke='{GRID}' stroke-width='1'/>")
            if numbers:
                parts.append(text(x + size / 2, y + size / 2 + 4, str(value), "#ffffff" if value > 8 else MUTED, 11))
    parts.append(f"<rect x='{left}' y='{top}' width='{size * 8}' height='{size * 8}' fill='none' stroke='{INK}' stroke-width='1.5'/>")
    return parts


def figure_flatten():
    """8×8 이미지를 줄 단위로 이어 붙여 길이 64인 벡터로 만든다."""
    body = [text(150, 26, "이미지: 8 × 8", INK, 14, weight="bold")]
    body += pixel_grid(50, 44, 25, numbers=True)
    highlight = 44 + 3 * 25
    body.append(f"<rect x='50' y='{highlight}' width='200' height='25' fill='none' stroke='{ORANGE}' stroke-width='3'/>")
    body.append(line(270, 144, 330, 144, MUTED, 2, arrow=True))
    body.append(text(300, 130, "펼친다", MUTED, 12))
    body.append(text(560, 26, "벡터: 길이 64", INK, 14, weight="bold"))
    for row in range(4):
        values = DIGIT[row * 2] + DIGIT[row * 2 + 1]
        for column, value in enumerate(values):
            x, y = 352 + column * 26, 60 + row * 50
            source_row = row * 2 + column // 8
            body.append(f"<rect x='{x}' y='{y}' width='26' height='26' fill='{gray(value)}' stroke='{ORANGE if source_row == 3 else GRID}' stroke-width='{2 if source_row == 3 else 1}'/>")
        body.append(text(352, 104 + row * 50, f"{row * 16}번부터", MUTED, 11, anchor="start"))
    body.append(text(560, 270, "윗줄부터 차례로 이어 붙인다. 넷째 줄(주황)은 24번부터 31번 칸이 된다", MUTED, 12))
    save(OUTPUT / "flatten.svg", 790, 288, body)


def stage(x, y, width, title, shape, fill, stroke):
    parts = [rectangle(x, y, width, 64, fill, stroke)]
    parts.append(text(x + width / 2, y + 28, title, INK, 14, weight="bold"))
    parts.append(text(x + width / 2, y + 48, shape, stroke, 12, monospace=True))
    return parts


def figure_pipeline():
    """입력에서 손실까지: 순전파의 여섯 단계와 모양."""
    body = [text(400, 26, "순전파: 이미지 N장이 왼쪽에서 오른쪽으로 흐른다", INK, 14, weight="bold")]
    stages = [
        (20, 96, "입력 X", "(N, 64)", GRAY_BACKGROUND, MUTED),
        (140, 110, "첫째 층", "(N, 32)", BLUE_BACKGROUND, BLUE),
        (274, 90, "ReLU", "(N, 32)", GREEN_BACKGROUND, GREEN),
        (388, 110, "둘째 층", "(N, 10)", BLUE_BACKGROUND, BLUE),
        (522, 110, "소프트맥스", "(N, 10)", GREEN_BACKGROUND, GREEN),
        (656, 124, "교차 엔트로피", "숫자 하나", RED_BACKGROUND, RED),
    ]
    for index, (x, width, title, shape, fill, stroke) in enumerate(stages):
        body += stage(x, 56, width, title, shape, fill, stroke)
        if index > 0:
            body.append(line(x - 22, 88, x - 4, 88, MUTED, 2, arrow=True))
    notes = [
        (68, "픽셀을 0~1로"), (195, "X Wᵀ + b"), (319, "max(0, ·)"), (443, "H Wᵀ + b"), (577, "점수 → 확률"), (718, "−log p_정답의 평균"),
    ]
    for x, note in notes:
        body.append(text(x, 142, note, MUTED, 12))
    body.append(text(195, 164, "가중치 32 × 64", BLUE, 11))
    body.append(text(443, 164, "가중치 10 × 32", BLUE, 11))
    body.append(text(718, 164, "정답 Y와 견준다", RED, 11))
    save(OUTPUT / "pipeline.svg", 800, 184, body)


def figure_backward():
    """역전파: 손실에서 출발해 그래디언트가 오른쪽에서 왼쪽으로 흐른다."""
    body = [text(400, 26, "역전파: 그래디언트가 오른쪽에서 왼쪽으로 흐른다", INK, 14, weight="bold")]
    stages = [
        (30, 150, "첫째 층", "(N, 32)", BLUE_BACKGROUND, BLUE),
        (220, 110, "ReLU", "(N, 32)", GREEN_BACKGROUND, GREEN),
        (370, 150, "둘째 층", "(N, 10)", BLUE_BACKGROUND, BLUE),
        (560, 210, "소프트맥스 + 교차 엔트로피", "(N, 10)", RED_BACKGROUND, RED),
    ]
    for index, (x, width, title, shape, fill, stroke) in enumerate(stages):
        body += stage(x, 60, width, title, shape, fill, stroke)
        if index > 0:
            body.append(line(x - 6, 92, x - 34, 92, ORANGE, 2.5, arrow=True))
    steps = [
        (665, "① 출발", "(P − Y) / N"),
        (445, "② 둘째 층을 거꾸로", "가중치: Gᵀ H   편향: G의 열 합"),
        (275, "③ ReLU를 거꾸로", "꺼진 칸은 0으로"),
        (105, "④ 첫째 층을 거꾸로", "가중치: Gᵀ X   편향: G의 열 합"),
    ]
    for x, title, formula in steps:
        body.append(text(x, 152, title, ORANGE, 13, weight="bold"))
        body.append(text(x, 174, formula, INK, 12))
    body.append(text(445, 196, "앞으로 넘길 것: G W", MUTED, 12))
    body.append(text(400, 228, "G는 그 단계에 들어온 그래디언트. 층마다 21장의 세 식을 그대로 쓴다", MUTED, 12))
    save(OUTPUT / "backward.svg", 800, 244, body)


def figure_loop():
    """학습의 한 걸음: 다섯 단계를 되풀이한다."""
    body = []
    names = [("배치 뽑기", "32장"), ("순전파", "확률을 구한다"), ("손실", "얼마나 틀렸나"), ("역전파", "그래디언트"), ("갱신", "w ← w − η × 기울기")]
    for index, (title, caption) in enumerate(names):
        x = 20 + index * 152
        body += box(x, 40, 130, 60, title, caption, BLUE_BACKGROUND if index % 2 == 0 else ORANGE_BACKGROUND, BLUE if index % 2 == 0 else ORANGE)
        if index > 0:
            body.append(line(x - 20, 70, x - 4, 70, MUTED, 2, arrow=True))
    body.append(f"<path d='M 693 104 L 693 136 L 85 136 L 85 108' fill='none' stroke='{MUTED}' stroke-width='2' marker-end='url(#arrow-{MUTED[1:]})'/>")
    body.append(text(389, 158, "1,500장을 32장씩 나누면 47걸음. 이것이 한 바퀴(epoch). 서른 바퀴를 돈다", MUTED, 13))
    save(OUTPUT / "loop.svg", 780, 174, body)


if __name__ == "__main__":
    figure_flatten()
    figure_pipeline()
    figure_backward()
    figure_loop()
