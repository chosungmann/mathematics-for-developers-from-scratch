// 6장: 활성화 함수를 골라 모양을 보고, 점을 끌어 입력과 출력, 그 자리의 기울기를 읽는다.
// 식은 examples/ch06/test_ch06.py가 확인하는 것과 같다.

import { COLORS, createButton, createPlane, createReadout, formatNumber } from "../figure.js";

function sigmoid(x) {
  return 1 / (1 + Math.exp(-x));
}

// 자바스크립트에는 erf가 없어서 근사식을 쓴다(Abramowitz와 Stegun 7.1.26, 오차 2e-7 이내).
function errorFunction(x) {
  const sign = x < 0 ? -1 : 1;
  const magnitude = Math.abs(x);
  const t = 1 / (1 + 0.3275911 * magnitude);
  const polynomial =
    ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t;
  return sign * (1 - polynomial * Math.exp(-magnitude * magnitude));
}

const FUNCTIONS = [
  { name: "계단", apply: (x) => (x >= 0 ? 1 : 0), note: "0 아니면 1. 거의 모든 곳에서 기울기가 0이에요." },
  { name: "시그모이드", apply: sigmoid, note: "0과 1 사이. 양 끝으로 갈수록 평평해져요." },
  { name: "tanh", apply: Math.tanh, note: "−1과 1 사이. 0을 넣으면 0이 나와요." },
  { name: "ReLU", apply: (x) => Math.max(0, x), note: "음수는 0, 양수는 그대로. 양수 쪽 기울기는 늘 1이에요." },
  { name: "Leaky ReLU", apply: (x) => (x > 0 ? x : 0.01 * x), note: "음수 쪽에 기울기 0.01을 남겨 둬요." },
  { name: "GELU", apply: (x) => x * 0.5 * (1 + errorFunction(x / Math.SQRT2)), note: "모서리가 둥근 ReLU. 트랜스포머가 즐겨 써요." },
  { name: "SiLU", apply: (x) => x * sigmoid(x), note: "x에 시그모이드를 곱한 것. Swish라고도 불러요." },
];

const RANGES = [
  { label: "가까이 보기 (−4 ~ 4)", x: [-4, 4], y: [-1.5, 4] },
  { label: "멀리 보기 (−12 ~ 12)", x: [-12, 12], y: [-2, 12] },
];

export function mount(container) {
  let selected = 1;
  let rangeIndex = 0;
  let input = 1;

  function build() {
    container.replaceChildren();
    const range = RANGES[rangeIndex];
    const current = FUNCTIONS[selected];
    const plane = createPlane(container, { xRange: range.x, yRange: range.y, aspectRatio: 1.5 });
    plane.addCurve(current.apply, { color: COLORS.blue });
    const readout = createReadout(container);
    const slopeReadout = createReadout(container);
    const noteReadout = createReadout(container);
    noteReadout.set(current.note);

    function describe(x) {
      const step = 1e-4;
      const slope = (current.apply(x + step) - current.apply(x - step)) / (2 * step);
      readout.set(`입력 ${formatNumber(x, 2)} → 출력 ${formatNumber(current.apply(x), 4)}`);
      slopeReadout.set(`이 자리의 기울기: ${formatNumber(slope, 4)}`);
    }

    input = Math.min(range.x[1], Math.max(range.x[0], input));
    plane.addPoint({
      x: input,
      y: current.apply(input),
      color: COLORS.orange,
      draggable: true,
      label: "입력",
      onMove(x) {
        input = Math.round(x * 20) / 20;
        describe(input);
        return [input, current.apply(input)];
      },
    });
    describe(input);

    FUNCTIONS.forEach((entry, index) => {
      const button = createButton(container, {
        label: entry.name,
        onClick() {
          selected = index;
          build();
        },
      });
      button.setAttribute("aria-pressed", index === selected ? "true" : "false");
    });
    createButton(container, {
      label: RANGES[1 - rangeIndex].label,
      onClick() {
        rangeIndex = 1 - rangeIndex;
        build();
      },
    });
  }

  build();
}
