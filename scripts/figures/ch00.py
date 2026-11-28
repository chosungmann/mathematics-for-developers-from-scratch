"""0장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch00.py
출력: book/src/images/ch00/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch00"  # noqa: F405


def figure_machine():
    """함수는 숫자를 넣으면 숫자가 나오는 기계다."""
    body = []
    body += circle(70, 70, 26, ORANGE_BACKGROUND, ORANGE, "0, 1")
    body.append(text(70, 125, "입력 두 개", MUTED, 13))
    body.append(line(100, 70, 196, 70, MUTED, 1.5, arrow=True))
    body += box(200, 35, 240, 70, "network(x1, x2)", "곱하고, 더하고, 꺾는다", BLUE_BACKGROUND, BLUE)
    body.append(text(320, 125, "신경망 = 함수", MUTED, 13))
    body.append(line(440, 70, 536, 70, MUTED, 1.5, arrow=True))
    body += circle(566, 70, 26, GREEN_BACKGROUND, GREEN, "1")
    body.append(text(566, 125, "출력 하나", MUTED, 13))
    save(OUTPUT / "machine.svg", 640, 150, body)


def figure_network():
    """이 장에서 해부하는 신경망. 선마다 가중치가 붙어 있다."""
    inputs = [(90, 90, "x1"), (90, 230, "x2")]
    hidden = [(330, 90, "h1"), (330, 230, "h2")]
    output = (570, 160, "y")
    weights = {(0, 0): "1", (0, 1): "1", (1, 0): "1", (1, 1): "1"}
    body = []
    for input_index, (x1, y1, _) in enumerate(inputs):
        for hidden_index, (x2, y2, _) in enumerate(hidden):
            body.append(line(x1 + 28, y1, x2 - 30, y2, MUTED, 1.5, arrow=True))
            # 엇갈리는 선의 숫자가 겹치지 않게 출발점 가까이에 둔다.
            ratio = 0.22
            label_x = x1 + 28 + (x2 - x1 - 58) * ratio
            label_y = y1 + (y2 - y1) * ratio
            offset = -10 if y2 <= y1 else 20
            if y1 == y2:
                offset = -10
            body.append(text(label_x, label_y + offset, "×" + weights[(input_index, hidden_index)], BLUE, 14, weight="bold"))
    for (x1, y1, _), weight in zip(hidden, ["×1", "×(−2)"]):
        body.append(line(x1 + 28, y1, output[0] - 30, output[1], MUTED, 1.5, arrow=True))
        middle_x = (x1 + output[0]) / 2
        middle_y = (y1 + output[1]) / 2
        body.append(text(middle_x, middle_y + (-12 if y1 < output[1] else 24), weight, BLUE, 14, weight="bold"))
    for x, y, name in inputs:
        body += circle(x, y, 26, ORANGE_BACKGROUND, ORANGE, name)
    for (x, y, name), bias in zip(hidden, ["+0", "−1"]):
        body += circle(x, y, 26, BLUE_BACKGROUND, BLUE, name)
        body.append(text(x, y - 38, bias, GREEN, 14, weight="bold"))
        body.append(text(x, y + 48, "음수면 0으로", MUTED, 12))
    body += circle(output[0], output[1], 26, GREEN_BACKGROUND, GREEN, output[2])
    body.append(text(90, 300, "입력", MUTED, 13))
    body.append(text(330, 300, "가운데 층", MUTED, 13))
    body.append(text(570, 300, "출력", MUTED, 13))
    body.append(text(330, 28, "파란 숫자: 곱하는 값(가중치)   초록 숫자: 더하는 값(편향)", MUTED, 12))
    save(OUTPUT / "network.svg", 660, 320, body)


def figure_map():
    """신경망의 어느 부분이 책의 어느 부에 해당하는지 보여 주는 지도."""
    rows = [
        ("max(0, …), 곱하기와 더하기", "1부. 수학의 기초 언어", "기호, 함수, 지수와 로그", ORANGE_BACKGROUND, ORANGE),
        ("입력 여러 개 × 가중치 여러 개", "2부. 선형대수", "벡터, 행렬, 텐서", BLUE_BACKGROUND, BLUE),
        ("오차가 줄어드는 쪽으로 가중치 바꾸기", "3부. 미적분", "기울기, 연쇄 법칙, 경사 하강법", GREEN_BACKGROUND, GREEN),
        ("출력을 확률로 읽고 오차를 정하기", "4부. 확률과 통계", "분포, 최대가능도, 엔트로피", RED_BACKGROUND, RED),
        ("전부 합쳐 진짜 문제 풀기", "5부, 6부. 조립과 실무", "숫자 분류기, 어텐션, 양자화", GRAY_BACKGROUND, MUTED),
    ]
    body = [
        text(150, 30, "신경망에서 본 것", MUTED, 13),
        text(530, 30, "이 책에서 배우는 곳", MUTED, 13),
    ]
    for index, (seen, part, topics, fill, stroke) in enumerate(rows):
        y = 48 + index * 66
        body += box(20, y, 260, 50, seen, None, "#ffffff", MUTED)
        body.append(line(284, y + 25, 366, y + 25, stroke, 1.5, arrow=True))
        body += box(370, y, 320, 50, part, topics, fill, stroke)
    save(OUTPUT / "map.svg", 710, 390, body)


if __name__ == "__main__":
    figure_machine()
    figure_network()
    figure_map()
