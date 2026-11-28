// 8장: 두 화살표를 끌어 내적을 본다. 짝지어 곱해 더한 값과
// "길이 × 길이 × 사이 각도의 코사인"이 언제나 같다는 것을 확인한다.

import { COLORS, createPlane, createReadout, formatNumber } from "../figure.js";

export function mount(container) {
  const a = { x: 3, y: 1 };
  const b = { x: 1, y: 3 };

  const plane = createPlane(container, { xRange: [-5, 5], yRange: [-4, 4], equalScale: true });
  const aArrow = plane.addArrow({ color: COLORS.blue });
  const bArrow = plane.addArrow({ color: COLORS.orange });
  const sumReadout = createReadout(container);
  const cosineReadout = createReadout(container);
  const verdict = createReadout(container);

  function refresh() {
    aArrow.set(0, 0, a.x, a.y);
    bArrow.set(0, 0, b.x, b.y);
    const dot = a.x * b.x + a.y * b.y;
    const lengthA = Math.hypot(a.x, a.y);
    const lengthB = Math.hypot(b.x, b.y);
    sumReadout.set(
      `a·b = ${formatNumber(a.x)} × ${formatNumber(b.x)} + ${formatNumber(a.y)} × ${formatNumber(b.y)} = ${formatNumber(dot, 2)}`,
    );
    if (lengthA === 0 || lengthB === 0) {
      cosineReadout.set("길이가 0인 화살표에는 방향이 없어서 각도를 잴 수 없어요.");
      verdict.set("");
      return;
    }
    const cosine = dot / (lengthA * lengthB);
    const degrees = (Math.acos(Math.min(1, Math.max(-1, cosine))) * 180) / Math.PI;
    cosineReadout.set(
      `길이 ${formatNumber(lengthA, 2)} × 길이 ${formatNumber(lengthB, 2)} × cos(${formatNumber(degrees, 0)}도) = ${formatNumber(lengthA * lengthB * cosine, 2)}`,
    );
    verdict.set(
      Math.abs(dot) < 1e-9
        ? "직각이에요. 내적이 0이에요."
        : dot > 0
          ? "같은 쪽을 향해요. 내적이 양수예요."
          : "반대쪽을 향해요. 내적이 음수예요.",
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
        vector.x = Math.min(4.5, Math.max(-4.5, Math.round(x * 2) / 2));
        vector.y = Math.min(3.5, Math.max(-3.5, Math.round(y * 2) / 2));
        refresh();
        return [vector.x, vector.y];
      },
    });
  }
  handle(a, COLORS.blue, "화살표 a의 끝");
  handle(b, COLORS.orange, "화살표 b의 끝");
  refresh();
}
