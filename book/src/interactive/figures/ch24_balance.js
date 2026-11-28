// 24장: 기댓값은 분포의 무게중심이다.
// 막대 꼭대기의 점을 끌어 주사위의 눈마다 무게를 바꾼다. 무게를 합으로 나눈 것이 확률이다.
// 세모는 기댓값, 빨간 선은 기댓값에서 양쪽으로 표준편차만큼이다.
// 식은 examples/ch24/expectation.py의 expectation, variance와 같다.

import { COLORS, createButton, createPlane, createReadout, formatNumber } from "../figure.js";

const FACES = [1, 2, 3, 4, 5, 6];

export function mount(container) {
  const weights = FACES.map(() => 0.5);

  const plane = createPlane(container, { xRange: [0, 7], yRange: [-0.15, 1.1], aspectRatio: 1.7 });
  const bars = FACES.map(() => plane.addPolygon({ color: COLORS.blue, fill: "#dbeafe" }));
  const fulcrum = plane.addPolygon({ color: COLORS.orange, fill: COLORS.orange, opacity: 1 });
  const spread = plane.addSegment({ color: COLORS.red, width: 4 });
  const probabilityReadout = createReadout(container);
  const summaryReadout = createReadout(container);

  function draw() {
    const total = weights.reduce((sum, weight) => sum + weight, 0);
    const probabilities = weights.map((weight) => weight / total);
    const center = FACES.reduce((sum, face, index) => sum + face * probabilities[index], 0);
    const variance = FACES.reduce((sum, face, index) => sum + (face - center) ** 2 * probabilities[index], 0);
    const deviation = Math.sqrt(variance);
    FACES.forEach((face, index) => {
      bars[index].set([
        [face - 0.35, 0],
        [face - 0.35, weights[index]],
        [face + 0.35, weights[index]],
        [face + 0.35, 0],
      ]);
    });
    fulcrum.set([
      [center, -0.01],
      [center - 0.18, -0.12],
      [center + 0.18, -0.12],
    ]);
    spread.set(center - deviation, 1.04, center + deviation, 1.04);
    probabilityReadout.set(`확률(무게 / 무게의 합): ${probabilities.map((probability) => formatNumber(probability, 2)).join(", ")}`);
    summaryReadout.set(
      `기댓값 ${formatNumber(center, 3)}   분산 ${formatNumber(variance, 3)}   표준편차 ${formatNumber(deviation, 3)}`,
    );
  }

  const points = FACES.map((face, index) =>
    plane.addPoint({
      x: face,
      y: weights[index],
      color: COLORS.blue,
      draggable: true,
      label: `눈 ${face}의 무게`,
      onMove(x, y) {
        // 무게가 모두 0이 되지 않게 아래를 0.02로 막는다.
        weights[index] = Math.min(1, Math.max(0.02, Math.round(y * 50) / 50));
        draw();
        return [face, weights[index]];
      },
    }),
  );
  createButton(container, {
    label: "공정한 주사위로",
    onClick() {
      FACES.forEach((face, index) => {
        weights[index] = 0.5;
        points[index].set(face, 0.5);
      });
      draw();
    },
  });
  draw();
}
