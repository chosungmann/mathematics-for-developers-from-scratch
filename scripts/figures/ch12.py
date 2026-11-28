"""12장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch12.py
출력: book/src/images/ch12/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch12"  # noqa: F405


def figure_neuron():
    """칸 하나: 가중치와 내적하고, 편향을 더하고, 활성화 함수를 씌운다."""
    body = []
    names, weights = ["x₁", "x₂", "x₃"], ["w₁", "w₂", "w₃"]
    for index in range(3):
        y = 60 + index * 70
        body += circle(60, y, 22, ORANGE_BACKGROUND, ORANGE, names[index])
        body.append(line(84, y, 248, 130 + (y - 130) * 0.25, MUTED, 1.5, arrow=True))
        body.append(text(160, y + (130 - y) * 0.4 - 8, weights[index], BLUE, 14, weight="bold"))
    body += box(252, 100, 140, 60, "w · x + b", "닮은 정도를 잰다", BLUE_BACKGROUND, BLUE)
    body.append(text(322, 204, "편향 b", GREEN, 13, weight="bold"))
    body.append(line(322, 188, 322, 164, GREEN, 1.5, arrow=True))
    body.append(line(392, 130, 438, 130, MUTED, 1.5, arrow=True))
    body.append(text(415, 120, "z", MUTED, 13))
    body += box(442, 100, 130, 60, "활성화 함수", "꺾거나 누른다", GREEN_BACKGROUND, GREEN)
    body.append(line(572, 130, 618, 130, MUTED, 1.5, arrow=True))
    body += circle(644, 130, 22, GRAY_BACKGROUND, MUTED, "a")
    for x, label in ((60, "입력"), (322, "곱해서 더하기"), (507, "직선이 아니게"), (644, "출력")):
        body.append(text(x, 250, label, MUTED, 13))
    save(OUTPUT / "neuron.svg", 700, 270, body)


def figure_boundary():
    """칸 하나는 평면을 직선으로 둘로 가른다. 가중치 벡터는 그 직선에 수직이다."""
    plane = Plane(60, 30, 380, 304, (-1, 6), (-1, 4.6))
    body = []
    corners = [plane.point(-1, 2.5), plane.point(6, -1), plane.point(6, 4.6), plane.point(-1, 4.6)]
    body.append("<polygon points='" + " ".join(f"{x:.1f},{y:.1f}" for x, y in corners) + f"' fill='{BLUE_BACKGROUND}' fill-opacity='0.7'/>")
    corners = [plane.point(-1, 2.5), plane.point(6, -1), plane.point(-1, -1)]
    body.append("<polygon points='" + " ".join(f"{x:.1f},{y:.1f}" for x, y in corners) + f"' fill='{RED_BACKGROUND}' fill-opacity='0.7'/>")
    body += plane.axes(x_ticks=range(0, 7), y_ticks=range(1, 5), x_label="x₁", y_label="x₂")
    body.append(plane.curve(lambda x: (4 - x) / 2, INK))
    start_x, start_y = plane.point(3, 0.5)
    end_x, end_y = plane.point(4, 2.5)
    body.append(line(start_x, start_y, end_x, end_y, GREEN, 3, arrow=True))
    body.append(text(end_x + 10, end_y + 4, "w = (1, 2)", GREEN, 14, anchor="start", weight="bold"))
    for point, color, name in (((2, 2), BLUE, "(2, 2): +2"), ((1, 1), RED, "(1, 1): −1"), ((4, 0), INK, "(4, 0): 0")):
        body.append(plane.dot(*point, color))
        x, y = plane.point(*point)
        body.append(text(x + 10, y - 8, name, color, 12, anchor="start", weight="bold"))
    body.append(text(590, 80, "x₁ + 2x₂ − 4 = 0", INK, 17, weight="bold"))
    body.append(text(590, 104, "이 직선이 경계", MUTED, 13))
    body.append(text(590, 160, "파란 쪽: 점수가 양수", BLUE, 13, weight="bold"))
    body.append(text(590, 184, "빨간 쪽: 점수가 음수", RED, 13, weight="bold"))
    body.append(text(590, 240, "초록 화살표 w는", GREEN, 13, weight="bold"))
    body.append(text(590, 262, "경계에 수직이고", MUTED, 13))
    body.append(text(590, 284, "양수 쪽을 가리킨다", MUTED, 13))
    save(OUTPUT / "boundary.svg", 740, 360, body)


def shape_block(x, y, rows, columns, label, fill, stroke, unit=22):
    width, height = columns * unit, rows * unit
    parts = [rectangle(x, y, width, height, fill, stroke, 4)]
    for row in range(1, rows):
        parts.append(line(x, y + row * unit, x + width, y + row * unit, stroke, 0.6))
    for column in range(1, columns):
        parts.append(line(x + column * unit, y, x + column * unit, y + height, stroke, 0.6))
    parts.append(text(x + width / 2, y + height + 20, label, stroke, 13, weight="bold"))
    return parts


def figure_batch():
    """입력 여러 개를 행으로 쌓아 한 번에 계산한다."""
    body = [text(370, 28, "행 하나가 데이터 하나. 네 개를 한 번에 계산한다", MUTED, 13)]
    body += shape_block(60, 70, 4, 2, "X  (4, 2)", ORANGE_BACKGROUND, ORANGE)
    body.append(text(132, 120, "@", MUTED, 18))
    body += shape_block(160, 92, 2, 3, "W.T  (2, 3)", BLUE_BACKGROUND, BLUE)
    body.append(text(252, 120, "+", MUTED, 20))
    body += shape_block(280, 103, 1, 3, "b  (3,)", GREEN_BACKGROUND, GREEN)
    body.append(text(376, 120, "=", MUTED, 22))
    body += shape_block(410, 70, 4, 3, "Z  (4, 3)", GRAY_BACKGROUND, MUTED)
    body.append(polyline([(96, 64), (96, 48), (170, 48), (170, 86)], RED, 1.5))
    body.append(text(133, 42, "2와 2가 같다", RED, 12, weight="bold"))
    body.append(text(600, 96, "데이터 4개가", MUTED, 13))
    body.append(text(600, 116, "칸 3개짜리 층을 지나", MUTED, 13))
    body.append(text(600, 136, "4 × 3 표가 된다", MUTED, 13))
    body.append(text(600, 176, "b는 모든 행에 더해진다", GREEN, 12, weight="bold"))
    save(OUTPUT / "batch.svg", 740, 200, body)


def figure_shapes_through_network():
    """층을 지날 때마다 열의 수가 바뀌고 행의 수(데이터의 수)는 그대로다."""
    stages = [("입력", "(32, 784)", ORANGE_BACKGROUND, ORANGE), ("층 1", "(32, 128)", BLUE_BACKGROUND, BLUE), ("층 2", "(32, 64)", BLUE_BACKGROUND, BLUE), ("층 3", "(32, 10)", GREEN_BACKGROUND, GREEN)]
    weights = ["W₁ (128, 784)", "W₂ (64, 128)", "W₃ (10, 64)"]
    body = [text(370, 28, "그림 32장이 세 층을 지나는 동안의 모양", MUTED, 13)]
    for index, (name, shape, fill, stroke) in enumerate(stages):
        x = 30 + index * 180
        body += box(x, 70, 130, 60, name, shape, fill, stroke)
        if index < 3:
            body.append(line(x + 134, 100, x + 176, 100, MUTED, 1.5, arrow=True))
            body.append(text(x + 155, 156, weights[index], MUTED, 11))
    body.append(text(370, 196, "행의 수 32(데이터의 수)는 끝까지 그대로이고, 열의 수만 784 → 128 → 64 → 10으로 바뀐다", INK, 13))
    save(OUTPUT / "shapes_through_network.svg", 740, 216, body)


if __name__ == "__main__":
    figure_neuron()
    figure_boundary()
    figure_batch()
    figure_shapes_through_network()
