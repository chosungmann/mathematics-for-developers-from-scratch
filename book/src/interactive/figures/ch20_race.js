// 20장: 같은 지형, 같은 출발점에서 세 가지 방법을 함께 굴린다.
//   경사 하강법:  x ← x − η g
//   모멘텀:       v ← β v + g,  x ← x − η v
//   Adam:         m ← 0.9 m + 0.1 g,  s ← 0.999 s + 0.001 g²,
//                 x ← x − η (m / (1 − 0.9ᵗ)) / (√(s / (1 − 0.999ᵗ)) + 1e−8)
// 길쭉한 골짜기에서 20걸음 간 자리는 examples/ch20/test_ch20.py의 값과 같아야 한다.

import { COLORS, createButton, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";
import { TERRAINS } from "./ch19_terrains.js";

const RANGE_X = 3;
const RANGE_Y = 2.2;
const METHODS = [
  { name: "경사 하강법", color: COLORS.muted },
  { name: "모멘텀", color: COLORS.orange },
  { name: "Adam", color: COLORS.green },
];

export function mount(container) {
  let selected = 0;
  const rates = { plain: 0.1, momentum: 0.02, adam: 0.2 };
  let beta = 0.9;
  let start = TERRAINS[0].start.slice();
  let runners = [];
  let redraw = () => {};

  function reset() {
    runners = METHODS.map(() => ({ path: [start.slice()], velocity: [0, 0], mean: [0, 0], square: [0, 0] }));
  }

  function advance(count) {
    const terrain = TERRAINS[selected];
    for (let index = 0; index < count; index++) {
      runners.forEach((runner, method) => {
        const [x, y] = runner.path[runner.path.length - 1];
        if (!Number.isFinite(x) || Math.abs(x) > 1e6 || Math.abs(y) > 1e6) {
          return;
        }
        const gradient = terrain.gradient(x, y);
        const step = runner.path.length;
        let move;
        if (method === 0) {
          move = gradient.map((g) => rates.plain * g);
        } else if (method === 1) {
          runner.velocity = runner.velocity.map((v, i) => beta * v + gradient[i]);
          move = runner.velocity.map((v) => rates.momentum * v);
        } else {
          runner.mean = runner.mean.map((m, i) => 0.9 * m + 0.1 * gradient[i]);
          runner.square = runner.square.map((s, i) => 0.999 * s + 0.001 * gradient[i] ** 2);
          move = runner.mean.map(
            (m, i) => (rates.adam * (m / (1 - 0.9 ** step))) / (Math.sqrt(runner.square[i] / (1 - 0.999 ** step)) + 1e-8),
          );
        }
        runner.path.push([x - move[0], y - move[1]]);
      });
    }
    redraw();
  }

  const stage = document.createElement("div");
  container.append(stage);

  function build() {
    stage.replaceChildren();
    const terrain = TERRAINS[selected];
    const plane = createPlane(stage, { xRange: [-RANGE_X, RANGE_X], yRange: [-RANGE_Y, RANGE_Y], equalScale: true });
    plane.addContours(terrain.f, { levels: terrain.levels });
    const trails = METHODS.map((method) => plane.addPath({ color: method.color }));
    const readouts = METHODS.map(() => createReadout(stage));

    redraw = () => {
      runners.forEach((runner, index) => {
        trails[index].set(runner.path.filter(([x, y]) => Math.abs(x) < 50 && Math.abs(y) < 50));
        const [x, y] = runner.path[runner.path.length - 1];
        const outside = Math.abs(x) > RANGE_X || Math.abs(y) > RANGE_Y;
        readouts[index].set(
          `${METHODS[index].name}: ${runner.path.length - 1}걸음, ` +
            (outside ? "지도 밖으로 나갔어요" : `자리 (${formatNumber(x, 3)}, ${formatNumber(y, 3)}), 높이 ${formatNumber(terrain.f(x, y), 4)}`),
        );
      });
    };

    plane.addPoint({
      x: start[0],
      y: start[1],
      color: COLORS.ink,
      draggable: true,
      label: "출발점",
      onMove(x, y) {
        start = [
          Math.min(RANGE_X, Math.max(-RANGE_X, Math.round(x * 10) / 10)),
          Math.min(RANGE_Y, Math.max(-RANGE_Y, Math.round(y * 10) / 10)),
        ];
        reset();
        redraw();
        return start;
      },
    });
    redraw();
  }

  const sliders = [
    ["경사 하강법의 학습률", "plain", 0.01, 0.3, 0.01],
    ["모멘텀의 학습률", "momentum", 0.005, 0.1, 0.005],
    ["Adam의 학습률", "adam", 0.01, 0.5, 0.01],
  ];
  for (const [label, key, minimum, maximum, step] of sliders) {
    createSlider(container, {
      label,
      minimum,
      maximum,
      step,
      value: rates[key],
      onInput(value) {
        rates[key] = value;
      },
    });
  }
  createSlider(container, {
    label: "모멘텀의 β",
    minimum: 0,
    maximum: 0.95,
    step: 0.05,
    value: beta,
    onInput(value) {
      beta = value;
    },
  });
  createButton(container, { label: "한 걸음", onClick: () => advance(1) });
  createButton(container, { label: "20걸음", onClick: () => advance(20) });
  createButton(container, {
    label: "처음으로",
    onClick() {
      reset();
      redraw();
    },
  });
  createSelect(container, {
    label: "지형",
    options: TERRAINS.map((entry) => entry.name),
    value: selected,
    onChange(index) {
      selected = index;
      start = TERRAINS[index].start.slice();
      reset();
      build();
    },
  });
  reset();
  build();
}
