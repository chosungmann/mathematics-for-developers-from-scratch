// 19장: 손실의 지형 위에서 공을 굴린다. 출발점을 끌고 학습률을 정한 뒤 걸음을 뗀다.
// 한 걸음은 "지금 자리의 그래디언트에 학습률을 곱해 뺀다"이다.

import { COLORS, createButton, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";
import { TERRAINS } from "./ch19_terrains.js";

const RANGE_X = 3;
const RANGE_Y = 2.2;

export function mount(container) {
  let selected = 0;
  let learningRate = 0.1;
  let path = [TERRAINS[0].start.slice()];
  let redraw = () => {};

  const stage = document.createElement("div");
  container.append(stage);

  function step(count) {
    const terrain = TERRAINS[selected];
    for (let index = 0; index < count; index++) {
      const [x, y] = path[path.length - 1];
      if (!Number.isFinite(x) || Math.abs(x) > 1e6 || Math.abs(y) > 1e6) {
        break;
      }
      const [gx, gy] = terrain.gradient(x, y);
      path.push([x - learningRate * gx, y - learningRate * gy]);
    }
    redraw();
  }

  function build() {
    stage.replaceChildren();
    const terrain = TERRAINS[selected];
    const plane = createPlane(stage, { xRange: [-RANGE_X, RANGE_X], yRange: [-RANGE_Y, RANGE_Y], equalScale: true });
    plane.addContours(terrain.f, { levels: terrain.levels });
    const trail = plane.addPath({ color: COLORS.orange });
    const ball = plane.addPoint({ x: 0, y: 0, color: "#dc2626" });
    const positionReadout = createReadout(stage);
    const verdict = createReadout(stage);

    redraw = () => {
      trail.set(path);
      const [x, y] = path[path.length - 1];
      const outside = Math.abs(x) > RANGE_X || Math.abs(y) > RANGE_Y;
      ball.set(outside ? 1e9 : x, outside ? 1e9 : y);
      const steps = path.length - 1;
      const height = terrain.f(x, y);
      positionReadout.set(`${steps}걸음.  자리 (${formatNumber(x, 3)}, ${formatNumber(y, 3)}),  높이 ${formatNumber(height, 4)}`);
      const [gx, gy] = terrain.gradient(x, y);
      const slope = Math.hypot(gx, gy);
      verdict.set(
        outside
          ? "공이 지도 밖으로 나갔어요. 학습률이 너무 크거나, 끝없이 내려가는 지형이에요."
          : steps === 0
            ? "주황 점을 끌어 출발점을 정하고, 아래 버튼으로 걸음을 떼 보세요."
            : slope < 1e-3
              ? "그래디언트가 거의 0이에요. 걸음이 멈췄어요."
              : `그래디언트의 길이 ${formatNumber(slope, 3)}.  다음 걸음의 크기 ${formatNumber(learningRate * slope, 3)}`,
      );
    };

    plane.addPoint({
      x: path[0][0],
      y: path[0][1],
      color: COLORS.orange,
      draggable: true,
      label: "출발점",
      onMove(x, y) {
        const start = [
          Math.min(RANGE_X, Math.max(-RANGE_X, Math.round(x * 10) / 10)),
          Math.min(RANGE_Y, Math.max(-RANGE_Y, Math.round(y * 10) / 10)),
        ];
        path = [start];
        redraw();
        return start;
      },
    });
    redraw();
  }

  createSlider(container, {
    label: "학습률",
    minimum: 0.01,
    maximum: 0.3,
    step: 0.01,
    value: learningRate,
    onInput(value) {
      learningRate = value;
    },
  });
  createButton(container, { label: "한 걸음", onClick: () => step(1) });
  createButton(container, { label: "20걸음", onClick: () => step(20) });
  createButton(container, {
    label: "처음으로",
    onClick() {
      path = [path[0]];
      redraw();
    },
  });
  createSelect(container, {
    label: "지형",
    options: TERRAINS.map((entry) => entry.name),
    value: selected,
    onChange(index) {
      selected = index;
      path = [TERRAINS[index].start.slice()];
      build();
    },
  });
  build();
}
