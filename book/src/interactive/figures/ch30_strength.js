// 30장: 규제의 세기를 바꾸며 과적합한 곡선이 펴지는 것을 본다.
// 위 그림: 학습 데이터 12개(파란 점), 진짜 곡선 sin(πx)(회색), 9차 다항식(주황).
// 아래 그림: 규제의 세기에 따른 학습 오차(파랑)와 새 데이터에서의 오차(주황).
// 다항식의 계수는 examples/ch30/overfit_polynomial.py의 fit과 같은 문제를 푼다:
// 제곱 오차 + λ × (계수의 제곱의 합)을 가장 작게 한다.
// 데이터는 그 예제의 train_x, train_y를 소수점 넷째 자리까지 옮긴 것이다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

export const TRAIN_X = [-0.9945, -0.9669, -0.9181, -0.4604, 0.0872, 0.2133, 0.2739, 0.459, 0.6265, 0.6317, 0.8255, 0.8701];
export const TRAIN_Y = [-0.4822, -0.1474, -0.5038, -1.1387, 0.1618, 0.5577, 0.8405, 1.2002, 0.8963, 1.1889, 0.3881, 0.467];
const DEGREE = 9;
const NOISE_VARIANCE = 0.04;

const truth = (x) => Math.sin(Math.PI * x);
const powers = (x) => Array.from({ length: DEGREE + 1 }, (unused, power) => x ** power);
const evaluate = (weights, x) => weights.reduce((sum, weight, power) => sum + weight * x ** power, 0);

// 하우스홀더 변환으로 최소제곱 문제 min |A w - b|²을 푼다. 행렬을 직접 뒤집는 것보다
// 반올림 오차에 훨씬 강하다.
function leastSquares(matrix, targets) {
  const rows = matrix.length;
  const columns = matrix[0].length;
  const a = matrix.map((row) => row.slice());
  const b = targets.slice();
  for (let column = 0; column < columns; column++) {
    let norm = 0;
    for (let row = column; row < rows; row++) {
      norm += a[row][column] ** 2;
    }
    norm = Math.sqrt(norm);
    if (norm === 0) {
      continue;
    }
    const alpha = a[column][column] > 0 ? -norm : norm;
    const vector = new Array(rows).fill(0);
    vector[column] = a[column][column] - alpha;
    for (let row = column + 1; row < rows; row++) {
      vector[row] = a[row][column];
    }
    let scale = 0;
    for (let row = column; row < rows; row++) {
      scale += vector[row] ** 2;
    }
    for (let other = column; other < columns; other++) {
      let dot = 0;
      for (let row = column; row < rows; row++) {
        dot += vector[row] * a[row][other];
      }
      for (let row = column; row < rows; row++) {
        a[row][other] -= (2 * dot * vector[row]) / scale;
      }
    }
    let dot = 0;
    for (let row = column; row < rows; row++) {
      dot += vector[row] * b[row];
    }
    for (let row = column; row < rows; row++) {
      b[row] -= (2 * dot * vector[row]) / scale;
    }
  }
  const weights = new Array(columns).fill(0);
  for (let column = columns - 1; column >= 0; column--) {
    let total = b[column];
    for (let other = column + 1; other < columns; other++) {
      total -= a[column][other] * weights[other];
    }
    weights[column] = total / a[column][column];
  }
  return weights;
}

// 세기 strength로 9차 다항식을 맞춘다. 벌점은 행을 덧붙여서 넣는다.
export function fit(strength) {
  const matrix = TRAIN_X.map(powers);
  const targets = TRAIN_Y.slice();
  for (let index = 0; index <= DEGREE; index++) {
    const row = new Array(DEGREE + 1).fill(0);
    row[index] = Math.sqrt(strength);
    matrix.push(row);
    targets.push(0);
  }
  return leastSquares(matrix, targets);
}

// 학습 오차, 새 데이터에서의 오차의 기댓값, 계수의 크기를 구한다.
export function measure(weights) {
  let training = 0;
  TRAIN_X.forEach((x, index) => {
    training += (evaluate(weights, x) - TRAIN_Y[index]) ** 2 / TRAIN_X.length;
  });
  let fresh = NOISE_VARIANCE;
  for (let index = 0; index < 200; index++) {
    const x = -1 + (2 * index) / 199;
    fresh += (evaluate(weights, x) - truth(x)) ** 2 / 200;
  }
  const size = Math.sqrt(weights.reduce((sum, weight) => sum + weight ** 2, 0));
  return { training, fresh, size };
}

export function mount(container) {
  let exponent = -8;

  const plane = createPlane(container, { xRange: [-1.05, 1.05], yRange: [-2.5, 2.5], aspectRatio: 1.8 });
  plane.addCurve(truth, { color: COLORS.muted });
  let weights = fit(10 ** exponent);
  const curve = plane.addCurve((x) => evaluate(weights, x), { color: COLORS.orange });
  TRAIN_X.forEach((x, index) => plane.addPoint({ x, y: TRAIN_Y[index], color: COLORS.blue }));
  const fitReadout = createReadout(container);

  // 세로축을 그리지 않는다(가로의 0은 λ = 1일 뿐 특별한 자리가 아니다). 위쪽 끝이 오차 0.5다.
  const errors = createPlane(container, { xRange: [-8.2, 2.2], yRange: [0, 0.5], aspectRatio: 2.6, numberLine: true });
  const trainingPath = errors.addPath({ color: COLORS.blue, width: 2, dots: false });
  const freshPath = errors.addPath({ color: COLORS.orange, width: 2, dots: false });
  const marker = errors.addSegment({ color: COLORS.ink, dashed: true, width: 1.5 });
  errors.addLabel({ x: -8, y: 0.44, text: "주황: 새 데이터에서의 오차.  파랑: 학습 오차.  가로축: λ가 10의 몇 제곱인가", color: COLORS.muted });
  const trainingPoints = [];
  const freshPoints = [];
  for (let step = -80; step <= 20; step++) {
    const measured = measure(fit(10 ** (step / 10)));
    trainingPoints.push([step / 10, Math.min(measured.training, 0.5)]);
    freshPoints.push([step / 10, Math.min(measured.fresh, 0.5)]);
  }
  trainingPath.set(trainingPoints);
  freshPath.set(freshPoints);
  const errorReadout = createReadout(container);

  function draw() {
    weights = fit(10 ** exponent);
    curve.update();
    marker.set(exponent, 0, exponent, 0.5);
    const { training, fresh, size } = measure(weights);
    fitReadout.set(`λ = ${(10 ** exponent).toExponential(1)}:  계수의 크기 ${formatNumber(size, 2)}`);
    errorReadout.set(`학습 오차 ${formatNumber(training, 4)}   새 데이터에서의 오차 ${formatNumber(fresh, 4)}   (잡음만의 오차 0.04)`);
  }

  createSlider(container, {
    label: "규제의 세기 λ",
    minimum: -8,
    maximum: 2,
    step: 0.1,
    value: exponent,
    format: (value) => `10^${formatNumber(value, 1)}`,
    onInput(value) {
      exponent = value;
      draw();
    },
  });
  draw();
}
