// 0장: 작은 신경망 안을 흐르는 숫자.
// 입력 두 개를 바꾸면 가운데 층과 출력의 값이 따라 바뀐다.
// 계산은 examples/ch00/network.py와 같다.

import { COLORS, createDiagram, createReadout, createSlider, formatNumber } from "../figure.js";

function relu(value) {
  return Math.max(0, value);
}

export function mount(container) {
  const diagram = createDiagram(container, { width: 660, height: 330 });
  const input1 = diagram.addNode({ x: 90, y: 90, name: "x1", color: COLORS.orange, fill: "#fef3c7" });
  const input2 = diagram.addNode({ x: 90, y: 230, name: "x2", color: COLORS.orange, fill: "#fef3c7" });
  const hidden1 = diagram.addNode({ x: 330, y: 90, name: "h1" });
  const hidden2 = diagram.addNode({ x: 330, y: 230, name: "h2" });
  const output = diagram.addNode({ x: 570, y: 160, name: "y", color: COLORS.green, fill: "#d1fae5" });

  diagram.addEdge(input1, hidden1, { label: "×1" });
  diagram.addEdge(input1, hidden2, { label: "×1", labelPosition: 0.2, labelOffset: 22 });
  diagram.addEdge(input2, hidden1, { label: "×1", labelPosition: 0.2, labelOffset: -8 });
  diagram.addEdge(input2, hidden2, { label: "×1", labelOffset: 22 });
  diagram.addEdge(hidden1, output, { label: "×1", labelPosition: 0.5, labelOffset: -12 });
  diagram.addEdge(hidden2, output, { label: "×(−2)", labelPosition: 0.5, labelOffset: 26 });
  diagram.addText(330, 44, "+0", { fill: COLORS.green, "font-weight": "bold" });
  diagram.addText(330, 184, "−1", { fill: COLORS.green, "font-weight": "bold" });

  const hiddenReadout = createReadout(container);
  const outputReadout = createReadout(container);

  let x1 = 1;
  let x2 = 0;

  function refresh() {
    const sum1 = x1 + x2;
    const sum2 = x1 + x2 - 1;
    const h1 = relu(sum1);
    const h2 = relu(sum2);
    const y = h1 - 2 * h2;
    input1.set(formatNumber(x1));
    input2.set(formatNumber(x2));
    hidden1.set(formatNumber(h1));
    hidden2.set(formatNumber(h2));
    output.set(formatNumber(y));
    hiddenReadout.set(
      `h1 = max(0, ${formatNumber(sum1)}) = ${formatNumber(h1)}    h2 = max(0, ${formatNumber(sum2)}) = ${formatNumber(h2)}`,
    );
    outputReadout.set(`y = ${formatNumber(h1)} − 2 × ${formatNumber(h2)} = ${formatNumber(y)}`);
  }

  createSlider(container, {
    label: "x1",
    minimum: 0,
    maximum: 1,
    step: 0.1,
    value: x1,
    onInput(value) {
      x1 = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "x2",
    minimum: 0,
    maximum: 1,
    step: 0.1,
    value: x2,
    onInput(value) {
      x2 = value;
      refresh();
    },
  });
  refresh();
}
