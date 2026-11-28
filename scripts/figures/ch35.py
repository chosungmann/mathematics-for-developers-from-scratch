"""35장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch35.py
출력: book/src/images/ch35/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch35"  # noqa: F405


def grid(left, top, rows, columns, size, fill="#ffffff", stroke=GRID, values=None, color=INK):
    parts = []
    for row in range(rows):
        for column in range(columns):
            x, y = left + column * size, top + row * size
            parts.append(f"<rect x='{x}' y='{y}' width='{size}' height='{size}' fill='{fill}' stroke='{stroke}' stroke-width='1.2'/>")
            if values is not None:
                parts.append(text(x + size / 2, y + size / 2 + 4, str(values[row][column]), color, 11))
    return parts


def figure_outer():
    """구구단 표는 세로 벡터 하나와 가로 벡터 하나의 곱이다."""
    numbers = list(range(1, 6))
    body = [text(380, 26, "구구단 표(5단까지)는 숫자 10개로 만들어진다", INK, 14, weight="bold")]
    body += grid(60, 70, 5, 1, 30, BLUE_BACKGROUND, BLUE, [[number] for number in numbers], BLUE)
    body.append(text(118, 150, "×", INK, 20))
    body += grid(150, 130, 1, 5, 30, ORANGE_BACKGROUND, ORANGE, [numbers], ORANGE)
    body.append(text(330, 150, "=", INK, 20))
    body += grid(370, 70, 5, 5, 30, "#ffffff", GRID, [[a * b for b in numbers] for a in numbers])
    body.append(f"<rect x='370' y='130' width='150' height='30' fill='none' stroke='{GREEN}' stroke-width='2.5'/>")
    body.append(text(535, 150, "셋째 줄 = 3 × (1, 2, 3, 4, 5)", GREEN, 12, anchor="start", weight="bold"))
    body.append(text(75, 244, "세로 (5, 1)", BLUE, 12))
    body.append(text(225, 184, "가로 (1, 5)", ORANGE, 12))
    body.append(text(445, 244, "표 (5, 5): 25칸", MUTED, 12))
    body.append(text(380, 276, "모든 줄이 한 줄의 몇 배다. 줄들이 가리키는 방향이 하나뿐이다: 랭크 1", MUTED, 13))
    save(OUTPUT / "outer.svg", 760, 292, body)


def figure_collapse():
    """랭크가 모자란 행렬은 평면을 직선으로 접는다."""
    body = [text(380, 24, "행렬이 평면을 어디로 보내는가", INK, 14, weight="bold")]
    cases = [("랭크 2: 평면이 평면으로", [[1.2, 0.4], [0.3, 1.0]]), ("랭크 1: 평면이 직선 하나로", [[1.0, 2.0], [0.5, 1.0]])]
    for index, (title, matrix) in enumerate(cases):
        body += transformed_panel(80 + index * 360, 50, 240, matrix, extent=3, letter=False)
        body.append(text(200 + index * 360, 314, title, INK, 13, weight="bold"))
    body.append(text(380, 340, "열 벡터 둘이 같은 방향이면 그 방향의 직선 밖으로는 나갈 수 없다", MUTED, 12))
    save(OUTPUT / "collapse.svg", 760, 356, body)


def figure_factor():
    """큰 행렬 하나를 길쭉한 행렬 둘의 곱으로."""
    body = [text(380, 26, "랭크 r인 행렬은 좁은 목을 지나는 곱으로 쓸 수 있다", INK, 14, weight="bold")]
    body.append(rectangle(60, 60, 200, 160, GRAY_BACKGROUND, MUTED, 4))
    body.append(text(160, 136, "W", INK, 26, weight="bold"))
    body.append(text(160, 164, "(m, n)", MUTED, 13))
    body.append(text(160, 246, "숫자 m × n개", MUTED, 13))
    body.append(text(300, 146, "=", INK, 26))
    body.append(rectangle(340, 60, 44, 160, BLUE_BACKGROUND, BLUE, 4))
    body.append(text(362, 136, "B", BLUE, 22, weight="bold"))
    body.append(text(362, 246, "(m, r)", BLUE, 13))
    body.append(text(408, 146, "×", INK, 22))
    body.append(rectangle(432, 118, 200, 44, ORANGE_BACKGROUND, ORANGE, 4))
    body.append(text(532, 146, "A", ORANGE, 22, weight="bold"))
    body.append(text(532, 188, "(r, n)", ORANGE, 13))
    body.append(text(532, 246, "숫자 r × (m + n)개", INK, 13, weight="bold"))
    body.append(text(380, 284, "m = n = 1000, r = 10이면 백만 개가 이만 개로 준다", MUTED, 13))
    save(OUTPUT / "factor.svg", 760, 300, body)


def figure_pieces():
    """특잇값 분해: 중요한 순서로 늘어선 랭크 1 조각들의 합."""
    body = [text(400, 26, "어떤 행렬이든 랭크 1 조각들의 합으로 쪼갤 수 있다. 조각은 중요한 순서로 나온다", INK, 14, weight="bold")]
    body.append(rectangle(30, 60, 110, 110, GRAY_BACKGROUND, MUTED, 4))
    body.append(text(85, 122, "M", INK, 24, weight="bold"))
    body.append(text(160, 122, "=", INK, 22))
    strengths = [("σ₁", 1.0, "가장 큰 조각"), ("σ₂", 0.6, ""), ("σ₃", 0.3, ""), ("⋯", 0.12, "점점 작아진다")]
    for index, (name, weight, caption) in enumerate(strengths):
        x = 190 + index * 150
        shade = 0.25 + 0.75 * weight
        body.append(f"<rect x='{x}' y='60' width='110' height='110' rx='4' fill='{BLUE}' fill-opacity='{0.6 * shade:.2f}' stroke='{BLUE}' stroke-width='1.5'/>")
        body.append(text(x + 55, 110, name if index < 3 else "⋯", "#ffffff" if weight > 0.5 else INK, 20, weight="bold"))
        if index < 3:
            body.append(text(x + 55, 136, "× 세로 × 가로", "#ffffff" if weight > 0.5 else INK, 11))
            body.append(text(x + 128, 122, "+", INK, 20))
        if caption:
            body.append(text(x + 55, 192, caption, MUTED, 12))
    body.append(text(400, 228, "σ는 특잇값: 그 조각이 얼마나 큰가. 앞의 k개만 남기면 가장 좋은 랭크 k 근사가 된다", MUTED, 13))
    save(OUTPUT / "pieces.svg", 800, 244, body)


def figure_lora():
    """LoRA: 큰 행렬은 얼리고, 옆에 붙인 좁은 길만 학습한다."""
    body = [text(380, 26, "LoRA: 원래 가중치는 그대로 두고 변화만 낮은 랭크로 배운다", INK, 14, weight="bold")]
    body.append(text(60, 150, "x", INK, 20, weight="bold"))
    body.append(line(76, 144, 150, 96, MUTED, 2, arrow=True))
    body.append(line(76, 144, 150, 196, MUTED, 2, arrow=True))
    body.append(rectangle(156, 60, 220, 70, GRAY_BACKGROUND, MUTED, 6))
    body.append(text(266, 92, "W₀: 이미 학습된 가중치", INK, 14, weight="bold"))
    body.append(text(266, 114, "(d, d). 얼려 둔다", MUTED, 12))
    body.append(rectangle(156, 170, 90, 54, ORANGE_BACKGROUND, ORANGE, 6))
    body.append(text(201, 194, "A", ORANGE, 16, weight="bold"))
    body.append(text(201, 212, "(r, d)", ORANGE, 11))
    body.append(line(250, 197, 282, 197, ORANGE, 2, arrow=True))
    body.append(rectangle(286, 170, 90, 54, BLUE_BACKGROUND, BLUE, 6))
    body.append(text(331, 194, "B", BLUE, 16, weight="bold"))
    body.append(text(331, 212, "(d, r)", BLUE, 11))
    body.append(line(380, 96, 456, 138, MUTED, 2, arrow=True))
    body.append(line(380, 196, 456, 152, MUTED, 2, arrow=True))
    body += circle(474, 145, 16, GREEN_BACKGROUND, GREEN, "+", 18)
    body.append(line(492, 145, 540, 145, MUTED, 2, arrow=True))
    body.append(text(552, 151, "W₀x + BAx", INK, 16, anchor="start", weight="bold"))
    body.append(text(266, 248, "학습하는 것은 A와 B뿐: 숫자 2 × d × r개", ORANGE, 13, weight="bold"))
    body.append(text(380, 276, "d = 768, r = 8이면 589,824개 대신 12,288개 (2.1%)", MUTED, 13))
    save(OUTPUT / "lora.svg", 760, 292, body)


if __name__ == "__main__":
    figure_outer()
    figure_collapse()
    figure_factor()
    figure_pieces()
    figure_lora()
