// 14장: 두 점을 잇는 선(할선)이, 두 점을 가까이 붙일수록 접선에 다가가는 모습.
// 주황 점을 끌어 자리를 옮기고, 슬라이더로 두 점 사이의 간격 h를 줄인다.

import { COLORS, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";

const RED = "#dc2626";
const FUNCTIONS = [
  { name: "x²", apply: (x) => x * x, xRange: [-3, 3], yRange: [-2, 8] },
  { name: "sin x", apply: Math.sin, xRange: [-4, 4], yRange: [-2.5, 2.5] },
  { name: "x³ − 2x", apply: (x) => x * x * x - 2 * x, xRange: [-2.5, 2.5], yRange: [-5, 5] },
];
const INTERVALS = [2, 1, 0.5, 0.2, 0.1, 0.05, 0.01, 0.001];

export function mount(container) {
  let selected = 0;
  let x = 1;
  let intervalIndex = 1;

  function build() {
    container.replaceChildren();
    const current = FUNCTIONS[selected];
    const plane = createPlane(container, { xRange: current.xRange, yRange: current.yRange, aspectRatio: 1.5 });
    plane.addCurve(current.apply, { color: COLORS.blue });
    const tangent = plane.addSegment({ color: COLORS.ink, dashed: true, width: 1.5 });
    const secant = plane.addSegment({ color: RED, width: 2.5 });
    const second = plane.addPoint({ x: 0, y: 0, color: RED });
    const pointReadout = createReadout(container);
    const slopeReadout = createReadout(container);
    const tangentReadout = createReadout(container);
    const span = current.xRange[1] - current.xRange[0];

    function refresh() {
      const h = INTERVALS[intervalIndex];
      const y = current.apply(x);
      const nextY = current.apply(x + h);
      const slope = (nextY - y) / h;
      const step = 1e-5;
      const trueSlope = (current.apply(x + step) - current.apply(x - step)) / (2 * step);
      secant.set(x - span, y - slope * span, x + span, y + slope * span);
      tangent.set(x - span, y - trueSlope * span, x + span, y + trueSlope * span);
      second.set(x + h, nextY);
      pointReadout.set(
        `두 점: (${formatNumber(x, 2)}, ${formatNumber(y, 3)}) 과 (${formatNumber(x + h, 3)}, ${formatNumber(nextY, 3)})`,
      );
      slopeReadout.set(
        `빨간 선의 기울기 = (${formatNumber(nextY, 3)} − ${formatNumber(y, 3)}) ÷ ${h} = ${formatNumber(slope, 4)}`,
      );
      tangentReadout.set(`점선(접선)의 기울기 = ${formatNumber(trueSlope, 4)}    차이 ${formatNumber(Math.abs(slope - trueSlope), 4)}`);
    }

    x = Math.min(current.xRange[1] - 0.5, Math.max(current.xRange[0] + 0.5, x));
    plane.addPoint({
      x,
      y: current.apply(x),
      color: COLORS.orange,
      draggable: true,
      label: "기울기를 재는 자리",
      onMove(newX) {
        x = Math.min(current.xRange[1] - 0.25, Math.max(current.xRange[0] + 0.25, Math.round(newX * 4) / 4));
        refresh();
        return [x, current.apply(x)];
      },
    });

    createSlider(container, {
      label: "두 점 사이의 간격 h",
      minimum: 0,
      maximum: INTERVALS.length - 1,
      step: 1,
      value: intervalIndex,
      format: (index) => String(INTERVALS[index]),
      onInput(index) {
        intervalIndex = index;
        refresh();
      },
    });
    createSelect(container, {
      label: "함수",
      options: FUNCTIONS.map((entry) => entry.name),
      value: selected,
      onChange(index) {
        selected = index;
        build();
      },
    });
    refresh();
  }

  build();
}
