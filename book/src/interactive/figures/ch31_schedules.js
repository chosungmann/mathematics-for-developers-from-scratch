// 31장: 학습률 스케줄을 골라 손실 곡선을 비교한다.
// 위 그림은 걸음마다의 학습률, 아래 그림은 잡음 섞인 그릇 0.5 × (x² + y²)을 내려가는
// 손실 곡선이다(세로축은 손실이 10의 몇 제곱인가). 회색은 바로 앞에 본 스케줄이다.
// 스케줄의 식은 examples/ch31/schedules.py와 같다. 잡음은 그림 안의 고정된 난수라서
// 실행 칸의 숫자와는 조금 다르다.

import { COLORS, createPlane, createReadout, createSelect, createSlider, formatNumber } from "../figure.js";

const STEPS = 600;
const WARMUP = 100;

const cosine = (step, total, peak) => peak * 0.5 * (1 + Math.cos((Math.PI * step) / total));
export const SCHEDULES = [
  { name: "상수", rate: (step, total, peak) => peak },
  { name: "계단 (3분의 1마다 10분의 1로)", rate: (step, total, peak) => peak * 0.1 ** Math.floor((3 * step) / total) },
  { name: "코사인", rate: cosine },
  {
    name: "워밍업 + 코사인",
    rate: (step, total, peak) => (step < WARMUP ? (peak * (step + 1)) / WARMUP : cosine(step - WARMUP, total - WARMUP, peak)),
  },
];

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
  let chosen = 0;
  let peak = 0.3;
  let previous = [];

  // 학습률은 꼭대기의 몇 배인지로 그린다. 꼭대기를 바꿔도 모양이 한눈에 보인다.
  const rates = createPlane(container, { xRange: [0, STEPS], yRange: [0, 1.15], aspectRatio: 3 });
  const ratePath = rates.addPath({ color: COLORS.blue, width: 2.5, dots: false });
  rates.addLabel({ x: 10, y: 1.0, text: "학습률 (꼭대기의 몇 배)", color: COLORS.muted });
  const losses = createPlane(container, { xRange: [0, STEPS], yRange: [-3.5, 2.5], aspectRatio: 2.2 });
  const previousPath = losses.addPath({ color: "#cbd5e1", width: 2, dots: false });
  const lossPath = losses.addPath({ color: COLORS.orange, width: 2, dots: false });
  losses.addLabel({ x: 10, y: 2.05, text: "손실 (10의 몇 제곱)", color: COLORS.muted });
  const readout = createReadout(container);

  function run() {
    // 스케줄을 바꿔도 같은 잡음을 쓰도록 매번 같은 씨앗에서 시작한다.
    const random = createRandom(31);
    const normal = () => Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random());
    let x = 8;
    let y = -6;
    const history = [];
    const schedule = [];
    for (let step = 0; step < STEPS; step++) {
      const rate = SCHEDULES[chosen].rate(step, STEPS, peak);
      x -= rate * (x + normal());
      y -= rate * (y + normal());
      schedule.push([step, rate / peak]);
      history.push(0.5 * (x * x + y * y));
    }
    return { schedule, history };
  }

  function draw(keepPrevious) {
    const { schedule, history } = run();
    const points = history.map((loss, step) => [step, Math.max(-3.5, Math.min(2.5, Math.log10(Math.max(loss, 1e-300))))]);
    previousPath.set(keepPrevious ? previous : []);
    ratePath.set(schedule);
    lossPath.set(points);
    previous = points;
    const last = history.slice(-100).reduce((sum, loss) => sum + loss, 0) / 100;
    const text = Number.isFinite(last) && last < 1e6 ? last.toPrecision(3) : "발산했어요";
    readout.set(
      `${SCHEDULES[chosen].name}, 꼭대기 ${formatNumber(peak, 2)}:  20걸음 뒤의 손실 ${history[19].toPrecision(3)},  마지막 100걸음의 평균 ${text}`,
    );
  }

  createSelect(container, {
    label: "스케줄",
    options: SCHEDULES.map((schedule) => schedule.name),
    value: chosen,
    onChange(index) {
      chosen = index;
      draw(true);
    },
  });
  createSlider(container, {
    label: "꼭대기 학습률",
    minimum: 0.01,
    maximum: 2.1,
    step: 0.01,
    value: peak,
    onInput(value) {
      peak = value;
      draw(false);
    },
  });
  draw(false);
}
