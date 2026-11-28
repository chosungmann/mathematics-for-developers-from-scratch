"""13장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch13.py
출력: book/src/images/ch13/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch13"  # noqa: F405


def cells(x, y, rows, columns, fill, stroke, unit=24, values=None):
    parts = []
    for row in range(rows):
        for column in range(columns):
            parts.append(rectangle(x + column * unit, y + row * unit, unit, unit, fill, stroke, 0))
            if values is not None:
                parts.append(text(x + column * unit + unit / 2, y + row * unit + unit / 2 + 5, str(values[row][column]), INK, 12))
    return parts


def stack(x, y, layers, rows, columns, fill, stroke, unit=24, shift=9):
    """표 여러 장을 비스듬히 겹쳐 그린다. 맨 앞 장이 마지막에 그려진다."""
    parts = []
    for layer in range(layers - 1, -1, -1):
        parts += cells(x + layer * shift, y - layer * shift, rows, columns, fill, stroke, unit)
    return parts


def figure_ladder():
    """숫자 하나에서 표의 묶음까지, 축이 하나씩 늘어난다."""
    body = []
    entries = [
        (70, "스칼라", "축 0개", "()"),
        (210, "벡터", "축 1개", "(4,)"),
        (380, "행렬", "축 2개", "(3, 4)"),
        (590, "3차원 텐서", "축 3개", "(2, 3, 4)"),
    ]
    body += cells(58, 96, 1, 1, ORANGE_BACKGROUND, ORANGE)
    body += cells(162, 96, 1, 4, BLUE_BACKGROUND, BLUE)
    body += cells(332, 72, 3, 4, GREEN_BACKGROUND, GREEN)
    body += stack(532, 82, 2, 3, 4, RED_BACKGROUND, RED)
    for x, name, axes, shape in entries:
        body.append(text(x, 40, name, INK, 15, weight="bold"))
        body.append(text(x, 182, axes, MUTED, 13))
        body.append(text(x, 204, shape, INK, 14, monospace=True))
    for x in (122, 276, 446):
        body.append(line(x, 108, x + 22, 108, MUTED, 1.5, arrow=True))
    save(OUTPUT / "ladder.svg", 720, 224, body)


def figure_image_batch():
    """컬러 그림의 묶음은 축이 네 개인 텐서다."""
    body = [text(370, 28, "컬러 그림 여러 장의 모양: (장수, 색, 세로, 가로)", MUTED, 13)]
    colors = [(RED_BACKGROUND, RED), (GREEN_BACKGROUND, GREEN), (BLUE_BACKGROUND, BLUE)]
    for image in range(3):
        left = 60 + image * 190
        for channel in range(2, -1, -1):
            fill, stroke = colors[channel]
            body += cells(left + channel * 12, 110 - channel * 12, 4, 4, fill, stroke, 22)
        body.append(text(left + 56, 224, f"그림 {image + 1}", MUTED, 12))
    body.append(text(626, 120, "…", MUTED, 28))
    body.append(text(116, 62, "빨강, 초록, 파랑 세 장이 겹쳐 그림 한 장", MUTED, 12, anchor="start"))
    body.append(text(370, 262, "(16, 3, 32, 32): 그림 16장, 색 3가지, 세로 32칸, 가로 32칸", INK, 14, monospace=True))
    save(OUTPUT / "image_batch.svg", 740, 282, body)


def figure_axis():
    """축을 따라 더하면 그 축이 사라진다."""
    table = [[1, 2, 3], [4, 5, 6]]
    body = [text(370, 28, "어느 축을 따라 더하느냐에 따라 그 축이 접혀 사라진다", MUTED, 13)]
    body += cells(300, 70, 2, 3, GRAY_BACKGROUND, MUTED, 40, table)
    body.append(text(360, 60, "모양 (2, 3)", MUTED, 12))
    # 0번 축(세로)을 따라 더한다.
    for column in range(3):
        body.append(line(320 + column * 40, 154, 320 + column * 40, 184, BLUE, 1.5, arrow=True))
    body += cells(300, 190, 1, 3, BLUE_BACKGROUND, BLUE, 40, [[5, 7, 9]])
    body.append(text(360, 252, "sum(axis=0): 세로로 접는다 → (3,)", BLUE, 13, weight="bold"))
    # 1번 축(가로)을 따라 더한다.
    for row in range(2):
        body.append(line(424, 90 + row * 40, 474, 90 + row * 40, GREEN, 1.5, arrow=True))
    body += cells(480, 70, 2, 1, GREEN_BACKGROUND, GREEN, 40, [[6], [15]])
    body.append(text(600, 96, "sum(axis=1)", GREEN, 13, weight="bold"))
    body.append(text(600, 116, "가로로 접는다 → (2,)", GREEN, 13, weight="bold"))
    body.append(text(140, 96, "0번 축: 행 방향 ↓", BLUE, 12))
    body.append(text(140, 116, "1번 축: 열 방향 →", GREEN, 12))
    save(OUTPUT / "axis.svg", 740, 272, body)


def figure_broadcasting():
    """모양이 다른 둘을 더할 때, 작은 쪽이 복사된 것처럼 늘어난다."""
    body = [text(370, 28, "(4, 3) + (3,): 한 줄짜리가 네 줄로 늘어난 것처럼 더해진다", MUTED, 13)]
    body += cells(60, 60, 4, 3, GRAY_BACKGROUND, MUTED, 34, [[0, 0, 0]] * 4)
    body.append(text(180, 134, "+", MUTED, 22))
    body += cells(210, 60, 1, 3, GREEN_BACKGROUND, GREEN, 34, [[10, 20, 30]])
    for row in range(1, 4):
        for column in range(3):
            x, y = 210 + column * 34, 60 + row * 34
            body.append(f"<rect x='{x}' y='{y}' width='34' height='34' fill='{GREEN_BACKGROUND}' fill-opacity='0.4' stroke='{GREEN}' stroke-dasharray='4 3'/>")
            body.append(text(x + 17, y + 22, str([10, 20, 30][column]), MUTED, 12))
    body.append(text(336, 134, "=", MUTED, 22))
    body += cells(366, 60, 4, 3, BLUE_BACKGROUND, BLUE, 34, [[10, 20, 30]] * 4)
    body.append(text(111, 220, "(4, 3)", MUTED, 13, monospace=True))
    body.append(text(261, 220, "(3,)", GREEN, 13, monospace=True))
    body.append(text(417, 220, "(4, 3)", BLUE, 13, monospace=True))
    body.append(text(610, 110, "점선: 실제로 복사하지는", MUTED, 12))
    body.append(text(610, 130, "않지만 그렇게 한 것과", MUTED, 12))
    body.append(text(610, 150, "같은 결과가 나온다", MUTED, 12))
    save(OUTPUT / "broadcasting.svg", 740, 240, body)


def figure_alignment():
    """브로드캐스팅 규칙: 모양을 오른쪽으로 맞춰 놓고 축마다 비교한다."""
    rows = [("A", ["16", "3", "32", "32"], ORANGE), ("B", ["", "3", "1", "1"], GREEN), ("결과", ["16", "3", "32", "32"], BLUE)]
    notes = ["B에 없음 → 1로 본다", "같다", "1은 늘어난다", "1은 늘어난다"]
    body = [text(370, 28, "모양을 오른쪽 끝에 맞춰 놓고, 뒤에서부터 축마다 비교한다", MUTED, 13)]
    for row, (name, sizes, color) in enumerate(rows):
        y = 60 + row * 50
        body.append(text(120, y + 26, name, color, 15, anchor="end", weight="bold"))
        for column, size in enumerate(sizes):
            x = 150 + column * 130
            if size:
                body.append(rectangle(x, y, 100, 38, "#ffffff", color, 6))
                body.append(text(x + 50, y + 26, size, INK, 17, monospace=True))
            else:
                body.append(f"<rect x='{x}' y='{y}' width='100' height='38' rx='6' fill='none' stroke='{MUTED}' stroke-dasharray='4 3'/>")
                body.append(text(x + 50, y + 25, "(1)", MUTED, 14, monospace=True))
    for column, note in enumerate(notes):
        body.append(text(200 + column * 130, 230, note, MUTED, 12))
    body.append(text(370, 262, "두 크기가 같거나 한쪽이 1이면 된다. 둘 다 1이 아닌데 다르면 오류", INK, 13))
    save(OUTPUT / "alignment.svg", 740, 282, body)


if __name__ == "__main__":
    figure_ladder()
    figure_image_batch()
    figure_axis()
    figure_broadcasting()
    figure_alignment()
