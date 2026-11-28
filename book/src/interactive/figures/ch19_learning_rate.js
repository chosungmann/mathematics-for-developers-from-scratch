// 19장: 포물선 f(x) = x²에서 학습률에 따라 걸음이 어떻게 달라지는지 본다.
// 기울기가 2x이므로 한 걸음마다 x는 (1 − 2η)배가 된다
// (examples/ch19/test_ch19.py가 확인한다).

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const STEPS = 12;

export function mount(container) {
  let learningRate = 0.1;
  let start = 1.8;

  const plane = createPlane(container, { xRange: [-2.4, 2.4], yRange: [-0.5, 5.5], aspectRatio: 1.6 });
  plane.addCurve((x) => x * x, { color: COLORS.blue });
  const trail = plane.addPath({ color: COLORS.orange });
  const factorReadout = createReadout(container);
  const valuesReadout = createReadout(container);
  const verdict = createReadout(container);

  function refresh() {
    const factor = 1 - 2 * learningRate;
    const xs = [start];
    for (let index = 0; index < STEPS; index++) {
      xs.push(xs[xs.length - 1] * factor);
    }
    trail.set(xs.filter((x) => Math.abs(x) < 50).map((x) => [x, x * x]));
    factorReadout.set(`학습률 ${formatNumber(learningRate, 2)}: 한 걸음마다 x는 1 − 2 × ${formatNumber(learningRate, 2)} = ${formatNumber(factor, 2)}배`);
    valuesReadout.set(`x: ${xs.slice(0, 5).map((x) => formatNumber(x, 3)).join(" → ")} → …`);
    const size = Math.abs(factor);
    verdict.set(
      size < 1e-9
        ? "한 걸음에 바닥에 닿아요."
        : size >= 1
          ? size === 1
            ? "양쪽 벽을 똑같은 높이로 영원히 오가요."
            : "걸음마다 더 멀리 튕겨 나가요. 발산해요."
          : factor < 0
            ? "바닥을 건너뛰며 좌우로 오가지만, 조금씩 가까워져요."
            : size > 0.9
              ? "바닥으로 가긴 하는데 아주 느려요."
              : "바닥으로 곧장 내려가요.",
    );
  }

  plane.addPoint({
    x: start,
    y: start * start,
    color: COLORS.orange,
    draggable: true,
    label: "출발점",
    onMove(x) {
      start = Math.min(2.2, Math.max(-2.2, Math.round(x * 10) / 10));
      refresh();
      return [start, start * start];
    },
  });
  createSlider(container, {
    label: "학습률",
    minimum: 0.01,
    maximum: 1.1,
    step: 0.01,
    value: learningRate,
    onInput(value) {
      learningRate = value;
      refresh();
    },
  });
  refresh();
}
