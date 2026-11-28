// 6장: 점수 세 개를 소프트맥스에 넣어 확률로 바꾼다.
// 계산은 examples/ch06/softmax_stable.py와 같다(가장 큰 값을 빼고 exp를 씌운다).

import { createButton, createPanel, createSlider, formatNumber, htmlElement } from "../figure.js";

const NAMES = ["고양이", "개", "새"];
const LIMIT = 6; // 슬라이더의 범위

function softmax(scores) {
  const largest = Math.max(...scores);
  const exponentials = scores.map((score) => Math.exp(score - largest));
  const total = exponentials.reduce((sum, value) => sum + value, 0);
  return exponentials.map((value) => value / total);
}

export function mount(container) {
  const scores = [2, 1, 0];

  const panel = createPanel(container);
  panel.classList.add("softmax-figure");
  const rows = NAMES.map((name) => {
    const label = htmlElement("div", "softmax-name", name);
    const score = htmlElement("div", "softmax-score");
    const track = htmlElement("div", "softmax-track");
    const bar = htmlElement("div", "softmax-bar");
    track.append(bar);
    const probability = htmlElement("div", "softmax-probability");
    panel.append(label, score, track, probability);
    return { score, bar, probability };
  });
  const total = htmlElement("div", "softmax-total");
  panel.append(total);

  const sliders = [];

  function refresh() {
    const probabilities = softmax(scores);
    rows.forEach((row, index) => {
      row.score.textContent = `점수 ${formatNumber(scores[index])}`;
      row.bar.style.width = `${(probabilities[index] * 100).toFixed(2)}%`;
      row.probability.textContent = formatNumber(probabilities[index], 3);
    });
    const sum = probabilities.reduce((accumulated, value) => accumulated + value, 0);
    total.textContent = `확률의 합: ${formatNumber(sum, 3)}`;
  }

  NAMES.forEach((name, index) => {
    sliders.push(
      createSlider(container, {
        label: `${name} 점수`,
        minimum: -LIMIT,
        maximum: LIMIT,
        step: 0.5,
        value: scores[index],
        onInput(value) {
          scores[index] = value;
          refresh();
        },
      }),
    );
  });
  createButton(container, {
    label: "모든 점수에 1 더하기",
    onClick() {
      if (Math.max(...scores) + 1 > LIMIT) {
        total.textContent = "슬라이더의 범위를 넘어서 더는 올릴 수 없어요.";
        return;
      }
      scores.forEach((score, index) => {
        scores[index] = score + 1;
        sliders[index].set(scores[index]);
      });
      refresh();
    },
  });
  createButton(container, {
    label: "모든 점수를 두 배로",
    onClick() {
      if (Math.max(...scores.map(Math.abs)) * 2 > LIMIT) {
        total.textContent = "슬라이더의 범위를 넘어서 더는 키울 수 없어요.";
        return;
      }
      scores.forEach((score, index) => {
        scores[index] = score * 2;
        sliders[index].set(scores[index]);
      });
      refresh();
    },
  });
  refresh();
}
