// 7장: 벡터에 숫자 하나를 곱한다(스칼라배). 길이는 |c|배가 되고, c가 음수면 방향이 뒤집힌다.
// 점선 삼각형은 길이를 구하는 피타고라스의 정리를 보여 준다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

export function mount(container) {
  const v = { x: 3, y: 4 };
  let scale = 1.5;

  const plane = createPlane(container, { xRange: [-10, 10], yRange: [-8.5, 8.5], equalScale: true });
  const scaled = plane.addArrow({ color: "#93c5fd", width: 7 });
  const horizontal = plane.addSegment({ color: COLORS.green, dashed: true });
  const vertical = plane.addSegment({ color: "#dc2626", dashed: true });
  const arrow = plane.addArrow({ color: COLORS.blue });
  const readout = createReadout(container);
  const normReadout = createReadout(container);
  const scaledReadout = createReadout(container);

  function refresh() {
    arrow.set(0, 0, v.x, v.y);
    scaled.set(0, 0, scale * v.x, scale * v.y);
    horizontal.set(0, 0, v.x, 0);
    vertical.set(v.x, 0, v.x, v.y);
    const norm = Math.hypot(v.x, v.y);
    readout.set(`v = (${formatNumber(v.x)}, ${formatNumber(v.y)})    ${formatNumber(scale)}v = (${formatNumber(scale * v.x, 2)}, ${formatNumber(scale * v.y, 2)})`);
    normReadout.set(
      `v의 길이 = √(${formatNumber(v.x)}² + ${formatNumber(v.y)}²) = √${formatNumber(v.x * v.x + v.y * v.y, 2)} = ${formatNumber(norm, 3)}`,
    );
    scaledReadout.set(`${formatNumber(scale)}v의 길이 = ${formatNumber(Math.abs(scale))} × ${formatNumber(norm, 3)} = ${formatNumber(Math.abs(scale) * norm, 3)}`);
  }

  plane.addPoint({
    x: v.x,
    y: v.y,
    color: COLORS.blue,
    draggable: true,
    label: "벡터 v의 끝",
    onMove(x, y) {
      v.x = Math.min(4, Math.max(-4, Math.round(x * 2) / 2));
      v.y = Math.min(4, Math.max(-4, Math.round(y * 2) / 2));
      refresh();
      return [v.x, v.y];
    },
  });
  createSlider(container, {
    label: "곱하는 수 c",
    minimum: -2,
    maximum: 2,
    step: 0.25,
    value: scale,
    onInput(value) {
      scale = value;
      refresh();
    },
  });
  refresh();
}
