"""26장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch26.py
출력: book/src/images/ch26/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch26"  # noqa: F405


def bell(mean, deviation):
    return lambda x: math.exp(-((x - mean) ** 2) / (2 * deviation**2)) / (deviation * math.sqrt(2 * math.pi))


def coin(chance):
    return chance**7 * (1 - chance) ** 3


def figure_two_directions():
    """같은 식을 두 방향으로 읽는다: 확률과 가능도."""
    body = [text(380, 30, "p⁷ × (1 − p)³", INK, 26, weight="bold")]
    body.append(text(380, 56, "앞면이 나올 확률이 p인 동전에서 앞면 7번, 뒷면 3번이 나올 확률", MUTED, 13))
    for left, title, color, fill, known, question, note in (
        (40, "확률로 읽기", BLUE, BLUE_BACKGROUND, "동전(p)을 알고 있다", "이런 데이터가 나올 확률은?", "p는 고정, 데이터가 변수"),
        (410, "가능도로 읽기", ORANGE, ORANGE_BACKGROUND, "데이터(앞 7, 뒤 3)를 이미 봤다", "어떤 p가 이 데이터를 잘 설명하나?", "데이터는 고정, p가 변수"),
    ):
        body.append(rectangle(left, 84, 310, 120, fill, color))
        body.append(text(left + 155, 114, title, color, 17, weight="bold"))
        body.append(text(left + 155, 146, known, INK, 13))
        body.append(text(left + 155, 172, "→ " + question, INK, 13, weight="bold"))
        body.append(text(left + 155, 228, note, MUTED, 12))
    save(OUTPUT / "two_directions.svg", 760, 250, body)


def figure_coin_curve():
    """동전의 가능도 곡선과 꼭대기."""
    plane = Plane(70, 30, 440, 240, (0, 1), (0, 0.0026))
    body = plane.axes(x_ticks=(0.1, 0.3, 0.5, 0.7, 0.9), x_label="p")
    body.append(plane.curve(coin, BLUE))
    for chance, color, name in ((0.5, MUTED, "p = 0.5: 0.00098"), (0.7, ORANGE, "p = 0.7: 0.00222")):
        x, y = plane.point(chance, coin(chance))
        _, floor = plane.point(chance, 0)
        body.append(line(x, floor, x, y, color, 1.5, dash="5 4"))
        body.append(plane.dot(chance, coin(chance), color))
    body.append(text(plane.left, plane.top - 10, "가능도 L(p)", MUTED, 13, anchor="start"))
    body.append(text(640, 90, "꼭대기는 p = 0.7", ORANGE, 15, weight="bold"))
    body.append(text(640, 114, "가능도 0.00222", ORANGE, 13))
    body.append(text(640, 164, "공정한 동전 p = 0.5", MUTED, 14, weight="bold"))
    body.append(text(640, 188, "가능도 0.00098", MUTED, 13))
    body.append(text(640, 238, "0.7이 0.5보다 2.3배 그럴듯하다", INK, 13))
    save(OUTPUT / "coin_curve.svg", 780, 310, body)


def figure_log_keeps_peak():
    """로그를 씌워도 꼭대기의 자리는 그대로다."""
    body = []
    left = Plane(60, 50, 280, 200, (0, 1), (0, 0.0026))
    body += left.axes(x_ticks=(0.1, 0.3, 0.5, 0.7, 0.9), x_label="p")
    body.append(left.curve(coin, BLUE))
    body.append(text(200, 28, "가능도", INK, 14, weight="bold"))
    right = Plane(440, 50, 280, 200, (0, 1), (-22, 0))
    body += right.axes(x_ticks=(0.1, 0.3, 0.5, 0.7, 0.9), y_ticks=(-20, -15, -10, -5), x_label="p")
    chances = [0.045 + (0.9985 - 0.045) * index / 200 for index in range(201)]
    body.append(polyline([right.point(chance, math.log(coin(chance))) for chance in chances], GREEN))
    body.append(text(580, 28, "로그 가능도", INK, 14, weight="bold"))
    for plane, function in ((left, coin), (right, lambda p: math.log(coin(p)))):
        x, y = plane.point(0.7, function(0.7))
        body.append(line(x, plane.top, x, plane.top + plane.height, ORANGE, 1.5, dash="5 4"))
        body.append(plane.dot(0.7, function(0.7), ORANGE))
    body.append(text(390, 296, "모양은 달라도 꼭대기는 같은 자리(p = 0.7). 로그는 큰 것을 크게, 작은 것을 작게 유지한다", MUTED, 13))
    save(OUTPUT / "log_keeps_peak.svg", 780, 314, body)


def figure_negative_log():
    """정답에 준 확률이 낮을수록 손실 -log p가 가파르게 커진다."""
    plane = Plane(70, 30, 420, 250, (0, 1), (0, 5))
    body = plane.axes(x_ticks=(0.2, 0.4, 0.6, 0.8, 1.0), y_ticks=(1, 2, 3, 4, 5), x_label="정답에 준 확률 p", y_label="손실 −log p")
    chances = [0.0068 + (1 - 0.0068) * (index / 300) ** 2 for index in range(301)]
    body.append(polyline([plane.point(chance, -math.log(chance)) for chance in chances], RED))
    notes = ((0.9, "0.9 → 0.105", GREEN), (0.5, "0.5 → 0.693", ORANGE), (0.1, "0.1 → 2.303", RED), (0.01, "0.01 → 4.605", RED))
    for index, (chance, name, color) in enumerate(notes):
        body.append(plane.dot(chance, -math.log(chance), color))
        body.append(text(560, 90 + index * 34, name, color, 14, anchor="start", weight="bold"))
    body.append(text(560, 56, "정답에 준 확률 → 손실", INK, 13, anchor="start"))
    body.append(text(560, 246, "확신하고 틀리면", MUTED, 13, anchor="start"))
    body.append(text(560, 266, "아주 크게 혼난다", MUTED, 13, anchor="start"))
    save(OUTPUT / "negative_log.svg", 780, 320, body)


def figure_fit_normal():
    """같은 데이터에 세 가지 종 모양을 대 본다."""
    data = [3.1, 3.8, 4.2, 4.5, 4.9, 5.3, 5.6, 6.6]
    mean = sum(data) / len(data)
    deviation = math.sqrt(sum((value - mean) ** 2 for value in data) / len(data))
    cases = [("자리가 틀렸다", 2.0, 1.0), ("너무 넓다", mean, 3.0), ("가장 잘 맞는다", mean, deviation)]
    body = []
    for index, (title, center, spread) in enumerate(cases):
        plane = Plane(40 + index * 245, 60, 215, 150, (0, 9), (0, 0.45))
        density = bell(center, spread)
        color = GREEN if index == 2 else BLUE
        x1, y = plane.point(0, 0)
        x2, _ = plane.point(9, 0)
        body.append(line(x1, y, x2, y, INK, 1.5))
        body.append(plane.curve(density, color))
        score = 0.0
        for value in data:
            px, py = plane.point(value, density(value))
            body.append(line(px, y, px, py, ORANGE, 1.5))
            body.append(plane.dot(value, 0, ORANGE, 4))
            score += math.log(density(value))
        body.append(text(plane.left + 107, 36, title, color if index == 2 else INK, 14, weight="bold"))
        body.append(text(plane.left + 107, 238, f"로그 가능도 {score:.2f}".replace("-", "−"), color if index == 2 else MUTED, 13, weight="bold"))
    body.append(text(385, 276, "주황 선의 길이가 그 데이터의 밀도. 모든 선이 고르게 길어야 가능도가 크다", MUTED, 13))
    save(OUTPUT / "fit_normal.svg", 770, 294, body)


def figure_noise_model():
    """회귀에서 정답은 예측 주위에 종 모양으로 흩어진다고 본다."""
    plane = Plane(70, 30, 420, 260, (0, 4.4), (0, 10.5))
    prediction = lambda x: 2 * x + 1
    body = plane.axes(x_ticks=(1, 2, 3, 4), y_ticks=(2, 4, 6, 8, 10), x_label="x", y_label="y")
    body.append(plane.curve(prediction, BLUE))
    for center in (1, 2, 3):
        points = []
        for index in range(61):
            offset = -3 + 6 * index / 60
            width = 0.9 * bell(0, 1)(offset) / bell(0, 1)(0)
            points.append(plane.point(center + width, prediction(center) + offset))
        body.append(polyline(points, GREEN, 1.5))
        x1, y1 = plane.point(center, prediction(center) - 3)
        x2, y2 = plane.point(center, prediction(center) + 3)
        body.append(line(x1, y1, x2, y2, GREEN, 1, dash="3 3"))
    for x, y in ((1, 3.6), (2, 4.3), (3, 7.4), (0.5, 1.7), (1.5, 4.6), (2.5, 6.9), (3.5, 7.1)):
        body.append(plane.dot(x, y, ORANGE, 5))
    body.append(text(540, 70, "파란 선: 모델의 예측 wx + b", BLUE, 13, anchor="start", weight="bold"))
    body.append(text(540, 110, "초록 종: 정답이 예측 주위에", GREEN, 13, anchor="start", weight="bold"))
    body.append(text(540, 130, "흩어지는 정도 (정규분포)", GREEN, 13, anchor="start", weight="bold"))
    body.append(text(540, 170, "주황 점: 실제 데이터", ORANGE, 13, anchor="start", weight="bold"))
    body.append(text(540, 220, "점이 선에 가까울수록", MUTED, 13, anchor="start"))
    body.append(text(540, 240, "종의 꼭대기에 가깝다", MUTED, 13, anchor="start"))
    body.append(text(540, 260, "= 가능도가 크다", MUTED, 13, anchor="start"))
    save(OUTPUT / "noise_model.svg", 780, 330, body)


if __name__ == "__main__":
    figure_two_directions()
    figure_coin_curve()
    figure_log_keeps_peak()
    figure_negative_log()
    figure_fit_normal()
    figure_noise_model()
