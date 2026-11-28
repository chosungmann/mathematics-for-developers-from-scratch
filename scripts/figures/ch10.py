"""10장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch10.py
출력: book/src/images/ch10/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch10"  # noqa: F405

# 변형을 알아보기 쉽게 좌우와 위아래가 다른 글자 F 모양을 쓴다.
LETTER = [(0, 0), (0.6, 0), (0.6, 1), (1.4, 1), (1.4, 1.6), (0.6, 1.6), (0.6, 2.2), (1.8, 2.2), (1.8, 2.8), (0, 2.8)]


def apply(matrix, point):
    (a, b), (c, d) = matrix
    x, y = point
    return (a * x + b * y, c * x + d * y)


def panel(left, top, size, matrix, extent=4, letter=True, basis=True, arrow_width=3):
    """matrix로 변형한 격자, 글자, 기준 화살표를 그린다. 그림 밖으로 나가는 부분은 잘라 낸다."""
    plane = Plane(left, top, size, size, (-extent, extent), (-extent, extent))
    identifier = f"panel-{int(left)}-{int(top)}"
    parts = [
        rectangle(left, top, size, size, "#ffffff", GRID, 4),
        f"<clipPath id='{identifier}'><rect x='{left}' y='{top}' width='{size}' height='{size}'/></clipPath>",
        f"<g clip-path='url(#{identifier})'>",
    ]
    reach = extent * 3
    for index in range(-reach, reach + 1):
        color = MUTED if index == 0 else "#bfdbfe"
        width = 1.5 if index == 0 else 1
        x1, y1 = plane.point(*apply(matrix, (index, -reach)))
        x2, y2 = plane.point(*apply(matrix, (index, reach)))
        parts.append(line(round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2), color, width))
        x1, y1 = plane.point(*apply(matrix, (-reach, index)))
        x2, y2 = plane.point(*apply(matrix, (reach, index)))
        parts.append(line(round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2), color, width))
    if letter:
        points = " ".join("{:.2f},{:.2f}".format(*plane.point(*apply(matrix, corner))) for corner in LETTER)
        parts.append(f"<polygon points='{points}' fill='{ORANGE_BACKGROUND}' stroke='{ORANGE}' stroke-width='1.5' fill-opacity='0.85'/>")
    if basis:
        origin_x, origin_y = plane.point(0, 0)
        for vector, color in (((1, 0), GREEN), ((0, 1), RED)):
            end_x, end_y = plane.point(*apply(matrix, vector))
            if (round(end_x, 2), round(end_y, 2)) != (round(origin_x, 2), round(origin_y, 2)):
                parts.append(line(origin_x, origin_y, round(end_x, 2), round(end_y, 2), color, arrow_width, arrow=True))
    parts.append("</g>")
    return parts


def matrix_label(x, y, matrix, size=13):
    (a, b), (c, d) = matrix
    return [
        text(x, y, f"[ {format_number(a)}  {format_number(b)} ]", INK, size, monospace=True),
        text(x, y + size + 4, f"[ {format_number(c)}  {format_number(d)} ]", INK, size, monospace=True),
    ]


def figure_columns():
    """행렬의 열은 기준 화살표 둘이 옮겨 가는 곳이다."""
    matrix = ((2, -1), (1, 1))
    body = [text(175, 28, "변형 전", MUTED, 13), text(545, 28, "행렬을 곱한 뒤", MUTED, 13)]
    body += panel(40, 44, 270, ((1, 0), (0, 1)))
    body += panel(410, 44, 270, matrix)
    body.append(line(322, 180, 398, 180, MUTED, 1.5, arrow=True))
    body += matrix_label(360, 150, matrix)
    body.append(text(175, 340, "초록 (1, 0), 빨강 (0, 1)", MUTED, 12))
    body.append(text(545, 340, "초록은 첫째 열 (2, 1)로, 빨강은 둘째 열 (−1, 1)로", MUTED, 12))
    save(OUTPUT / "columns.svg", 720, 356, body)


def figure_gallery():
    """자주 만나는 변환 다섯 가지."""
    entries = [
        ("가로로 2배", ((2, 0), (0, 1))),
        ("좌우 뒤집기", ((-1, 0), (0, 1))),
        ("기울이기", ((1, 1), (0, 1))),
        ("직각 회전", ((0, -1), (1, 0))),
        ("찌부러뜨리기", ((1, 1), (1, 1))),
    ]
    body = []
    for index, (name, matrix) in enumerate(entries):
        left = 16 + index * 146
        body.append(text(left + 65, 24, name, INK, 13, weight="bold"))
        body += panel(left, 36, 130, matrix, arrow_width=1.8)
        body += matrix_label(left + 65, 186, matrix, 12)
    save(OUTPUT / "gallery.svg", 746, 216, body)


def figure_layer_steps():
    """0장의 가운데 층이 네 점을 옮기는 세 단계: 곱하기, 더하기, 접기."""
    inputs = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
    weights = ((1, 1), (1, 1))
    bias = (0, -1)
    stages = [("입력", lambda p: p), ("W를 곱한다", lambda p: apply(weights, p))]
    stages.append(("b를 더한다", lambda p: tuple(v + b for v, b in zip(apply(weights, p), bias))))
    stages.append(("음수를 0으로 접는다", lambda p: tuple(max(0, v + b) for v, b in zip(apply(weights, p), bias))))
    body = []
    for index, (name, move) in enumerate(stages):
        left = 24 + index * 182
        plane = Plane(left, 44, 160, 160, (-1.5, 2.8), (-1.5, 2.8))
        body.append(text(left + 80, 28, name, INK, 13, weight="bold"))
        body += plane.axes(x_ticks=(1, 2), y_ticks=(1, 2))
        if index == 3:
            # 직선 h1 - 2 h2 = 0.5: 접은 뒤에는 이 선 하나로 정답이 갈린다.
            x1, y1 = plane.point(0.5 - 2 * 0.6, -0.6)
            x2, y2 = plane.point(0.5 + 2 * 1.1, 1.1)
            body.append(line(x1, y1, x2, y2, MUTED, 1.5, dash="5 4"))
        seen = {}
        for point, answer in inputs:
            moved = move(point)
            count = seen.get(moved, 0)
            seen[moved] = count + 1
            x, y = plane.point(*moved)
            color = BLUE if answer == 1 else RED
            body.append(f"<circle cx='{x + count * 6:.2f}' cy='{y - count * 6:.2f}' r='7' fill='{color}' stroke='#ffffff' stroke-width='2'/>")
        if index < 3:
            body.append(line(left + 164, 124, left + 178, 124, MUTED, 1.5, arrow=True))
    body.append(text(372, 232, "파랑: 정답 1, 빨강: 정답 0. 곱한 뒤로 파란 점 둘은 같은 자리에 겹친다. 접은 뒤에는 점선 하나로 파랑과 빨강이 갈린다", MUTED, 12))
    save(OUTPUT / "layer_steps.svg", 760, 250, body)


if __name__ == "__main__":
    figure_columns()
    figure_gallery()
    figure_layer_steps()
