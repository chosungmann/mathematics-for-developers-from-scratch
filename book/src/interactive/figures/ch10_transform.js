// 10장: 2×2 행렬이 평면을 어떻게 변형하는지 본다.
// 초록 화살표의 끝이 행렬의 첫째 열, 빨강 화살표의 끝이 둘째 열이다.
// 두 끝을 끌면 행렬이 바뀌고, 격자와 글자 F가 따라 변형된다.
// 넓이가 몇 배가 되는지는 |ad − bc|로 구한다(examples/ch10/test_ch10.py가 확인한다).

import { COLORS, createButton, createPlane, createReadout, formatNumber } from "../figure.js";

const RED = "#dc2626";
const LETTER = [
  [0, 0], [0.6, 0], [0.6, 1], [1.4, 1], [1.4, 1.6], [0.6, 1.6], [0.6, 2.2], [1.8, 2.2], [1.8, 2.8], [0, 2.8],
];
const REACH = 12; // 격자선을 그리는 범위
const PRESETS = [
  { label: "그대로", matrix: [1, 0, 0, 1] },
  { label: "가로로 2배", matrix: [2, 0, 0, 1] },
  { label: "좌우 뒤집기", matrix: [-1, 0, 0, 1] },
  { label: "기울이기", matrix: [1, 1, 0, 1] },
  { label: "직각 회전", matrix: [0, -1, 1, 0] },
  { label: "찌부러뜨리기", matrix: [1, 1, 1, 1] },
];

export function mount(container) {
  // 행렬 [[a, b], [c, d]]. 첫째 열이 (a, c), 둘째 열이 (b, d)다.
  let [a, b, c, d] = [1, 0, 0, 1];

  const plane = createPlane(container, { xRange: [-5, 5], yRange: [-4, 4], equalScale: true });
  const gridLines = [];
  for (let index = -REACH; index <= REACH; index++) {
    const style = index === 0 ? { color: COLORS.muted, width: 1.5 } : { color: "#bfdbfe", width: 1 };
    gridLines.push({ index, vertical: plane.addSegment(style), horizontal: plane.addSegment(style) });
  }
  const letter = plane.addPolygon();
  const firstArrow = plane.addArrow({ color: COLORS.green });
  const secondArrow = plane.addArrow({ color: RED });
  const matrixReadout = createReadout(container);
  const columnReadout = createReadout(container);
  const areaReadout = createReadout(container);

  function move(x, y) {
    return [a * x + b * y, c * x + d * y];
  }

  function refresh() {
    for (const { index, vertical, horizontal } of gridLines) {
      vertical.set(...move(index, -REACH), ...move(index, REACH));
      horizontal.set(...move(-REACH, index), ...move(REACH, index));
    }
    letter.set(LETTER.map(([x, y]) => move(x, y)));
    firstArrow.set(0, 0, a, c);
    secondArrow.set(0, 0, b, d);
    matrixReadout.set(`행렬: [ ${formatNumber(a)}  ${formatNumber(b)} ]  [ ${formatNumber(c)}  ${formatNumber(d)} ]   (윗줄, 아랫줄)`);
    columnReadout.set(`초록 (1, 0) → (${formatNumber(a)}, ${formatNumber(c)})    빨강 (0, 1) → (${formatNumber(b)}, ${formatNumber(d)})`);
    const factor = a * d - b * c;
    areaReadout.set(
      Math.abs(factor) < 1e-9
        ? "넓이가 0배예요. 평면이 선 하나로 찌부러졌어요. 되돌릴 수 없어요."
        : `넓이는 ${formatNumber(Math.abs(factor), 2)}배${factor < 0 ? ", 그리고 뒤집혔어요" : ""}`,
    );
  }

  function snap(value, limit) {
    return Math.min(limit, Math.max(-limit, Math.round(value * 2) / 2));
  }

  const firstHandle = plane.addPoint({
    x: a,
    y: c,
    color: COLORS.green,
    draggable: true,
    label: "첫째 열: (1, 0)이 가는 곳",
    onMove(x, y) {
      a = snap(x, 4);
      c = snap(y, 3.5);
      refresh();
      return [a, c];
    },
  });
  const secondHandle = plane.addPoint({
    x: b,
    y: d,
    color: RED,
    draggable: true,
    label: "둘째 열: (0, 1)이 가는 곳",
    onMove(x, y) {
      b = snap(x, 4);
      d = snap(y, 3.5);
      refresh();
      return [b, d];
    },
  });

  for (const preset of PRESETS) {
    createButton(container, {
      label: preset.label,
      onClick() {
        [a, b, c, d] = preset.matrix;
        firstHandle.set(a, c);
        secondHandle.set(b, d);
        refresh();
      },
    });
  }
  refresh();
}
