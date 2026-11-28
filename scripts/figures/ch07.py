"""7장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch07.py
출력: book/src/images/ch07/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch07"  # noqa: F405


def arrow(plane, x1, y1, x2, y2, color, width=3):
    start_x, start_y = plane.point(x1, y1)
    end_x, end_y = plane.point(x2, y2)
    return line(start_x, start_y, end_x, end_y, color, width, arrow=True)


def label(plane, x, y, content, color, dx=10, dy=-8, anchor="start"):
    screen_x, screen_y = plane.point(x, y)
    return text(screen_x + dx, screen_y + dy, content, color, 14, anchor=anchor, weight="bold")


def figure_two_views():
    """벡터를 보는 두 가지 눈: 숫자 목록과 화살표."""
    body = [text(150, 30, "숫자 목록으로 보기", MUTED, 13), text(520, 30, "화살표로 보기", MUTED, 13)]
    body.append(rectangle(90, 70, 60, 50, ORANGE_BACKGROUND, ORANGE, 6))
    body.append(rectangle(150, 70, 60, 50, ORANGE_BACKGROUND, ORANGE, 6))
    body.append(text(120, 102, "3", INK, 20))
    body.append(text(180, 102, "4", INK, 20))
    body.append(text(120, 142, "x₁", BLUE, 14, weight="bold"))
    body.append(text(180, 142, "x₂", BLUE, 14, weight="bold"))
    body.append(text(150, 190, "np.array([3, 4])", INK, 14, monospace=True))
    body.append(text(150, 224, "원소가 두 개인 배열", MUTED, 12))
    plane = Plane(380, 50, 280, 224, (-1, 5), (-0.8, 5))
    body += plane.axes(x_ticks=range(1, 6), y_ticks=range(1, 6))
    body.append(arrow(plane, 0, 0, 3, 4, BLUE))
    x1, y1 = plane.point(3, 0)
    x2, y2 = plane.point(3, 4)
    x0, y0 = plane.point(0, 0)
    body.append(line(x0, y0, x1, y1, GREEN, 2, dash="5 4"))
    body.append(line(x1, y1, x2, y2, RED, 2, dash="5 4"))
    body.append(text((x0 + x1) / 2, y0 + 34, "오른쪽으로 3", GREEN, 12, weight="bold"))
    body.append(text(x1 + 8, (y1 + y2) / 2, "위로 4", RED, 12, anchor="start", weight="bold"))
    body.append(label(plane, 3, 4, "(3, 4)", BLUE))
    save(OUTPUT / "two_views.svg", 740, 300, body)


def figure_addition():
    """벡터의 덧셈은 화살표를 이어 붙이는 것이고, 숫자로는 자리끼리 더하는 것이다."""
    plane = Plane(60, 30, 360, 300, (-0.5, 4.5), (-0.5, 4.5))
    body = plane.axes(x_ticks=range(1, 5), y_ticks=range(1, 5))
    body.append(arrow(plane, 0, 0, 2, 1, BLUE))
    body.append(arrow(plane, 2, 1, 3, 4, ORANGE))
    body.append(arrow(plane, 0, 0, 3, 4, GREEN))
    x1, y1 = plane.point(0, 0)
    x2, y2 = plane.point(1, 3)
    x3, y3 = plane.point(3, 4)
    body.append(line(x1, y1, x2, y2, ORANGE, 1.5, dash="5 4"))
    body.append(line(x2, y2, x3, y3, BLUE, 1.5, dash="5 4"))
    body.append(label(plane, 1, 0.5, "u = (2, 1)", BLUE, dy=18))
    body.append(label(plane, 2.5, 2.5, "v = (1, 3)", ORANGE))
    body.append(label(plane, 1.5, 2, "u + v", GREEN, dx=-12, anchor="end"))
    body.append(text(590, 90, "화살표로는", MUTED, 13))
    body.append(text(590, 114, "u의 끝에 v를 이어 붙인다", INK, 14))
    body.append(text(590, 170, "숫자로는", MUTED, 13))
    body.append(text(590, 198, "(2, 1) + (1, 3)", INK, 16))
    body.append(text(590, 226, "= (2 + 1, 1 + 3)", INK, 16))
    body.append(text(590, 254, "= (3, 4)", GREEN, 18, weight="bold"))
    body.append(text(590, 300, "점선: v를 먼저 가도 같은 곳에 도착한다", MUTED, 12))
    save(OUTPUT / "addition.svg", 760, 360, body)


def figure_scaling():
    """스칼라배는 방향을 지킨 채 길이만 바꾼다. 음수를 곱하면 뒤집힌다."""
    plane = Plane(60, 30, 400, 280, (-3, 5), (-1.6, 3))
    body = plane.axes(x_ticks=range(-2, 6), y_ticks=range(-1, 4))
    body.append(arrow(plane, 0, 0, 4, 2, "#93c5fd", 7))
    body.append(arrow(plane, 0, 0, 2, 1, BLUE, 3))
    body.append(arrow(plane, 0, 0, -2, -1, RED, 3))
    body.append(label(plane, 2, 1, "v = (2, 1)", BLUE, dx=-4, dy=-12, anchor="end"))
    body.append(label(plane, 4, 2, "2v = (4, 2)", "#3b82f6", dx=-8, dy=-12, anchor="end"))
    body.append(label(plane, -2, -1, "−1v = (−2, −1)", RED, dx=6, dy=20))
    body.append(text(610, 110, "숫자 하나를 곱하면", MUTED, 13))
    body.append(text(610, 138, "모든 원소에 곱해진다", INK, 14))
    body.append(text(610, 190, "2배: 같은 방향, 길이 두 배", "#3b82f6", 13, weight="bold"))
    body.append(text(610, 218, "−1배: 길이는 같고 반대 방향", RED, 13, weight="bold"))
    save(OUTPUT / "scaling.svg", 760, 340, body)


def figure_norm():
    """벡터의 길이는 피타고라스의 정리로 구한다."""
    plane = Plane(60, 30, 330, 264, (-0.5, 4.5), (-0.5, 4.5 * 0.8 + 0.5))
    body = plane.axes(x_ticks=range(1, 5), y_ticks=range(1, 5))
    x0, y0 = plane.point(0, 0)
    x1, y1 = plane.point(3, 0)
    x2, y2 = plane.point(3, 4)
    body.append(f"<polygon points='{x0},{y0} {x1},{y1} {x2},{y2}' fill='{GRAY_BACKGROUND}'/>")
    body.append(line(x0, y0, x1, y1, GREEN, 3))
    body.append(line(x1, y1, x2, y2, RED, 3))
    body.append(arrow(plane, 0, 0, 3, 4, BLUE))
    body.append(text((x0 + x1) / 2, y0 + 34, "3", GREEN, 16, weight="bold"))
    body.append(text(x1 + 12, (y1 + y2) / 2 + 5, "4", RED, 16, anchor="start", weight="bold"))
    body.append(text((x0 + x2) / 2 - 14, (y0 + y2) / 2 - 6, "?", BLUE, 18, anchor="end", weight="bold"))
    body.append(text(570, 90, "빗변² = 가로² + 세로²", MUTED, 13))
    body.append(text(570, 130, "‖x‖² = 3² + 4² = 25", INK, 16))
    body.append(text(570, 166, "‖x‖ = √25 = 5", BLUE, 18, weight="bold"))
    body.append(text(570, 220, "원소를 제곱해서 다 더하고", MUTED, 13))
    body.append(text(570, 242, "제곱근을 씌운다", MUTED, 13))
    save(OUTPUT / "norm.svg", 760, 330, body)


def figure_image_to_vector():
    """작은 그림을 한 줄로 펴면 벡터가 된다."""
    image = [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
    body = [text(110, 30, "3×3 그림", MUTED, 13), text(480, 30, "한 줄로 펴면 9차원 벡터", MUTED, 13)]
    for row in range(3):
        for column in range(3):
            lit = image[row][column] == 1
            body.append(rectangle(50 + column * 40, 50 + row * 40, 40, 40, INK if lit else "#ffffff", MUTED, 0))
            body.append(text(70 + column * 40, 76 + row * 40, str(image[row][column]), "#ffffff" if lit else MUTED, 14))
    body.append(line(190, 110, 256, 110, MUTED, 1.5, arrow=True))
    flat = [value for row in image for value in row]
    colors = [ORANGE, GREEN, BLUE]
    for index, value in enumerate(flat):
        x = 270 + index * 46
        lit = value == 1
        body.append(rectangle(x, 90, 46, 40, INK if lit else "#ffffff", MUTED, 0))
        body.append(text(x + 23, 116, str(value), "#ffffff" if lit else MUTED, 14))
        body.append(line(x + 2, 138, x + 44, 138, colors[index // 3], 3))
    for group, name in enumerate(["첫째 줄", "둘째 줄", "셋째 줄"]):
        body.append(text(270 + group * 138 + 69, 160, name, colors[group], 12, weight="bold"))
    body.append(text(480, 200, "손글씨 숫자 그림은 28×28이라 784차원 벡터가 된다", INK, 13))
    save(OUTPUT / "image_to_vector.svg", 740, 220, body)


if __name__ == "__main__":
    figure_two_views()
    figure_addition()
    figure_scaling()
    figure_norm()
    figure_image_to_vector()
