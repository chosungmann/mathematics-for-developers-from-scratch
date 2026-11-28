// 29장: 층을 쌓으며 값의 크기가 어떻게 변하는지 본다.
// 폭이 64인 ReLU 층 12개에 표준 정규분포의 입력 64개를 넣고, 층마다 값의 크기
// (제곱의 평균의 제곱근)를 잰다. 세로축은 그 크기의 상용로그다.
// 가중치의 표준편차는 (슬라이더의 값) / sqrt(64)이다. 슬라이더가 sqrt(2) = 1.41이면
// 본문의 sqrt(2 / n)이 된다. 식은 examples/ch29의 forward_sizes, normalized_sizes와 같다.

import { COLORS, createButton, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const WIDTH = 64;
const DEPTH = 12;
const SAMPLES = 64;

// 씨앗이 같으면 늘 같은 수열을 내는 간단한 난수 생성기.
function createRandom(seed) {
  let state = seed;
  return () => {
    state = (state + 0x6d2b79f5) | 0;
    let value = Math.imul(state ^ (state >>> 15), 1 | state);
    value = (value + Math.imul(value ^ (value >>> 7), 61 | value)) ^ value;
    return ((value ^ (value >>> 14)) >>> 0) / 4294967296;
  };
}

export function mount(container) {
  const random = createRandom(29);
  const normal = () => Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random());
  // 표준편차가 1인 가중치와 입력을 한 번만 뽑아 두고, 슬라이더의 값은 곱해서 쓴다.
  const inputs = Array.from({ length: SAMPLES }, () => Float64Array.from({ length: WIDTH }, normal));
  const weights = Array.from({ length: DEPTH }, () => Float64Array.from({ length: WIDTH * WIDTH }, normal));

  let gain = 1;
  let normalize = false;

  const plane = createPlane(container, { xRange: [0, DEPTH + 0.5], yRange: [-4.5, 4.5], aspectRatio: 1.7 });
  const level = plane.addSegment({ color: COLORS.muted, dashed: true });
  level.set(0, 0, DEPTH + 0.5, 0);
  const path = plane.addPath({ color: COLORS.orange, width: 2.5 });
  plane.addLabel({ x: 0.1, y: 4, text: "값의 크기 (10의 몇 제곱)", color: COLORS.muted });
  const ruleReadout = createReadout(container);
  const sizeReadout = createReadout(container);

  function sizes() {
    const deviation = gain / Math.sqrt(WIDTH);
    let values = inputs;
    const result = [];
    for (const weight of weights) {
      let total = 0;
      values = values.map((row) => {
        const next = new Float64Array(WIDTH);
        for (let output = 0; output < WIDTH; output++) {
          let sum = 0;
          for (let input = 0; input < WIDTH; input++) {
            sum += weight[output * WIDTH + input] * row[input];
          }
          next[output] = deviation * sum;
        }
        if (normalize) {
          // 층 정규화: 샘플 하나 안에서 평균을 빼고 표준편차로 나눈다.
          const mean = next.reduce((accumulated, value) => accumulated + value, 0) / WIDTH;
          const variance = next.reduce((accumulated, value) => accumulated + (value - mean) ** 2, 0) / WIDTH;
          for (let index = 0; index < WIDTH; index++) {
            next[index] = (next[index] - mean) / Math.sqrt(variance + 1e-5);
          }
        }
        for (let index = 0; index < WIDTH; index++) {
          next[index] = Math.max(0, next[index]);
          total += next[index] ** 2;
        }
        return next;
      });
      result.push(Math.sqrt(total / (SAMPLES * WIDTH)));
    }
    return result;
  }

  function draw() {
    const result = sizes();
    path.set(result.map((size, index) => [index + 1, Math.log10(Math.max(size, 1e-300))]));
    const perLayer = (result[DEPTH - 1] / result[0]) ** (1 / (DEPTH - 1));
    ruleReadout.set(
      `가중치의 표준편차 = ${formatNumber(gain, 2)} / √64 = ${formatNumber(gain / Math.sqrt(WIDTH), 3)}.  정규화가 없을 때의 이론: 층마다 ${formatNumber(gain / Math.SQRT2, 2)}배`,
    );
    sizeReadout.set(
      `1층 ${result[0].toPrecision(3)}  →  ${DEPTH}층 ${result[DEPTH - 1].toPrecision(3)}  (잰 값: 층마다 약 ${formatNumber(perLayer, 2)}배)${normalize ? "  층 정규화 켜짐" : ""}`,
    );
  }

  const slider = createSlider(container, {
    label: "표준편차 × √n",
    minimum: 0.3,
    maximum: 3,
    step: 0.01,
    value: gain,
    onInput(value) {
      gain = value;
      draw();
    },
  });
  createButton(container, {
    label: "√2로 (본문의 규칙)",
    onClick() {
      gain = 1.41;
      slider.set(gain);
      draw();
    },
  });
  const toggle = createButton(container, {
    label: "층 정규화 켜기",
    onClick() {
      normalize = !normalize;
      toggle.textContent = normalize ? "층 정규화 끄기" : "층 정규화 켜기";
      toggle.setAttribute("aria-pressed", String(normalize));
      draw();
    },
  });
  toggle.setAttribute("aria-pressed", "false");
  draw();
}
