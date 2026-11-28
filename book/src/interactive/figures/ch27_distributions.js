// 27장: 두 분포의 막대를 바꾸며 엔트로피, 교차 엔트로피, KL 발산을 견준다.
// 파란 막대가 진짜 분포 p, 주황 막대가 믿는 분포 q다. 막대 꼭대기의 점을 끌면 무게가 바뀌고,
// 무게를 합으로 나눈 것이 확률이다. 단위는 비트(밑이 2인 로그)다.
// 식은 examples/ch27/entropy.py, cross_entropy_and_divergence.py와 같다.

import { COLORS, createButton, createPlane, createReadout, formatNumber } from "../figure.js";

const NAMES = ["A", "B", "C", "D"];

export function mount(container) {
  const truthWeights = [0.8, 0.4, 0.2, 0.2];
  const beliefWeights = [0.5, 0.5, 0.5, 0.5];

  const plane = createPlane(container, { xRange: [0, 5], yRange: [0, 1.1], aspectRatio: 1.9 });
  const truthBars = NAMES.map(() => plane.addPolygon({ color: COLORS.blue, fill: "#bfdbfe" }));
  const beliefBars = NAMES.map(() => plane.addPolygon({ color: COLORS.orange, fill: "#fed7aa" }));
  NAMES.forEach((name, index) => plane.addLabel({ x: index + 0.82, y: 1.02, text: name, color: COLORS.muted }));
  const truthReadout = createReadout(container);
  const beliefReadout = createReadout(container);
  const valueReadout = createReadout(container);
  const reverseReadout = createReadout(container);

  const normalize = (weights) => {
    const total = weights.reduce((sum, weight) => sum + weight, 0);
    return weights.map((weight) => weight / total);
  };
  const crossEntropy = (truth, belief) =>
    truth.reduce((sum, chance, index) => (chance > 0 ? sum - chance * Math.log2(belief[index]) : sum), 0);
  const show = (distribution) => distribution.map((chance) => formatNumber(chance, 3)).join(", ");

  function draw() {
    const truth = normalize(truthWeights);
    const belief = normalize(beliefWeights);
    NAMES.forEach((name, index) => {
      const center = index + 1;
      truthBars[index].set([
        [center - 0.36, 0],
        [center - 0.36, truthWeights[index]],
        [center - 0.02, truthWeights[index]],
        [center - 0.02, 0],
      ]);
      beliefBars[index].set([
        [center + 0.02, 0],
        [center + 0.02, beliefWeights[index]],
        [center + 0.36, beliefWeights[index]],
        [center + 0.36, 0],
      ]);
    });
    const own = crossEntropy(truth, truth);
    const cross = crossEntropy(truth, belief);
    const reverse = crossEntropy(belief, truth) - crossEntropy(belief, belief);
    truthReadout.set(`진짜 분포 p (파랑): ${show(truth)}`);
    beliefReadout.set(`믿는 분포 q (주황): ${show(belief)}`);
    valueReadout.set(
      `엔트로피 H(p) ${formatNumber(own, 3)}  +  KL(p ‖ q) ${formatNumber(cross - own, 3)}  =  교차 엔트로피 H(p, q) ${formatNumber(cross, 3)} 비트`,
    );
    reverseReadout.set(`순서를 바꾼 KL(q ‖ p) = ${formatNumber(reverse, 3)} 비트`);
  }

  // 무게가 0이면 로그가 끝없이 커지므로 아래를 0.01로 막는다.
  const limit = (y) => Math.min(1, Math.max(0.01, Math.round(y * 100) / 100));
  const truthPoints = NAMES.map((name, index) =>
    plane.addPoint({
      x: index + 0.81,
      y: truthWeights[index],
      color: COLORS.blue,
      draggable: true,
      label: `p의 ${name} 무게`,
      onMove(x, y) {
        truthWeights[index] = limit(y);
        draw();
        return [index + 0.81, truthWeights[index]];
      },
    }),
  );
  const beliefPoints = NAMES.map((name, index) =>
    plane.addPoint({
      x: index + 1.19,
      y: beliefWeights[index],
      color: COLORS.orange,
      draggable: true,
      label: `q의 ${name} 무게`,
      onMove(x, y) {
        beliefWeights[index] = limit(y);
        draw();
        return [index + 1.19, beliefWeights[index]];
      },
    }),
  );

  function setWeights(weights, points, offset, values) {
    values.forEach((value, index) => {
      weights[index] = value;
      points[index].set(index + offset, value);
    });
    draw();
  }
  createButton(container, { label: "q를 p와 같게", onClick: () => setWeights(beliefWeights, beliefPoints, 1.19, truthWeights.slice()) });
  createButton(container, { label: "q를 고르게", onClick: () => setWeights(beliefWeights, beliefPoints, 1.19, [0.5, 0.5, 0.5, 0.5]) });
  createButton(container, { label: "p를 한 칸에 몰기", onClick: () => setWeights(truthWeights, truthPoints, 0.81, [1, 0.01, 0.01, 0.01]) });
  createButton(container, { label: "처음으로", onClick: () => {
    setWeights(truthWeights, truthPoints, 0.81, [0.8, 0.4, 0.2, 0.2]);
    setWeights(beliefWeights, beliefPoints, 1.19, [0.5, 0.5, 0.5, 0.5]);
  } });
  draw();
}
