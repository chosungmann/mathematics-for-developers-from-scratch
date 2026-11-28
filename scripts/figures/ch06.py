"""6장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch06.py
출력: book/src/images/ch06/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch06"  # noqa: F405


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def gelu(x):
    return x * 0.5 * (1 + math.erf(x / math.sqrt(2)))


def figure_step_and_sigmoid():
    """계단 함수와, 그 모서리를 깎은 시그모이드."""
    body = []
    for index, (title, function, color, note) in enumerate(
        [
            ("계단 함수", lambda x: 1.0 if x >= 0 else 0.0, MUTED, "거의 모든 곳에서 평평하다. 기울기가 0"),
            ("시그모이드", sigmoid, BLUE, "가운데에서 매끄럽게 올라간다"),
        ]
    ):
        plane = Plane(50 + index * 350, 50, 290, 160, (-6, 6), (-0.2, 1.2))
        body += plane.axes(x_ticks=(-6, -3, 3, 6), y_ticks=(0.5, 1))
        if index == 0:
            x1, y1 = plane.point(-6, 0)
            x2, _ = plane.point(0, 0)
            x3, y3 = plane.point(0, 1)
            x4, _ = plane.point(6, 1)
            body.append(line(x1, y1, x2, y1, color, 2.5))
            body.append(line(x3, y3, x4, y3, color, 2.5))
            body.append(line(x2, y1, x3, y3, color, 1.5, dash="4 4"))
        else:
            body.append(plane.curve(function, color))
            body.append(plane.dot(0, 0.5))
        body.append(text(plane.left + 145, 32, title, INK, 15, weight="bold"))
        body.append(text(plane.left + 145, 240, note, MUTED, 12))
    save(OUTPUT / "step_and_sigmoid.svg", 740, 258, body)


def figure_three_activations():
    """시그모이드, tanh, ReLU를 같은 눈금으로 나란히 놓는다."""
    entries = [
        ("시그모이드", sigmoid, BLUE, "0과 1 사이"),
        ("tanh", math.tanh, GREEN, "−1과 1 사이"),
        ("ReLU", lambda x: max(0.0, x), RED, "0 이상, 위로는 끝없이"),
    ]
    body = []
    for index, (title, function, color, note) in enumerate(entries):
        plane = Plane(40 + index * 236, 50, 200, 200, (-4, 4), (-1.5, 2.5))
        body += plane.axes(x_ticks=(-4, -2, 2, 4), y_ticks=(-1, 1, 2))
        body.append(plane.curve(function, color))
        body.append(text(plane.left + 100, 32, title, color, 15, weight="bold"))
        body.append(text(plane.left + 100, 278, note, MUTED, 12))
    save(OUTPUT / "three_activations.svg", 740, 296, body)


def figure_relu_variants():
    """0 근처를 확대해 ReLU와 그 변형들을 겹쳐 그린다."""
    plane = Plane(60, 30, 420, 280, (-4, 2), (-0.6, 2))
    body = plane.axes(x_ticks=(-4, -3, -2, -1, 1, 2), y_ticks=(-0.5, 0.5, 1, 1.5, 2))
    entries = [
        ("ReLU", lambda x: max(0.0, x), RED, "음수는 전부 0"),
        ("Leaky ReLU", lambda x: x if x > 0 else 0.1 * x, ORANGE, "음수 쪽을 조금 살려 둔다 (그림은 기울기 0.1)"),
        ("GELU", gelu, BLUE, "모서리가 둥글고 살짝 내려갔다 온다"),
        ("SiLU", lambda x: x * sigmoid(x), GREEN, "x에 시그모이드를 곱한 것"),
    ]
    for index, (name, function, color, note) in enumerate(entries):
        body.append(plane.curve(function, color))
        y = 80 + index * 58
        body.append(line(510, y - 5, 540, y - 5, color, 3))
        body.append(text(550, y, name, color, 15, anchor="start", weight="bold"))
        body.append(text(550, y + 20, note, MUTED, 11, anchor="start"))
    save(OUTPUT / "relu_variants.svg", 800, 340, body)


def figure_softmax():
    """소프트맥스의 두 단계: exp로 양수를 만들고, 합으로 나눠 합이 1이 되게 한다."""
    scores = [2.0, 1.0, 0.0]
    exponentials = [math.exp(score) for score in scores]
    total = sum(exponentials)
    probabilities = [value / total for value in exponentials]
    columns = [
        (70, "점수", [f"{value:.1f}" for value in scores], ORANGE_BACKGROUND, ORANGE, "아무 실수나 된다"),
        (300, "exp를 씌운 값", [f"{value:.3f}" for value in exponentials], BLUE_BACKGROUND, BLUE, "모두 양수가 된다"),
        (560, "확률", [f"{value:.3f}" for value in probabilities], GREEN_BACKGROUND, GREEN, "합이 1이 된다"),
    ]
    body = []
    for x, title, values, fill, stroke, note in columns:
        body.append(text(x + 55, 30, title, stroke, 15, weight="bold"))
        for row, value in enumerate(values):
            body.append(rectangle(x, 46 + row * 52, 110, 40, fill, stroke, 6))
            body.append(text(x + 55, 72 + row * 52, value, INK, 17))
        body.append(text(x + 55, 222, note, MUTED, 12))
    body.append(line(184, 118, 294, 118, MUTED, 1.5, arrow=True))
    body.append(text(239, 106, "exp", MUTED, 13))
    body.append(line(414, 118, 554, 118, MUTED, 1.5, arrow=True))
    body.append(text(484, 106, f"÷ {total:.3f}", MUTED, 13))
    body.append(text(484, 138, "(셋의 합)", MUTED, 11))
    for row, probability in enumerate(probabilities):
        body.append(rectangle(684, 54 + row * 52, probability * 60 + 2, 24, GREEN, GREEN, 3))
    save(OUTPUT / "softmax.svg", 760, 240, body)


if __name__ == "__main__":
    figure_step_and_sigmoid()
    figure_three_activations()
    figure_relu_variants()
    figure_softmax()
