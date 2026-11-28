// 36장: 비트 수를 줄이며 양자화의 오차가 어떻게 퍼지는지 본다.
// 위 그림: 가중치 5,000개(표준 정규분포)의 히스토그램과, 그 위에 놓인 눈금(주황 세로선).
// 아래 그림: 되돌린 값에서 원래 값을 뺀 오차의 히스토그램.
// 식은 examples/ch36/quantize.py의 quantize, dequantize와 같다(영점은 0).

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const COUNT = 5000;
const BINS = 60;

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

// 값 하나를 bits비트의 칸 번호로 바꿨다가 되돌린다. 범위는 ±limit.
// JS의 Math.round는 .5를 위로 올리지만 NumPy는 짝수 쪽으로 보낸다. 같은 결과가 나오게 맞춘다.
export function roundTrip(value, bits, limit) {
  const highest = 2 ** (bits - 1) - 1;
  const lowest = -(2 ** (bits - 1));
  const scale = limit / highest;
  const scaled = value / scale;
  let number = Math.round(scaled);
  if (Math.abs(scaled - Math.trunc(scaled)) === 0.5 && number % 2 !== 0) {
    number -= 1;
  }
  number = Math.max(lowest, Math.min(highest, number));
  return { number, restored: scale * number, scale };
}

export function mount(container) {
  const random = createRandom(36);
  const samples = Array.from({ length: COUNT }, () => Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random()));
  let bits = 4;
  let limit = 4;

  const values = createPlane(container, { xRange: [-4.2, 4.2], yRange: [0, 0.55], aspectRatio: 2.4, numberLine: true });
  const valueBars = Array.from({ length: BINS }, () => values.addPolygon({ color: COLORS.blue, fill: "#bfdbfe", opacity: 0.8 }));
  const levels = Array.from({ length: 64 }, () => values.addSegment({ color: COLORS.orange, width: 1.5 }));
  values.addLabel({ x: -4.1, y: 0.48, text: "가중치의 분포와 눈금(주황)", color: COLORS.muted });
  const errors = createPlane(container, { xRange: [-1.6, 1.6], yRange: [0, 1.1], aspectRatio: 3, numberLine: true });
  const errorBars = Array.from({ length: BINS }, () => errors.addPolygon({ color: COLORS.red, fill: "#fecaca", opacity: 0.8 }));
  errors.addLabel({ x: -1.55, y: 0.95, text: "오차의 분포 (되돌린 값 − 원래 값)", color: COLORS.muted });
  const stepReadout = createReadout(container);
  const errorReadout = createReadout(container);

  function histogram(bars, data, minimum, maximum, height) {
    const counts = new Array(BINS).fill(0);
    const width = (maximum - minimum) / BINS;
    for (const value of data) {
      const bin = Math.floor((value - minimum) / width);
      if (bin >= 0 && bin < BINS) {
        counts[bin] += 1;
      }
    }
    const tallest = Math.max(...counts, 1);
    counts.forEach((count, index) => {
      const left = minimum + index * width;
      const top = (height * count) / tallest;
      bars[index].set([
        [left, 0],
        [left, top],
        [left + width, top],
        [left + width, 0],
      ]);
    });
  }

  histogram(valueBars, samples, -4.2, 4.2, 0.42);

  function draw() {
    const scale = limit / (2 ** (bits - 1) - 1);
    const lowest = -(2 ** (bits - 1));
    const count = 2 ** bits;
    levels.forEach((segment, index) => {
      const position = scale * (lowest + index);
      // 눈금이 64개를 넘으면(7, 8비트) 촘촘해서 구분되지 않으므로 그리지 않는다.
      if (count <= 64 && index < count && Math.abs(position) <= 4.2) {
        segment.set(position, 0, position, 0.44);
      } else {
        segment.set(0, 0, 0, 0);
      }
    });
    const differences = samples.map((value) => roundTrip(value, bits, limit).restored - value);
    histogram(errorBars, differences, -1.6, 1.6, 0.85);
    const size = Math.sqrt(differences.reduce((sum, value) => sum + value * value, 0) / COUNT);
    const clipped = samples.filter((value) => value > limit || value < scale * lowest).length;
    stepReadout.set(
      `${bits}비트: 칸 ${count}개, 범위 ±${formatNumber(limit, 1)}, 눈금 간격 ${formatNumber(scale, 4)}.  범위 밖이라 잘린 값 ${clipped}개`,
    );
    errorReadout.set(`오차의 크기 ${formatNumber(size, 4)}  (눈금 간격 / √12 = ${formatNumber(scale / Math.sqrt(12), 4)})`);
  }

  createSlider(container, {
    label: "비트 수",
    minimum: 2,
    maximum: 8,
    step: 1,
    value: bits,
    format: (value) => `${value}비트`,
    onInput(value) {
      bits = value;
      draw();
    },
  });
  createSlider(container, {
    label: "범위 ±",
    minimum: 0.5,
    maximum: 4,
    step: 0.1,
    value: limit,
    onInput(value) {
      limit = value;
      draw();
    },
  });
  draw();
}
