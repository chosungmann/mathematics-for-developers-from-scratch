// 23장: 주사위를 많이 던질수록 각 눈이 나온 비율이 1/6에 다가간다.
// 막대는 눈마다 나온 비율이고, 점선은 1/6이다.

import { COLORS, createButton, createPlane, createReadout, formatNumber } from "../figure.js";

// 씨앗이 같으면 늘 같은 수열을 내는 간단한 난수 생성기.
function createRandom(seed) {
  let state = seed;
  return () => {
    state = (state + 0x6d2b79f5) | 0;
    let value = Math.imul(state ^ (state >>> 15), 1 | state);
    value = (value + Math.imul(value ^ (value >>> 7), 61 | value)) ^ value;
    return ((value ^ (value >>> 14)) >>> 0) / 4294967296;
  };
}

export function mount(container) {
  let random = createRandom(23);
  let counts = [0, 0, 0, 0, 0, 0];
  let total = 0;

  const plane = createPlane(container, { xRange: [0, 7], yRange: [0, 1], aspectRatio: 1.8 });
  const bars = counts.map(() => plane.addPolygon({ color: COLORS.blue, fill: "#dbeafe" }));
  const expected = plane.addSegment({ color: COLORS.orange, dashed: true });
  expected.set(0.4, 1 / 6, 6.6, 1 / 6);
  plane.addLabel({ x: 6.6, y: 1 / 6, text: "1/6", color: COLORS.orange, anchor: "end" });
  const countReadout = createReadout(container);
  const evenReadout = createReadout(container);

  function draw() {
    counts.forEach((count, index) => {
      const height = total === 0 ? 0 : count / total;
      const left = index + 0.6;
      bars[index].set([
        [left, 0],
        [left, height],
        [left + 0.8, height],
        [left + 0.8, 0],
      ]);
    });
    countReadout.set(`던진 횟수 ${total}번. 눈마다 나온 횟수: ${counts.join(", ")}`);
    if (total === 0) {
      evenReadout.set("버튼을 눌러 주사위를 던져 보세요.");
    } else {
      const even = (counts[1] + counts[3] + counts[5]) / total;
      evenReadout.set(`짝수가 나온 비율 ${formatNumber(even, 4)} (확률은 0.5)`);
    }
  }

  function roll(times) {
    for (let index = 0; index < times; index++) {
      counts[Math.floor(random() * 6)] += 1;
    }
    total += times;
    draw();
  }

  for (const times of [1, 10, 100, 10000]) {
    createButton(container, { label: `${times}번 던지기`, onClick: () => roll(times) });
  }
  createButton(container, {
    label: "처음부터",
    onClick() {
      random = createRandom(23);
      counts = [0, 0, 0, 0, 0, 0];
      total = 0;
      draw();
    },
  });
  draw();
}
