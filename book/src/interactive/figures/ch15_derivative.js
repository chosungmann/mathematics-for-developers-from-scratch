// 15장: 함수(위)와 그 도함수(아래)를 나란히 본다.
// 위 그림의 점을 끌면 그 자리의 접선이 그려지고, 아래 그림의 점이 그 기울기를 가리킨다.
// 도함수의 식은 examples/ch15/test_ch15.py가 수치 미분과 대조한다.

import { COLORS, createPlane, createReadout, createSelect, formatNumber } from "../figure.js";

function sigmoid(x) {
  return 1 / (1 + Math.exp(-x));
}

const FUNCTIONS = [
  { name: "x²", f: (x) => x * x, d: (x) => 2 * x, rule: "2x", x: [-3, 3], y: [-1, 8], dy: [-6.5, 6.5] },
  { name: "x³ − 3x", f: (x) => x ** 3 - 3 * x, d: (x) => 3 * x * x - 3, rule: "3x² − 3", x: [-2.4, 2.4], y: [-3.5, 3.5], dy: [-4, 10] },
  { name: "sin x", f: Math.sin, d: Math.cos, rule: "cos x", x: [-6.5, 6.5], y: [-1.6, 1.6], dy: [-1.6, 1.6] },
  { name: "eˣ", f: Math.exp, d: Math.exp, rule: "eˣ (자기 자신)", x: [-3, 2.2], y: [-1, 8], dy: [-1, 8] },
  { name: "log x", f: (x) => (x > 0 ? Math.log(x) : NaN), d: (x) => (x > 0 ? 1 / x : NaN), rule: "1 / x", x: [-0.5, 6], y: [-3, 3], dy: [-1, 5], minimum: 0.25 },
  { name: "시그모이드", f: sigmoid, d: (x) => sigmoid(x) * (1 - sigmoid(x)), rule: "σ(x)(1 − σ(x))", x: [-6, 6], y: [-0.3, 1.3], dy: [-0.1, 0.4] },
  { name: "tanh", f: Math.tanh, d: (x) => 1 - Math.tanh(x) ** 2, rule: "1 − tanh²(x)", x: [-4, 4], y: [-1.4, 1.4], dy: [-0.3, 1.3] },
  { name: "ReLU", f: (x) => Math.max(0, x), d: (x) => (x > 0 ? 1 : 0), rule: "x가 양수면 1, 아니면 0", x: [-4, 4], y: [-1, 4], dy: [-0.5, 1.5] },
];

export function mount(container) {
  let selected = 0;
  let x = 1;

  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const current = FUNCTIONS[selected];
    const minimum = current.minimum ?? current.x[0];
    const top = createPlane(stage, { xRange: current.x, yRange: current.y, aspectRatio: 2.4 });
    top.addCurve(current.f, { color: COLORS.blue });
    const tangent = top.addSegment({ color: COLORS.orange, width: 2 });
    const functionReadout = createReadout(stage);
    const bottom = createPlane(stage, { xRange: current.x, yRange: current.dy, aspectRatio: 2.4 });
    bottom.addCurve(current.d, { color: COLORS.orange });
    const derivativePoint = bottom.addPoint({ x: 0, y: 0, color: COLORS.orange });
    const derivativeReadout = createReadout(stage);
    const span = current.x[1] - current.x[0];
    const snap = span > 8 ? 4 : 10;

    function refresh() {
      const value = current.f(x);
      const slope = current.d(x);
      tangent.set(x - span, value - slope * span, x + span, value + slope * span);
      derivativePoint.set(x, slope);
      functionReadout.set(`위: f(x) = ${current.name}.  x = ${formatNumber(x, 2)}에서 높이 ${formatNumber(value, 3)}`);
      const direction = Math.abs(slope) < 1e-9 ? "평평해요" : slope > 0 ? "오르막이에요" : "내리막이에요";
      derivativeReadout.set(`아래: f′(x) = ${current.rule}.  그 자리의 기울기 ${formatNumber(slope, 3)} → ${direction}`);
    }

    x = Math.min(current.x[1], Math.max(minimum, x));
    top.addPoint({
      x,
      y: current.f(x),
      color: COLORS.blue,
      draggable: true,
      label: "기울기를 보는 자리",
      onMove(newX) {
        x = Math.min(current.x[1], Math.max(minimum, Math.round(newX * snap) / snap));
        refresh();
        return [x, current.f(x)];
      },
    });
    refresh();
  }

  createSelect(container, {
    label: "함수",
    options: FUNCTIONS.map((entry) => entry.name),
    value: selected,
    onChange(index) {
      selected = index;
      build();
    },
  });
  build();
}
