// 14장: 곡선의 한 점을 계속 확대하면 직선처럼 보인다.
// 슬라이더로 배율을 올리면 보이는 범위가 좁아진다. 점선은 접선이다.

import { COLORS, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";

const FUNCTIONS = [
  { name: "x²", apply: (x) => x * x, center: 1 },
  { name: "sin x", apply: Math.sin, center: 1 },
  { name: "|x| (꺾인 곳)", apply: Math.abs, center: 0 },
];
const MAGNIFICATIONS = [1, 2, 5, 10, 50, 200];

export function mount(container) {
  let selected = 0;
  let level = 0;

  // 그림은 배율이 바뀔 때마다 다시 그리지만, 슬라이더는 끄는 도중에 사라지면
  // 안 되므로 한 번만 만든다. 그래서 그림을 담는 자리를 따로 둔다.
  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const current = FUNCTIONS[selected];
    const half = 2 / MAGNIFICATIONS[level];
    const center = current.center;
    const height = current.apply(center);
    const step = 1e-6;
    // 오른쪽에서 잰 기울기. 꺾인 곳에서는 왼쪽에서 잰 것과 다르다.
    const slope = (current.apply(center + step) - height) / step;
    const leftSlope = (height - current.apply(center - step)) / step;
    const plane = createPlane(stage, {
      xRange: [center - half, center + half],
      yRange: [height - half, height + half],
      equalScale: true,
    });
    plane.addSegment({ color: COLORS.orange, dashed: true, width: 2 }).set(
      center - 2 * half,
      height - slope * 2 * half,
      center + 2 * half,
      height + slope * 2 * half,
    );
    plane.addCurve(current.apply, { color: COLORS.blue });
    plane.addPoint({ x: center, y: height, color: COLORS.orange });
    const readout = createReadout(stage);
    const verdict = createReadout(stage);
    readout.set(`보이는 범위: x가 ${formatNumber(center - half, 3)}부터 ${formatNumber(center + half, 3)}까지`);
    verdict.set(
      Math.abs(slope - leftSlope) > 1e-3
        ? "아무리 확대해도 꺾인 채예요. 이 점에서는 기울기를 하나로 정할 수 없어요."
        : level < 3
          ? "아직 휘어 있는 것이 보여요. 더 확대해 보세요."
          : "곡선(파랑)과 접선(주황 점선)이 거의 겹쳐요.",
    );

  }

  createSlider(container, {
    label: "배율",
    minimum: 0,
    maximum: MAGNIFICATIONS.length - 1,
    step: 1,
    value: level,
    format: (index) => `${MAGNIFICATIONS[index]}배`,
    onInput(index) {
      level = index;
      build();
    },
  });
  createSelect(container, {
    label: "함수",
    options: FUNCTIONS.map((entry) => entry.name),
    value: selected,
    onChange(index) {
      selected = index;
      build();
    },
  });
  build();
}
