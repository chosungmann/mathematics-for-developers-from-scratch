// 26장: 정규분포를 움직여 데이터에 맞춘다.
// 주황 점이 데이터, 곡선이 후보 분포다. 점에서 곡선까지의 세로선 길이가 그 데이터의 밀도이고,
// 로그 가능도는 밀도의 로그를 모두 더한 것이다.
// 식은 examples/ch26/fit_normal.py의 normal_log_likelihood와 같다.

import { COLORS, createButton, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const DATA = [3.1, 3.8, 4.2, 4.5, 4.9, 5.3, 5.6, 6.6];

export function mount(container) {
  const state = { mean: 2, deviation: 1.5 };
  const count = DATA.length;
  const bestMean = DATA.reduce((sum, value) => sum + value, 0) / count;
  const bestDeviation = Math.sqrt(DATA.reduce((sum, value) => sum + (value - bestMean) ** 2, 0) / count);

  const density = (x, mean = state.mean, deviation = state.deviation) =>
    Math.exp(-((x - mean) ** 2) / (2 * deviation ** 2)) / (deviation * Math.sqrt(2 * Math.PI));
  const logLikelihood = (mean, deviation) =>
    DATA.reduce((sum, value) => sum + Math.log(density(value, mean, deviation)), 0);
  const bestScore = logLikelihood(bestMean, bestDeviation);

  const plane = createPlane(container, { xRange: [0, 9], yRange: [0, 0.9], aspectRatio: 1.8 });
  const stems = DATA.map(() => plane.addSegment({ color: COLORS.orange, width: 2 }));
  const curve = plane.addCurve((x) => density(x), { color: COLORS.blue });
  DATA.forEach((value) => plane.addPoint({ x: value, y: 0, color: COLORS.orange }));
  const scoreReadout = createReadout(container);
  const hintReadout = createReadout(container);

  function draw() {
    curve.update();
    DATA.forEach((value, index) => stems[index].set(value, 0, value, density(value)));
    const score = logLikelihood(state.mean, state.deviation);
    scoreReadout.set(
      `평균 ${formatNumber(state.mean, 2)}, 표준편차 ${formatNumber(state.deviation, 2)}:  로그 가능도 ${formatNumber(score, 2)}`,
    );
    hintReadout.set(
      `가장 클 때의 값 ${formatNumber(bestScore, 2)}까지 ${formatNumber(bestScore - score, 2)} 남았어요.  데이터의 평균 ${formatNumber(bestMean, 2)}, 표준편차 ${formatNumber(bestDeviation, 2)}`,
    );
  }

  const meanSlider = createSlider(container, {
    label: "평균 μ",
    minimum: 1,
    maximum: 8,
    step: 0.05,
    value: state.mean,
    onInput(value) {
      state.mean = value;
      draw();
    },
  });
  const deviationSlider = createSlider(container, {
    label: "표준편차 σ",
    minimum: 0.5,
    maximum: 3,
    step: 0.01,
    value: state.deviation,
    onInput(value) {
      state.deviation = value;
      draw();
    },
  });
  createButton(container, {
    label: "데이터의 평균과 표준편차로",
    onClick() {
      state.mean = Math.round(bestMean * 20) / 20;
      state.deviation = Math.round(bestDeviation * 100) / 100;
      meanSlider.set(state.mean);
      deviationSlider.set(state.deviation);
      draw();
    },
  });
  draw();
}
