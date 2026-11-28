// 5장: y = A sin(kx + φ). 진폭, 진동수, 위상이 물결을 어떻게 바꾸는지 본다.
// 회색 선은 비교를 위한 기본 물결 y = sin(x)다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

export function mount(container) {
  let amplitude = 1;
  let frequency = 1;
  let phase = 0;

  const plane = createPlane(container, { xRange: [0, 4 * Math.PI], yRange: [-2.4, 2.4], aspectRatio: 2 });
  plane.addCurve(Math.sin, { color: "#d1d5db" });
  const curve = plane.addCurve((x) => amplitude * Math.sin(frequency * x + phase), { color: COLORS.blue });
  const readout = createReadout(container);
  const periodReadout = createReadout(container);

  function refresh() {
    curve.update();
    const phaseText = phase === 0 ? "" : ` + ${formatNumber(phase, 2)}`;
    readout.set(`y = ${formatNumber(amplitude)} × sin(${formatNumber(frequency)}x${phaseText})`);
    periodReadout.set(
      `높이는 ±${formatNumber(amplitude)}, 한 주기의 길이는 2π ÷ ${formatNumber(frequency)} = ${formatNumber((2 * Math.PI) / frequency, 2)}`,
    );
  }

  createSlider(container, {
    label: "진폭 A",
    minimum: 0.5,
    maximum: 2,
    step: 0.1,
    value: amplitude,
    onInput(value) {
      amplitude = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "진동수 k",
    minimum: 0.5,
    maximum: 4,
    step: 0.5,
    value: frequency,
    onInput(value) {
      frequency = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "위상 φ",
    minimum: 0,
    maximum: 6.28,
    step: 0.157,
    value: phase,
    onInput(value) {
      phase = value;
      refresh();
    },
  });
  refresh();
}
