"""33장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch33.py
출력: book/src/images/ch33/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch33"  # noqa: F405


def figure_waves():
    """칸마다 다른 빠르기로 물결친다. 한 위치의 값들을 세로로 읽으면 그 위치의 벡터다."""
    body = [text(380, 24, "위치 인코딩: 칸마다 다른 빠르기의 물결", INK, 14, weight="bold")]
    colors = [BLUE, ORANGE, GREEN, RED]
    for row, pair in enumerate(range(4)):
        top = 44 + row * 62
        plane = Plane(110, top, 520, 46, (0, 40), (-1.1, 1.1))
        x1, y = plane.point(0, 0)
        x2, _ = plane.point(40, 0)
        body.append(line(x1, y, x2, y, GRID, 1))
        wave = lambda position, pair=pair: math.sin(position / 10000 ** (2 * pair / 16))
        body.append(plane.curve(wave, colors[row], samples=300, width=2))
        body.append(text(100, y + 4, f"칸 {2 * pair}", colors[row], 13, anchor="end", weight="bold"))
        body.append(plane.dot(12, wave(12), colors[row], 5))
        body.append(text(650, y + 4, f"{wave(12):.3f}".replace("-", "−"), colors[row], 13, anchor="start", weight="bold"))
    px, _ = Plane(110, 44, 520, 46, (0, 40), (-1.1, 1.1)).point(12, 0)
    body.append(line(px, 40, px, 284, INK, 1.5, dash="5 4"))
    body.append(text(px, 302, "위치 12", INK, 12, weight="bold"))
    body.append(text(110, 302, "위치 0", MUTED, 11))
    body.append(text(630, 302, "위치 40", MUTED, 11))
    body.append(text(672, 36, "위치 12의 벡터", INK, 12))
    body.append(text(380, 328, "빠른 물결은 가까운 위치를 구분하고, 느린 물결은 먼 위치를 구분한다. 시계의 초침과 시침처럼", MUTED, 12))
    save(OUTPUT / "waves.svg", 760, 344, body)


def figure_add_position():
    """임베딩에 위치 인코딩을 더해 블록에 넣는다."""
    body = []
    words = ["나는", "배를", "탔다"]
    for index, word in enumerate(words):
        x = 60 + index * 220
        body += box(x, 30, 160, 40, f"'{word}'의 임베딩", fill=BLUE_BACKGROUND, stroke=BLUE)
        body.append(text(x + 80, 96, "+", INK, 22, weight="bold"))
        body += box(x, 110, 160, 40, f"위치 {index}의 인코딩", fill=ORANGE_BACKGROUND, stroke=ORANGE)
        body.append(line(x + 80, 154, x + 80, 184, MUTED, 1.5, arrow=True))
        body += box(x, 188, 160, 40, "블록에 들어갈 벡터", fill=GREEN_BACKGROUND, stroke=GREEN)
    body.append(text(380, 256, "무엇인지(임베딩)와 어디인지(위치)가 한 벡터에 담긴다. 셋 모두 같은 차원이라 더할 수 있다", MUTED, 12))
    save(OUTPUT / "add_position.svg", 760, 272, body)


def figure_residual():
    """잔차 연결: 입력을 건너뛰어 그대로 더한다."""
    body = [text(170, 22, "잔차 연결 없음", INK, 14, weight="bold"), text(560, 22, "잔차 연결 있음", INK, 14, weight="bold")]
    for index, skip in enumerate((False, True)):
        left = 40 + index * 360
        body.append(text(left, 106, "x", INK, 18, weight="bold"))
        body.append(line(left + 14, 100, left + 76, 100, MUTED, 2, arrow=True))
        body += box(left + 80, 76, 100, 48, "층 f")
        if skip:
            body.append(line(left + 184, 100, left + 216, 100, MUTED, 2, arrow=True))
            body += circle(left + 234, 100, 14, GREEN_BACKGROUND, GREEN, "+", 18)
            body.append(f"<path d='M {left + 40} 100 L {left + 40} 54 L {left + 234} 54 L {left + 234} 82' fill='none' stroke='{GREEN}' stroke-width='2.5' marker-end='url(#arrow-{GREEN[1:]})'/>")
            body.append(text(left + 137, 46, "그대로 건너뛰는 길", GREEN, 12, weight="bold"))
            body.append(line(left + 250, 100, left + 286, 100, MUTED, 2, arrow=True))
            body.append(text(left + 294, 106, "x + f(x)", INK, 16, anchor="start", weight="bold"))
        else:
            body.append(line(left + 184, 100, left + 240, 100, MUTED, 2, arrow=True))
            body.append(text(left + 248, 106, "f(x)", INK, 16, anchor="start", weight="bold"))
    body.append(text(170, 160, "기울기: f의 기울기", MUTED, 13))
    body.append(text(170, 182, "스무 층이면 스무 번 곱한다", MUTED, 12))
    body.append(text(170, 204, "작으면 사라진다", RED, 12, weight="bold"))
    body.append(text(560, 160, "기울기: 1 + f의 기울기", MUTED, 13))
    body.append(text(560, 182, "f의 기울기가 0이어도 1은 남는다", MUTED, 12))
    body.append(text(560, 204, "그래디언트가 끝까지 닿는다", GREEN, 12, weight="bold"))
    save(OUTPUT / "residual.svg", 780, 222, body)


def figure_multi_head():
    """벡터의 칸을 헤드 수만큼 나눠 따로 어텐션을 하고 다시 이어 붙인다."""
    body = [text(380, 26, "멀티 헤드: 16칸을 4칸씩 네 묶음으로", INK, 14, weight="bold")]
    colors = [(BLUE, BLUE_BACKGROUND), (ORANGE, ORANGE_BACKGROUND), (GREEN, GREEN_BACKGROUND), (RED, RED_BACKGROUND)]
    for head, (stroke, fill) in enumerate(colors):
        for cell in range(4):
            x = 140 + (head * 4 + cell) * 30
            body.append(f"<rect x='{x}' y='44' width='30' height='26' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>")
            body.append(f"<rect x='{x}' y='196' width='30' height='26' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>")
        center = 140 + head * 120 + 60
        body.append(line(center, 74, center, 100, stroke, 1.5, arrow=True))
        body += box(center - 52, 104, 104, 54, f"헤드 {head + 1}", "어텐션 (T, 4)", fill, stroke)
        body.append(line(center, 162, center, 192, stroke, 1.5, arrow=True))
    body.append(text(126, 62, "쿼리·키·값", MUTED, 12, anchor="end"))
    body.append(text(126, 214, "이어 붙임", MUTED, 12, anchor="end"))
    body.append(text(640, 62, "(T, 16)", MUTED, 12, anchor="start"))
    body.append(text(640, 214, "(T, 16)", MUTED, 12, anchor="start"))
    body.append(text(380, 252, "헤드마다 다른 관계를 본다. 계산량은 헤드 하나로 16칸을 다 쓸 때와 비슷하다", MUTED, 12))
    save(OUTPUT / "multi_head.svg", 760, 268, body)


def figure_block():
    """트랜스포머 블록 하나의 흐름과 모양."""
    body = [text(400, 24, "트랜스포머 블록 하나: (T, d)가 들어가서 (T, d)가 나온다", INK, 14, weight="bold")]
    stages = [(30, 110, "입력", "(T, d)", GRAY_BACKGROUND, MUTED), (190, 130, "멀티 헤드 어텐션", "(T, d)", BLUE_BACKGROUND, BLUE), (370, 90, "더하고 정규화", "(T, d)", GREEN_BACKGROUND, GREEN), (510, 120, "피드포워드", "(T, 4d) → (T, d)", ORANGE_BACKGROUND, ORANGE), (680, 90, "더하고 정규화", "(T, d)", GREEN_BACKGROUND, GREEN)]
    for index, (x, width, title, shape, fill, stroke) in enumerate(stages):
        body.append(rectangle(x, 80, width, 60, fill, stroke))
        body.append(text(x + width / 2, 106, title, INK, 13, weight="bold"))
        body.append(text(x + width / 2, 126, shape, stroke, 11))
        if index > 0:
            previous = stages[index - 1]
            body.append(line(previous[0] + previous[1] + 4, 110, x - 4, 110, MUTED, 2, arrow=True))
    body.append(f"<path d='M 160 110 L 160 52 L 415 52 L 415 76' fill='none' stroke='{GREEN}' stroke-width='2.5' marker-end='url(#arrow-{GREEN[1:]})'/>")
    body.append(f"<path d='M 480 110 L 480 52 L 725 52 L 725 76' fill='none' stroke='{GREEN}' stroke-width='2.5' marker-end='url(#arrow-{GREEN[1:]})'/>")
    body.append(text(288, 46, "잔차 연결", GREEN, 12, weight="bold"))
    body.append(text(602, 46, "잔차 연결", GREEN, 12, weight="bold"))
    body.append(text(255, 164, "토큰끼리 정보를 나눈다", BLUE, 12))
    body.append(text(255, 182, "32장", MUTED, 11))
    body.append(text(570, 164, "토큰마다 따로 생각한다", ORANGE, 12))
    body.append(text(570, 182, "28장의 층 두 개", MUTED, 11))
    body.append(text(415, 164, "29장", MUTED, 11))
    body.append(text(725, 164, "29장", MUTED, 11))
    save(OUTPUT / "block.svg", 800, 198, body)


def figure_whole():
    """토큰 번호에서 다음 토큰의 확률까지."""
    body = []
    stages = [("토큰 번호", "(T,)", GRAY_BACKGROUND, MUTED), ("임베딩 + 위치", "(T, d)", BLUE_BACKGROUND, BLUE), ("블록 × N", "(T, d)", GREEN_BACKGROUND, GREEN), ("단어마다의 점수", "(T, 단어 수)", ORANGE_BACKGROUND, ORANGE), ("소프트맥스", "다음 토큰의 확률", RED_BACKGROUND, RED)]
    for index, (title, shape, fill, stroke) in enumerate(stages):
        x = 20 + index * 152
        body.append(rectangle(x, 40, 132, 60, fill, stroke))
        body.append(text(x + 66, 66, title, INK, 13, weight="bold"))
        body.append(text(x + 66, 86, shape, stroke, 11))
        if index > 0:
            body.append(line(x - 18, 70, x - 4, 70, MUTED, 2, arrow=True))
    body.append(text(238, 124, "32장, 이 장", MUTED, 11))
    body.append(text(390, 124, "이 장", MUTED, 11))
    body.append(text(618, 124, "34장", MUTED, 11))
    save(OUTPUT / "whole.svg", 790, 140, body)


if __name__ == "__main__":
    figure_waves()
    figure_add_position()
    figure_residual()
    figure_multi_head()
    figure_block()
    figure_whole()
