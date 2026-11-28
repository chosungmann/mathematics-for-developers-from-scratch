// 16장: 맞물린 바퀴 셋. A를 돌리면 B는 첫째 비율만큼, C는 B의 둘째 비율만큼 돈다.
// A에 대한 C의 비율은 두 비율의 곱이다. 이것이 연쇄 법칙이다.

import { COLORS, createPanel, createReadout, createSlider, formatNumber, svgElement } from "../figure.js";

const WHEELS = [
  { name: "A", x: 110, color: COLORS.orange, fill: "#fef3c7" },
  { name: "B", x: 330, color: COLORS.blue, fill: "#dbeafe" },
  { name: "C", x: 550, color: COLORS.green, fill: "#d1fae5" },
];
const RADIUS = 62;
const CENTER_Y = 100;

export function mount(container) {
  let turns = 0.25;
  let firstRatio = 2;
  let secondRatio = 3;

  const panel = createPanel(container);
  const svg = svgElement("svg", { viewBox: "0 0 660 220", role: "img" });
  svg.style.width = "100%";
  svg.style.maxWidth = "40em";
  svg.style.display = "block";
  svg.style.margin = "0 auto";
  panel.append(svg);

  const hands = WHEELS.map((wheel) => {
    svg.append(svgElement("circle", { cx: wheel.x, cy: CENTER_Y, r: RADIUS, fill: wheel.fill, stroke: wheel.color, "stroke-width": 2 }));
    // 눈금 열두 개
    for (let tick = 0; tick < 12; tick++) {
      const angle = (tick * Math.PI) / 6;
      svg.append(
        svgElement("line", {
          x1: wheel.x + (RADIUS - 8) * Math.sin(angle),
          y1: CENTER_Y - (RADIUS - 8) * Math.cos(angle),
          x2: wheel.x + RADIUS * Math.sin(angle),
          y2: CENTER_Y - RADIUS * Math.cos(angle),
          stroke: wheel.color,
          "stroke-width": tick === 0 ? 3 : 1,
        }),
      );
    }
    const hand = svgElement("line", { x1: wheel.x, y1: CENTER_Y, x2: wheel.x, y2: CENTER_Y - RADIUS + 14, stroke: COLORS.ink, "stroke-width": 4, "stroke-linecap": "round" });
    svg.append(hand, svgElement("circle", { cx: wheel.x, cy: CENTER_Y, r: 5, fill: COLORS.ink }));
    const label = svgElement("text", { x: wheel.x, y: CENTER_Y + RADIUS + 30, "text-anchor": "middle", "font-size": 16, "font-weight": "bold", fill: wheel.color });
    svg.append(label);
    return { hand, label, wheel };
  });
  const ratios = [0, 1].map((index) => {
    const x = (WHEELS[index].x + WHEELS[index + 1].x) / 2;
    svg.append(svgElement("line", { x1: x - 36, y1: CENTER_Y, x2: x + 36, y2: CENTER_Y, stroke: COLORS.muted, "stroke-width": 1.5 }));
    svg.append(svgElement("path", { d: `M${x + 36},${CENTER_Y - 5} L${x + 46},${CENTER_Y} L${x + 36},${CENTER_Y + 5} z`, fill: COLORS.muted }));
    const label = svgElement("text", { x: x + 4, y: CENTER_Y - 14, "text-anchor": "middle", "font-size": 16, "font-weight": "bold", fill: COLORS.ink });
    svg.append(label);
    return label;
  });
  const readout = createReadout(container);
  const product = createReadout(container);

  function refresh() {
    const amounts = [turns, turns * firstRatio, turns * firstRatio * secondRatio];
    hands.forEach(({ hand, label, wheel }, index) => {
      hand.setAttribute("transform", `rotate(${amounts[index] * 360} ${wheel.x} ${CENTER_Y})`);
      label.textContent = `${wheel.name}: ${formatNumber(amounts[index], 2)}바퀴`;
    });
    ratios[0].textContent = `× ${formatNumber(firstRatio)}`;
    ratios[1].textContent = `× ${formatNumber(secondRatio)}`;
    readout.set(`A가 1바퀴 돌 때 B는 ${formatNumber(firstRatio)}바퀴, B가 1바퀴 돌 때 C는 ${formatNumber(secondRatio)}바퀴`);
    product.set(`A가 1바퀴 돌 때 C는 ${formatNumber(firstRatio)} × ${formatNumber(secondRatio)} = ${formatNumber(firstRatio * secondRatio, 2)}바퀴`);
  }

  createSlider(container, {
    label: "A를 돌린 양",
    minimum: 0,
    maximum: 1,
    step: 0.05,
    value: turns,
    onInput(value) {
      turns = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "A → B 비율",
    minimum: -3,
    maximum: 3,
    step: 0.5,
    value: firstRatio,
    onInput(value) {
      firstRatio = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "B → C 비율",
    minimum: -3,
    maximum: 3,
    step: 0.5,
    value: secondRatio,
    onInput(value) {
      secondRatio = value;
      refresh();
    },
  });
  refresh();
}
