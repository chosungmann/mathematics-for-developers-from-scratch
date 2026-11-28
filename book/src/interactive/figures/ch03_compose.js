// 3장: 두 함수를 이어 붙인 파이프라인. 입력을 바꾸고 함수의 순서를 뒤집어 본다.
// 함수는 examples/ch03/compose.py의 g(x) = 2x + 1 과 square(u) = u² 이다.

import { COLORS, createButton, createDiagram, createReadout, createSlider, formatNumber } from "../figure.js";

const FUNCTIONS = {
  g: { name: "g: 2를 곱하고 1을 더한다", apply: (x) => 2 * x + 1 },
  square: { name: "square: 제곱한다", apply: (x) => x * x },
};

export function mount(container) {
  let x = 3;
  let order = ["g", "square"];

  const diagram = createDiagram(container, { width: 700, height: 200 });
  const input = diagram.addNode({ x: 80, y: 90, name: "입력", color: COLORS.orange, fill: "#fef3c7" });
  const middle = diagram.addNode({ x: 350, y: 90, name: "중간 값", color: COLORS.muted, fill: "#f3f4f6" });
  const output = diagram.addNode({ x: 620, y: 90, name: "출력", color: COLORS.green, fill: "#d1fae5" });
  const firstEdge = diagram.addEdge(input, middle, { labelPosition: 0.5, labelOffset: -14 });
  const secondEdge = diagram.addEdge(middle, output, { labelPosition: 0.5, labelOffset: -14 });
  const readout = createReadout(container);

  function refresh() {
    const [first, second] = order.map((key) => FUNCTIONS[key]);
    const between = first.apply(x);
    const result = second.apply(between);
    input.set(formatNumber(x, 0));
    middle.set(formatNumber(between, 0));
    output.set(formatNumber(result, 0));
    firstEdge.set(first.name);
    secondEdge.set(second.name);
    readout.set(`${order[1]}(${order[0]}(${formatNumber(x, 0)})) = ${order[1]}(${formatNumber(between, 0)}) = ${formatNumber(result, 0)}`);
  }

  createSlider(container, {
    label: "입력 x",
    minimum: -4,
    maximum: 4,
    step: 1,
    value: x,
    onInput(value) {
      x = value;
      refresh();
    },
  });
  createButton(container, {
    label: "순서 바꾸기",
    onClick() {
      order = [order[1], order[0]];
      refresh();
    },
  });
  refresh();
}
