// 23장: 넓이로 보는 조건부 확률과 베이즈 정리.
// 왼쪽 정사각형은 전체 세계(넓이 1)다. 세로선이 병이 있는 사람과 없는 사람을 가르고,
// 각 기둥의 아래쪽이 양성이 나온 사람이다. 오른쪽 막대는 양성만 모아 다시 1로 늘인 것이다.
// 계산은 examples/ch23/bayes_rule.py의 posterior와 같다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

export function mount(container) {
  const state = { prior: 0.2, likelihood: 0.9, falseAlarm: 0.1 };

  const plane = createPlane(container, { xRange: [0, 1.6], yRange: [0, 1.08], equalScale: true });
  const world = plane.addPolygon({ color: COLORS.ink, fill: "#ffffff", opacity: 1 });
  world.set([
    [0, 0],
    [0, 1],
    [1, 1],
    [1, 0],
  ]);
  const sickPositive = plane.addPolygon({ color: COLORS.orange, fill: "#fdba74" });
  const healthyPositive = plane.addPolygon({ color: COLORS.blue, fill: "#bfdbfe" });
  const divider = plane.addSegment({ color: COLORS.ink, width: 1.5 });
  const narrowedSick = plane.addPolygon({ color: COLORS.orange, fill: "#fdba74" });
  const narrowedHealthy = plane.addPolygon({ color: COLORS.blue, fill: "#bfdbfe" });
  const sickLabel = plane.addLabel({ x: 0, y: 1, text: "", color: COLORS.orange });
  const healthyLabel = plane.addLabel({ x: 1, y: 1, text: "병이 없다", color: COLORS.muted, anchor: "end" });
  plane.addLabel({ x: 1.2, y: 1, text: "양성만 모으면", color: COLORS.ink });
  const answerLabel = plane.addLabel({ x: 1.2, y: 0, text: "", color: COLORS.orange });
  const positiveReadout = createReadout(container);
  const answerReadout = createReadout(container);

  function rectangle(left, bottom, right, top) {
    return [
      [left, bottom],
      [left, top],
      [right, top],
      [right, bottom],
    ];
  }

  function draw() {
    const { prior, likelihood, falseAlarm } = state;
    const sickArea = prior * likelihood;
    const healthyArea = (1 - prior) * falseAlarm;
    const positive = sickArea + healthyArea;
    const answer = sickArea / positive;
    sickPositive.set(rectangle(0, 0, prior, likelihood));
    healthyPositive.set(rectangle(prior, 0, 1, falseAlarm));
    divider.set(prior, 0, prior, 1);
    narrowedSick.set(rectangle(1.2, 0, 1.45, answer));
    narrowedHealthy.set(rectangle(1.2, answer, 1.45, 1));
    sickLabel.set("병이 있다", 0, 1);
    answerLabel.set(formatNumber(answer, 3), 1.45, answer / 2);
    positiveReadout.set(
      `P(양성) = 주황 넓이 + 파란 넓이 = ${formatNumber(prior, 2)} × ${formatNumber(likelihood, 2)} + ${formatNumber(1 - prior, 2)} × ${formatNumber(falseAlarm, 2)} = ${formatNumber(positive, 4)}`,
    );
    answerReadout.set(
      `P(병 | 양성) = 주황 넓이 / 양성 넓이 = ${formatNumber(sickArea, 4)} / ${formatNumber(positive, 4)} = ${formatNumber(answer, 3)}`,
    );
  }

  createSlider(container, {
    label: "P(병)",
    minimum: 0.01,
    maximum: 0.99,
    step: 0.01,
    value: state.prior,
    onInput(value) {
      state.prior = value;
      draw();
    },
  });
  createSlider(container, {
    label: "P(양성 | 병)",
    minimum: 0.01,
    maximum: 0.99,
    step: 0.01,
    value: state.likelihood,
    onInput(value) {
      state.likelihood = value;
      draw();
    },
  });
  createSlider(container, {
    label: "P(양성 | 병 없음)",
    minimum: 0.01,
    maximum: 0.99,
    step: 0.01,
    value: state.falseAlarm,
    onInput(value) {
      state.falseAlarm = value;
      draw();
    },
  });
  draw();
}
