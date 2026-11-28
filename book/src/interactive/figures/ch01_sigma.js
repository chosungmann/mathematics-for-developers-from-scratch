// 1장: 합 기호와 for 문을 나란히 놓고 한 단계씩 실행한다.
// 계산은 examples/ch01/sum_as_loop.py와 같다: i를 1부터 n까지, i의 제곱을 더한다.

import { createButton, createPanel, createSlider, htmlElement } from "../figure.js";

export function mount(container) {
  let upperLimit = 4;
  let step = 0; // 지금까지 끝낸 반복의 수. 0이면 아직 시작 전이다.

  const panel = createPanel(container);
  panel.classList.add("sigma-figure");

  const formula = htmlElement("div", "sigma-formula");
  const limits = htmlElement("div", "sigma-limits");
  const upper = htmlElement("div", "sigma-upper");
  const symbol = htmlElement("div", "sigma-symbol", "Σ");
  const lower = htmlElement("div", "sigma-lower");
  limits.append(upper, symbol, lower);
  const body = htmlElement("div", "sigma-body");
  body.innerHTML = "<i>i</i><sup>2</sup>";
  const current = htmlElement("div", "sigma-current");
  formula.append(limits, body, current);

  const code = htmlElement("pre", "sigma-code");
  const lines = [
    htmlElement("div", "", "total = 0"),
    htmlElement("div"),
    htmlElement("div", "", "    total += i ** 2"),
  ];
  code.append(...lines);

  const trace = htmlElement("ol", "sigma-trace");
  panel.append(formula, code, trace);

  function refresh() {
    upper.textContent = String(upperLimit);
    lower.textContent = "i = 1";
    lines[1].textContent = `for i in range(1, ${upperLimit} + 1):`;
    for (const line of lines) {
      line.classList.remove("sigma-active");
    }

    trace.replaceChildren();
    let total = 0;
    for (let i = 1; i <= step; i++) {
      const before = total;
      total += i * i;
      const item = htmlElement("li", "", `i = ${i}:  ${before} + ${i}² = ${before} + ${i * i} = ${total}`);
      trace.append(item);
    }

    if (step === 0) {
      lines[0].classList.add("sigma-active");
      current.textContent = "아직 아무것도 더하지 않았어요. total = 0";
    } else if (step < upperLimit) {
      lines[2].classList.add("sigma-active");
      current.textContent = `지금 i = ${step}.  total = ${total}`;
    } else {
      current.textContent = `끝났어요. 합은 ${total}`;
    }
    nextButton.disabled = step >= upperLimit;
  }

  createSlider(container, {
    label: "어디까지 (n)",
    minimum: 1,
    maximum: 8,
    step: 1,
    value: upperLimit,
    onInput(value) {
      upperLimit = value;
      step = 0;
      refresh();
    },
  });
  const nextButton = createButton(container, {
    label: "한 단계",
    onClick() {
      step = Math.min(upperLimit, step + 1);
      refresh();
    },
  });
  createButton(container, {
    label: "끝까지",
    onClick() {
      step = upperLimit;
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
