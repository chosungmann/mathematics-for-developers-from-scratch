// 27장: 온도를 바꾸며 소프트맥스의 출력과 그 엔트로피를 본다.
// 점수는 (2, 1, 0.5, 0, -1)로 고정이고, softmax(점수 / T)를 막대로 그린다.
// 식은 examples/ch27/temperature.py의 softmax와 같다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const SCORES = [2, 1, 0.5, 0, -1];

export function mount(container) {
  let temperature = 1;

  const plane = createPlane(container, { xRange: [0, 6], yRange: [0, 1.1], aspectRatio: 1.9 });
  const bars = SCORES.map(() => plane.addPolygon({ color: COLORS.blue, fill: "#bfdbfe" }));
  const labels = SCORES.map((score, index) => plane.addLabel({ x: index + 0.7, y: 0, text: "", color: COLORS.blue }));
  const distributionReadout = createReadout(container);
  const entropyReadout = createReadout(container);

  function draw() {
    const scaled = SCORES.map((score) => score / temperature);
    const largest = Math.max(...scaled);
    const shifted = scaled.map((value) => Math.exp(value - largest));
    const total = shifted.reduce((sum, value) => sum + value, 0);
    const distribution = shifted.map((value) => value / total);
    distribution.forEach((chance, index) => {
      bars[index].set([
        [index + 0.65, 0],
        [index + 0.65, chance],
        [index + 1.35, chance],
        [index + 1.35, 0],
      ]);
      labels[index].set(formatNumber(chance, 3), index + 0.7, chance);
    });
    const entropy = distribution.reduce((sum, chance) => (chance > 0 ? sum - chance * Math.log2(chance) : sum), 0);
    distributionReadout.set(`점수 (2, 1, 0.5, 0, −1)을 T = ${formatNumber(temperature, 2)}로 나눠 소프트맥스`);
    entropyReadout.set(
      `엔트로피 ${formatNumber(entropy, 3)} 비트 (가장 클 때 ${formatNumber(Math.log2(SCORES.length), 3)}).  실질적인 선택지 2^엔트로피 = ${formatNumber(2 ** entropy, 2)}개`,
    );
  }

  createSlider(container, {
    label: "온도 T",
    minimum: 0.1,
    maximum: 5,
    step: 0.05,
    value: temperature,
    onInput(value) {
      temperature = value;
      draw();
    },
  });
  draw();
}
