"""21장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch21.py
출력: book/src/images/ch21/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch21"  # noqa: F405


def grid(x, y, values, size=40, fill=GRAY_BACKGROUND, stroke=MUTED, highlight=None, highlight_fill=ORANGE_BACKGROUND, highlight_stroke=ORANGE, font=14):
    parts = []
    for row, line_values in enumerate(values):
        for column, value in enumerate(line_values):
            marked = highlight is not None and highlight(row, column)
            parts.append(rectangle(x + column * size, y + row * size, size - 4, size - 4, highlight_fill if marked else fill, highlight_stroke if marked else stroke, 4))
            parts.append(text(x + column * size + (size - 4) / 2, y + row * size + (size - 4) / 2 + 5, value, INK, font))
    return parts


def figure_jacobian_table():
    """야코비안: 행은 출력, 열은 입력. 칸 하나가 '이 입력이 이 출력을 얼마나 움직이나'."""
    body = [text(370, 28, "입력 하나를 조금 건드렸을 때 출력 하나가 변하는 비율을 모은 표", MUTED, 13)]
    names = [["∂y₁/∂x₁", "∂y₁/∂x₂", "∂y₁/∂x₃"], ["∂y₂/∂x₁", "∂y₂/∂x₂", "∂y₂/∂x₃"]]
    body += grid(230, 80, names, size=100, highlight=lambda r, c: c == 1, font=15)
    for column, name in enumerate(["x₁", "x₂", "x₃"]):
        body.append(text(278 + column * 100, 66, f"입력 {name}", BLUE, 13, weight="bold"))
    for row, name in enumerate(["y₁", "y₂"]):
        body.append(text(214, 132 + row * 100, f"출력 {name}", GREEN, 13, anchor="end", weight="bold"))
    body.append(text(378, 302, "주황 열: 입력 x₂를 건드리면 출력들이 각각 얼마나 변하는가", ORANGE, 13, weight="bold"))
    body.append(text(378, 326, "출력이 2개, 입력이 3개이면 표는 2 × 3", MUTED, 12))
    save(OUTPUT / "jacobian_table.svg", 740, 344, body)


def figure_patterns():
    """야코비안의 세 가지 흔한 모양."""
    entries = [
        ("선형 층 y = Wx", [["1", "2", "0"], ["0", "1", "3"]], lambda r, c: True, "표가 곧 W. 모든 입력이 모든 출력에 닿는다"),
        ("원소별 함수 (ReLU 등)", [["1", "0", "0"], ["0", "0", "0"], ["0", "0", "1"]], lambda r, c: r == c, "대각선뿐. 입력 j는 출력 j에만 닿는다"),
        ("소프트맥스", [["0.17", "−0.03", "−0.14"], ["−0.03", "0.04", "−0.01"], ["−0.14", "−0.01", "0.15"]], lambda r, c: True, "꽉 찬 표. 한 점수가 모든 확률을 바꾼다"),
    ]
    body = []
    for index, (name, values, marked, note) in enumerate(entries):
        left = 60 + index * 250
        body.append(text(left + 78, 32, name, INK, 14, weight="bold"))
        top = 70 if len(values) == 2 else 50
        body += grid(left, top, values, size=54, highlight=marked, font=12)
        body.append(text(left + 78, 240, note, MUTED, 11))
    save(OUTPUT / "patterns.svg", 780, 258, body)


def shape_box(x, y, width, height, label, fill, stroke):
    return [rectangle(x, y, width, height, fill, stroke, 5), text(x + width / 2, y + height / 2 + 5, label, INK, 13, weight="bold")]


def figure_shapes():
    """모양을 맞추면 식이 정해진다."""
    body = [text(380, 28, "재료의 모양과 답의 모양을 알면, 곱하는 방법은 하나뿐이다", MUTED, 13)]
    body.append(text(120, 70, "가진 재료", INK, 13, weight="bold"))
    body += shape_box(40, 86, 44, 66, "δ (2)", RED_BACKGROUND, RED)
    body += shape_box(100, 86, 44, 96, "x (3)", ORANGE_BACKGROUND, ORANGE)
    body += shape_box(160, 86, 96, 66, "W (2 × 3)", BLUE_BACKGROUND, BLUE)
    rows = [
        ("dL/db는 b와 같은 모양 (2)", "δ 그대로", "δ", 86),
        ("dL/dx는 x와 같은 모양 (3)", "(3 × 2)(2) → (3)", "Wᵀ δ", 150),
        ("dL/dW는 W와 같은 모양 (2 × 3)", "(2 × 1)(1 × 3) → (2 × 3)", "δ xᵀ", 214),
    ]
    for need, how, answer, y in rows:
        body.append(text(330, y + 18, need, INK, 13, anchor="start"))
        body.append(text(330, y + 38, how, MUTED, 12, anchor="start"))
        body.append(line(580, y + 22, 636, y + 22, MUTED, 1.5, arrow=True))
        body.append(text(690, y + 28, answer, GREEN, 18, weight="bold"))
    save(OUTPUT / "shapes.svg", 760, 270, body)


def figure_layer_flow():
    """한 층을 지나는 두 방향: 앞으로는 값이, 뒤로는 그래디언트가 흐른다."""
    body = [text(380, 28, "앞으로 갈 때 받은 입력 x를 기억해 뒀다가, 뒤로 올 때 쓴다", MUTED, 13)]
    body += box(280, 90, 200, 80, "층  z = W x + b", "W와 b를 갖고 있다", BLUE_BACKGROUND, BLUE)
    body.append(line(100, 112, 276, 112, INK, 2, arrow=True))
    body.append(text(188, 102, "x", INK, 15, weight="bold"))
    body.append(line(480, 112, 656, 112, INK, 2, arrow=True))
    body.append(text(568, 102, "z", INK, 15, weight="bold"))
    body.append(line(656, 150, 484, 150, GREEN, 2, arrow=True))
    body.append(text(568, 172, "δ = dL/dz", GREEN, 14, weight="bold"))
    body.append(line(276, 150, 104, 150, GREEN, 2, arrow=True))
    body.append(text(188, 172, "dL/dx = Wᵀ δ", GREEN, 14, weight="bold"))
    body.append(line(340, 174, 340, 218, GREEN, 2, arrow=True))
    body.append(text(340, 240, "dL/dW = δ xᵀ", GREEN, 14, weight="bold"))
    body.append(line(420, 174, 420, 218, GREEN, 2, arrow=True))
    body.append(text(420, 262, "dL/db = δ", GREEN, 14, weight="bold"))
    body.append(text(100, 80, "앞으로 →", INK, 12, anchor="start"))
    body.append(text(656, 196, "← 뒤로", GREEN, 12, anchor="end"))
    body.append(text(380, 296, "아래로 나온 둘은 이 층의 가중치를 고치는 데 쓰고, 왼쪽으로 나온 것은 앞 층에 넘겨준다", MUTED, 12))
    save(OUTPUT / "layer_flow.svg", 760, 312, body)


def figure_fan_out():
    """입력 하나는 모든 출력에 닿고, 가중치 하나는 출력 하나에만 닿는다."""
    body = []
    for index, (title, note) in enumerate((("입력 x₂는 모든 z에 닿는다", "길이 여러 갈래이니 더한다: Σ δᵢ wᵢ₂"), ("가중치 w₁₂는 z₁에만 닿는다", "길이 하나: δ₁ × x₂"))):
        left = 60 + index * 380
        body.append(text(left + 140, 30, title, INK, 13, weight="bold"))
        inputs = [(left + 20, 70 + row * 56, f"x{'₁₂₃'[row]}") for row in range(3)]
        outputs = [(left + 260, 98 + row * 56, f"z{'₁₂'[row]}") for row in range(2)]
        for input_index, (ix, iy, _) in enumerate(inputs):
            for output_index, (ox, oy, _) in enumerate(outputs):
                if index == 0:
                    strong = input_index == 1
                else:
                    strong = input_index == 1 and output_index == 0
                body.append(line(ix + 22, iy, ox - 24, oy, ORANGE if strong else GRID, 2.5 if strong else 1.2, arrow=strong))
        for input_index, (ix, iy, name) in enumerate(inputs):
            marked = input_index == 1 and index == 0
            body += circle(ix, iy, 20, ORANGE_BACKGROUND if marked else GRAY_BACKGROUND, ORANGE if marked else MUTED, name)
        for ox, oy, name in outputs:
            body += circle(ox, oy, 20, BLUE_BACKGROUND, BLUE, name)
        body.append(text(left + 140, 250, note, MUTED, 12))
    save(OUTPUT / "fan_out.svg", 780, 268, body)


if __name__ == "__main__":
    figure_jacobian_table()
    figure_patterns()
    figure_shapes()
    figure_layer_flow()
    figure_fan_out()
