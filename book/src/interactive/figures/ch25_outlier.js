// 25장: 멀리 떨어진 값 하나가 평균과 표준편차를 끌고 간다. 중앙값은 버틴다.
// 주황 점을 좌우로 끌어 본다. 세모는 평균, 초록 선은 중앙값, 빨간 선은 평균에서 양쪽으로 표준편차만큼이다.

import { COLORS, createPlane, createReadout, formatNumber } from "../figure.js";

export function mount(container) {
  const values = [2, 3, 3.5, 4, 4.5, 5, 6];
  const last = values.length - 1;

  const plane = createPlane(container, { xRange: [0, 15], yRange: [-1, 1], aspectRatio: 3, numberLine: true });
  const spread = plane.addSegment({ color: COLORS.red, width: 4 });
  const median = plane.addSegment({ color: COLORS.green, width: 3 });
  const mean = plane.addPolygon({ color: COLORS.orange, fill: COLORS.orange, opacity: 1 });
  const meanLabel = plane.addLabel({ x: 0, y: 0, text: "", color: COLORS.orange });
  const medianLabel = plane.addLabel({ x: 0, y: 0, text: "", color: COLORS.green, anchor: "end" });
  values.slice(0, last).forEach((value) => plane.addPoint({ x: value, y: 0, color: COLORS.blue }));
  const readout = createReadout(container);

  function draw() {
    const average = values.reduce((sum, value) => sum + value, 0) / values.length;
    const variance = values.reduce((sum, value) => sum + (value - average) ** 2, 0) / values.length;
    const deviation = Math.sqrt(variance);
    const middle = values.slice().sort((a, b) => a - b)[Math.floor(values.length / 2)];
    mean.set([
      [average, -0.12],
      [average - 0.25, -0.5],
      [average + 0.25, -0.5],
    ]);
    meanLabel.set(`평균 ${formatNumber(average, 2)}`, average, -0.95);
    median.set(middle, 0.15, middle, 0.6);
    medianLabel.set(`중앙값 ${formatNumber(middle, 1)}`, middle, 0.2);
    spread.set(average - deviation, 0.85, average + deviation, 0.85);
    readout.set(
      `평균 ${formatNumber(average, 2)}   중앙값 ${formatNumber(middle, 1)}   표준편차 ${formatNumber(deviation, 2)}`,
    );
  }

  plane.addPoint({
    x: values[last],
    y: 0,
    color: COLORS.orange,
    draggable: true,
    label: "끌 수 있는 값",
    onMove(x) {
      values[last] = Math.min(14.5, Math.max(0.5, Math.round(x * 2) / 2));
      draw();
      return [values[last], 0];
    },
  });
  draw();
}
