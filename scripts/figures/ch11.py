"""11장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch11.py
출력: book/src/images/ch11/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch11"  # noqa: F405

SHEAR = ((1, 1), (0, 1))
TURN = ((0, -1), (1, 0))
IDENTITY = ((1, 0), (0, 1))


def multiply(first, second):
    return tuple(
        tuple(sum(first[i][k] * second[k][j] for k in range(2)) for j in range(2)) for i in range(2)
    )


def grid(x, y, values, highlight_row=None, highlight_column=None, size=46, result=False):
    parts = []
    for row, line_values in enumerate(values):
        for column, value in enumerate(line_values):
            fill, stroke = GRAY_BACKGROUND, MUTED
            if highlight_row == row and highlight_column is None:
                fill, stroke = BLUE_BACKGROUND, BLUE
            if highlight_column == column and highlight_row is None:
                fill, stroke = GREEN_BACKGROUND, GREEN
            if result and (row, column) == (highlight_row, highlight_column):
                fill, stroke = ORANGE_BACKGROUND, ORANGE
            parts.append(rectangle(x + column * size, y + row * size, size - 6, size - 6, fill, stroke, 5))
            parts.append(text(x + column * size + (size - 6) / 2, y + row * size + (size - 6) / 2 + 6, format_number(value), INK, 17))
    width, height = len(values[0]) * size, len(values) * size
    parts.append(polyline([(x - 4, y - 6), (x - 12, y - 6), (x - 12, y + height), (x - 4, y + height)], INK, 2))
    parts.append(polyline([(x + width - 10, y - 6), (x + width - 2, y - 6), (x + width - 2, y + height), (x + width - 10, y + height)], INK, 2))
    return parts


def figure_entry():
    """곱의 원소 하나는 앞 행렬의 행과 뒤 행렬의 열의 내적이다."""
    product = multiply(SHEAR, TURN)
    body = [text(370, 28, "곱의 1행 2열 = 앞 행렬의 1행과 뒤 행렬의 2열의 내적", MUTED, 13)]
    body += grid(90, 70, SHEAR, highlight_row=0)
    body += grid(260, 70, TURN, highlight_column=1)
    body.append(text(396, 122, "=", MUTED, 26))
    body += grid(440, 70, product, highlight_row=0, highlight_column=1, result=True)
    body.append(text(133, 186, "앞 행렬", MUTED, 13))
    body.append(text(303, 186, "뒤 행렬", MUTED, 13))
    body.append(text(483, 186, "곱", MUTED, 13))
    body.append(text(370, 226, "1 × (−1) + 1 × 0 = −1", ORANGE, 17, weight="bold"))
    save(OUTPUT / "entry.svg", 740, 248, body)


def figure_shapes():
    """모양의 규칙: 안쪽 숫자가 같아야 하고 바깥 숫자가 결과의 모양이다."""
    body = [text(370, 28, "안쪽 두 숫자가 같아야 곱할 수 있고, 바깥 두 숫자가 결과의 모양이 된다", MUTED, 13)]
    def block(x, y, width, height, label, fill, stroke):
        return [rectangle(x, y, width, height, fill, stroke, 6), text(x + width / 2, y + height / 2 + 6, label, INK, 16, weight="bold")]

    body += block(90, 78, 90, 60, "2 × 3", BLUE_BACKGROUND, BLUE)
    body += block(230, 63, 120, 90, "3 × 4", GREEN_BACKGROUND, GREEN)
    body.append(text(205, 114, "@", MUTED, 18))
    body.append(text(385, 114, "=", MUTED, 24))
    body += block(420, 78, 120, 60, "2 × 4", ORANGE_BACKGROUND, ORANGE)
    body.append(polyline([(160, 150), (160, 176), (262, 176), (262, 160)], RED, 2))
    body.append(text(211, 196, "안쪽: 3과 3이 같다", RED, 13, weight="bold"))
    body.append(polyline([(112, 70), (112, 46), (330, 46), (330, 56)], ORANGE, 2))
    body.append(text(600, 100, "행의 수는 앞에서,", MUTED, 12))
    body.append(text(600, 120, "열의 수는 뒤에서 온다", MUTED, 12))
    save(OUTPUT / "shapes.svg", 740, 212, body)


def figure_order():
    """같은 두 변형도 순서가 다르면 결과가 다르다."""
    body = []
    rows = [("돌린 다음 기울이기", TURN, multiply(SHEAR, TURN)), ("기울인 다음 돌리기", SHEAR, multiply(TURN, SHEAR))]
    for row, (name, after_first, after_both) in enumerate(rows):
        top = 44 + row * 190
        body.append(text(370, top - 16, name, INK, 14, weight="bold"))
        for column, matrix in enumerate((IDENTITY, after_first, after_both)):
            left = 90 + column * 200
            body += transformed_panel(left, top, 150, matrix, arrow_width=2)
            if column < 2:
                body.append(line(left + 156, top + 75, left + 194, top + 75, MUTED, 1.5, arrow=True))
        body += matrix_label(690, top + 66, after_both, 12)
    save(OUTPUT / "order.svg", 760, 420, body)


def figure_transpose():
    """전치는 행과 열을 맞바꾼다."""
    table = ((1, 2, 3), (4, 5, 6))
    flipped = tuple(zip(*table))
    body = [text(370, 28, "전치: 행이 열이 되고 열이 행이 된다", MUTED, 13)]
    colors = [(BLUE_BACKGROUND, BLUE), (GREEN_BACKGROUND, GREEN)]
    size = 46
    for row in range(2):
        for column in range(3):
            fill, stroke = colors[row]
            body.append(rectangle(140 + column * size, 70 + row * size, size - 6, size - 6, fill, stroke, 5))
            body.append(text(140 + column * size + 20, 70 + row * size + 26, str(table[row][column]), INK, 17))
    for row in range(3):
        for column in range(2):
            fill, stroke = colors[column]
            body.append(rectangle(460 + column * size, 50 + row * size, size - 6, size - 6, fill, stroke, 5))
            body.append(text(460 + column * size + 20, 50 + row * size + 26, str(flipped[row][column]), INK, 17))
    body.append(line(300, 112, 430, 112, MUTED, 1.5, arrow=True))
    body.append(text(365, 100, "전치", MUTED, 13))
    body.append(text(206, 190, "2 × 3", MUTED, 13))
    body.append(text(503, 212, "3 × 2", MUTED, 13))
    body.append(text(640, 106, "파란 행이", BLUE, 12, weight="bold"))
    body.append(text(640, 126, "파란 열이 됐다", BLUE, 12, weight="bold"))
    save(OUTPUT / "transpose.svg", 740, 232, body)


if __name__ == "__main__":
    figure_entry()
    figure_shapes()
    figure_order()
    figure_transpose()
