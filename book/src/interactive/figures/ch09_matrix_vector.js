// 9장: 행렬과 벡터의 곱을 한 행씩 따라간다.
// 행 하나와 벡터의 내적이 결과의 원소 하나가 된다(examples/ch09/matrix_vector.py).

import { createButton, createPanel, createSlider, formatNumber, htmlElement } from "../figure.js";

const MATRIX = [
  [2, 1],
  [0, 3],
  [1, -1],
];

function wrapped(value) {
  return value < 0 ? `(${formatNumber(value, 0)})` : formatNumber(value, 0);
}

export function mount(container) {
  const vector = [1, 2];
  let step = 0; // 지금까지 계산한 행의 수

  const panel = createPanel(container);
  panel.classList.add("matrix-figure");

  function grid(rows, columns, className) {
    const element = htmlElement("div", `matrix-grid ${className}`);
    element.style.gridTemplateColumns = `repeat(${columns}, 2.6em)`;
    const cells = [];
    for (let row = 0; row < rows; row++) {
      cells.push([]);
      for (let column = 0; column < columns; column++) {
        const cell = htmlElement("div", "matrix-cell");
        element.append(cell);
        cells[row].push(cell);
      }
    }
    return { element, cells };
  }

  const matrix = grid(3, 2, "matrix-weights");
  const input = grid(2, 1, "matrix-input");
  const output = grid(3, 1, "matrix-output");
  const equation = htmlElement("div", "matrix-equation");
  equation.append(matrix.element, htmlElement("span", "matrix-operator", "·"), input.element, htmlElement("span", "matrix-operator", "="), output.element);
  const explanation = htmlElement("div", "matrix-explanation");
  panel.append(equation, explanation);

  MATRIX.forEach((row, rowIndex) =>
    row.forEach((value, columnIndex) => {
      matrix.cells[rowIndex][columnIndex].textContent = formatNumber(value, 0);
    }),
  );

  function refresh() {
    vector.forEach((value, index) => {
      input.cells[index][0].textContent = formatNumber(value, 0);
    });
    MATRIX.forEach((row, rowIndex) => {
      const active = rowIndex === step - 1;
      const done = rowIndex < step;
      const product = row[0] * vector[0] + row[1] * vector[1];
      row.forEach((_, columnIndex) => {
        matrix.cells[rowIndex][columnIndex].classList.toggle("matrix-active", active);
      });
      output.cells[rowIndex][0].textContent = done ? formatNumber(product, 0) : "?";
      output.cells[rowIndex][0].classList.toggle("matrix-active", active);
      output.cells[rowIndex][0].classList.toggle("matrix-pending", !done);
    });
    input.cells.forEach((cells) => cells[0].classList.toggle("matrix-active", step > 0 && step <= MATRIX.length));
    if (step === 0) {
      explanation.textContent = "한 단계를 누르면 첫째 행부터 벡터와 내적해요.";
    } else {
      const row = MATRIX[step - 1];
      const product = row[0] * vector[0] + row[1] * vector[1];
      explanation.textContent = `${step}행: ${wrapped(row[0])} × ${wrapped(vector[0])} + ${wrapped(row[1])} × ${wrapped(vector[1])} = ${formatNumber(product, 0)}`;
    }
    nextButton.disabled = step >= MATRIX.length;
  }

  ["x의 첫째 원소", "x의 둘째 원소"].forEach((label, index) => {
    createSlider(container, {
      label,
      minimum: -3,
      maximum: 3,
      step: 1,
      value: vector[index],
      onInput(value) {
        vector[index] = value;
        refresh();
      },
    });
  });
  const nextButton = createButton(container, {
    label: "한 단계",
    onClick() {
      step = Math.min(MATRIX.length, step + 1);
      refresh();
    },
  });
  createButton(container, {
    label: "처음부터",
    onClick() {
      step = 0;
      refresh();
    },
  });
  refresh();
}
