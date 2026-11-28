// 실험실의 시제품 그림: 직선 y = ax + b.
// 슬라이더로 기울기와 절편을 바꾸거나, 점을 끌어 직선을 옮긴다.

import { COLORS, createPlane, createReadout, createSlider } from "../figure.js";

const LIMIT = 3;

function signed(value) {
  return (value < 0 ? "− " : "+ ") + Math.abs(value).toFixed(1);
}

export function mount(container) {
  let slope = 1.5;
  let intercept = 0.5;

  const plane = createPlane(container, { xRange: [-5, 5], yRange: [-5, 5], aspectRatio: 1.5 });
  const curve = plane.addCurve((x) => slope * x + intercept, { color: COLORS.blue });
  const readout = createReadout(container);

  const point = plane.addPoint({
    x: 1,
    y: slope * 1 + intercept,
    color: COLORS.orange,
    draggable: true,
    label: "직선 위의 점",
    // 점을 끌면 기울기는 그대로 두고, 직선이 그 점을 지나도록 절편을 바꾼다.
    onMove(x, y) {
      intercept = Math.min(LIMIT, Math.max(-LIMIT, y - slope * x));
      interceptSlider.set(intercept);
      refresh();
      return [x, slope * x + intercept];
    },
  });

  const slopeSlider = createSlider(container, {
    label: "기울기 a",
    minimum: -LIMIT,
    maximum: LIMIT,
    step: 0.1,
    value: slope,
    onInput(value) {
      slope = value;
      point.set(point.x, slope * point.x + intercept);
      refresh();
    },
  });
  const interceptSlider = createSlider(container, {
    label: "절편 b",
    minimum: -LIMIT,
    maximum: LIMIT,
    step: 0.1,
    value: intercept,
    onInput(value) {
      intercept = value;
      point.set(point.x, slope * point.x + intercept);
      refresh();
    },
  });

  function refresh() {
    curve.update();
    readout.set(`y = ${slope.toFixed(1).replace("-", "−")}x ${signed(intercept)}`);
  }
  refresh();
}
