// 17장: 곡선 아래의 넓이를 막대로 채운다. 막대를 늘릴수록 진짜 넓이에 다가간다.
// 막대의 높이는 가운데에서 잰다(examples/ch17/integrate.py와 같다).

import { COLORS, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";

const FUNCTIONS = [
  { name: "x²", apply: (x) => x * x, range: [0, 2], yRange: [-0.5, 4.5], exact: 8 / 3 },
  { name: "x", apply: (x) => x, range: [0, 2], yRange: [-0.3, 2.5], exact: 2 },
  { name: "sin x", apply: Math.sin, range: [0, Math.PI], yRange: [-0.2, 1.3], exact: 2 },
  {
    name: "종 모양 곡선",
    apply: (x) => Math.exp(-(x * x) / 2) / Math.sqrt(2 * Math.PI),
    range: [-1, 1],
    yRange: [-0.05, 0.45],
    exact: 0.6826894921370859,
  },
];
const COUNTS = [1, 2, 4, 8, 16, 32, 64, 128];

export function mount(container) {
  let selected = 0;
  let countIndex = 2;

  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const current = FUNCTIONS[selected];
    const [start, end] = current.range;
    const margin = (end - start) * 0.12;
    const plane = createPlane(stage, { xRange: [start - margin, end + margin], yRange: current.yRange, aspectRatio: 1.7 });
    const pieces = COUNTS[countIndex];
    const width = (end - start) / pieces;
    let total = 0;
    for (let index = 0; index < pieces; index++) {
      const left = start + index * width;
      const height = current.apply(left + width / 2);
      total += height * width;
      plane.addPolygon({ color: COLORS.blue, fill: "#dbeafe", opacity: 0.8 }).set([
        [left, 0],
        [left, height],
        [left + width, height],
        [left + width, 0],
      ]);
    }
    plane.addCurve((x) => (x < start || x > end ? NaN : current.apply(x)), { color: COLORS.orange });
    const sumReadout = createReadout(stage);
    const exactReadout = createReadout(stage);
    sumReadout.set(`막대 ${pieces}개, 폭 ${formatNumber(width, 4)}.  넓이의 합 = ${formatNumber(total, 5)}`);
    exactReadout.set(`진짜 넓이 = ${formatNumber(current.exact, 5)}.  차이 ${formatNumber(Math.abs(total - current.exact), 5)}`);
  }

  createSlider(container, {
    label: "막대의 수",
    minimum: 0,
    maximum: COUNTS.length - 1,
    step: 1,
    value: countIndex,
    format: (index) => `${COUNTS[index]}개`,
    onInput(index) {
      countIndex = index;
      build();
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
  build();
}
