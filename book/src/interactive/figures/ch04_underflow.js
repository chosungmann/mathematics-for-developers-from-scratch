// 4장: 작은 확률을 거듭 곱하면 0이 되지만, 로그를 더하면 멀쩡하다.
// 자바스크립트의 숫자도 파이썬의 float와 같은 64비트 부동소수점이라 같은 일이 일어난다.
// (examples/ch04/test_ch04.py: 0.1을 324번 곱하면 처음 0이 된다.)

import { createPanel, createSlider, formatNumber, htmlElement } from "../figure.js";

export function mount(container) {
  let probability = 0.1;
  let count = 100;

  const panel = createPanel(container);
  panel.classList.add("underflow-figure");
  const productLabel = htmlElement("div", "underflow-label", "그대로 곱하기");
  const product = htmlElement("div", "underflow-value");
  const productNote = htmlElement("div", "underflow-note");
  const sumLabel = htmlElement("div", "underflow-label", "로그를 더하기");
  const sum = htmlElement("div", "underflow-value");
  const sumNote = htmlElement("div", "underflow-note");
  panel.append(productLabel, product, productNote, sumLabel, sum, sumNote);

  function refresh() {
    let multiplied = 1;
    let added = 0;
    for (let index = 0; index < count; index++) {
      multiplied *= probability;
      added += Math.log(probability);
    }
    const shown = formatNumber(probability, 2);
    product.textContent = multiplied === 0 ? "0" : multiplied.toExponential(3).replace("-", "−");
    product.classList.toggle("underflow-lost", multiplied === 0);
    productNote.textContent =
      multiplied === 0
        ? `${count}번 곱했더니, 담을 수 있는 가장 작은 수보다 작아져서 0이 됐어요. 정보가 사라졌어요.`
        : `${shown} × ${shown} × … (${count}번)`;
    sum.textContent = formatNumber(added, 2);
    sumNote.textContent = `log(${shown}) + log(${shown}) + … (${count}번). 다루기 편한 크기의 수예요.`;
  }

  createSlider(container, {
    label: "확률 하나의 값",
    minimum: 0.05,
    maximum: 0.95,
    step: 0.05,
    value: probability,
    onInput(value) {
      probability = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "곱하는 횟수",
    minimum: 1,
    maximum: 1000,
    step: 1,
    value: count,
    onInput(value) {
      count = value;
      refresh();
    },
  });
  refresh();
}
