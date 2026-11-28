// 11장: 두 변형을 차례로 적용한다. 순서를 바꾸면 결과가 달라지는지 본다.
// 먼저 하는 변형이 B, 나중에 하는 변형이 A이면 합친 행렬은 A @ B다.

import { COLORS, createButton, createPlane, createReadout, createSelect, formatNumber } from "../figure.js";

const LETTER = [
  [0, 0], [0.6, 0], [0.6, 1], [1.4, 1], [1.4, 1.6], [0.6, 1.6], [0.6, 2.2], [1.8, 2.2], [1.8, 2.8], [0, 2.8],
];
const TRANSFORMATIONS = [
  { name: "직각 회전", matrix: [0, -1, 1, 0] },
  { name: "기울이기", matrix: [1, 1, 0, 1] },
  { name: "가로로 2배", matrix: [2, 0, 0, 1] },
  { name: "좌우 뒤집기", matrix: [-1, 0, 0, 1] },
  { name: "전체를 1.5배", matrix: [1.5, 0, 0, 1.5] },
];

function multiply(first, second) {
  const [a, b, c, d] = first;
  const [e, f, g, h] = second;
  return [a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h];
}

function apply(matrix, [x, y]) {
  return [matrix[0] * x + matrix[1] * y, matrix[2] * x + matrix[3] * y];
}

function show(matrix) {
  return `[ ${formatNumber(matrix[0])}  ${formatNumber(matrix[1])} ]  [ ${formatNumber(matrix[2])}  ${formatNumber(matrix[3])} ]`;
}

export function mount(container) {
  let first = 0;
  let second = 1;

  const plane = createPlane(container, { xRange: [-6, 6], yRange: [-5, 5], equalScale: true });
  const original = plane.addPolygon({ color: COLORS.muted, fill: "#f3f4f6", opacity: 0.6 });
  const middle = plane.addPolygon({ color: COLORS.blue, fill: "#dbeafe", opacity: 0.7 });
  const final = plane.addPolygon({ color: COLORS.orange, fill: "#fef3c7", opacity: 0.9 });
  const stepReadout = createReadout(container);
  const matrixReadout = createReadout(container);
  const verdict = createReadout(container);

  function refresh() {
    const firstMatrix = TRANSFORMATIONS[first].matrix;
    const secondMatrix = TRANSFORMATIONS[second].matrix;
    const combined = multiply(secondMatrix, firstMatrix);
    const swapped = multiply(firstMatrix, secondMatrix);
    original.set(LETTER);
    middle.set(LETTER.map((corner) => apply(firstMatrix, corner)));
    final.set(LETTER.map((corner) => apply(combined, corner)));
    stepReadout.set(`회색 → (${TRANSFORMATIONS[first].name}) → 파랑 → (${TRANSFORMATIONS[second].name}) → 주황`);
    matrixReadout.set(`합친 행렬: ${show(combined)}`);
    const same = combined.every((value, index) => Math.abs(value - swapped[index]) < 1e-9);
    verdict.set(same ? "이 둘은 순서를 바꿔도 결과가 같아요." : `순서를 바꾸면 ${show(swapped)} 이 돼서 결과가 달라요.`);
  }

  const names = TRANSFORMATIONS.map((entry) => entry.name);
  const firstSelect = createSelect(container, {
    label: "먼저",
    options: names,
    value: first,
    onChange(index) {
      first = index;
      refresh();
    },
  });
  const secondSelect = createSelect(container, {
    label: "나중에",
    options: names,
    value: second,
    onChange(index) {
      second = index;
      refresh();
    },
  });
  createButton(container, {
    label: "순서 바꾸기",
    onClick() {
      [first, second] = [second, first];
      firstSelect.set(first);
      secondSelect.set(second);
      refresh();
    },
  });
  refresh();
}
