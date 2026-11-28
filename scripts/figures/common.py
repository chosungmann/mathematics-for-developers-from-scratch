"""그림 생성 스크립트가 함께 쓰는 SVG 도우미.

모든 그림은 흰 배경을 깔아 mdBook의 어떤 테마에서도 읽히게 한다.
색은 book/src/interactive/figure.js의 COLORS와 같다.
"""

from pathlib import Path

IMAGES = Path(__file__).resolve().parents[2] / "book" / "src" / "images"

INK, MUTED, GRID = "#1f2933", "#6b7280", "#e5e7eb"
BLUE, ORANGE, GREEN, RED = "#2563eb", "#d97706", "#059669", "#dc2626"
BLUE_BACKGROUND, ORANGE_BACKGROUND = "#dbeafe", "#fef3c7"
GREEN_BACKGROUND, GRAY_BACKGROUND, RED_BACKGROUND = "#d1fae5", "#f3f4f6", "#fee2e2"
FONT = "font-family='-apple-system, Segoe UI, Noto Sans KR, sans-serif'"
MONOSPACE = "font-family='ui-monospace, SFMono-Regular, Menlo, monospace'"


def save(path, width, height, body):
    """body(문자열의 목록)를 흰 배경의 SVG 파일로 저장한다."""
    markers = "".join(
        f"<marker id='arrow-{color[1:]}' viewBox='0 0 10 10' refX='9' refY='5' "
        "markerWidth='7' markerHeight='7' orient='auto'>"
        f"<path d='M0,0 L10,5 L0,10 z' fill='{color}'/></marker>"
        for color in (INK, MUTED, BLUE, ORANGE, GREEN, RED)
    )
    head = (
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {width} {height}' "
        f"width='{width}' height='{height}' {FONT} font-size='14'>"
        f"<defs>{markers}</defs>"
        f"<rect width='{width}' height='{height}' rx='8' fill='#ffffff'/>"
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(head + "".join(flatten(body)) + "</svg>\n", encoding="utf-8")
    print(path.relative_to(IMAGES.parents[2]))


def flatten(items):
    for item in items:
        if isinstance(item, str):
            yield item
        else:
            yield from flatten(item)


def text(x, y, content, fill=INK, size=14, anchor="middle", weight="normal", monospace=False, halo=False):
    # 고정폭 글자는 코드이므로 들여쓰기의 빈칸을 지킨다.
    family = f" {MONOSPACE} xml:space='preserve'" if monospace else ""
    # halo: 글자 둘레에 흰 테두리를 둘러 색칠된 배경 위에서도 읽히게 한다.
    outline = " stroke='#ffffff' stroke-width='3' paint-order='stroke' stroke-linejoin='round'" if halo else ""
    return (
        f"<text x='{x}' y='{y}' fill='{fill}' font-size='{size}' "
        f"text-anchor='{anchor}' font-weight='{weight}'{family}{outline}>{content}</text>"
    )


def line(x1, y1, x2, y2, stroke=INK, width=2, arrow=False, dash=None):
    extra = f" marker-end='url(#arrow-{stroke[1:]})'" if arrow else ""
    extra += f" stroke-dasharray='{dash}'" if dash else ""
    return (
        f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{stroke}' "
        f"stroke-width='{width}'{extra}/>"
    )


def rectangle(x, y, width, height, fill=GRAY_BACKGROUND, stroke=MUTED, radius=8):
    return (
        f"<rect x='{x}' y='{y}' width='{width}' height='{height}' rx='{radius}' "
        f"fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
    )


def box(x, y, width, height, title, subtitle=None, fill=GRAY_BACKGROUND, stroke=MUTED):
    """모서리가 둥근 상자. 제목 한 줄과 선택적인 설명 한 줄을 넣는다."""
    parts = [rectangle(x, y, width, height, fill, stroke)]
    if subtitle is None:
        parts.append(text(x + width / 2, y + height / 2 + 5, title, weight="bold"))
    else:
        parts.append(text(x + width / 2, y + height / 2 - 4, title, weight="bold"))
        parts.append(text(x + width / 2, y + height / 2 + 16, subtitle, MUTED, 12))
    return parts


def circle(x, y, radius, fill=GRAY_BACKGROUND, stroke=MUTED, label=None, size=14):
    parts = [f"<circle cx='{x}' cy='{y}' r='{radius}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"]
    if label is not None:
        parts.append(text(x, y + 5, label, size=size))
    return parts


def polyline(points, stroke=BLUE, width=2.5):
    joined = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return (
        f"<polyline points='{joined}' fill='none' stroke='{stroke}' "
        f"stroke-width='{width}' stroke-linejoin='round'/>"
    )


class Plane:
    """수학 좌표를 그림 좌표로 바꿔 주는 좌표 평면."""

    def __init__(self, left, top, width, height, x_range, y_range):
        self.left, self.top, self.width, self.height = left, top, width, height
        self.x_range, self.y_range = x_range, y_range

    def point(self, x, y):
        x_minimum, x_maximum = self.x_range
        y_minimum, y_maximum = self.y_range
        return (
            self.left + (x - x_minimum) / (x_maximum - x_minimum) * self.width,
            self.top + self.height - (y - y_minimum) / (y_maximum - y_minimum) * self.height,
        )

    def axes(self, x_ticks=(), y_ticks=(), x_label=None, y_label=None):
        """격자, 축, 눈금 숫자를 그린다."""
        x_minimum, x_maximum = self.x_range
        y_minimum, y_maximum = self.y_range
        axis_y = min(max(0, y_minimum), y_maximum)
        axis_x = min(max(0, x_minimum), x_maximum)
        parts = []
        for tick in x_ticks:
            x, _ = self.point(tick, 0)
            parts.append(line(x, self.top, x, self.top + self.height, GRID, 1))
            _, y = self.point(0, axis_y)
            parts.append(text(x, y + 18, format_number(tick), MUTED, 12, halo=True))
        for tick in y_ticks:
            _, y = self.point(0, tick)
            parts.append(line(self.left, y, self.left + self.width, y, GRID, 1))
            x, _ = self.point(axis_x, 0)
            if tick != 0 or axis_x != 0:
                parts.append(text(x - 8, y + 4, format_number(tick), MUTED, 12, anchor="end", halo=True))
        x1, y1 = self.point(x_minimum, axis_y)
        x2, y2 = self.point(x_maximum, axis_y)
        parts.append(line(x1, y1, x2, y2, INK, 1.5))
        x1, y1 = self.point(axis_x, y_minimum)
        x2, y2 = self.point(axis_x, y_maximum)
        parts.append(line(x1, y1, x2, y2, INK, 1.5))
        if x_label:
            _, label_y = self.point(0, axis_y)
            parts.append(text(self.left + self.width + 10, label_y + 5, x_label, MUTED, 13, anchor="start"))
        if y_label:
            parts.append(text(self.left, self.top - 10, y_label, MUTED, 13, anchor="start"))
        return parts

    def curve(self, function, stroke=BLUE, samples=200, width=2.5):
        x_minimum, x_maximum = self.x_range
        points = []
        for index in range(samples + 1):
            x = x_minimum + (x_maximum - x_minimum) * index / samples
            points.append(self.point(x, function(x)))
        # 곡선이 좌표 평면 밖으로 나가지 않게 잘라 낸다.
        identifier = f"clip-{int(self.left)}-{int(self.top)}-{int(self.width)}-{int(self.height)}"
        return (
            f"<clipPath id='{identifier}'><rect x='{self.left}' y='{self.top}' "
            f"width='{self.width}' height='{self.height}'/></clipPath>"
            f"<g clip-path='url(#{identifier})'>{polyline(points, stroke, width)}</g>"
        )

    def dot(self, x, y, fill=ORANGE, radius=6):
        screen_x, screen_y = self.point(x, y)
        return f"<circle cx='{screen_x:.2f}' cy='{screen_y:.2f}' r='{radius}' fill='{fill}' stroke='#ffffff' stroke-width='2'/>"


# 변형을 알아보기 쉽게 좌우와 위아래가 다른 글자 F 모양을 쓴다.
def shade(ratio):
    """등고선 지도의 색. 낮은 곳은 짙은 파랑, 높은 곳은 옅은 노랑. figure.js의 addContours와 같다."""
    stops = [(59, 130, 246), (147, 197, 253), (219, 234, 254), (254, 249, 195)]
    position = min(1.0, max(0.0, ratio)) * (len(stops) - 1)
    index = min(len(stops) - 2, int(position))
    mix = position - index
    color = [round(a + (b - a) * mix) for a, b in zip(stops[index], stops[index + 1])]
    return "rgb({},{},{})".format(*color)


def contour_map(plane, surface, levels, columns=44, rows=32, minimum=None, maximum=None):
    """입력이 둘인 함수 surface(x, y)를 위에서 내려다본 지도로 그린다."""
    x_minimum, x_maximum = plane.x_range
    y_minimum, y_maximum = plane.y_range
    cell_width = (x_maximum - x_minimum) / columns
    cell_height = (y_maximum - y_minimum) / rows
    values = [
        [surface(x_minimum + column * cell_width, y_minimum + row * cell_height) for column in range(columns + 1)]
        for row in range(rows + 1)
    ]
    flat = [value for row in values for value in row]
    low = min(flat) if minimum is None else minimum
    high = max(flat) if maximum is None else maximum
    parts = []
    for row in range(rows):
        for column in range(columns):
            middle = surface(x_minimum + (column + 0.5) * cell_width, y_minimum + (row + 0.5) * cell_height)
            left, bottom = plane.point(x_minimum + column * cell_width, y_minimum + row * cell_height)
            right, top = plane.point(x_minimum + (column + 1) * cell_width, y_minimum + (row + 1) * cell_height)
            parts.append(
                f"<rect x='{left:.2f}' y='{top:.2f}' width='{right - left + 0.6:.2f}' height='{bottom - top + 0.6:.2f}' "
                f"fill='{shade((middle - low) / ((high - low) or 1))}'/>"
            )
    for level in levels:
        description = []
        for row in range(rows):
            for column in range(columns):
                corners = [
                    (column, row, values[row][column]),
                    (column + 1, row, values[row][column + 1]),
                    (column + 1, row + 1, values[row + 1][column + 1]),
                    (column, row + 1, values[row + 1][column]),
                ]
                crossings = []
                for edge in range(4):
                    x1, y1, v1 = corners[edge]
                    x2, y2, v2 = corners[(edge + 1) % 4]
                    if (v1 < level) != (v2 < level):
                        mix = (level - v1) / (v2 - v1)
                        crossings.append(
                            plane.point(
                                x_minimum + (x1 + (x2 - x1) * mix) * cell_width,
                                y_minimum + (y1 + (y2 - y1) * mix) * cell_height,
                            )
                        )
                for index in range(0, len(crossings) - 1, 2):
                    (ax, ay), (bx, by) = crossings[index], crossings[index + 1]
                    description.append(f"M{ax:.1f},{ay:.1f}L{bx:.1f},{by:.1f}")
        parts.append(f"<path d='{''.join(description)}' fill='none' stroke='{INK}' stroke-width='0.8' stroke-opacity='0.55'/>")
    return parts


LETTER = [(0, 0), (0.6, 0), (0.6, 1), (1.4, 1), (1.4, 1.6), (0.6, 1.6), (0.6, 2.2), (1.8, 2.2), (1.8, 2.8), (0, 2.8)]


def apply_matrix(matrix, point):
    (a, b), (c, d) = matrix
    x, y = point
    return (a * x + b * y, c * x + d * y)


def transformed_panel(left, top, size, matrix, extent=4, letter=True, basis=True, arrow_width=3):
    """matrix로 변형한 격자, 글자, 기준 화살표를 그린다. 그림 밖으로 나가는 부분은 잘라 낸다."""
    plane = Plane(left, top, size, size, (-extent, extent), (-extent, extent))
    identifier = f"panel-{int(left)}-{int(top)}"
    parts = [
        rectangle(left, top, size, size, "#ffffff", GRID, 4),
        f"<clipPath id='{identifier}'><rect x='{left}' y='{top}' width='{size}' height='{size}'/></clipPath>",
        f"<g clip-path='url(#{identifier})'>",
    ]
    reach = extent * 3
    for index in range(-reach, reach + 1):
        color = MUTED if index == 0 else "#bfdbfe"
        width = 1.5 if index == 0 else 1
        x1, y1 = plane.point(*apply_matrix(matrix, (index, -reach)))
        x2, y2 = plane.point(*apply_matrix(matrix, (index, reach)))
        parts.append(line(round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2), color, width))
        x1, y1 = plane.point(*apply_matrix(matrix, (-reach, index)))
        x2, y2 = plane.point(*apply_matrix(matrix, (reach, index)))
        parts.append(line(round(x1, 2), round(y1, 2), round(x2, 2), round(y2, 2), color, width))
    if letter:
        points = " ".join("{:.2f},{:.2f}".format(*plane.point(*apply_matrix(matrix, corner))) for corner in LETTER)
        parts.append(f"<polygon points='{points}' fill='{ORANGE_BACKGROUND}' stroke='{ORANGE}' stroke-width='1.5' fill-opacity='0.85'/>")
    if basis:
        origin_x, origin_y = plane.point(0, 0)
        for vector, color in (((1, 0), GREEN), ((0, 1), RED)):
            end_x, end_y = plane.point(*apply_matrix(matrix, vector))
            if (round(end_x, 2), round(end_y, 2)) != (round(origin_x, 2), round(origin_y, 2)):
                parts.append(line(origin_x, origin_y, round(end_x, 2), round(end_y, 2), color, arrow_width, arrow=True))
    parts.append("</g>")
    return parts


def matrix_label(x, y, matrix, size=13):
    (a, b), (c, d) = matrix
    return [
        text(x, y, f"[ {format_number(a)}  {format_number(b)} ]", INK, size, monospace=True),
        text(x, y + size + 4, f"[ {format_number(c)}  {format_number(d)} ]", INK, size, monospace=True),
    ]


def format_number(value):
    """눈금에 쓰는 숫자. 빼기 기호는 글자 폭이 맞는 '−'를 쓴다."""
    if float(value).is_integer():
        shown = str(int(value))
    else:
        shown = f"{value:g}"
    return shown.replace("-", "−")
