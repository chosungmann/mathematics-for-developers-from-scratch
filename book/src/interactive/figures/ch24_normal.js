// 24장: 정규분포의 평균과 표준편차를 바꾸고 표본을 뽑아 본다.
// 곡선은 확률 밀도, 진한 띠는 평균에서 표준편차 한 배 안, 막대는 뽑은 표본의 히스토그램이다.
// 밀도의 식은 examples/ch24/normal_density.py의 normal_density와 같다.

import { COLORS, createButton, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const BIN_WIDTH = 0.25;
const BINS = 48;
const LEFT = -6;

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
  const state = { mean: 0, deviation: 1 };
  const random = createRandom(24);
  let samples = [];

  const density = (x) =>
    Math.exp(-((x - state.mean) ** 2) / (2 * state.deviation ** 2)) / (state.deviation * Math.sqrt(2 * Math.PI));

  const plane = createPlane(container, { xRange: [LEFT, -LEFT], yRange: [0, 1.4], aspectRatio: 1.7 });
  const band = plane.addPolygon({ color: COLORS.blue, fill: "#bfdbfe", opacity: 0.7 });
  const bars = Array.from({ length: BINS }, () => plane.addPolygon({ color: COLORS.orange, fill: "#fed7aa", opacity: 0.7 }));
  const curve = plane.addCurve(density, { color: COLORS.blue });
  const densityReadout = createReadout(container);
  const sampleReadout = createReadout(container);

  function draw() {
    const points = [[state.mean - state.deviation, 0]];
    for (let index = 0; index <= 40; index++) {
      const x = state.mean - state.deviation + (2 * state.deviation * index) / 40;
      points.push([x, density(x)]);
    }
    points.push([state.mean + state.deviation, 0]);
    band.set(points);
    curve.update();

    const counts = new Array(BINS).fill(0);
    for (const sample of samples) {
      const bin = Math.floor((sample - LEFT) / BIN_WIDTH);
      if (bin >= 0 && bin < BINS) {
        counts[bin] += 1;
      }
    }
    counts.forEach((count, index) => {
      const height = samples.length === 0 ? 0 : Math.min(1.4, count / (samples.length * BIN_WIDTH));
      const left = LEFT + index * BIN_WIDTH;
      bars[index].set([
        [left, 0],
        [left, height],
        [left + BIN_WIDTH, height],
        [left + BIN_WIDTH, 0],
      ]);
    });
    densityReadout.set(
      `평균 ${formatNumber(state.mean, 1)}, 표준편차 ${formatNumber(state.deviation, 1)}.  꼭대기의 높이 ${formatNumber(density(state.mean), 3)}.  파란 띠의 넓이 0.683`,
    );
    if (samples.length === 0) {
      sampleReadout.set("버튼을 눌러 이 분포에서 표본을 뽑아 보세요.");
      return;
    }
    const average = samples.reduce((sum, sample) => sum + sample, 0) / samples.length;
    const variance = samples.reduce((sum, sample) => sum + (sample - average) ** 2, 0) / samples.length;
    const inside = samples.filter((sample) => Math.abs(sample - state.mean) < state.deviation).length / samples.length;
    sampleReadout.set(
      `표본 ${samples.length}개: 평균 ${formatNumber(average, 2)}, 표준편차 ${formatNumber(Math.sqrt(variance), 2)}, 파란 띠 안의 비율 ${formatNumber(inside, 3)}`,
    );
  }

  function drawSamples(count) {
    for (let index = 0; index < count; index++) {
      // 표준 정규분포에서 뽑아 평균과 표준편차로 옮긴다.
      const standard = Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random());
      samples.push(state.mean + state.deviation * standard);
    }
    draw();
  }

  createSlider(container, {
    label: "평균 μ",
    minimum: -3,
    maximum: 3,
    step: 0.1,
    value: state.mean,
    onInput(value) {
      state.mean = value;
      samples = [];
      draw();
    },
  });
  createSlider(container, {
    label: "표준편차 σ",
    minimum: 0.3,
    maximum: 3,
    step: 0.1,
    value: state.deviation,
    onInput(value) {
      state.deviation = value;
      samples = [];
      draw();
    },
  });
  createButton(container, { label: "10개 뽑기", onClick: () => drawSamples(10) });
  createButton(container, { label: "1000개 뽑기", onClick: () => drawSamples(1000) });
  createButton(container, {
    label: "지우기",
    onClick() {
      samples = [];
      draw();
    },
  });
  draw();
}
