"""22장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch22.py
출력: book/src/images/ch22/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch22"  # noqa: F405

NODES = {"b": (80, 70), "a": (80, 190), "d": (280, 70), "e": (460, 130), "L": (630, 130)}
EDGES = [("b", "d"), ("a", "d"), ("d", "e"), ("a", "e"), ("e", "L")]
NAMES = {"a": "a", "b": "b", "d": "d = a × b", "e": "e = d + a", "L": "L = e²"}
VALUES = {"a": "2", "b": "3", "d": "6", "e": "8", "L": "64"}
GRADIENTS = {"L": "1", "e": "16", "d": "16", "a": "16 + 48 = 64", "b": "32"}


def edge(start, end, color=MUTED, width=1.5, offset=0):
    (x1, y1), (x2, y2) = NODES[start], NODES[end]
    length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    nx, ny = -uy * offset, ux * offset
    return line(round(x1 + ux * 36 + nx, 1), round(y1 + uy * 36 + ny, 1), round(x2 - ux * 38 + nx, 1), round(y2 - uy * 38 + ny, 1), color, width, arrow=True)


def node(name, value, gradient=None):
    x, y = NODES[name]
    fill, stroke = (ORANGE_BACKGROUND, ORANGE) if name in "ab" else (RED_BACKGROUND, RED) if name == "L" else (BLUE_BACKGROUND, BLUE)
    parts = circle(x, y, 34, fill, stroke)
    parts.append(text(x, y + (6 if gradient is None else -2), value, INK, 17, weight="bold"))
    if gradient is not None and len(gradient) < 5:
        parts.append(text(x, y + 20, f"∇ {gradient}", GREEN, 13, weight="bold"))
    parts.append(text(x, y + 56, NAMES[name], MUTED, 13))
    return parts


def figure_graph_forward():
    """식 L = (a × b + a)²을 작은 연산의 그래프로 풀어 쓰고, 앞으로 값을 채운다."""
    body = [text(350, 28, "식을 한 번에 하나씩 하는 연산으로 쪼갠다. 화살표를 따라 값이 앞으로 흐른다", MUTED, 13)]
    for start, end in EDGES:
        body.append(edge(start, end))
    for name in NODES:
        body += node(name, VALUES[name])
    body.append(text(350, 276, "a는 두 군데에 쓰인다: d를 만들 때 한 번, e를 만들 때 한 번", ORANGE, 13, weight="bold"))
    save(OUTPUT / "graph_forward.svg", 710, 294, body)


def figure_graph_backward():
    """같은 그래프를 거꾸로 따라가며 그래디언트를 채운다."""
    body = [text(350, 28, "끝에서 1로 시작해 화살표를 거꾸로 따라간다. 초록 숫자가 그래디언트", MUTED, 13)]
    for start, end in EDGES:
        body.append(edge(start, end, GRID, 1.5))
        body.append(edge(end, start, GREEN, 2, offset=7))
    for name in NODES:
        body += node(name, VALUES[name], GRADIENTS[name])
    x, y = NODES["a"]
    body.append(text(x, y + 20, "∇ 64", GREEN, 13, weight="bold"))
    notes = [(545, 96, "× 2e = 16"), (370, 70, "× 1"), (300, 196, "× 1 → 16"), (180, 50, "× a → 32"), (150, 138, "× b → 48")]
    for nx, ny, label in notes:
        body.append(text(nx, ny, label, GREEN, 12))
    body.append(text(350, 276, "a에는 두 길로 16과 48이 도착한다. 더해서 64", GREEN, 13, weight="bold"))
    save(OUTPUT / "graph_backward.svg", 710, 294, body)


def figure_local_rules():
    """연산마다 그래디언트를 뒤로 넘기는 규칙."""
    rules = [
        ("더하기", "x + y", "양쪽에 그대로 넘긴다", "g", "g", BLUE_BACKGROUND, BLUE),
        ("곱하기", "x × y", "상대방의 값을 곱해 넘긴다", "g × y", "g × x", GREEN_BACKGROUND, GREEN),
        ("ReLU", "max(0, x)", "양수였으면 통과, 아니면 막는다", "g 또는 0", None, ORANGE_BACKGROUND, ORANGE),
    ]
    body = [text(385, 28, "뒤에서 그래디언트 g가 도착했을 때, 연산마다 앞으로 넘기는 것", MUTED, 13)]
    for index, (name, expression, rule, first, second, fill, stroke) in enumerate(rules):
        left = 40 + index * 250
        body += box(left + 60, 80, 110, 60, name, expression, fill, stroke)
        body.append(line(left + 232, 110, left + 176, 110, GREEN, 2, arrow=True))
        body.append(text(left + 206, 98, "g", GREEN, 14, weight="bold"))
        if second is None:
            body.append(line(left + 56, 110, left + 6, 110, GREEN, 2, arrow=True))
            body.append(text(left + 30, 98, first, GREEN, 12, weight="bold"))
        else:
            body.append(line(left + 56, 96, left + 6, 70, GREEN, 2, arrow=True))
            body.append(line(left + 56, 124, left + 6, 150, GREEN, 2, arrow=True))
            body.append(text(left + 26, 62, first, GREEN, 12, weight="bold"))
            body.append(text(left + 26, 172, second, GREEN, 12, weight="bold"))
        body.append(text(left + 115, 206, rule, INK, 12))
    save(OUTPUT / "local_rules.svg", 790, 226, body)


def figure_forward_and_backward_cost():
    """앞에서부터 미분하면 입력마다 한 번, 뒤에서부터 미분하면 한 번에 전부."""
    body = [text(380, 28, "가중치가 백만 개일 때 그래디언트를 모두 구하려면", MUTED, 13)]
    body += box(40, 60, 320, 110, "가중치를 하나씩 건드려 보기", "가중치마다 신경망을 한 번씩 계산", RED_BACKGROUND, RED)
    body.append(text(200, 200, "백만 번 계산", RED, 18, weight="bold"))
    body += box(410, 60, 320, 110, "역전파", "앞으로 한 번, 뒤로 한 번", GREEN_BACKGROUND, GREEN)
    body.append(text(570, 200, "두 번 계산", GREEN, 18, weight="bold"))
    body.append(text(385, 240, "뒤에서 내려오는 그래디언트를 모든 가중치가 함께 쓰기 때문이다", INK, 13))
    save(OUTPUT / "cost.svg", 770, 258, body)


if __name__ == "__main__":
    figure_graph_forward()
    figure_graph_backward()
    figure_local_rules()
    figure_forward_and_backward_cost()
