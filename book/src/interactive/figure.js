// 움직이는 그림의 공통 도우미. 모든 장의 그림은 이 파일의 부품으로 만든다.
//
// 원고에서는 이렇게 쓴다.
//
//   <div class="interactive-figure" data-figure="playground_line"></div>
//
// 로더가 figures/playground_line.js를 불러 그 모듈의 mount(container)를 부른다.

// scripts/figures의 정적인 그림과 같은 색을 쓴다.
export const COLORS = {
  ink: "#1f2933",
  muted: "#6b7280",
  grid: "#e5e7eb",
  blue: "#2563eb",
  orange: "#d97706",
  green: "#059669",
  red: "#dc2626",
};

const SVG_NAMESPACE = "http://www.w3.org/2000/svg";
const VIEW_WIDTH = 600;
const MARGIN = 32;
const FONT_FAMILY = "-apple-system, Segoe UI, Noto Sans KR, sans-serif";

// SVG 요소를 만든다. 도우미로 그릴 수 없는 모양을 그림이 직접 그릴 때 쓴다.
export function svgElement(name, attributes = {}) {
  const element = document.createElementNS(SVG_NAMESPACE, name);
  for (const [key, value] of Object.entries(attributes)) {
    element.setAttribute(key, value);
  }
  return element;
}

function clamp(value, minimum, maximum) {
  return Math.min(maximum, Math.max(minimum, value));
}

// 눈금 간격을 1, 2, 5, 10, ... 가운데 줄이 너무 촘촘하지 않은 것으로 고른다.
function gridStep(span) {
  const rough = span / 12;
  const power = Math.pow(10, Math.floor(Math.log10(rough)));
  for (const multiple of [1, 2, 5, 10]) {
    if (multiple * power >= rough) {
      return multiple * power;
    }
  }
  return 10 * power;
}

function formatTick(value, step) {
  const decimals = step < 1 ? Math.ceil(-Math.log10(step)) : 0;
  return value.toFixed(decimals).replace("-", "−");
}

// 흰 배경의 좌표 평면을 만든다. 폭은 컨테이너에 맞춰 줄어든다.
// equalScale이 참이면 가로와 세로의 한 칸 길이를 같게 맞춘다(원이 원으로 보인다).
// numberLine이 참이면 세로축과 가로 격자를 그리지 않는다. 값을 한 줄에 늘어놓는 그림에 쓴다.
export function createPlane(container, { xRange, yRange, aspectRatio = 1.5, equalScale = false, numberLine = false }) {
  const [xMinimum, xMaximum] = xRange;
  const [yMinimum, yMaximum] = yRange;
  const viewHeight = equalScale
    ? 2 * MARGIN + ((VIEW_WIDTH - 2 * MARGIN) * (yMaximum - yMinimum)) / (xMaximum - xMinimum)
    : VIEW_WIDTH / aspectRatio;

  const svg = svgElement("svg", {
    viewBox: `0 0 ${VIEW_WIDTH} ${viewHeight}`,
    class: "interactive-figure-plane",
    role: "img",
  });
  svg.style.fontFamily = FONT_FAMILY;
  svg.append(svgElement("rect", { width: VIEW_WIDTH, height: viewHeight, fill: "#ffffff" }));
  container.append(svg);

  const plane = {
    svg,
    xRange,
    yRange,
    toScreen(x, y) {
      return [
        MARGIN + ((x - xMinimum) / (xMaximum - xMinimum)) * (VIEW_WIDTH - 2 * MARGIN),
        viewHeight - MARGIN - ((y - yMinimum) / (yMaximum - yMinimum)) * (viewHeight - 2 * MARGIN),
      ];
    },
    toMath(screenX, screenY) {
      return [
        xMinimum + ((screenX - MARGIN) / (VIEW_WIDTH - 2 * MARGIN)) * (xMaximum - xMinimum),
        yMinimum + ((viewHeight - MARGIN - screenY) / (viewHeight - 2 * MARGIN)) * (yMaximum - yMinimum),
      ];
    },
  };

  // 화면의 픽셀 위치를 수학 좌표로 바꾼다. 그림이 줄어든 비율을 되돌린다.
  function pointerToMath(event) {
    const box = svg.getBoundingClientRect();
    return plane.toMath(
      ((event.clientX - box.left) / box.width) * VIEW_WIDTH,
      ((event.clientY - box.top) / box.height) * viewHeight,
    );
  }

  function line(x1, y1, x2, y2, attributes) {
    const [screenX1, screenY1] = plane.toScreen(x1, y1);
    const [screenX2, screenY2] = plane.toScreen(x2, y2);
    return svgElement("line", { x1: screenX1, y1: screenY1, x2: screenX2, y2: screenY2, ...attributes });
  }

  const xStep = gridStep(xMaximum - xMinimum);
  const yStep = gridStep(yMaximum - yMinimum);
  const axisY = clamp(0, yMinimum, yMaximum);
  const axisX = clamp(0, xMinimum, xMaximum);

  for (let x = Math.ceil(xMinimum / xStep) * xStep; x <= xMaximum + 1e-9; x += xStep) {
    svg.append(line(x, yMinimum, x, yMaximum, { stroke: COLORS.grid, "stroke-width": 1 }));
    if (Math.abs(x) > 1e-9) {
      const [screenX, screenY] = plane.toScreen(x, axisY);
      const label = svgElement("text", {
        x: screenX,
        y: screenY + 19,
        "text-anchor": "middle",
        "font-size": 15,
        fill: COLORS.muted,
        stroke: "#ffffff",
        "stroke-width": 3,
        "paint-order": "stroke",
        "stroke-linejoin": "round",
      });
      label.textContent = formatTick(x, xStep);
      svg.append(label);
    }
  }
  for (let y = Math.ceil(yMinimum / yStep) * yStep; !numberLine && y <= yMaximum + 1e-9; y += yStep) {
    svg.append(line(xMinimum, y, xMaximum, y, { stroke: COLORS.grid, "stroke-width": 1 }));
    if (Math.abs(y) > 1e-9) {
      const [screenX, screenY] = plane.toScreen(axisX, y);
      const label = svgElement("text", {
        x: screenX - 8,
        y: screenY + 5,
        "text-anchor": "end",
        "font-size": 15,
        fill: COLORS.muted,
        stroke: "#ffffff",
        "stroke-width": 3,
        "paint-order": "stroke",
        "stroke-linejoin": "round",
      });
      label.textContent = formatTick(y, yStep);
      svg.append(label);
    }
  }
  svg.append(line(xMinimum, axisY, xMaximum, axisY, { stroke: COLORS.ink, "stroke-width": 1.5 }));
  if (!numberLine) {
    svg.append(line(axisX, yMinimum, axisX, yMaximum, { stroke: COLORS.ink, "stroke-width": 1.5 }));
  }

  // 곡선이 좌표 평면 밖으로 삐져나가지 않게 잘라 낸다.
  const clipIdentifier = "interactive-figure-clip-" + Math.random().toString(36).slice(2);
  const clipPath = svgElement("clipPath", { id: clipIdentifier });
  clipPath.append(
    svgElement("rect", { x: MARGIN, y: MARGIN, width: VIEW_WIDTH - 2 * MARGIN, height: viewHeight - 2 * MARGIN }),
  );
  svg.append(clipPath);
  const curveLayer = svgElement("g", { "clip-path": `url(#${clipIdentifier})` });
  const pointLayer = svgElement("g");
  svg.append(curveLayer, pointLayer);

  // 수학 함수 x -> y를 그린다. 함수가 쓰는 값이 바뀌면 update()를 부른다.
  plane.addCurve = function (mathFunction, { color = COLORS.blue } = {}) {
    const path = svgElement("path", { fill: "none", stroke: color, "stroke-width": 2.5, "stroke-linejoin": "round" });
    curveLayer.append(path);
    const curve = {
      update() {
        const samples = 240;
        let description = "";
        let drawing = false;
        for (let index = 0; index <= samples; index++) {
          const x = xMinimum + ((xMaximum - xMinimum) * index) / samples;
          const y = mathFunction(x);
          if (!Number.isFinite(y)) {
            drawing = false;
            continue;
          }
          const [screenX, screenY] = plane.toScreen(x, y);
          // 값이 아주 커도 SVG가 감당할 수 있는 범위로 묶는다.
          description += `${drawing ? "L" : "M"}${screenX.toFixed(2)},${clamp(screenY, -1e4, 1e4).toFixed(2)}`;
          drawing = true;
        }
        path.setAttribute("d", description);
      },
    };
    curve.update();
    return curve;
  };

  // 점을 놓는다. draggable이면 마우스, 터치, 방향키로 움직일 수 있다.
  // onMove(x, y)가 [x, y]를 돌려주면 점은 그 자리에 놓인다(움직임을 제한할 때 쓴다).
  plane.addPoint = function ({ x, y, color = COLORS.orange, draggable = false, onMove = null, label = "점" }) {
    const group = svgElement("g");
    const visible = svgElement("circle", { r: 7, fill: color, stroke: "#ffffff", "stroke-width": 2 });
    group.append(visible);
    pointLayer.append(group);

    const point = {
      x,
      y,
      set(newX, newY) {
        point.x = newX;
        point.y = newY;
        const [screenX, screenY] = plane.toScreen(newX, newY);
        group.setAttribute("transform", `translate(${screenX.toFixed(2)},${screenY.toFixed(2)})`);
        if (draggable) {
          group.setAttribute("aria-valuetext", `x ${newX.toFixed(2)}, y ${newY.toFixed(2)}`);
        }
      },
    };

    function moveTo(newX, newY) {
      const wantedX = clamp(newX, xMinimum, xMaximum);
      const wantedY = clamp(newY, yMinimum, yMaximum);
      const adjusted = onMove ? onMove(wantedX, wantedY) : null;
      if (Array.isArray(adjusted)) {
        point.set(adjusted[0], adjusted[1]);
      } else {
        point.set(wantedX, wantedY);
      }
    }

    if (draggable) {
      // 손가락으로 잡기 쉽게, 보이는 원보다 넓은 투명한 영역을 둔다.
      group.prepend(svgElement("circle", { r: 22, fill: "transparent" }));
      group.classList.add("interactive-figure-handle");
      group.setAttribute("tabindex", "0");
      group.setAttribute("role", "slider");
      group.setAttribute("aria-label", label);

      let dragging = false;
      group.addEventListener("pointerdown", (event) => {
        dragging = true;
        group.setPointerCapture(event.pointerId);
        group.classList.add("interactive-figure-dragging");
        event.preventDefault();
      });
      group.addEventListener("pointermove", (event) => {
        if (dragging) {
          moveTo(...pointerToMath(event));
        }
      });
      const endDrag = () => {
        dragging = false;
        group.classList.remove("interactive-figure-dragging");
      };
      group.addEventListener("pointerup", endDrag);
      group.addEventListener("pointercancel", endDrag);
      group.addEventListener("keydown", (event) => {
        // 한 번 누를 때 눈금 한두 칸쯤 움직인다. 걸음이 너무 작으면 값을
        // 반올림해 붙이는 그림에서 점이 제자리로 돌아와 버린다.
        const stepX = (xMaximum - xMinimum) / 24;
        const stepY = (yMaximum - yMinimum) / 24;
        const moves = {
          ArrowLeft: [-stepX, 0],
          ArrowRight: [stepX, 0],
          ArrowUp: [0, stepY],
          ArrowDown: [0, -stepY],
        };
        if (event.key in moves) {
          event.preventDefault();
          moveTo(point.x + moves[event.key][0], point.y + moves[event.key][1]);
        }
      });
    }

    point.set(x, y);
    return point;
  };

  // 글자를 놓는다. anchor가 "start"면 점의 오른쪽 위에, "end"면 왼쪽 위에 놓인다.
  plane.addLabel = function ({ x, y, text, color = COLORS.ink, anchor = "start" }) {
    const element = svgElement("text", { "font-size": 15, fill: color, "text-anchor": anchor });
    pointLayer.append(element);
    const label = {
      set(newText, newX = x, newY = y) {
        const [screenX, screenY] = plane.toScreen(newX, newY);
        element.setAttribute("x", screenX + (anchor === "end" ? -4 : 10));
        element.setAttribute("y", screenY - 10);
        element.textContent = newText;
      },
    };
    label.set(text);
    return label;
  };

  // 원. 가로와 세로의 눈금 비율이 달라도 수학 좌표의 원으로 그린다.
  plane.addCircle = function ({ x, y, radius, color = COLORS.muted, width = 1.5 }) {
    const [centerX, centerY] = plane.toScreen(x, y);
    const [edgeX] = plane.toScreen(x + radius, y);
    const [, edgeY] = plane.toScreen(x, y + radius);
    curveLayer.append(
      svgElement("ellipse", {
        cx: centerX,
        cy: centerY,
        rx: Math.abs(edgeX - centerX),
        ry: Math.abs(edgeY - centerY),
        fill: "none",
        stroke: color,
        "stroke-width": width,
      }),
    );
  };

  // 화살표. 벡터를 그릴 때 쓴다. set으로 시작점과 끝점을 옮긴다.
  plane.addArrow = function ({ color = COLORS.blue, width = 3, dashed = false } = {}) {
    const markerIdentifier = clipIdentifier + "-arrow-" + color.replace("#", "");
    if (svg.querySelector("#" + markerIdentifier) === null) {
      const marker = svgElement("marker", {
        id: markerIdentifier,
        viewBox: "0 0 10 10",
        refX: 8,
        refY: 5,
        markerWidth: 5,
        markerHeight: 5,
        orient: "auto",
      });
      marker.append(svgElement("path", { d: "M0,0 L10,5 L0,10 z", fill: color }));
      svg.append(marker);
    }
    const element = svgElement("line", {
      stroke: color,
      "stroke-width": width,
      "marker-end": `url(#${markerIdentifier})`,
    });
    if (dashed) {
      element.setAttribute("stroke-dasharray", "6 5");
    }
    curveLayer.append(element);
    return {
      set(x1, y1, x2, y2) {
        const [screenX1, screenY1] = plane.toScreen(x1, y1);
        const [screenX2, screenY2] = plane.toScreen(x2, y2);
        element.setAttribute("x1", screenX1.toFixed(2));
        element.setAttribute("y1", screenY1.toFixed(2));
        element.setAttribute("x2", screenX2.toFixed(2));
        element.setAttribute("y2", screenY2.toFixed(2));
        // 길이가 0이면 화살촉이 엉뚱한 방향을 가리키므로 숨긴다.
        element.style.visibility = x1 === x2 && y1 === y2 ? "hidden" : "visible";
      },
    };
  };

  // 입력이 둘인 함수 f(x, y)를 위에서 내려다본 지도로 그린다.
  // 낮은 곳은 짙은 파랑, 높은 곳은 옅은 색으로 칠하고, levels에 적은 높이마다 등고선을 긋는다.
  // 값이 바뀌면 update()를 부른다.
  plane.addContours = function (surface, { levels, columns = 44, rows = 32, minimum = null, maximum = null }) {
    // 격자와 축, 눈금 숫자가 지도 위에 보이도록 배경 바로 다음에 끼워 넣는다.
    const group = svgElement("g", { "clip-path": `url(#${clipIdentifier})` });
    svg.insertBefore(group, svg.children[1]);
    const cellWidth = (xMaximum - xMinimum) / columns;
    const cellHeight = (yMaximum - yMinimum) / rows;

    function shade(ratio) {
      // 짙은 파랑(낮음)에서 옅은 노랑(높음)으로.
      const stops = [
        [59, 130, 246],
        [147, 197, 253],
        [219, 234, 254],
        [254, 249, 195],
      ];
      const position = clamp(ratio, 0, 1) * (stops.length - 1);
      const index = Math.min(stops.length - 2, Math.floor(position));
      const mix = position - index;
      const color = stops[index].map((channel, i) => Math.round(channel + (stops[index + 1][i] - channel) * mix));
      return `rgb(${color.join(",")})`;
    }

    const contours = {
      update() {
        group.replaceChildren();
        const values = [];
        for (let row = 0; row <= rows; row++) {
          values.push([]);
          for (let column = 0; column <= columns; column++) {
            values[row].push(surface(xMinimum + column * cellWidth, yMinimum + row * cellHeight));
          }
        }
        const flat = values.flat().filter(Number.isFinite);
        const low = minimum ?? Math.min(...flat);
        const high = maximum ?? Math.max(...flat);
        for (let row = 0; row < rows; row++) {
          for (let column = 0; column < columns; column++) {
            const middle = surface(xMinimum + (column + 0.5) * cellWidth, yMinimum + (row + 0.5) * cellHeight);
            const [left, bottom] = plane.toScreen(xMinimum + column * cellWidth, yMinimum + row * cellHeight);
            const [right, top] = plane.toScreen(xMinimum + (column + 1) * cellWidth, yMinimum + (row + 1) * cellHeight);
            group.append(
              svgElement("rect", {
                x: left.toFixed(2),
                y: top.toFixed(2),
                width: (right - left + 0.6).toFixed(2),
                height: (bottom - top + 0.6).toFixed(2),
                fill: shade((middle - low) / (high - low || 1)),
              }),
            );
          }
        }
        // 등고선: 칸마다 네 귀퉁이의 값을 보고, 높이가 level인 선이 지나가는 변 위의 점을 잇는다.
        for (const level of levels) {
          let description = "";
          for (let row = 0; row < rows; row++) {
            for (let column = 0; column < columns; column++) {
              const corners = [
                [column, row, values[row][column]],
                [column + 1, row, values[row][column + 1]],
                [column + 1, row + 1, values[row + 1][column + 1]],
                [column, row + 1, values[row + 1][column]],
              ];
              const crossings = [];
              for (let edge = 0; edge < 4; edge++) {
                const [x1, y1, v1] = corners[edge];
                const [x2, y2, v2] = corners[(edge + 1) % 4];
                if (v1 < level !== v2 < level) {
                  const mix = (level - v1) / (v2 - v1);
                  crossings.push(
                    plane.toScreen(
                      xMinimum + (x1 + (x2 - x1) * mix) * cellWidth,
                      yMinimum + (y1 + (y2 - y1) * mix) * cellHeight,
                    ),
                  );
                }
              }
              for (let index = 0; index + 1 < crossings.length; index += 2) {
                const [a, b] = [crossings[index], crossings[index + 1]];
                description += `M${a[0].toFixed(1)},${a[1].toFixed(1)}L${b[0].toFixed(1)},${b[1].toFixed(1)}`;
              }
            }
          }
          group.append(svgElement("path", { d: description, fill: "none", stroke: "#1f2933", "stroke-width": 0.8, "stroke-opacity": 0.55 }));
        }
      },
    };
    contours.update();
    return contours;
  };

  // 여러 점을 차례로 잇는 꺾은선과, 점마다 찍는 작은 동그라미. 지나온 길을 그릴 때 쓴다.
  plane.addPath = function ({ color = COLORS.orange, width = 2, dots = true } = {}) {
    const group = svgElement("g");
    curveLayer.append(group);
    return {
      set(points) {
        group.replaceChildren();
        const screen = points.map(([x, y]) => plane.toScreen(x, y));
        if (screen.length > 1) {
          group.append(
            svgElement("polyline", {
              points: screen.map(([x, y]) => `${x.toFixed(1)},${clamp(y, -1e4, 1e4).toFixed(1)}`).join(" "),
              fill: "none",
              stroke: color,
              "stroke-width": width,
              "stroke-linejoin": "round",
            }),
          );
        }
        if (dots) {
          for (const [x, y] of screen) {
            group.append(svgElement("circle", { cx: x.toFixed(1), cy: clamp(y, -1e4, 1e4).toFixed(1), r: 3.5, fill: color, stroke: "#ffffff", "stroke-width": 1 }));
          }
        }
      },
    };
  };

  // 다각형. set에 수학 좌표의 꼭짓점 목록을 준다.
  plane.addPolygon = function ({ color = COLORS.orange, fill = "#fef3c7", opacity = 0.85 } = {}) {
    const element = svgElement("polygon", {
      fill,
      stroke: color,
      "stroke-width": 1.5,
      "fill-opacity": opacity,
      "stroke-linejoin": "round",
    });
    curveLayer.append(element);
    return {
      set(points) {
        element.setAttribute(
          "points",
          points
            .map(([x, y]) => {
              const [screenX, screenY] = plane.toScreen(x, y);
              return `${screenX.toFixed(2)},${screenY.toFixed(2)}`;
            })
            .join(" "),
        );
      },
    };
  };

  // 두 점을 잇는 선분. 값이 바뀌면 set으로 옮긴다.
  plane.addSegment = function ({ color = COLORS.muted, dashed = false, width = 2 } = {}) {
    const element = svgElement("line", { stroke: color, "stroke-width": width });
    if (dashed) {
      element.setAttribute("stroke-dasharray", "6 5");
    }
    curveLayer.append(element);
    return {
      set(x1, y1, x2, y2) {
        const [screenX1, screenY1] = plane.toScreen(x1, y1);
        const [screenX2, screenY2] = plane.toScreen(x2, y2);
        element.setAttribute("x1", screenX1.toFixed(2));
        element.setAttribute("y1", clamp(screenY1, -1e4, 1e4).toFixed(2));
        element.setAttribute("x2", screenX2.toFixed(2));
        element.setAttribute("y2", clamp(screenY2, -1e4, 1e4).toFixed(2));
      },
    };
  };

  return plane;
}

function controls(container) {
  let element = container.querySelector(":scope > .interactive-figure-controls");
  if (element === null) {
    element = document.createElement("div");
    element.className = "interactive-figure-controls";
    container.append(element);
  }
  return element;
}

// 이름과 현재 값을 함께 보여 주는 슬라이더.
// format을 주면 슬라이더 옆에 보이는 글자를 그 함수로 만든다.
export function createSlider(container, { label, minimum, maximum, step, value, onInput, format = null }) {
  const decimals = step < 1 ? Math.ceil(-Math.log10(step)) : 0;
  const wrapper = document.createElement("label");
  wrapper.className = "interactive-figure-slider";
  const name = document.createElement("span");
  name.textContent = label;
  const input = document.createElement("input");
  input.type = "range";
  input.min = minimum;
  input.max = maximum;
  input.step = step;
  input.value = value;
  const shown = document.createElement("output");
  wrapper.append(name, input, shown);
  controls(container).append(wrapper);

  const show = () => {
    shown.textContent = format
      ? format(Number(input.value))
      : Number(input.value).toFixed(decimals).replace("-", "−");
  };
  const slider = {
    get value() {
      return Number(input.value);
    },
    // 코드에서 값을 바꿀 때 쓴다. onInput은 부르지 않는다.
    set(newValue) {
      input.value = newValue;
      show();
    },
  };
  input.addEventListener("input", () => {
    show();
    onInput(slider.value);
  });
  show();
  return slider;
}

// 그림 아래에 현재 식이나 값을 한 줄로 보여 준다.
export function createReadout(container) {
  const element = document.createElement("div");
  element.className = "interactive-figure-readout";
  element.setAttribute("role", "status");
  container.append(element);
  return {
    set(text) {
      element.textContent = text;
    },
  };
}

// 동그라미(값이 든 칸)와 화살표로 이루어진 그림. 신경망이나 계산 그래프를 그린다.
// 좌표는 viewBox 단위이고, 폭은 컨테이너에 맞춰 줄어든다.
export function createDiagram(container, { width, height }) {
  const svg = svgElement("svg", {
    viewBox: `0 0 ${width} ${height}`,
    class: "interactive-figure-plane",
    role: "img",
  });
  svg.style.fontFamily = FONT_FAMILY;
  svg.append(svgElement("rect", { width, height, fill: "#ffffff" }));
  const definitions = svgElement("defs");
  const marker = svgElement("marker", {
    id: "interactive-figure-arrow",
    viewBox: "0 0 10 10",
    refX: 9,
    refY: 5,
    markerWidth: 7,
    markerHeight: 7,
    orient: "auto",
  });
  marker.append(svgElement("path", { d: "M0,0 L10,5 L0,10 z", fill: COLORS.muted }));
  definitions.append(marker);
  const edgeLayer = svgElement("g");
  const nodeLayer = svgElement("g");
  svg.append(definitions, edgeLayer, nodeLayer);
  container.append(svg);

  function addText(layer, x, y, content, attributes = {}) {
    const element = svgElement("text", { x, y, "text-anchor": "middle", "font-size": 15, fill: COLORS.ink, ...attributes });
    element.textContent = content;
    layer.append(element);
    return element;
  }

  return {
    svg,
    // 값이 든 동그라미. name은 아래에, 값은 안에 보인다.
    addNode({ x, y, radius = 30, name = "", color = COLORS.blue, fill = "#dbeafe" }) {
      nodeLayer.append(svgElement("circle", { cx: x, cy: y, r: radius, fill, stroke: color, "stroke-width": 2 }));
      const value = addText(nodeLayer, x, y + 6, "", { "font-size": 17, "font-weight": "bold" });
      // 값 아래에 작게 적는 둘째 줄. 그래디언트를 보일 때 쓴다.
      const note = addText(nodeLayer, x, y + 20, "", { "font-size": 13, "font-weight": "bold", fill: COLORS.green });
      const circle = nodeLayer.querySelector("circle:last-of-type");
      if (name !== "") {
        addText(nodeLayer, x, y + radius + 20, name, { fill: COLORS.muted, "font-size": 14 });
      }
      return {
        x,
        y,
        radius,
        set(text) {
          value.textContent = text;
        },
        setNote(text) {
          note.textContent = text;
          // 둘째 줄이 있으면 값을 조금 올려 두 줄이 동그라미 안에 들어가게 한다.
          value.setAttribute("y", text === "" ? y + 6 : y - 2);
        },
        setHighlighted(highlighted) {
          circle.setAttribute("stroke-width", highlighted ? 4.5 : 2);
        },
      };
    },
    // 두 동그라미를 잇는 화살표. label은 선의 출발점 쪽에 놓인다.
    addEdge(from, to, { label = "", labelPosition = 0.3, labelOffset = -10 } = {}) {
      const distance = Math.hypot(to.x - from.x, to.y - from.y);
      const unitX = (to.x - from.x) / distance;
      const unitY = (to.y - from.y) / distance;
      const startX = from.x + unitX * (from.radius + 2);
      const startY = from.y + unitY * (from.radius + 2);
      const endX = to.x - unitX * (to.radius + 4);
      const endY = to.y - unitY * (to.radius + 4);
      edgeLayer.append(
        svgElement("line", {
          x1: startX,
          y1: startY,
          x2: endX,
          y2: endY,
          stroke: COLORS.muted,
          "stroke-width": 1.5,
          "marker-end": "url(#interactive-figure-arrow)",
        }),
      );
      const text = addText(
        edgeLayer,
        startX + (endX - startX) * labelPosition,
        startY + (endY - startY) * labelPosition + labelOffset,
        label,
        { fill: COLORS.blue, "font-weight": "bold" },
      );
      return {
        set(newLabel) {
          text.textContent = newLabel;
        },
      };
    },
    addText(x, y, content, attributes) {
      return addText(nodeLayer, x, y, content, attributes);
    },
  };
}

// 숫자를 그림에 쓸 글자로 바꾼다. 빼기 기호는 폭이 맞는 '−'를 쓴다.
export function formatNumber(value, decimals = 1) {
  const text = value.toFixed(decimals);
  // 반올림해서 0이 된 음수는 "−0.0"이 아니라 "0.0"으로 보여 준다.
  return Number(text) === 0 ? text.replace("-", "") : text.replace("-", "−");
}

// 그림 아래 조작부에 버튼을 놓는다.
export function createButton(container, { label, onClick }) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = label;
  button.addEventListener("click", onClick);
  controls(container).append(button);
  return button;
}

// 글과 코드로 이루어진 그림을 위한 빈 판. 흰 배경 위에 HTML을 직접 놓는다.
export function createPanel(container) {
  const panel = document.createElement("div");
  panel.className = "interactive-figure-panel";
  container.append(panel);
  return panel;
}

// 태그 이름, 클래스, 글자로 HTML 요소를 만든다.
export function htmlElement(name, className = "", text = "") {
  const element = document.createElement(name);
  if (className !== "") {
    element.className = className;
  }
  element.textContent = text;
  return element;
}

// 여러 선택지 가운데 하나를 고르는 목록.
export function createSelect(container, { label, options, value, onChange }) {
  const wrapper = document.createElement("label");
  wrapper.className = "interactive-figure-select";
  const name = document.createElement("span");
  name.textContent = label;
  const select = document.createElement("select");
  options.forEach((option, index) => {
    const element = document.createElement("option");
    element.value = String(index);
    element.textContent = option;
    select.append(element);
  });
  select.value = String(value);
  select.addEventListener("change", () => onChange(Number(select.value)));
  wrapper.append(name, select);
  controls(container).append(wrapper);
  return {
    get value() {
      return Number(select.value);
    },
    set(newValue) {
      select.value = String(newValue);
    },
  };
}

// 글자를 입력받는 칸. 값이 바뀔 때마다 onInput을 부른다.
export function createTextInput(container, { label, value, onInput }) {
  const wrapper = document.createElement("label");
  wrapper.className = "interactive-figure-text";
  const name = document.createElement("span");
  name.textContent = label;
  const input = document.createElement("input");
  input.type = "text";
  input.value = value;
  input.spellcheck = false;
  input.autocomplete = "off";
  input.setAttribute("autocapitalize", "off");
  input.addEventListener("input", () => onInput(input.value));
  wrapper.append(name, input);
  controls(container).append(wrapper);
  return {
    get value() {
      return input.value;
    },
    set(newValue) {
      input.value = newValue;
    },
  };
}
