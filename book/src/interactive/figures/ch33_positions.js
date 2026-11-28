// 33장: 위치 인코딩의 파형을 겹쳐 본다.
// 16차원 위치 인코딩의 짝수 칸 넷(0, 2, 4, 6번 칸)을 위치에 따라 그린다. 칸 번호가 클수록 느리게 물결친다.
// 세로선 둘은 위치 A와 위치 B다. 두 위치의 벡터(16칸 전부)의 코사인 유사도를 아래에 적는다.
// 식은 examples/ch33/positional_encoding.py와 같다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const SIZE = 16;
const LAST = 60;

// 위치 하나의 인코딩: 짝수 칸은 사인, 홀수 칸은 코사인.
export function encode(position) {
  const vector = new Array(SIZE);
  for (let pair = 0; pair < SIZE / 2; pair++) {
    const angle = position / 10000 ** ((2 * pair) / SIZE);
    vector[2 * pair] = Math.sin(angle);
    vector[2 * pair + 1] = Math.cos(angle);
  }
  return vector;
}

export function similarity(first, second) {
  const dot = first.reduce((sum, value, index) => sum + value * second[index], 0);
  const length = (vector) => Math.sqrt(vector.reduce((sum, value) => sum + value * value, 0));
  return dot / (length(first) * length(second));
}

export function mount(container) {
  let positionA = 10;
  let positionB = 12;
  const colors = [COLORS.blue, COLORS.orange, COLORS.green, COLORS.red];

  const plane = createPlane(container, { xRange: [0, LAST], yRange: [-1.25, 1.25], aspectRatio: 2 });
  colors.forEach((color, pair) => plane.addCurve((position) => Math.sin(position / 10000 ** ((2 * pair) / SIZE)), { color }));
  const lineA = plane.addSegment({ color: COLORS.ink, width: 2.5 });
  const lineB = plane.addSegment({ color: COLORS.muted, width: 2.5, dashed: true });
  const labelA = plane.addLabel({ x: 0, y: 1.1, text: "A", color: COLORS.ink });
  const labelB = plane.addLabel({ x: 0, y: 1.1, text: "B", color: COLORS.muted });
  const vectorReadout = createReadout(container);
  const similarityReadout = createReadout(container);

  function draw() {
    lineA.set(positionA, -1.25, positionA, 1.25);
    lineB.set(positionB, -1.25, positionB, 1.25);
    labelA.set("A", positionA, 1.1);
    labelB.set("B", positionB, 1.1);
    const vectorA = encode(positionA);
    vectorReadout.set(
      `위치 A(${positionA})의 0, 2, 4, 6번 칸 (파랑, 주황, 초록, 빨강): ${[0, 2, 4, 6].map((index) => formatNumber(vectorA[index], 3)).join(", ")}`,
    );
    similarityReadout.set(
      `위치 A(${positionA})와 위치 B(${positionB})의 코사인 유사도 (16칸 전부): ${formatNumber(similarity(vectorA, encode(positionB)), 3)}`,
    );
  }

  createSlider(container, {
    label: "위치 A",
    minimum: 0,
    maximum: LAST,
    step: 1,
    value: positionA,
    format: (value) => String(value),
    onInput(value) {
      positionA = value;
      draw();
    },
  });
  createSlider(container, {
    label: "위치 B",
    minimum: 0,
    maximum: LAST,
    step: 1,
    value: positionB,
    format: (value) => String(value),
    onInput(value) {
      positionB = value;
      draw();
    },
  });
  draw();
}
