// 21장: 층 하나를 거꾸로 지날 때의 모양 계산기.
// 데이터의 수 N, 입력의 수 n, 출력의 수 m을 바꾸면 그래디언트 셋의 모양이 어떻게 정해지는지 본다.
// 식은 examples/ch21/batch_gradients.py와 같다.

import { createPanel, createSlider, htmlElement } from "../figure.js";

const UNIT = 11;

export function mount(container) {
  let batch = 4;
  let inputs = 3;
  let outputs = 2;

  const panel = createPanel(container);
  panel.classList.add("shapes-figure");

  function block(name, rows, columns, kind) {
    const wrapper = htmlElement("div", "shapes-block");
    const rectangle = htmlElement("div", `shapes-rectangle shapes-${kind}`);
    rectangle.style.width = `${columns * UNIT}px`;
    rectangle.style.height = `${rows * UNIT}px`;
    rectangle.style.backgroundSize = `${UNIT}px ${UNIT}px`;
    wrapper.append(rectangle, htmlElement("div", "shapes-label", name));
    return wrapper;
  }

  function equation(title, pieces, note) {
    const wrapper = htmlElement("div", "shapes-equation");
    const row = htmlElement("div", "shapes-row");
    row.append(...pieces);
    wrapper.append(htmlElement("div", "shapes-title", title), row, htmlElement("div", "shapes-count", note));
    return wrapper;
  }

  const operator = (symbol) => htmlElement("span", "shapes-operator", symbol);

  function refresh() {
    panel.replaceChildren(
      equation(
        "가중치의 그래디언트: W와 같은 모양",
        [
          block(`deltaᵀ (${outputs}, ${batch})`, outputs, batch, "bias"),
          operator("@"),
          block(`X (${batch}, ${inputs})`, batch, inputs, "input"),
          operator("="),
          block(`dL/dW (${outputs}, ${inputs})`, outputs, inputs, "weight"),
        ],
        `안쪽의 ${batch}와 ${batch}가 맞고, 바깥의 (${outputs}, ${inputs})가 W의 모양이에요.`,
      ),
      equation(
        "입력의 그래디언트: X와 같은 모양",
        [
          block(`delta (${batch}, ${outputs})`, batch, outputs, "bias"),
          operator("@"),
          block(`W (${outputs}, ${inputs})`, outputs, inputs, "weight"),
          operator("="),
          block(`dL/dX (${batch}, ${inputs})`, batch, inputs, "input"),
        ],
        `안쪽의 ${outputs}와 ${outputs}가 맞고, 바깥의 (${batch}, ${inputs})가 X의 모양이에요.`,
      ),
      equation(
        "편향의 그래디언트: b와 같은 모양",
        [block(`delta (${batch}, ${outputs})`, batch, outputs, "bias"), operator("→ 세로로 더하기 →"), block(`dL/db (${outputs},)`, 1, outputs, "output")],
        `데이터 ${batch}개의 몫을 더해서 원소 ${outputs}개가 남아요.`,
      ),
    );
  }

  const sliders = [
    ["데이터의 수 N", () => batch, (value) => (batch = value)],
    ["입력의 수 n", () => inputs, (value) => (inputs = value)],
    ["출력의 수 m", () => outputs, (value) => (outputs = value)],
  ];
  for (const [label, read, write] of sliders) {
    createSlider(container, {
      label,
      minimum: 1,
      maximum: 8,
      step: 1,
      value: read(),
      onInput(value) {
        write(value);
        refresh();
      },
    });
  }
  refresh();
}
