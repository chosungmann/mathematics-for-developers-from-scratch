// 7장: 두 벡터 u, v의 끝을 끌어 덧셈을 본다.
// u의 끝에 v를 이어 붙이면(점선) u + v의 끝에 닿는다.

import { COLORS, createPlane, createReadout, formatNumber } from "../figure.js";

function pair(x, y) {
  return `(${formatNumber(x)}, ${formatNumber(y)})`;
}

export function mount(container) {
  const u = { x: 2, y: 1 };
  const v = { x: 1, y: 3 };

  const plane = createPlane(container, { xRange: [-6, 6], yRange: [-5, 5], equalScale: true });
  const shiftedV = plane.addArrow({ color: COLORS.orange, width: 2, dashed: true });
  const shiftedU = plane.addArrow({ color: COLORS.blue, width: 2, dashed: true });
  const sumArrow = plane.addArrow({ color: COLORS.green, width: 4 });
  const uArrow = plane.addArrow({ color: COLORS.blue });
  const vArrow = plane.addArrow({ color: COLORS.orange });
  const readout = createReadout(container);
  const lengthReadout = createReadout(container);

  function snap(value) {
    return Math.round(value * 2) / 2;
  }

  function refresh() {
    uArrow.set(0, 0, u.x, u.y);
    vArrow.set(0, 0, v.x, v.y);
    shiftedV.set(u.x, u.y, u.x + v.x, u.y + v.y);
    shiftedU.set(v.x, v.y, u.x + v.x, u.y + v.y);
    sumArrow.set(0, 0, u.x + v.x, u.y + v.y);
    readout.set(`u ${pair(u.x, u.y)} + v ${pair(v.x, v.y)} = ${pair(u.x + v.x, u.y + v.y)}`);
    lengthReadout.set(
      `길이: u ${formatNumber(Math.hypot(u.x, u.y), 2)}, v ${formatNumber(Math.hypot(v.x, v.y), 2)}, u + v ${formatNumber(Math.hypot(u.x + v.x, u.y + v.y), 2)}`,
    );
  }

  function handle(vector, color, label) {
    plane.addPoint({
      x: vector.x,
      y: vector.y,
      color,
      draggable: true,
      label,
      onMove(x, y) {
        vector.x = Math.min(3, Math.max(-3, snap(x)));
        vector.y = Math.min(2.5, Math.max(-2.5, snap(y)));
        refresh();
        return [vector.x, vector.y];
      },
    });
  }
  handle(u, COLORS.blue, "벡터 u의 끝");
  handle(v, COLORS.orange, "벡터 v의 끝");
  refresh();
}
