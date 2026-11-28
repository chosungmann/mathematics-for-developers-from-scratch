// 12장: 층 하나의 모양 계산기. 데이터의 수, 입력의 수, 출력의 수를 바꾸면
// X, W, b, Z의 모양과 매개변수의 수가 어떻게 달라지는지 보여 준다.
// 매개변수의 수 = 입력 × 출력 + 출력 (examples/ch12/parameter_count.py).

import { createPanel, createSlider, htmlElement } from "../figure.js";

const UNIT = 12; // 칸 하나의 크기(픽셀)

export function mount(container) {
  let batch = 4;
  let inputs = 2;
  let outputs = 3;

  const panel = createPanel(container);
  panel.classList.add("shapes-figure");
  const row = htmlElement("div", "shapes-row");
  const explanation = htmlElement("div", "shapes-explanation");
  const count = htmlElement("div", "shapes-count");
  panel.append(row, explanation, count);

  function block(name, rows, columns, kind) {
    const wrapper = htmlElement("div", "shapes-block");
    const rectangle = htmlElement("div", `shapes-rectangle shapes-${kind}`);
    rectangle.style.width = `${columns * UNIT}px`;
    rectangle.style.height = `${rows * UNIT}px`;
    rectangle.style.backgroundSize = `${UNIT}px ${UNIT}px`;
    const label = htmlElement("div", "shapes-label", name);
    wrapper.append(rectangle, label);
    return wrapper;
  }

  function refresh() {
    row.replaceChildren(
      block(`X (${batch}, ${inputs})`, batch, inputs, "input"),
      htmlElement("span", "shapes-operator", "@"),
      block(`W.T (${inputs}, ${outputs})`, inputs, outputs, "weight"),
      htmlElement("span", "shapes-operator", "+"),
      block(`b (${outputs},)`, 1, outputs, "bias"),
      htmlElement("span", "shapes-operator", "="),
      block(`Z (${batch}, ${outputs})`, batch, outputs, "output"),
    );
    explanation.textContent = `데이터 ${batch}개가, 입력 ${inputs}개를 받아 출력 ${outputs}개를 내는 층을 지나요.`;
    count.textContent = `매개변수: 가중치 ${inputs} × ${outputs} = ${inputs * outputs}개, 편향 ${outputs}개, 합쳐서 ${inputs * outputs + outputs}개. 데이터의 수와는 상관없어요.`;
  }

  createSlider(container, {
    label: "데이터의 수",
    minimum: 1,
    maximum: 8,
    step: 1,
    value: batch,
    onInput(value) {
      batch = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "입력의 수",
    minimum: 1,
    maximum: 8,
    step: 1,
    value: inputs,
    onInput(value) {
      inputs = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "출력의 수",
    minimum: 1,
    maximum: 8,
    step: 1,
    value: outputs,
    onInput(value) {
      outputs = value;
      refresh();
    },
  });
  refresh();
}
