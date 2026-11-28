// 25장: 점 구름을 끌어 공분산과 상관계수를 바꿔 본다.
// 점선은 x의 평균과 y의 평균이다. 점마다 평균까지 그린 사각형의 넓이가
// (x - x의 평균) × (y - y의 평균)이고, 파란 사각형은 양수, 주황 사각형은 음수다.
// 공분산은 그 넓이의 평균이다. 식은 examples/ch25/covariance.py와 같다.

import { COLORS, createButton, createPlane, createReadout, formatNumber } from "../figure.js";

const PRESETS = {
  오르막: [2, 1.5, 3.5, 3, 5, 4.5, 6.5, 6],
  내리막: [6.5, 6, 5, 5.5, 3.5, 3, 2, 1],
  흩어짐: [4, 6, 1.5, 5, 2.5, 6.5, 3, 4.5],
  "U자": [7, 4.5, 2.5, 1.5, 1.5, 2.5, 4.5, 7],
};

export function mount(container) {
  const xs = [1, 2, 3, 4, 5, 6, 7, 8];
  const ys = PRESETS["오르막"].slice();

  const plane = createPlane(container, { xRange: [0, 9], yRange: [0, 8], equalScale: true });
  const areas = xs.map(() => ({
    positive: plane.addPolygon({ color: COLORS.blue, fill: "#bfdbfe", opacity: 0.45 }),
    negative: plane.addPolygon({ color: COLORS.orange, fill: "#fed7aa", opacity: 0.45 }),
  }));
  const meanX = plane.addSegment({ color: COLORS.muted, dashed: true });
  const meanY = plane.addSegment({ color: COLORS.muted, dashed: true });
  const covarianceReadout = createReadout(container);
  const correlationReadout = createReadout(container);

  function draw() {
    const count = xs.length;
    const centerX = xs.reduce((sum, value) => sum + value, 0) / count;
    const centerY = ys.reduce((sum, value) => sum + value, 0) / count;
    let covariance = 0;
    let varianceX = 0;
    let varianceY = 0;
    xs.forEach((x, index) => {
      const product = (x - centerX) * (ys[index] - centerY);
      covariance += product / count;
      varianceX += (x - centerX) ** 2 / count;
      varianceY += (ys[index] - centerY) ** 2 / count;
      const corners = [
        [centerX, centerY],
        [x, centerY],
        [x, ys[index]],
        [centerX, ys[index]],
      ];
      areas[index].positive.set(product > 0 ? corners : []);
      areas[index].negative.set(product < 0 ? corners : []);
    });
    meanX.set(centerX, 0, centerX, 8);
    meanY.set(0, centerY, 9, centerY);
    covarianceReadout.set(`공분산 = 사각형 넓이의 평균(파랑은 +, 주황은 −) = ${formatNumber(covariance, 3)}`);
    if (varianceX === 0 || varianceY === 0) {
      correlationReadout.set("한쪽 값이 모두 같아서 상관계수를 구할 수 없어요(0으로 나누게 돼요).");
    } else {
      const correlation = covariance / Math.sqrt(varianceX * varianceY);
      correlationReadout.set(
        `상관계수 = ${formatNumber(covariance, 3)} / (${formatNumber(Math.sqrt(varianceX), 3)} × ${formatNumber(Math.sqrt(varianceY), 3)}) = ${formatNumber(correlation, 3)}`,
      );
    }
  }

  const points = xs.map((x, index) =>
    plane.addPoint({
      x,
      y: ys[index],
      color: COLORS.ink,
      draggable: true,
      label: `점 ${index + 1}`,
      onMove(newX, newY) {
        xs[index] = Math.min(8.5, Math.max(0.5, Math.round(newX * 4) / 4));
        ys[index] = Math.min(7.5, Math.max(0.5, Math.round(newY * 4) / 4));
        draw();
        return [xs[index], ys[index]];
      },
    }),
  );
  for (const [name, preset] of Object.entries(PRESETS)) {
    createButton(container, {
      label: name,
      onClick() {
        preset.forEach((y, index) => {
          xs[index] = index + 1;
          ys[index] = y;
          points[index].set(index + 1, y);
        });
        draw();
      },
    });
  }
  draw();
}
