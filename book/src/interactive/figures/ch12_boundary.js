// 12장: 칸 하나의 결정 경계. 가중치 벡터의 끝을 끌고 편향을 바꾸면 경계가 움직인다.
// 경계는 w · x + b = 0 인 직선이고, w는 그 직선에 수직이며 점수가 양수인 쪽을 가리킨다
// (examples/ch12/test_ch12.py가 확인한다).

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const RED = "#dc2626";
// 파랑은 정답이 1, 빨강은 정답이 0인 점이다.
const POINTS = [
  { x: 2, y: 3, answer: 1 },
  { x: 3, y: 1.5, answer: 1 },
  { x: 0.5, y: 3.5, answer: 1 },
  { x: -1, y: -1, answer: 0 },
  { x: 1, y: -2, answer: 0 },
  { x: -2.5, y: 1, answer: 0 },
];
const FAR = 30;

export function mount(container) {
  const weight = { x: -1, y: 1 };
  let bias = -3;

  const plane = createPlane(container, { xRange: [-5, 5], yRange: [-4, 4], equalScale: true });
  const positiveSide = plane.addPolygon({ color: "none", fill: "#dbeafe", opacity: 0.7 });
  const negativeSide = plane.addPolygon({ color: "none", fill: "#fee2e2", opacity: 0.7 });
  const boundary = plane.addSegment({ color: COLORS.ink, width: 2.5 });
  const weightArrow = plane.addArrow({ color: COLORS.green });
  for (const point of POINTS) {
    plane.addPoint({ x: point.x, y: point.y, color: point.answer === 1 ? COLORS.blue : RED });
  }
  const equation = createReadout(container);
  const score = createReadout(container);

  function refresh() {
    const length = Math.hypot(weight.x, weight.y);
    weightArrow.set(0, 0, weight.x, weight.y);
    if (length === 0) {
      boundary.set(0, 0, 0, 0);
      positiveSide.set([]);
      negativeSide.set([]);
      equation.set("가중치가 모두 0이면 방향이 없어서 경계를 그을 수 없어요.");
      score.set("");
      return;
    }
    // 경계 위의 한 점: 원점에서 w 방향으로 −b / |w| 만큼 간 곳.
    const unitX = weight.x / length;
    const unitY = weight.y / length;
    const baseX = (-bias / length) * unitX;
    const baseY = (-bias / length) * unitY;
    // 경계를 따라가는 방향은 w를 직각으로 돌린 것이다.
    const alongX = -unitY;
    const alongY = unitX;
    const start = [baseX - FAR * alongX, baseY - FAR * alongY];
    const end = [baseX + FAR * alongX, baseY + FAR * alongY];
    boundary.set(...start, ...end);
    positiveSide.set([start, end, [end[0] + FAR * unitX, end[1] + FAR * unitY], [start[0] + FAR * unitX, start[1] + FAR * unitY]]);
    negativeSide.set([start, end, [end[0] - FAR * unitX, end[1] - FAR * unitY], [start[0] - FAR * unitX, start[1] - FAR * unitY]]);

    const correct = POINTS.filter((point) => (weight.x * point.x + weight.y * point.y + bias > 0 ? 1 : 0) === point.answer).length;
    const biasText = (bias < 0 ? "− " : "+ ") + formatNumber(Math.abs(bias));
    equation.set(`경계: ${formatNumber(weight.x)} × x₁ + ${formatNumber(weight.y)} × x₂ ${biasText} = 0`);
    score.set(
      correct === POINTS.length
        ? "여섯 점을 모두 맞게 갈랐어요."
        : `여섯 점 가운데 ${correct}개가 맞는 쪽에 있어요. 파란 점은 파란 쪽에, 빨간 점은 빨간 쪽에 오게 해 보세요.`,
    );
  }

  plane.addPoint({
    x: weight.x,
    y: weight.y,
    color: COLORS.green,
    draggable: true,
    label: "가중치 벡터의 끝",
    onMove(x, y) {
      weight.x = Math.min(4, Math.max(-4, Math.round(x * 2) / 2));
      weight.y = Math.min(3.5, Math.max(-3.5, Math.round(y * 2) / 2));
      refresh();
      return [weight.x, weight.y];
    },
  });
  createSlider(container, {
    label: "편향 b",
    minimum: -8,
    maximum: 8,
    step: 0.5,
    value: bias,
    onInput(value) {
      bias = value;
      refresh();
    },
  });
  refresh();
}
