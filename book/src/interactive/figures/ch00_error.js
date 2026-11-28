// 0장: 가중치 하나를 바꾸면 오차가 어떻게 변하는지 보여 주는 골짜기.
// 오차는 examples/ch00/error.py의 error(w)이고, 그 값은 (2 + w)^2 이다.
// (examples/ch00/test_ch00.py가 두 식이 같음을 확인한다.)

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const MINIMUM = -4;
const MAXIMUM = 0;

function error(weight) {
  return (2 + weight) ** 2;
}

export function mount(container) {
  let weight = -0.5;

  const plane = createPlane(container, { xRange: [-4.5, 0.5], yRange: [-0.5, 4.5], aspectRatio: 1.6 });
  plane.addCurve(error, { color: COLORS.blue });
  plane.addLabel({ x: 0.5, y: 0, text: "가중치", color: COLORS.muted, anchor: "end" });
  plane.addLabel({ x: 0, y: 4.5, text: "오차", color: COLORS.muted });
  const readout = createReadout(container);

  const point = plane.addPoint({
    x: weight,
    y: error(weight),
    color: COLORS.orange,
    draggable: true,
    label: "가중치",
    // 점은 곡선 위에서만 움직인다.
    onMove(x) {
      weight = Math.min(MAXIMUM, Math.max(MINIMUM, Math.round(x * 10) / 10));
      slider.set(weight);
      refresh();
      return [weight, error(weight)];
    },
  });

  const slider = createSlider(container, {
    label: "가중치",
    minimum: MINIMUM,
    maximum: MAXIMUM,
    step: 0.1,
    value: weight,
    onInput(value) {
      weight = value;
      point.set(weight, error(weight));
      refresh();
    },
  });

  function refresh() {
    const current = error(weight);
    const verdict = current === 0 ? "  ← 여기가 골짜기의 바닥이에요" : "";
    readout.set(`가중치 ${formatNumber(weight)} → 오차 ${formatNumber(current, 2)}${verdict}`);
  }
  refresh();
}
