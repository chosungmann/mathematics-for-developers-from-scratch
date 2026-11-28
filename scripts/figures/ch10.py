"""10장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch10.py
출력: book/src/images/ch10/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch10"  # noqa: F405

def figure_columns():
    """행렬의 열은 기준 화살표 둘이 옮겨 가는 곳이다."""
    matrix = ((2, -1), (1, 1))
    body = [text(175, 28, "변형 전", MUTED, 13), text(545, 28, "행렬을 곱한 뒤", MUTED, 13)]
    body += transformed_panel(40, 44, 270, ((1, 0), (0, 1)))
    body += transformed_panel(410, 44, 270, matrix)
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
        body += transformed_panel(left, 36, 130, matrix, arrow_width=1.8)
        body += matrix_label(left + 65, 186, matrix, 12)
    save(OUTPUT / "gallery.svg", 746, 216, body)


def figure_layer_steps():
    """0장의 가운데 층이 네 점을 옮기는 세 단계: 곱하기, 더하기, 접기."""
    inputs = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
    weights = ((1, 1), (1, 1))
    bias = (0, -1)
    stages = [("입력", lambda p: p), ("W를 곱한다", lambda p: apply_matrix(weights, p))]
    stages.append(("b를 더한다", lambda p: tuple(v + b for v, b in zip(apply_matrix(weights, p), bias))))
    stages.append(("음수를 0으로 접는다", lambda p: tuple(max(0, v + b) for v, b in zip(apply_matrix(weights, p), bias))))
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
