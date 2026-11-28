// 18장: 등고선 지도 위의 점을 끌어 그 자리의 그래디언트를 본다.
// 주황 화살표가 그래디언트(가장 가파른 오르막), 초록 점선이 그 반대(가장 가파른 내리막)다.
// 슬라이더로 고른 방향(검은 화살표)으로 갈 때의 기울기는 그래디언트와 그 방향의 내적이다.

import { COLORS, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";
import { SURFACES } from "./ch18_surfaces.js";

const RANGE = 3;

export function mount(container) {
  let selected = 1;
  let degrees = 0;
  const position = { x: 1, y: 1 };
  let refresh = () => {};

  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const surface = SURFACES[selected];
    const plane = createPlane(stage, { xRange: [-RANGE, RANGE], yRange: [-RANGE, RANGE], equalScale: true });
    plane.addContours(surface.f, { levels: surface.levels });
    const downhill = plane.addArrow({ color: COLORS.green, width: 2.5, dashed: true });
    const uphill = plane.addArrow({ color: COLORS.orange, width: 3.5 });
    const chosen = plane.addArrow({ color: COLORS.ink, width: 2.5 });
    const gradientReadout = createReadout(stage);
    const directionReadout = createReadout(stage);
    const heightReadout = createReadout(stage);

    refresh = () => {
      const [gx, gy] = surface.gradient(position.x, position.y);
      const length = Math.hypot(gx, gy);
      // 화살표가 그림을 벗어나지 않게 길이를 줄여 그린다. 방향과 상대적인 길이는 그대로다.
      const scale = 0.25;
      uphill.set(position.x, position.y, position.x + scale * gx, position.y + scale * gy);
      downhill.set(position.x, position.y, position.x - scale * gx, position.y - scale * gy);
      const angle = (degrees * Math.PI) / 180;
      const ux = Math.cos(angle);
      const uy = Math.sin(angle);
      chosen.set(position.x, position.y, position.x + 0.9 * ux, position.y + 0.9 * uy);
      const rate = gx * ux + gy * uy;
      heightReadout.set(`점 (${formatNumber(position.x)}, ${formatNumber(position.y)})의 높이 ${formatNumber(surface.f(position.x, position.y), 3)}`);
      gradientReadout.set(`그래디언트 = (${formatNumber(gx, 2)}, ${formatNumber(gy, 2)}),  길이 ${formatNumber(length, 2)}`);
      directionReadout.set(
        length < 1e-9
          ? "그래디언트가 0이에요. 어느 방향으로 가도 평평해요."
          : `검은 화살표(${degrees}도) 방향으로 갈 때의 기울기 = ${formatNumber(rate, 2)}  (가장 가파른 오르막의 ${formatNumber((rate / length) * 100, 0)}%)`,
      );
    };

    plane.addPoint({
      x: position.x,
      y: position.y,
      color: COLORS.orange,
      draggable: true,
      label: "그래디언트를 보는 자리",
      onMove(x, y) {
        position.x = Math.min(RANGE, Math.max(-RANGE, Math.round(x * 4) / 4));
        position.y = Math.min(RANGE, Math.max(-RANGE, Math.round(y * 4) / 4));
        refresh();
        return [position.x, position.y];
      },
    });
    refresh();
  }

  createSlider(container, {
    label: "가 볼 방향",
    minimum: 0,
    maximum: 355,
    step: 5,
    value: degrees,
    format: (value) => `${value}도`,
    onInput(value) {
      degrees = value;
      refresh();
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
