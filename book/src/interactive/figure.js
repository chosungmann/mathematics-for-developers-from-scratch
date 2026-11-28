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
};

const SVG_NAMESPACE = "http://www.w3.org/2000/svg";
const VIEW_WIDTH = 600;
const MARGIN = 32;
const FONT_FAMILY = "-apple-system, Segoe UI, Noto Sans KR, sans-serif";

function svgElement(name, attributes = {}) {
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
export function createPlane(container, { xRange, yRange, aspectRatio = 1.5 }) {
  const [xMinimum, xMaximum] = xRange;
  const [yMinimum, yMaximum] = yRange;
  const viewHeight = VIEW_WIDTH / aspectRatio;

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
      });
      label.textContent = formatTick(x, xStep);
      svg.append(label);
    }
  }
  for (let y = Math.ceil(yMinimum / yStep) * yStep; y <= yMaximum + 1e-9; y += yStep) {
    svg.append(line(xMinimum, y, xMaximum, y, { stroke: COLORS.grid, "stroke-width": 1 }));
    if (Math.abs(y) > 1e-9) {
      const [screenX, screenY] = plane.toScreen(axisX, y);
      const label = svgElement("text", {
        x: screenX - 8,
        y: screenY + 5,
        "text-anchor": "end",
        "font-size": 15,
        fill: COLORS.muted,
      });
      label.textContent = formatTick(y, yStep);
      svg.append(label);
    }
  }
  svg.append(line(xMinimum, axisY, xMaximum, axisY, { stroke: COLORS.ink, "stroke-width": 1.5 }));
  svg.append(line(axisX, yMinimum, axisX, yMaximum, { stroke: COLORS.ink, "stroke-width": 1.5 }));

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
        const stepX = (xMaximum - xMinimum) / 60;
        const stepY = (yMaximum - yMinimum) / 60;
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

  plane.addLabel = function ({ x, y, text, color = COLORS.ink }) {
    const element = svgElement("text", { "font-size": 14, fill: color });
    pointLayer.append(element);
    const label = {
      set(newText, newX = x, newY = y) {
        const [screenX, screenY] = plane.toScreen(newX, newY);
        element.setAttribute("x", screenX + 10);
        element.setAttribute("y", screenY - 10);
        element.textContent = newText;
      },
    };
    label.set(text);
    return label;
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
export function createSlider(container, { label, minimum, maximum, step, value, onInput }) {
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
    shown.textContent = Number(input.value).toFixed(decimals).replace("-", "−");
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
