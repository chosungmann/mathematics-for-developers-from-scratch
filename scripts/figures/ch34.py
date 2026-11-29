"""34장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch34.py
출력: book/src/images/ch34/*.svg
"""

import math

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch34"  # noqa: F405

# 본문의 작은 언어 모델에서 '오늘' 다음에 올 토큰의 확률(큰 것 넷과 나머지의 합).
NAMES = ["수학을", "책을", "커피를", "영화를", "나머지 12개"]
COUNTS = [4, 2, 2, 1] + [0] * 12


def distribution(temperature=1.0):
    total = sum(count + 0.01 for count in COUNTS)
    powered = [((count + 0.01) / total) ** (1 / temperature) for count in COUNTS]
    return [value / sum(powered) for value in powered]


def bars(left, top, width, height, values, colors, labels=True):
    parts = [line(left, top + height, left + width, top + height, INK, 1.5)]
    slot = width / len(values)
    for index, value in enumerate(values):
        tall = height * value
        x = left + index * slot + slot * 0.15
        parts.append(f"<rect x='{x:.2f}' y='{top + height - tall:.2f}' width='{slot * 0.7:.2f}' height='{max(tall, 0.6):.2f}' fill='{colors[index][1]}' stroke='{colors[index][0]}' stroke-width='1.5'/>")
        parts.append(text(x + slot * 0.35, top + height - tall - 6, f"{value:.3f}", colors[index][0], 11, weight="bold"))
        if labels:
            parts.append(text(x + slot * 0.35, top + height + 16, NAMES[index], MUTED, 10))
    return parts


def figure_loop():
    """한 토큰씩 뽑아 붙이는 고리."""
    body = []
    stages = [("지금까지의 글", "나는 오늘", GRAY_BACKGROUND, MUTED), ("모델", "블록 여러 개", GREEN_BACKGROUND, GREEN), ("로짓", "단어마다 점수", ORANGE_BACKGROUND, ORANGE), ("확률", "소프트맥스", BLUE_BACKGROUND, BLUE), ("하나 뽑기", "수학을", RED_BACKGROUND, RED)]
    for index, (title, caption, fill, stroke) in enumerate(stages):
        x = 20 + index * 152
        body += box(x, 40, 130, 60, title, caption, fill, stroke)
        if index > 0:
            body.append(line(x - 20, 70, x - 4, 70, MUTED, 2, arrow=True))
    body.append(f"<path d='M 693 104 L 693 138 L 85 138 L 85 108' fill='none' stroke='{MUTED}' stroke-width='2' marker-end='url(#arrow-{MUTED[1:]})'/>")
    body.append(text(389, 160, "뽑은 토큰을 글 끝에 붙이고 처음부터 다시: 나는 오늘 수학을 ___", MUTED, 13))
    save(OUTPUT / "loop.svg", 780, 176, body)


def figure_temperature():
    """온도에 따라 같은 로짓이 다른 분포가 된다."""
    body = []
    colors = [(BLUE, BLUE_BACKGROUND)] * 4 + [(MUTED, GRAY_BACKGROUND)]
    for index, (temperature, caption) in enumerate(((0.5, "뾰족하다: 뻔한 답"), (1.0, "모델이 배운 그대로"), (2.0, "평평하다: 엉뚱한 답도"))):
        full = distribution(temperature)
        values = full[:4] + [sum(full[4:])]
        left = 30 + index * 255
        body += bars(left, 56, 225, 130, values, colors)
        body.append(text(left + 112, 30, f"T = {temperature}", INK, 15, weight="bold"))
        body.append(text(left + 112, 232, caption, MUTED, 12))
    save(OUTPUT / "temperature.svg", 800, 248, body)


def figure_filtering():
    """top-k는 개수로, top-p는 쌓인 확률로 자른다."""
    full = distribution()
    values = full[:4] + [sum(full[4:])]
    body = []
    for index, (title, kept, note) in enumerate((("top-k = 3: 위에서 세 개만", 3, "개수를 정한다"), ("top-p = 0.9: 쌓인 확률이 0.9를 넘을 때까지", 4, "0.438 + 0.219 + 0.219 = 0.876 &lt; 0.9 → 하나 더"))):
        colors = [(BLUE, BLUE_BACKGROUND) if position < kept else ("#cbd5e1", "#f8fafc") for position in range(5)]
        left = 40 + index * 390
        body += bars(left, 56, 320, 130, values, colors)
        cut = left + 320 * kept / 5
        body.append(line(cut, 44, cut, 200, RED, 2, dash="6 4"))
        body.append(text(left + 160, 30, title, INK, 14, weight="bold"))
        body.append(text(left + 160, 232, note, MUTED, 12))
    body.append(text(400, 262, "남은 것끼리 다시 합이 1이 되게 나눈 뒤에 뽑는다", MUTED, 12))
    save(OUTPUT / "filtering.svg", 800, 278, body)


def figure_perplexity():
    """퍼플렉시티: 정답에 준 확률에서 '몇 개 중에 고르는 셈인가'까지."""
    body = [text(380, 26, "퍼플렉시티 계산하기", INK, 14, weight="bold")]
    chances = [0.5, 0.25, 0.125]
    for index, chance in enumerate(chances):
        x = 60 + index * 150
        body += box(x, 46, 120, 40, f"정답에 준 확률 {format_number(chance)}", fill=BLUE_BACKGROUND, stroke=BLUE)
        body.append(line(x + 60, 90, x + 60, 112, MUTED, 1.5, arrow=True))
        body += box(x, 116, 120, 40, f"−log = {-math.log(chance):.3f}", fill=ORANGE_BACKGROUND, stroke=ORANGE)
        body.append(line(x + 60, 160, 270, 190, MUTED, 1.5))
    body += box(190, 192, 160, 40, "평균 1.386", fill=ORANGE_BACKGROUND, stroke=ORANGE)
    body.append(line(354, 212, 420, 212, MUTED, 2, arrow=True))
    body.append(text(387, 200, "e의 지수로", MUTED, 11))
    body += box(424, 192, 150, 40, "퍼플렉시티 4", fill=GREEN_BACKGROUND, stroke=GREEN)
    body.append(text(640, 88, "매번 평균", MUTED, 13))
    body.append(text(640, 110, "네 개 중 하나를", GREEN, 14, weight="bold"))
    body.append(text(640, 132, "고르는 만큼 헷갈린다", MUTED, 13))
    body.append(text(380, 262, "평균 −log는 26장의 교차 엔트로피 손실 그대로다. 퍼플렉시티 = e^손실", MUTED, 12))
    save(OUTPUT / "perplexity.svg", 760, 278, body)


if __name__ == "__main__":
    figure_loop()
    figure_temperature()
    figure_filtering()
    figure_perplexity()
