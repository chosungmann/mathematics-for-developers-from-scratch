// 21장: 입력 한 칸을 조금 건드리면 출력의 어느 칸이 얼마나 변하는지 본다.
// 아래 표가 야코비안이다. 행은 출력, 열은 입력이고, 건드린 입력의 열이 강조된다.
// 표의 식은 examples/ch21/test_ch21.py가 수치 미분과 대조한다.

import { createPanel, createSelect, createSlider, formatNumber, htmlElement } from "../figure.js";

const WEIGHTS = [
  [1, 2, 0],
  [0, 1, 3],
];

function softmax(values) {
  const largest = Math.max(...values);
  const exponentials = values.map((value) => Math.exp(value - largest));
  const total = exponentials.reduce((sum, value) => sum + value, 0);
  return exponentials.map((value) => value / total);
}

const FUNCTIONS = [
  {
    name: "선형 층 y = Wx",
    apply: (x) => WEIGHTS.map((row) => row.reduce((sum, weight, j) => sum + weight * x[j], 0)),
    jacobian: () => WEIGHTS,
    note: "표가 W 그 자체예요. 입력이 어디에 있든 표는 변하지 않아요.",
  },
  {
    name: "원소별 ReLU",
    apply: (x) => x.map((value) => Math.max(0, value)),
    jacobian: (x) => x.map((value, i) => x.map((_, j) => (i === j ? (value > 0 ? 1 : 0) : 0))),
    note: "대각선에만 값이 있어요. 입력 한 칸은 같은 자리의 출력만 움직여요.",
  },
  {
    name: "소프트맥스",
    apply: softmax,
    jacobian: (x) => {
      const p = softmax(x);
      return p.map((pi, i) => p.map((pj, j) => (i === j ? pi * (1 - pi) : -pi * pj)));
    },
    note: "모든 칸에 값이 있어요. 점수 하나를 올리면 그 확률은 오르고 나머지는 내려가요.",
  },
  {
    name: "다 더하기",
    apply: (x) => [x.reduce((sum, value) => sum + value, 0)],
    jacobian: (x) => [x.map(() => 1)],
    note: "출력이 하나라 표가 한 줄이에요. 이 한 줄이 18장의 그래디언트예요.",
  },
];
const NUDGE = 0.1;

export function mount(container) {
  let selected = 0;
  let chosen = 1;
  const inputs = [1, 1, 2];

  const panel = createPanel(container);
  panel.classList.add("jacobian-figure");

  function row(label, cells) {
    const wrapper = htmlElement("div", "jacobian-row");
    wrapper.append(htmlElement("div", "jacobian-label", label), ...cells);
    return wrapper;
  }

  function refresh() {
    const current = FUNCTIONS[selected];
    const outputs = current.apply(inputs);
    const nudged = inputs.slice();
    nudged[chosen] += NUDGE;
    const changed = current.apply(nudged);
    const table = current.jacobian(inputs);
    panel.replaceChildren();

    const inputCells = inputs.map((value, j) => {
      const cell = htmlElement("button", `jacobian-cell jacobian-input${j === chosen ? " jacobian-chosen" : ""}`);
      cell.type = "button";
      cell.textContent = j === chosen ? `${formatNumber(value)} + ${NUDGE}` : formatNumber(value);
      cell.setAttribute("aria-pressed", j === chosen ? "true" : "false");
      cell.setAttribute("aria-label", `입력 ${j + 1}번을 건드리기`);
      cell.addEventListener("click", () => {
        chosen = j;
        refresh();
      });
      return cell;
    });
    panel.append(row("입력 x (눌러서 고르기)", inputCells));

    const outputCells = outputs.map((value, i) => {
      const difference = changed[i] - value;
      const moved = Math.abs(difference) > 1e-9;
      const cell = htmlElement("div", `jacobian-cell jacobian-output${moved ? " jacobian-moved" : ""}`);
      cell.textContent = `${formatNumber(value, 3)}${moved ? ` (${difference > 0 ? "+" : "−"}${formatNumber(Math.abs(difference), 3)})` : ""}`;
      return cell;
    });
    panel.append(row("출력 y (괄호는 변한 양)", outputCells));

    const grid = htmlElement("div", "jacobian-table");
    grid.style.gridTemplateColumns = `repeat(${inputs.length}, minmax(4.2em, auto))`;
    table.forEach((line) =>
      line.forEach((value, j) => {
        grid.append(htmlElement("div", `jacobian-cell${j === chosen ? " jacobian-chosen" : ""}`, formatNumber(value, 3)));
      }),
    );
    const tableRow = htmlElement("div", "jacobian-row");
    tableRow.append(htmlElement("div", "jacobian-label", "표 (행: 출력, 열: 입력)"), grid);
    panel.append(tableRow);

    const predicted = table.map((line) => line[chosen] * NUDGE);
    panel.append(
      htmlElement(
        "div",
        "jacobian-note",
        `강조된 열 × ${NUDGE} = (${predicted.map((value) => formatNumber(value, 3)).join(", ")}).  출력이 실제로 변한 양과 견줘 보세요.`,
      ),
      htmlElement("div", "jacobian-note", current.note),
    );
  }

  inputs.forEach((_, j) => {
    createSlider(container, {
      label: `입력 ${j + 1}`,
      minimum: -3,
      maximum: 3,
      step: 0.5,
      value: inputs[j],
      onInput(value) {
        inputs[j] = value;
        refresh();
      },
    });
  });
  createSelect(container, {
    label: "함수",
    options: FUNCTIONS.map((entry) => entry.name),
    value: selected,
    onChange(index) {
      selected = index;
      refresh();
    },
  });
  refresh();
}
