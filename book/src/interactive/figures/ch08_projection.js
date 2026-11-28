// 8장: a가 b의 방향에 드리우는 그림자(정사영).
// 그림자의 길이는 a와, 길이를 1로 줄인 b의 내적이다(examples/ch08/projection.py).

import { COLORS, createPlane, createReadout, formatNumber } from "../figure.js";

export function mount(container) {
  const a = { x: 1, y: 3 };
  const b = { x: 4, y: 4 };

  const plane = createPlane(container, { xRange: [-6, 6], yRange: [-5, 5], equalScale: true });
  const directionLine = plane.addSegment({ color: "#bfdbfe", width: 2 });
  const bArrow = plane.addArrow({ color: "#60a5fa", width: 3 });
  const drop = plane.addSegment({ color: COLORS.muted, dashed: true, width: 1.5 });
  const shadowArrow = plane.addArrow({ color: COLORS.green, width: 5 });
  const aArrow = plane.addArrow({ color: COLORS.orange });
  const readout = createReadout(container);
  const shadowReadout = createReadout(container);

  function refresh() {
    const length = Math.hypot(b.x, b.y);
    aArrow.set(0, 0, a.x, a.y);
    bArrow.set(0, 0, b.x, b.y);
    if (length === 0) {
      shadowArrow.set(0, 0, 0, 0);
      drop.set(0, 0, 0, 0);
      directionLine.set(0, 0, 0, 0);
      readout.set("b의 길이가 0이면 방향이 없어서 그림자를 드리울 곳이 없어요.");
      shadowReadout.set("");
      return;
    }
    const unitX = b.x / length;
    const unitY = b.y / length;
    const shadowLength = a.x * unitX + a.y * unitY;
    directionLine.set(-10 * unitX, -10 * unitY, 10 * unitX, 10 * unitY);
    shadowArrow.set(0, 0, shadowLength * unitX, shadowLength * unitY);
    drop.set(a.x, a.y, shadowLength * unitX, shadowLength * unitY);
    readout.set(`길이 1로 줄인 b = (${formatNumber(unitX, 2)}, ${formatNumber(unitY, 2)})`);
    shadowReadout.set(
      `그림자의 길이 = a와의 내적 = ${formatNumber(shadowLength, 2)}${shadowLength < 0 ? "  (b와 반대쪽으로 드리워요)" : ""}`,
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
        vector.x = Math.min(5, Math.max(-5, Math.round(x * 2) / 2));
        vector.y = Math.min(4, Math.max(-4, Math.round(y * 2) / 2));
        refresh();
        return [vector.x, vector.y];
      },
    });
  }
  handle(b, "#60a5fa", "방향을 정하는 화살표 b의 끝");
  handle(a, COLORS.orange, "화살표 a의 끝");
  refresh();
}
