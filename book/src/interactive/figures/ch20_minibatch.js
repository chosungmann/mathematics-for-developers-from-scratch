// 20장: 배치 하나로 구한 그래디언트는 흩어진다. 배치가 클수록 덜 흩어진다.
// 데이터 200개(y = 2x + 1에 잡음)에 직선 y = wx + b를 맞추는 손실의 지형 위에서,
// 검은 화살표는 데이터 전부로 구한 내리막 방향, 주황 화살표는 배치 하나로 구한 방향이다.
// 그래디언트의 식은 examples/ch20/minibatch_gradient.py의 gradient와 같다.

import { COLORS, createButton, createPlane, createReadout, createSlider, formatNumber } from "../figure.js";

const BATCH_SIZES = [1, 2, 5, 10, 20, 50, 100, 200];
const ARROWS = 16;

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
  const random = createRandom(7);
  const normal = () => Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random());
  const data = Array.from({ length: 200 }, () => {
    const x = 2 * random() - 1;
    return [x, 2 * x + 1 + 0.3 * normal()];
  });

  function gradient(w, b, rows) {
    let gw = 0;
    let gb = 0;
    for (const [x, y] of rows) {
      const error = w * x + b - y;
      gw += 2 * error * x;
      gb += 2 * error;
    }
    return [gw / rows.length, gb / rows.length];
  }

  function loss(w, b) {
    let total = 0;
    for (const [x, y] of data) {
      total += (w * x + b - y) ** 2;
    }
    return total / data.length;
  }

  const position = { w: 0, b: 0 };
  let sizeIndex = 3;

  const plane = createPlane(container, { xRange: [-1, 4], yRange: [-1, 3], equalScale: true });
  plane.addContours(loss, { levels: [0.15, 0.3, 0.6, 1, 1.6, 2.4, 3.5, 5] });
  const estimates = Array.from({ length: ARROWS }, () => plane.addArrow({ color: COLORS.orange, width: 1.5 }));
  const truth = plane.addArrow({ color: COLORS.ink, width: 3.5 });
  const fullReadout = createReadout(container);
  const spreadReadout = createReadout(container);

  function draw() {
    const size = BATCH_SIZES[sizeIndex];
    const [fw, fb] = gradient(position.w, position.b, data);
    const scale = 0.4;
    truth.set(position.w, position.b, position.w - scale * fw, position.b - scale * fb);
    let squared = 0;
    for (const arrow of estimates) {
      // 겹치지 않게 size개를 뽑는다.
      const pool = data.slice();
      const batch = [];
      for (let index = 0; index < size; index++) {
        const pick = Math.floor(random() * pool.length);
        batch.push(pool.splice(pick, 1)[0]);
      }
      const [gw, gb] = gradient(position.w, position.b, batch);
      arrow.set(position.w, position.b, position.w - scale * gw, position.b - scale * gb);
      squared += (gw - fw) ** 2 + (gb - fb) ** 2;
    }
    fullReadout.set(`데이터 200개 전부로 구한 그래디언트: (${formatNumber(fw, 2)}, ${formatNumber(fb, 2)})`);
    spreadReadout.set(
      `${size}개씩 뽑은 배치 ${ARROWS}개의 그래디언트가 그 값에서 벗어난 정도: 평균 ${formatNumber(Math.sqrt(squared / ARROWS), 3)}`,
    );
  }

  plane.addPoint({
    x: position.w,
    y: position.b,
    color: COLORS.ink,
    draggable: true,
    label: "지금의 가중치 (w, b)",
    onMove(x, y) {
      position.w = Math.min(3.5, Math.max(-0.5, Math.round(x * 4) / 4));
      position.b = Math.min(2.5, Math.max(-0.5, Math.round(y * 4) / 4));
      draw();
      return [position.w, position.b];
    },
  });
  createSlider(container, {
    label: "배치 크기",
    minimum: 0,
    maximum: BATCH_SIZES.length - 1,
    step: 1,
    value: sizeIndex,
    format: (index) => `${BATCH_SIZES[index]}개`,
    onInput(index) {
      sizeIndex = index;
      draw();
    },
  });
  createButton(container, { label: "다시 뽑기", onClick: draw });
  draw();
}
