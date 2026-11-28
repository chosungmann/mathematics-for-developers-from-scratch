// 2장: 16개의 비트를 켜고 끄며 float16 값을 만든다.
// 비트를 값으로 바꾸는 규칙은 examples/ch02/test_ch02.py의 decode_float16과 같고,
// 그 테스트가 NumPy의 float16과 같은 값을 내는지 확인한다.

import { createButton, createPanel, htmlElement } from "../figure.js";

const EXPONENT_BITS = 5;
const FRACTION_BITS = 10;
const BIAS = 15;

function fieldOf(index) {
  if (index === 0) {
    return "sign";
  }
  return index <= EXPONENT_BITS ? "exponent" : "fraction";
}

// 사람이 읽기 좋은 십진 표기. 아주 작거나 큰 값은 지수 표기를 쓴다.
function show(value) {
  if (Number.isNaN(value)) {
    return "nan (숫자가 아님)";
  }
  if (!Number.isFinite(value)) {
    return value > 0 ? "inf (무한대)" : "−inf (음의 무한대)";
  }
  if (value === 0) {
    return Object.is(value, -0) ? "−0" : "0";
  }
  const magnitude = Math.abs(value);
  const text = magnitude < 1e-4 ? value.toExponential(6) : String(Number(value.toPrecision(12)));
  return text.replace("-", "−");
}

export function mount(container) {
  // 5.5에서 시작한다.
  const bits = "0100010110000000".split("").map(Number);

  const panel = createPanel(container);
  panel.classList.add("float-figure");
  const row = htmlElement("div", "float-bits");
  const buttons = bits.map((_, index) => {
    const button = htmlElement("button", `float-bit float-${fieldOf(index)}`);
    button.type = "button";
    button.addEventListener("click", () => {
      bits[index] = 1 - bits[index];
      refresh();
    });
    row.append(button);
    return button;
  });
  const legend = htmlElement("div", "float-legend");
  legend.append(
    htmlElement("span", "float-sign", "부호 1비트"),
    htmlElement("span", "float-exponent", "지수 5비트"),
    htmlElement("span", "float-fraction", "가수 10비트"),
  );
  const steps = htmlElement("div", "float-steps");
  const value = htmlElement("div", "float-value");
  const gap = htmlElement("div", "float-gap");
  panel.append(row, legend, steps, value, gap);

  function refresh() {
    bits.forEach((bit, index) => {
      buttons[index].textContent = String(bit);
      buttons[index].setAttribute("aria-pressed", bit === 1 ? "true" : "false");
      buttons[index].setAttribute("aria-label", `${index + 1}번째 비트, 지금 ${bit}`);
    });
    const sign = bits[0] === 1 ? -1 : 1;
    const exponent = parseInt(bits.slice(1, 1 + EXPONENT_BITS).join(""), 2);
    const fraction = parseInt(bits.slice(1 + EXPONENT_BITS).join(""), 2);
    const signText = `부호: ${bits[0]} → ${sign > 0 ? "+" : "−"}`;

    let result;
    let lines;
    let gapText;
    if (exponent === 2 ** EXPONENT_BITS - 1) {
      result = fraction === 0 ? sign * Infinity : NaN;
      lines = [
        signText,
        `지수: ${exponent} (다섯 비트가 모두 1) → 특별한 값을 뜻해요`,
        fraction === 0 ? "가수: 0 → 무한대" : `가수: ${fraction} (0이 아님) → 숫자가 아님`,
      ];
      gapText = "지수 칸이 모두 1이면 보통 숫자가 아니에요.";
    } else if (exponent === 0) {
      result = sign * (fraction / 2 ** FRACTION_BITS) * 2 ** (1 - BIAS);
      lines = [
        signText,
        "지수: 0 (다섯 비트가 모두 0) → 0에 아주 가까운 수를 위한 특별한 칸이에요",
        `가수: 0 + ${fraction} / 1024 = ${fraction / 2 ** FRACTION_BITS}  (1을 더하지 않아요)`,
      ];
      gapText = `이 근처에서 이웃한 수와의 간격: ${show(2 ** (1 - BIAS - FRACTION_BITS))}`;
    } else {
      const significand = 1 + fraction / 2 ** FRACTION_BITS;
      result = sign * significand * 2 ** (exponent - BIAS);
      lines = [
        signText,
        `지수: ${exponent} − 15 = ${exponent - BIAS} → 2의 ${exponent - BIAS}제곱 = ${show(2 ** (exponent - BIAS))}`,
        `가수: 1 + ${fraction} / 1024 = ${significand}`,
      ];
      gapText = `바로 다음으로 큰 수와의 간격: ${show(2 ** (exponent - BIAS - FRACTION_BITS))}`;
    }
    steps.replaceChildren(...lines.map((line) => htmlElement("div", "", line)));
    value.textContent = `값: ${show(result)}`;
    gap.textContent = gapText;
  }

  function preset(label, pattern) {
    createButton(container, {
      label,
      onClick() {
        pattern.split("").forEach((bit, index) => {
          bits[index] = Number(bit);
        });
        refresh();
      },
    });
  }
  preset("5.5", "0100010110000000");
  preset("0.1에 가장 가까운 수", "0010111001100110");
  preset("1", "0011110000000000");
  preset("가장 큰 수", "0111101111111111");
  preset("가장 작은 양수", "0000000000000001");
  preset("무한대", "0111110000000000");
  refresh();
}
