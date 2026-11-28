// 4장: 지수 함수 y = aˣ 와 로그 함수 y = log_a x 는 대각선을 사이에 둔 거울상이다.
// 지수 곡선 위의 점 (x, aˣ)을 끌면 로그 곡선 위의 점 (aˣ, x)이 함께 움직인다.

import { COLORS, createButton, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

export function mount(container) {
  let base = 2;

  const plane = createPlane(container, { xRange: [-4, 10], yRange: [-4, 10], equalScale: true });
  plane.addSegment({ color: COLORS.muted, dashed: true, width: 1.5 }).set(-4, -4, 10, 10);
  const exponential = plane.addCurve((x) => base ** x, { color: COLORS.blue });
  const logarithm = plane.addCurve((x) => (x > 0 ? Math.log(x) / Math.log(base) : NaN), { color: COLORS.green });
  const link = plane.addSegment({ color: COLORS.muted, dashed: true, width: 1 });
  const mirrored = plane.addPoint({ x: 8, y: 3, color: COLORS.green });
  const exponentialReadout = createReadout(container);
  const logarithmReadout = createReadout(container);

  const point = plane.addPoint({
    x: 3,
    y: 8,
    color: COLORS.blue,
    draggable: true,
    label: "지수 곡선 위의 점",
    onMove(x) {
      const snapped = Math.round(x * 4) / 4;
      const limit = Math.log(10) / Math.log(base);
      const exponent = Math.min(limit, Math.max(-4, snapped));
      draw(exponent);
      return [exponent, base ** exponent];
    },
  });

  function draw(exponent) {
    const value = base ** exponent;
    mirrored.set(value, exponent);
    link.set(exponent, value, value, exponent);
    const baseText = formatNumber(base, base === Math.E ? 3 : 1);
    exponentialReadout.set(`${baseText}의 ${formatNumber(exponent, 2)}제곱 = ${formatNumber(value, 3)}`);
    logarithmReadout.set(`밑이 ${baseText}인 로그: log(${formatNumber(value, 3)}) = ${formatNumber(exponent, 2)}`);
  }

  function refresh() {
    exponential.update();
    logarithm.update();
    const limit = Math.log(10) / Math.log(base);
    const exponent = Math.min(limit, point.x);
    point.set(exponent, base ** exponent);
    draw(exponent);
  }

  const slider = createSlider(container, {
    label: "밑 a",
    minimum: 1.5,
    maximum: 4,
    step: 0.1,
    value: base,
    onInput(value) {
      base = value;
      refresh();
    },
  });
  createButton(container, {
    label: "밑을 e로",
    onClick() {
      base = Math.E;
      slider.set(2.7);
      refresh();
    },
  });
  refresh();
}
