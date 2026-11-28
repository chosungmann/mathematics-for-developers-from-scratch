// 34장: 온도, top-k, top-p를 바꾸며 다음 토큰의 분포를 본다.
// "오늘" 다음에 올 토큰의 분포다(본문의 작은 언어 모델에서 가져왔다). 막대는 걸러 낸 뒤의 확률이고,
// 걸러져서 뽑힐 수 없게 된 토큰은 회색이다. "스무 번 뽑기"를 누르면 그 분포에서 실제로 뽑는다.
// 식은 examples/ch34의 softmax, keep_top_k, keep_top_p와 같다.

import { createButton, createPanel, createReadout, createSlider, formatNumber, htmlElement } from "../figure.js";

// 토큰 16개 가운데 "오늘" 다음에 실제로 나온 넷과, 한 번도 안 나온 나머지 12개.
const NAMES = ["수학을", "책을", "커피를", "영화를", "<시작>", "<끝>", "공부했다", "나는", "너는", "마셨다", "봤다", "어제", "오늘", "우리는", "읽었다", "좋아한다"];
const COUNTS = [4, 2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
const SHOWN = 8;

// 온도를 건 소프트맥스 뒤에 top-k와 top-p로 거른 분포를 돌려준다.
// NAMES가 이미 확률이 큰 순서(같으면 본문의 토큰 번호 순서)라서 따로 정렬하지 않는다.
export function decode(temperature, topK, topP) {
  const total = COUNTS.reduce((sum, count) => sum + count + 0.01, 0);
  const logits = COUNTS.map((count) => Math.log((count + 0.01) / total));
  const largest = Math.max(...logits);
  let distribution = logits.map((logit) => Math.exp((logit - largest) / temperature));
  const normalize = (values) => {
    const sum = values.reduce((accumulated, value) => accumulated + value, 0);
    return values.map((value) => value / sum);
  };
  distribution = normalize(distribution);
  distribution = normalize(distribution.map((value, index) => (index < topK ? value : 0)));
  let reached = 0;
  let count = distribution.length;
  for (let index = 0; index < distribution.length; index++) {
    reached += distribution[index];
    if (reached >= topP) {
      count = index + 1;
      break;
    }
  }
  return normalize(distribution.map((value, index) => (index < count ? value : 0)));
}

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
  const state = { temperature: 1, topK: 16, topP: 1 };
  const random = createRandom(34);

  const panel = createPanel(container);
  panel.classList.add("decoding-figure");
  panel.append(htmlElement("div", "decoding-title", "나는 오늘 ___"));
  const rows = NAMES.slice(0, SHOWN).map((name) => {
    const row = htmlElement("div", "decoding-row");
    const fill = htmlElement("div", "decoding-fill");
    const track = htmlElement("div", "decoding-track");
    track.append(fill);
    const value = htmlElement("div", "decoding-value");
    row.append(htmlElement("div", "decoding-name", name), track, value);
    panel.append(row);
    return { row, fill, value };
  });
  const rest = htmlElement("div", "decoding-rest");
  panel.append(rest);
  const summary = createReadout(container);
  const samples = createReadout(container);

  function draw() {
    const distribution = decode(state.temperature, state.topK, state.topP);
    rows.forEach(({ row, fill, value }, index) => {
      fill.style.width = `${(100 * distribution[index]).toFixed(1)}%`;
      value.textContent = formatNumber(distribution[index], 3);
      row.classList.toggle("decoding-removed", distribution[index] === 0);
    });
    const hidden = distribution.slice(SHOWN).reduce((sum, value) => sum + value, 0);
    rest.textContent = `나머지 ${NAMES.length - SHOWN}개 토큰의 확률을 합치면 ${formatNumber(hidden, 3)}`;
    const entropy = distribution.reduce((sum, value) => (value > 0 ? sum - value * Math.log2(value) : sum), 0);
    const alive = distribution.filter((value) => value > 0).length;
    summary.set(
      `뽑힐 수 있는 토큰 ${alive}개.  엔트로피 ${formatNumber(entropy, 3)}비트,  2^엔트로피 = ${formatNumber(2 ** entropy, 2)}`,
    );
    samples.set("\"스무 번 뽑기\"를 눌러 이 분포에서 뽑아 보세요.");
  }

  function sample() {
    const distribution = decode(state.temperature, state.topK, state.topP);
    const picked = [];
    for (let index = 0; index < 20; index++) {
      let threshold = random();
      let chosen = distribution.length - 1;
      for (let token = 0; token < distribution.length; token++) {
        threshold -= distribution[token];
        if (threshold < 0) {
          chosen = token;
          break;
        }
      }
      picked.push(NAMES[chosen]);
    }
    samples.set(picked.join(" · "));
  }

  createSlider(container, {
    label: "온도 T",
    minimum: 0.1,
    maximum: 3,
    step: 0.05,
    value: state.temperature,
    onInput(value) {
      state.temperature = value;
      draw();
    },
  });
  createSlider(container, {
    label: "top-k",
    minimum: 1,
    maximum: 16,
    step: 1,
    value: state.topK,
    format: (value) => (value === 16 ? "끔" : `${value}개`),
    onInput(value) {
      state.topK = value;
      draw();
    },
  });
  createSlider(container, {
    label: "top-p",
    minimum: 0.05,
    maximum: 1,
    step: 0.05,
    value: state.topP,
    format: (value) => (value === 1 ? "끔" : formatNumber(value, 2)),
    onInput(value) {
      state.topP = value;
      draw();
    },
  });
  createButton(container, { label: "스무 번 뽑기", onClick: sample });
  draw();
}
