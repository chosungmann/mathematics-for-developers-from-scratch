"""9장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch09.py
출력: book/src/images/ch09/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch09"  # noqa: F405

MATRIX = [[2, 1], [0, 3], [1, -1]]
VECTOR = [1, 2]
ROW_COLORS = [(BLUE, BLUE_BACKGROUND), (GREEN, GREEN_BACKGROUND), (RED, RED_BACKGROUND)]


def cell(x, y, value, fill, stroke, size=44):
    return [rectangle(x, y, size, size, fill, stroke, 5), text(x + size / 2, y + size / 2 + 6, format_number(value), INK, 18)]


def brackets(x, y, width, height):
    """행렬을 감싸는 대괄호."""
    return [
        polyline([(x + 8, y), (x, y), (x, y + height), (x + 8, y + height)], INK, 2),
        polyline([(x + width - 8, y), (x + width, y), (x + width, y + height), (x + width - 8, y + height)], INK, 2),
    ]


def figure_anatomy():
    """행렬의 행, 열, 원소, 모양."""
    body = [text(370, 28, "3행 2열 행렬. 모양은 행을 먼저 적어 3 × 2", MUTED, 13)]
    left, top, size = 250, 60, 52
    for row in range(3):
        for column in range(2):
            highlighted = (row, column) == (1, 1)
            body += cell(left + column * size, top + row * size, MATRIX[row][column], ORANGE_BACKGROUND if highlighted else GRAY_BACKGROUND, ORANGE if highlighted else MUTED, size - 6)
    body += brackets(left - 12, top - 8, 2 * size + 18, 3 * size + 10)
    for row in range(3):
        body.append(text(left - 30, top + row * size + 29, f"{row + 1}행", BLUE, 13, anchor="end", weight="bold"))
    for column in range(2):
        body.append(text(left + column * size + 23, top - 18, f"{column + 1}열", GREEN, 13, weight="bold"))
    body.append(line(left + 2 * size + 30, top + size + 23, left + size + 52, top + size + 23, ORANGE, 1.5, arrow=True))
    body.append(text(left + 2 * size + 38, top + size + 20, "w₂₂ = 3", ORANGE, 15, anchor="start", weight="bold"))
    body.append(text(left + 2 * size + 38, top + size + 42, "2행 2열. 코드로는 W[1, 1]", MUTED, 12, anchor="start"))
    body.append(text(120, top + size + 20, "행: 가로줄", BLUE, 13, weight="bold"))
    body.append(text(120, top + size + 42, "열: 세로줄", GREEN, 13, weight="bold"))
    save(OUTPUT / "anatomy.svg", 740, 240, body)


def figure_matrix_vector():
    """행렬과 벡터의 곱: 행마다 벡터와 내적한다."""
    body = [text(370, 28, "행 하나와 벡터의 내적이 결과의 원소 하나가 된다", MUTED, 13)]
    left, top, size = 60, 60, 52
    for row in range(3):
        stroke, fill = ROW_COLORS[row]
        for column in range(2):
            body += cell(left + column * size, top + row * size, MATRIX[row][column], fill, stroke, size - 6)
    body += brackets(left - 12, top - 8, 2 * size + 18, 3 * size + 10)
    vector_left = left + 2 * size + 50
    for index in range(2):
        body += cell(vector_left, top + 26 + index * size, VECTOR[index], ORANGE_BACKGROUND, ORANGE, size - 6)
    body += brackets(vector_left - 12, top + 18, size + 18, 2 * size + 10)
    body.append(text(vector_left + size + 36, top + 3 * size / 2 + 6, "=", MUTED, 26))
    result_left = vector_left + size + 76
    for row in range(3):
        stroke, fill = ROW_COLORS[row]
        value = sum(a * b for a, b in zip(MATRIX[row], VECTOR))
        body += cell(result_left, top + row * size, value, fill, stroke, size - 6)
        a, b = MATRIX[row]
        body.append(
            text(
                result_left + size + 30,
                top + row * size + 29,
                f"{format_number(a)} × 1 + {format_number(b) if b >= 0 else '(' + format_number(b) + ')'} × 2 = {format_number(value)}",
                stroke,
                14,
                anchor="start",
                weight="bold",
            )
        )
    body += brackets(result_left - 12, top - 8, size + 18, 3 * size + 10)
    body.append(text(left + size, top + 3 * size + 34, "W (3 × 2)", MUTED, 13))
    body.append(text(vector_left + 23, top + 3 * size + 34, "x (2)", MUTED, 13))
    body.append(text(result_left + 23, top + 3 * size + 34, "W x (3)", MUTED, 13))
    save(OUTPUT / "matrix_vector.svg", 740, 264, body)


def figure_column_view():
    """같은 곱을 열의 눈으로 보면 열들을 섞는 것이다."""
    body = [text(370, 28, "같은 곱을 다르게 보기: 벡터의 원소가 각 열에 곱해져 더해진다", MUTED, 13)]
    top, size = 60, 48
    def column(x, values, fill, stroke):
        parts = []
        for index, value in enumerate(values):
            parts += cell(x, top + index * size, value, fill, stroke, size - 6)
        parts += brackets(x - 10, top - 6, size + 14, 3 * size + 6)
        return parts

    body.append(text(96, top + 78, "1 ×", ORANGE, 22, weight="bold"))
    body += column(140, [2, 0, 1], BLUE_BACKGROUND, BLUE)
    body.append(text(228, top + 78, "+", MUTED, 24))
    body.append(text(276, top + 78, "2 ×", ORANGE, 22, weight="bold"))
    body += column(320, [1, 3, -1], GREEN_BACKGROUND, GREEN)
    body.append(text(408, top + 78, "=", MUTED, 24))
    body += column(450, [4, 6, -1], GRAY_BACKGROUND, MUTED)
    body.append(text(161, top + 3 * size + 26, "첫째 열", BLUE, 13, weight="bold"))
    body.append(text(341, top + 3 * size + 26, "둘째 열", GREEN, 13, weight="bold"))
    body.append(text(471, top + 3 * size + 26, "W x", MUTED, 13, weight="bold"))
    body.append(text(620, top + 62, "주황색 숫자가", MUTED, 13))
    body.append(text(620, top + 84, "벡터 x = (1, 2)", ORANGE, 14, weight="bold"))
    save(OUTPUT / "column_view.svg", 740, 250, body)


def figure_layer():
    """신경망의 한 층에서 행렬의 한 행은 칸 하나로 들어가는 화살표들이다."""
    body = [text(190, 28, "0장의 신경망", MUTED, 13), text(560, 28, "가운데 층의 가중치 행렬", MUTED, 13)]
    inputs = [(70, 90, "x1"), (70, 200, "x2")]
    hidden = [(300, 90, "h1", BLUE, BLUE_BACKGROUND), (300, 200, "h2", GREEN, GREEN_BACKGROUND)]
    for hx, hy, _, color, _ in hidden:
        for ix, iy, _ in inputs:
            body.append(line(ix + 26, iy, hx - 28, hy, color, 2, arrow=True))
    for ix, iy, name in inputs:
        body += circle(ix, iy, 24, ORANGE_BACKGROUND, ORANGE, name)
    for hx, hy, name, color, fill in hidden:
        body += circle(hx, hy, 24, fill, color, name)
    left, top, size = 500, 80, 56
    rows = [([1, 1], BLUE, BLUE_BACKGROUND, "h1로 들어가는 화살표"), ([1, 1], GREEN, GREEN_BACKGROUND, "h2로 들어가는 화살표")]
    for row, (values, color, fill, note) in enumerate(rows):
        for column, value in enumerate(values):
            body += cell(left + column * size, top + row * size, value, fill, color, size - 8)
        body.append(text(left + 2 * size + 18, top + row * size + 30, note, color, 12, anchor="start", weight="bold"))
    body += brackets(left - 12, top - 8, 2 * size + 16, 2 * size + 8)
    body.append(text(left + 24, top - 20, "x1에서", ORANGE, 12))
    body.append(text(left + size + 24, top - 20, "x2에서", ORANGE, 12))
    body.append(text(left + size, top + 2 * size + 30, "행 = 받는 칸, 열 = 보내는 칸", MUTED, 13))
    save(OUTPUT / "layer.svg", 780, 260, body)


if __name__ == "__main__":
    figure_anatomy()
    figure_matrix_vector()
    figure_column_view()
    figure_layer()
