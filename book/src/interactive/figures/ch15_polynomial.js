// 15장: f(x) = ax² + bx + c 의 계수를 바꾸면 도함수 f′(x) = 2ax + b 가 어떻게 달라지는지 본다.
// 상수 c는 그래프를 위아래로 옮길 뿐 기울기를 바꾸지 않으므로 도함수에서 사라진다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

function signed(value) {
  return (value < 0 ? "− " : "+ ") + formatNumber(Math.abs(value));
}

export function mount(container) {
  let a = 1;
  let b = -2;
  let c = 1;

  const top = createPlane(container, { xRange: [-4, 4], yRange: [-6, 10], aspectRatio: 2.2 });
  const curve = top.addCurve((x) => a * x * x + b * x + c, { color: COLORS.blue });
  const functionReadout = createReadout(container);
  const bottom = createPlane(container, { xRange: [-4, 4], yRange: [-10, 10], aspectRatio: 2.2 });
  const derivative = bottom.addCurve((x) => 2 * a * x + b, { color: COLORS.orange });
  const derivativeReadout = createReadout(container);

  function refresh() {
    curve.update();
    derivative.update();
    functionReadout.set(`위: f(x) = ${formatNumber(a)}x² ${signed(b)}x ${signed(c)}`);
    derivativeReadout.set(`아래: f′(x) = ${formatNumber(2 * a)}x ${signed(b)}`);
  }

  const sliders = [
    ["a", -2, 2, 0.5, () => a, (value) => (a = value)],
    ["b", -4, 4, 0.5, () => b, (value) => (b = value)],
    ["c", -5, 5, 0.5, () => c, (value) => (c = value)],
  ];
  for (const [label, minimum, maximum, step, read, write] of sliders) {
    createSlider(container, {
      label,
      minimum,
      maximum,
      step,
      value: read(),
      onInput(value) {
        write(value);
        refresh();
      },
    });
  }
  refresh();
}
