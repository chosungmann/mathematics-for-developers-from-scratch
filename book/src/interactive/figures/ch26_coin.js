// 26장: 동전을 열 번 던진 결과를 보고, 앞면이 나올 확률 p마다 가능도를 본다.
// 곡선은 가능도 p^앞 × (1 - p)^뒤 를 꼭대기가 1이 되게 나눈 것이다.
// 식은 examples/ch26/coin_likelihood.py의 likelihood와 같다.

import { COLORS, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const FLIPS = 10;

export function mount(container) {
  const state = { heads: 7, chance: 0.5 };

  const likelihood = (chance) => chance ** state.heads * (1 - chance) ** (FLIPS - state.heads);
  const best = () => state.heads / FLIPS;

  const plane = createPlane(container, { xRange: [0, 1], yRange: [0, 1.15], aspectRatio: 1.8 });
  const curve = plane.addCurve((chance) => likelihood(chance) / likelihood(best()), { color: COLORS.blue });
  const peak = plane.addSegment({ color: COLORS.orange, dashed: true });
  const drop = plane.addSegment({ color: COLORS.muted, width: 1.5 });
  const dataReadout = createReadout(container);
  const likelihoodReadout = createReadout(container);
  const logReadout = createReadout(container);

  function draw() {
    curve.update();
    const value = likelihood(state.chance);
    const relative = value / likelihood(best());
    peak.set(best(), 0, best(), 1);
    drop.set(state.chance, 0, state.chance, relative);
    point.set(state.chance, relative);
    dataReadout.set(`데이터: 앞면 ${state.heads}번, 뒷면 ${FLIPS - state.heads}번.  가능도가 가장 큰 p = ${formatNumber(best(), 1)}`);
    likelihoodReadout.set(
      `p = ${formatNumber(state.chance, 2)}의 가능도 = ${formatNumber(state.chance, 2)}^${state.heads} × ${formatNumber(1 - state.chance, 2)}^${FLIPS - state.heads} = ${value.toExponential(3)}  (꼭대기의 ${formatNumber(100 * relative, 1)}%)`,
    );
    logReadout.set(value > 0 ? `로그 가능도 = ${formatNumber(Math.log(value), 3)}` : "로그 가능도 = −∞ (이 p로는 이 데이터가 나올 수 없어요)");
  }

  const point = plane.addPoint({
    x: state.chance,
    y: 0,
    color: COLORS.orange,
    draggable: true,
    label: "앞면이 나올 확률 p",
    onMove(x) {
      state.chance = Math.min(1, Math.max(0, Math.round(x * 100) / 100));
      draw();
      return [state.chance, likelihood(state.chance) / likelihood(best())];
    },
  });
  createSlider(container, {
    label: "앞면이 나온 횟수",
    minimum: 0,
    maximum: FLIPS,
    step: 1,
    value: state.heads,
    format: (heads) => `${heads}번`,
    onInput(heads) {
      state.heads = heads;
      draw();
    },
  });
  draw();
}
