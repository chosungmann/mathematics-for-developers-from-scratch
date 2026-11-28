// 18장: 편미분은 곡면을 한 방향으로 자른 단면의 기울기다.
// 위 지도의 점을 끌면, 그 점을 지나는 가로 단면(초록)이나 세로 단면(빨강)이 아래에 그려진다.

import { COLORS, createButton, createPlane, createReadout, createSelect, formatNumber } from "../figure.js";
import { SURFACES } from "./ch18_surfaces.js";

const RANGE = 3;
const RED = "#dc2626";

export function mount(container) {
  let selected = 1;
  let alongX = true;
  const position = { x: 1, y: 1 };

  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const surface = SURFACES[selected];
    const color = alongX ? COLORS.green : RED;
    const map = createPlane(stage, { xRange: [-RANGE, RANGE], yRange: [-RANGE, RANGE], aspectRatio: 1.9 });
    map.addContours(surface.f, { levels: surface.levels });
    const cut = map.addSegment({ color, width: 2.5 });
    const mapReadout = createReadout(stage);
    // 단면의 세로 범위는 이 지형이 그림 안에서 갖는 높이의 범위로 잡는다.
    let low = Infinity;
    let high = -Infinity;
    for (let x = -RANGE; x <= RANGE; x += 0.25) {
      for (let y = -RANGE; y <= RANGE; y += 0.25) {
        low = Math.min(low, surface.f(x, y));
        high = Math.max(high, surface.f(x, y));
      }
    }
    const padding = (high - low) * 0.08;
    const section = createPlane(stage, { xRange: [-RANGE, RANGE], yRange: [low - padding, high + padding], aspectRatio: 2.4 });
    const curve = section.addCurve((value) => (alongX ? surface.f(value, position.y) : surface.f(position.x, value)), { color });
    const tangent = section.addSegment({ color: COLORS.ink, dashed: true, width: 1.5 });
    const sectionPoint = section.addPoint({ x: 0, y: 0, color: COLORS.orange });
    const sectionReadout = createReadout(stage);

    function refresh() {
      const [gx, gy] = surface.gradient(position.x, position.y);
      const height = surface.f(position.x, position.y);
      const along = alongX ? position.x : position.y;
      const slope = alongX ? gx : gy;
      if (alongX) {
        cut.set(-RANGE, position.y, RANGE, position.y);
      } else {
        cut.set(position.x, -RANGE, position.x, RANGE);
      }
      curve.update();
      sectionPoint.set(along, height);
      tangent.set(along - 2 * RANGE, height - slope * 2 * RANGE, along + 2 * RANGE, height + slope * 2 * RANGE);
      mapReadout.set(
        alongX
          ? `위: y를 ${formatNumber(position.y)}에 멈춰 두고 x만 움직여요 (초록 선)`
          : `위: x를 ${formatNumber(position.x)}에 멈춰 두고 y만 움직여요 (빨강 선)`,
      );
      sectionReadout.set(
        `아래: 그 선을 따라 자른 단면.  점에서의 기울기 = ${alongX ? "∂f/∂x" : "∂f/∂y"} = ${formatNumber(slope, 2)}`,
      );
    }

    map.addPoint({
      x: position.x,
      y: position.y,
      color: COLORS.orange,
      draggable: true,
      label: "단면이 지나는 점",
      onMove(x, y) {
        position.x = Math.min(RANGE, Math.max(-RANGE, Math.round(x * 4) / 4));
        position.y = Math.min(RANGE, Math.max(-RANGE, Math.round(y * 4) / 4));
        refresh();
        return [position.x, position.y];
      },
    });
    refresh();
  }

  const toggle = createButton(container, {
    label: "y 방향으로 자르기",
    onClick() {
      alongX = !alongX;
      toggle.textContent = alongX ? "y 방향으로 자르기" : "x 방향으로 자르기";
      build();
    },
  });
  createSelect(container, {
    label: "지형",
    options: SURFACES.map((entry) => entry.name),
    value: selected,
    onChange(index) {
      selected = index;
      build();
    },
  });
  build();
}
