// 11장: 행렬곱의 원소를 하나씩 채운다.
// 곱의 i행 j열은 앞 행렬의 i행과 뒤 행렬의 j열의 내적이다(examples/ch11/product.py).

import { createButton, createPanel, formatNumber, htmlElement } from "../figure.js";

const FIRST = [
  [1, 1],
  [0, 1],
];
const SECOND = [
  [0, -1],
  [1, 0],
];

function wrapped(value) {
  return value < 0 ? `(${formatNumber(value, 0)})` : formatNumber(value, 0);
}

export function mount(container) {
  let step = 0; // 지금까지 채운 원소의 수 (0 ~ 4)

  const panel = createPanel(container);
  panel.classList.add("matrix-figure");

  function grid(values) {
    const element = htmlElement("div", "matrix-grid");
    element.style.gridTemplateColumns = "repeat(2, 2.6em)";
    const cells = values.map((row) =>
      row.map((value) => {
        const cell = htmlElement("div", "matrix-cell", value === null ? "?" : formatNumber(value, 0));
        element.append(cell);
        return cell;
      }),
    );
    return { element, cells };
  }

  const first = grid(FIRST);
  const second = grid(SECOND);
  const product = grid([
    [null, null],
    [null, null],
  ]);
  const equation = htmlElement("div", "matrix-equation");
  equation.append(first.element, htmlElement("span", "matrix-operator", "@"), second.element, htmlElement("span", "matrix-operator", "="), product.element);
  const explanation = htmlElement("div", "matrix-explanation");
  panel.append(equation, explanation);

  function refresh() {
    const activeRow = step === 0 ? -1 : Math.floor((step - 1) / 2);
    const activeColumn = step === 0 ? -1 : (step - 1) % 2;
    for (let row = 0; row < 2; row++) {
      for (let column = 0; column < 2; column++) {
        const index = row * 2 + column;
        const value = FIRST[row][0] * SECOND[0][column] + FIRST[row][1] * SECOND[1][column];
        first.cells[row][column].classList.toggle("matrix-active", row === activeRow);
        second.cells[row][column].classList.toggle("matrix-active-column", column === activeColumn);
        product.cells[row][column].textContent = index < step ? formatNumber(value, 0) : "?";
        product.cells[row][column].classList.toggle("matrix-pending", index >= step);
        product.cells[row][column].classList.toggle("matrix-active-result", row === activeRow && column === activeColumn);
      }
    }
    if (step === 0) {
      explanation.textContent = "한 단계를 누르면 곱의 1행 1열부터 채워요.";
    } else {
      const a = FIRST[activeRow];
      const b = [SECOND[0][activeColumn], SECOND[1][activeColumn]];
      explanation.textContent = `${activeRow + 1}행 ${activeColumn + 1}열: 앞의 ${activeRow + 1}행 · 뒤의 ${activeColumn + 1}열 = ${wrapped(a[0])} × ${wrapped(b[0])} + ${wrapped(a[1])} × ${wrapped(b[1])} = ${formatNumber(a[0] * b[0] + a[1] * b[1], 0)}`;
    }
    nextButton.disabled = step >= 4;
  }

  const nextButton = createButton(container, {
    label: "한 단계",
    onClick() {
      step = Math.min(4, step + 1);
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
