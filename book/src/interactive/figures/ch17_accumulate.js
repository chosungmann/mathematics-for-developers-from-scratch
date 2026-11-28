// 17장: 넓이를 쌓아 가는 함수. 위 그림에서 점을 오른쪽으로 끌면 색칠된 넓이가 늘고,
// 아래 그림은 "0부터 그 자리까지의 넓이"를 그린다. 아래 곡선의 기울기는 위 곡선의 높이와 같다.
// 넓이 함수의 식은 examples/ch17/test_ch17.py가 수치 적분과 대조한다.

import { COLORS, createPlane, createReadout, createSelect, formatNumber } from "../figure.js";

const FUNCTIONS = [
  { name: "f(x) = 1.5 (일정한 속도)", f: () => 1.5, F: (x) => 1.5 * x, y: [-0.5, 3], Fy: [-0.5, 5] },
  { name: "f(x) = x", f: (x) => x, F: (x) => (x * x) / 2, y: [-0.5, 3.5], Fy: [-0.5, 5] },
  { name: "f(x) = x²", f: (x) => x * x, F: (x) => x ** 3 / 3, y: [-0.5, 9.5], Fy: [-0.5, 9.5] },
  { name: "f(x) = cos x", f: Math.cos, F: Math.sin, y: [-1.4, 1.4], Fy: [-1.4, 1.4] },
  { name: "f(x) = 2 − x", f: (x) => 2 - x, F: (x) => 2 * x - (x * x) / 2, y: [-1.5, 2.5], Fy: [-0.5, 2.5] },
];
const END = 3;

export function mount(container) {
  let selected = 1;
  let x = 1.5;

  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const current = FUNCTIONS[selected];
    const top = createPlane(stage, { xRange: [-0.2, END + 0.2], yRange: current.y, aspectRatio: 2.4 });
    const shaded = top.addPolygon({ color: "none", fill: "#dbeafe", opacity: 0.9 });
    top.addCurve((value) => (value < 0 || value > END ? NaN : current.f(value)), { color: COLORS.blue });
    const heightLine = top.addSegment({ color: COLORS.orange, width: 3 });
    const topReadout = createReadout(stage);
    const bottom = createPlane(stage, { xRange: [-0.2, END + 0.2], yRange: current.Fy, aspectRatio: 2.4 });
    bottom.addCurve((value) => (value < 0 || value > END ? NaN : current.F(value)), { color: COLORS.green });
    const tangent = bottom.addSegment({ color: COLORS.orange, width: 2 });
    const areaPoint = bottom.addPoint({ x: 0, y: 0, color: COLORS.green });
    const bottomReadout = createReadout(stage);

    function refresh() {
      const height = current.f(x);
      const area = current.F(x);
      const outline = [[0, 0]];
      for (let index = 0; index <= 60; index++) {
        const value = (x * index) / 60;
        outline.push([value, current.f(value)]);
      }
      outline.push([x, 0]);
      shaded.set(outline);
      heightLine.set(x, 0, x, height);
      areaPoint.set(x, area);
      tangent.set(x - 1, area - height, x + 1, area + height);
      topReadout.set(`위: ${current.name}.  x = ${formatNumber(x, 2)}에서 높이 ${formatNumber(height, 3)}`);
      bottomReadout.set(`아래: 0부터 ${formatNumber(x, 2)}까지 쌓인 넓이 ${formatNumber(area, 3)}.  이 곡선의 기울기 ${formatNumber(height, 3)} = 위의 높이`);
    }

    top.addPoint({
      x,
      y: 0,
      color: COLORS.orange,
      draggable: true,
      label: "어디까지 쌓을지",
      onMove(newX) {
        x = Math.min(END, Math.max(0, Math.round(newX * 20) / 20));
        refresh();
        return [x, 0];
      },
    });
    refresh();
  }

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
