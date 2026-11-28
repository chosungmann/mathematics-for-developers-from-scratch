"""1장의 그림을 SVG로 생성한다.

실행: python3 scripts/figures/ch01.py
출력: book/src/images/ch01/*.svg
"""

from common import *  # noqa: F403

OUTPUT = IMAGES / "ch01"  # noqa: F405


def colored(content, color):
    return f"<tspan fill='{color}' font-weight='bold'>{content}</tspan>"


def figure_subscripts():
    """수식의 첨자와 코드의 인덱스를 나란히 놓는다."""
    values = [3, 1, 4, 1, 5]
    body = [text(40, 34, "숫자 다섯 개", MUTED, 13, anchor="start")]
    for index, value in enumerate(values):
        x = 150 + index * 84
        body.append(text(x + 32, 34, f"x{'₁₂₃₄₅'[index]}", BLUE, 18, weight="bold"))
        body.append(rectangle(x, 46, 64, 50, ORANGE_BACKGROUND, ORANGE, 6))
        body.append(text(x + 32, 78, str(value), size=20))
        body.append(text(x + 32, 120, f"x[{index}]", GREEN, 14, monospace=True))
    body.append(text(600, 34, "수식: 1부터 센다", BLUE, 13, anchor="start"))
    body.append(text(600, 120, "코드: 0부터 센다", GREEN, 13, anchor="start"))

    body.append(text(40, 200, "숫자의 표", MUTED, 13, anchor="start"))
    table = [[10, 20, 30], [40, 50, 60]]
    for row in range(2):
        for column in range(3):
            x = 150 + column * 120
            y = 160 + row * 76
            highlighted = (row, column) == (1, 2)
            body.append(rectangle(x, y, 100, 60, BLUE_BACKGROUND if highlighted else GRAY_BACKGROUND, BLUE if highlighted else MUTED, 6))
            body.append(text(x + 50, y + 26, str(table[row][column]), size=18))
            subscript = "₁₂₃"[row] + "₁₂₃"[column]
            body.append(text(x + 50, y + 48, f"w{subscript}  w[{row}][{column}]", MUTED, 11))
    body.append(text(530, 222, "w₂₃ = w[1][2] = 60", BLUE, 15, anchor="start", weight="bold"))
    body.append(text(530, 246, "앞 숫자가 줄, 뒤 숫자가 칸", MUTED, 13, anchor="start"))
    save(OUTPUT / "subscripts.svg", 740, 320, body)


def figure_sigma():
    """합 기호의 세 부분이 for 문의 어느 부분인지 색으로 잇는다."""
    body = []
    # 왼쪽: 수식
    body.append(text(150, 190, "Σ", INK, 110))
    body.append(text(150, 70, "4", GREEN, 26, weight="bold"))
    body.append(text(150, 236, "i = 1", ORANGE, 24, weight="bold"))
    body.append(text(240, 172, "i²", BLUE, 44, weight="bold"))
    body.append(text(56, 66, "어디까지", GREEN, 13))
    body.append(line(84, 62, 132, 62, GREEN, 1.5, arrow=True))
    body.append(text(56, 258, "세는 변수와", ORANGE, 13))
    body.append(text(56, 276, "시작하는 값", ORANGE, 13))
    body.append(line(92, 244, 112, 236, ORANGE, 1.5, arrow=True))
    body.append(text(262, 106, "매번 더할 것", BLUE, 13))
    body.append(line(256, 114, 246, 136, BLUE, 1.5, arrow=True))
    # 가운데: 같다는 표시
    body.append(text(340, 172, "=", MUTED, 40))
    # 오른쪽: 코드
    body.append(rectangle(390, 96, 330, 124, GRAY_BACKGROUND, MUTED))
    body.append(text(410, 132, "total = 0", INK, 17, anchor="start", monospace=True))
    body.append(
        text(
            410,
            164,
            f"for i in range({colored('1', ORANGE)}, {colored('4', GREEN)} + 1):",
            INK,
            17,
            anchor="start",
            monospace=True,
        )
    )
    body.append(text(410, 196, f"    total += {colored('i ** 2', BLUE)}", INK, 17, anchor="start", monospace=True))
    body.append(text(555, 250, "1 + 4 + 9 + 16 = 30", MUTED, 15))
    save(OUTPUT / "sigma.svg", 740, 300, body)


def figure_reading():
    """평균 제곱 오차를 조각으로 나눠 읽는다."""
    pieces = [
        (60, "L", "결과에 붙인 이름", INK),
        (170, "1/n", "개수로 나눈다", GREEN),
        (300, "Σ", "i가 1부터 n까지 더한다", ORANGE),
        (450, "yᵢ − ŷᵢ", "정답 빼기 예측", BLUE),
        (620, "( … )²", "그 차이를 제곱한다", RED),
    ]
    body = [text(370, 34, "안쪽부터 읽는다: 차이 → 제곱 → 전부 더하기 → 개수로 나누기", MUTED, 13)]
    for x, symbol, meaning, color in pieces:
        body.append(rectangle(x - 55, 60, 110, 60, "#ffffff", color))
        body.append(text(x, 99, symbol, color, 24, weight="bold"))
        body.append(line(x, 124, x, 150, color, 1.5, arrow=True))
        body.append(text(x, 172, meaning, INK, 12))
    save(OUTPUT / "reading.svg", 740, 200, body)


if __name__ == "__main__":
    figure_subscripts()
    figure_sigma()
    figure_reading()
