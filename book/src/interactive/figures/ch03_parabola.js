// 3장: 이차함수 y = ax² + bx + c. 계수 세 개가 포물선의 모양과 위치를 어떻게 바꾸는지 본다.
// 꼭짓점의 x좌표는 −b / (2a)이다 (examples/ch03/test_ch03.py가 확인한다).

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

function signed(value) {
  return (value < 0 ? "− " : "+ ") + formatNumber(Math.abs(value));
}

export function mount(container) {
  // 0장의 오차 골짜기 (2 + w)² = w² + 4w + 4 에서 시작한다.
  let a = 1;
  let b = 4;
  let c = 4;

  const plane = createPlane(container, { xRange: [-6, 6], yRange: [-6, 10], aspectRatio: 1.4 });
  const curve = plane.addCurve((x) => a * x * x + b * x + c, { color: COLORS.blue });
  const vertex = plane.addPoint({ x: 0, y: 0, color: COLORS.orange });
  const readout = createReadout(container);
  const vertexReadout = createReadout(container);

  function refresh() {
    curve.update();
    readout.set(`y = ${formatNumber(a)}x² ${signed(b)}x ${signed(c)}`);
    if (a === 0) {
      // 제곱 항이 사라지면 직선이 된다. 꼭짓점이 없으므로 점을 그림 밖으로 치운다.
      vertex.set(0, 1e6);
      vertexReadout.set("a가 0이면 제곱 항이 사라져서 직선이 돼요.");
      return;
    }
    const x = -b / (2 * a);
    const y = a * x * x + b * x + c;
    vertex.set(x, y);
    vertexReadout.set(
      `${a > 0 ? "가장 낮은 점" : "가장 높은 점"}: x = ${formatNumber(x, 2)}, y = ${formatNumber(y, 2)}`,
    );
  }

  createSlider(container, {
    label: "a",
    minimum: -2,
    maximum: 2,
    step: 0.25,
    value: a,
    onInput(value) {
      a = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "b",
    minimum: -6,
    maximum: 6,
    step: 0.5,
    value: b,
    onInput(value) {
      b = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "c",
    minimum: -5,
    maximum: 8,
    step: 0.5,
    value: c,
    onInput(value) {
      c = value;
      refresh();
    },
  });
  refresh();
}
