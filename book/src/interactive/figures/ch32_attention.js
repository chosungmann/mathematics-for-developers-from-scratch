// 32장: 문장을 넣고 어텐션 가중치를 본다.
// 단어 버튼을 눌러 문장을 만들면, 줄마다 "이 토큰이 어느 토큰을 얼마나 보는가"가 표로 나온다.
// 아래 표는 문맥에서 온 것을 더해 고쳐진 벡터의 과일 칸과 탈것 칸이다.
// 임베딩과 세 변환(쿼리, 키, 값)은 examples/ch32/embedding.py, attention.py와 같다.

import { createButton, createPanel, createReadout, formatNumber, htmlElement } from "../figure.js";

// 칸의 뜻: [과일, 탈것, 먹기, 타기, 사람]
export const EMBEDDINGS = {
  나는: [0, 0, 0, 0, 1],
  배를: [1, 1, 0, 0, 0],
  사과를: [1, 0, 0, 0, 0],
  버스를: [0, 1, 0, 0, 0],
  먹었다: [0, 0, 1, 0, 0],
  탔다: [0, 0, 0, 1, 0],
};
const MAXIMUM = 6;

// 쿼리: 3 × (과일 + 탈것). 키: 먹기 + 타기. 값: 먹기는 과일 칸으로, 타기는 탈것 칸으로.
const query = (vector) => 3 * (vector[0] + vector[1]);
const key = (vector) => vector[2] + vector[3];
const value = (vector) => [vector[2], vector[3], 0, 0, 0];

// 가중치(줄마다 합이 1)와, 원래 벡터에 어텐션의 출력을 더한 벡터를 돌려준다.
export function attend(tokens, causal) {
  const vectors = tokens.map((token) => EMBEDDINGS[token]);
  const weights = vectors.map((looking, row) => {
    // 키와 쿼리가 1차원이라 나누는 수 sqrt(1)은 1이다.
    const scores = vectors.map((looked, column) => (causal && column > row ? -Infinity : query(looking) * key(looked)));
    const largest = Math.max(...scores);
    const shifted = scores.map((score) => Math.exp(score - largest));
    const total = shifted.reduce((sum, each) => sum + each, 0);
    return shifted.map((each) => each / total);
  });
  const updated = vectors.map((vector, row) =>
    vector.map((entry, index) => entry + weights[row].reduce((sum, weight, column) => sum + weight * value(vectors[column])[index], 0)),
  );
  return { weights, updated };
}

export function mount(container) {
  let tokens = ["나는", "배를", "먹었다"];
  let causal = false;

  const panel = createPanel(container);
  panel.classList.add("attention-figure");
  const grid = htmlElement("div", "attention-grid");
  const meaning = htmlElement("div", "attention-meaning");
  panel.append(grid, meaning);
  const readout = createReadout(container);

  function draw() {
    grid.replaceChildren();
    meaning.replaceChildren();
    if (tokens.length === 0) {
      readout.set("단어 버튼을 눌러 문장을 만들어 보세요.");
      return;
    }
    const { weights, updated } = attend(tokens, causal);
    grid.style.gridTemplateColumns = `auto repeat(${tokens.length}, minmax(2.6em, 1fr))`;
    grid.append(htmlElement("div", "attention-corner", "보는 쪽 ↓  보이는 쪽 →"));
    tokens.forEach((token) => grid.append(htmlElement("div", "attention-head", token)));
    tokens.forEach((token, row) => {
      grid.append(htmlElement("div", "attention-head attention-row", token));
      weights[row].forEach((weight) => {
        const cell = htmlElement("div", "attention-cell", formatNumber(weight, 2));
        cell.style.background = `rgba(37, 99, 235, ${(0.9 * weight).toFixed(3)})`;
        cell.style.color = weight > 0.55 ? "#ffffff" : "#1f2933";
        grid.append(cell);
      });
    });
    meaning.style.gridTemplateColumns = `auto repeat(${tokens.length}, minmax(2.6em, 1fr))`;
    meaning.append(htmlElement("div", "attention-corner", "고쳐진 벡터"));
    tokens.forEach((token) => meaning.append(htmlElement("div", "attention-head", token)));
    ["과일", "탈것"].forEach((name, index) => {
      meaning.append(htmlElement("div", "attention-head attention-row", name));
      tokens.forEach((token, column) => {
        const before = EMBEDDINGS[token][index];
        const after = updated[column][index];
        const cell = htmlElement("div", "attention-cell", formatNumber(after, 2));
        if (after - before > 0.005) {
          cell.classList.add("attention-changed");
        }
        meaning.append(cell);
      });
    });
    readout.set(
      `${tokens.join(" ")}${causal ? "  (미래를 가림: 자기보다 뒤의 토큰은 못 봐요)" : ""}.  주황색 칸은 문맥 때문에 커진 값이에요.`,
    );
  }

  for (const token of Object.keys(EMBEDDINGS)) {
    createButton(container, {
      label: token,
      onClick() {
        if (tokens.length < MAXIMUM) {
          tokens.push(token);
          draw();
        }
      },
    });
  }
  createButton(container, {
    label: "끝 단어 지우기",
    onClick() {
      tokens.pop();
      draw();
    },
  });
  createButton(container, {
    label: "모두 지우기",
    onClick() {
      tokens = [];
      draw();
    },
  });
  const toggle = createButton(container, {
    label: "미래 가리기",
    onClick() {
      causal = !causal;
      toggle.setAttribute("aria-pressed", String(causal));
      draw();
    },
  });
  toggle.setAttribute("aria-pressed", "false");
  draw();
}
