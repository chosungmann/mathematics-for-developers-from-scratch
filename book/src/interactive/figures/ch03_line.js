// 3장: 일차함수 y = ax + b. 슬라이더로 기울기와 절편을 바꾸고,
// 점을 끌어 "x가 1 늘 때 y가 얼마나 느는지"를 직선의 여러 곳에서 잰다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

function signed(value) {
  return (value < 0 ? "− " : "+ ") + formatNumber(Math.abs(value));
}

export function mount(container) {
  let slope = 2;
  let intercept = 1;

  const plane = createPlane(container, { xRange: [-5, 5], yRange: [-6, 8], aspectRatio: 1.4 });
  const curve = plane.addCurve((x) => slope * x + intercept, { color: COLORS.blue });
  const run = plane.addSegment({ color: COLORS.green, dashed: true });
  const rise = plane.addSegment({ color: "#dc2626", dashed: true });
  const readout = createReadout(container);
  const stepReadout = createReadout(container);

  const point = plane.addPoint({
    x: 0,
    y: intercept,
    color: COLORS.orange,
    draggable: true,
    label: "직선 위의 점",
    // 점은 직선 위에서만 움직인다. 직선은 바뀌지 않는다.
    onMove(x) {
      const snapped = Math.min(4, Math.max(-5, Math.round(x * 2) / 2));
      draw(snapped);
      return [snapped, slope * snapped + intercept];
    },
  });

  function draw(x) {
    const y = slope * x + intercept;
    run.set(x, y, x + 1, y);
    rise.set(x + 1, y, x + 1, y + slope);
    stepReadout.set(
      `x: ${formatNumber(x)} → ${formatNumber(x + 1)} (+1)    y: ${formatNumber(y)} → ${formatNumber(y + slope)} (${slope < 0 ? "−" : "+"}${formatNumber(Math.abs(slope))})`,
    );
  }

  function refresh() {
    curve.update();
    point.set(point.x, slope * point.x + intercept);
    draw(point.x);
    readout.set(`y = ${formatNumber(slope)}x ${signed(intercept)}`);
  }

  createSlider(container, {
    label: "기울기 a",
    minimum: -3,
    maximum: 3,
    step: 0.5,
    value: slope,
    onInput(value) {
      slope = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "절편 b",
    minimum: -4,
    maximum: 4,
    step: 0.5,
    value: intercept,
    onInput(value) {
      intercept = value;
      refresh();
    },
  });
  refresh();
}
