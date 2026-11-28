// 28장: 숫자를 그려 넣고 신경망의 층마다 값을 본다. 학습도 이 페이지 안에서 한다.
// 왼쪽 격자에 숫자를 그리면 가운데(숨은 층 32칸)와 오른쪽(확률 10칸)이 바로 바뀐다.
// "학습시키기"를 누르면 손글씨 숫자 1,500장으로 한 바퀴씩 학습하고, 그리는 대로 답이 달라진다.
// 신경망의 계산은 ch28_network.js에 있고, 그 식은 examples/ch28과 같다.

import { loadDataFile } from "../data_files.js";
import { createButton, createPanel, createReadout, formatNumber, htmlElement } from "../figure.js";
import { createNetwork, createRandom, evaluate, forward, trainEpoch } from "./ch28_network.js";

const SIDE = 8;
const EPOCHS = 30;
const TRAINING_COUNT = 1500;

// 처음에 그려져 있는 숫자 3. 값은 데이터와 같이 0부터 16까지다.
const STARTING_DIGIT = [
  [0, 0, 6, 14, 16, 10, 0, 0],
  [0, 4, 14, 6, 6, 16, 2, 0],
  [0, 0, 0, 0, 6, 16, 2, 0],
  [0, 0, 2, 12, 16, 8, 0, 0],
  [0, 0, 0, 4, 10, 16, 4, 0],
  [0, 0, 0, 0, 0, 14, 8, 0],
  [0, 4, 10, 6, 8, 16, 4, 0],
  [0, 0, 8, 14, 14, 6, 0, 0],
].flat();

export function mount(container) {
  const pixels = Float64Array.from(STARTING_DIGIT);
  let random = createRandom(28);
  let network = createNetwork(random);
  let data = null;
  let epoch = 0;
  let training = false;
  let cursor = 27;
  let sample = 0;

  const panel = createPanel(container);
  panel.classList.add("digits-figure");

  const drawing = htmlElement("div", "digits-column");
  const grid = htmlElement("div", "digits-grid");
  grid.tabIndex = 0;
  grid.setAttribute("role", "application");
  grid.setAttribute("aria-label", "숫자를 그리는 8×8 격자. 방향키로 옮기고 스페이스로 칠하고 백스페이스로 지워요.");
  const cells = Array.from({ length: SIDE * SIDE }, () => htmlElement("div", "digits-cell"));
  grid.append(...cells);
  drawing.append(htmlElement("div", "digits-title", "입력 8×8 = 64칸"), grid);

  const middle = htmlElement("div", "digits-column");
  const hiddenGrid = htmlElement("div", "digits-hidden");
  const hiddenCells = Array.from({ length: 32 }, () => htmlElement("div", "digits-hidden-cell"));
  hiddenGrid.append(...hiddenCells);
  middle.append(htmlElement("div", "digits-title", "가운데 층 32칸 (ReLU 뒤)"), hiddenGrid);

  const output = htmlElement("div", "digits-column");
  const bars = htmlElement("div", "digits-bars");
  const rows = Array.from({ length: 10 }, (unused, digit) => {
    const row = htmlElement("div", "digits-row");
    const fill = htmlElement("div", "digits-fill");
    const track = htmlElement("div", "digits-track");
    track.append(fill);
    const value = htmlElement("div", "digits-value");
    row.append(htmlElement("div", "digits-name", String(digit)), track, value);
    bars.append(row);
    return { row, fill, value };
  });
  output.append(htmlElement("div", "digits-title", "확률 10칸 (소프트맥스 뒤)"), bars);
  panel.append(drawing, middle, output);

  const answerReadout = createReadout(container);
  const trainingReadout = createReadout(container);

  function draw() {
    const { hidden, probabilities } = forward(network, pixels.map((value) => value / 16));
    cells.forEach((cell, index) => {
      const shade = Math.round(255 - (pixels[index] / 16) * 225);
      cell.style.background = `rgb(${shade}, ${shade}, ${shade})`;
      cell.classList.toggle("digits-cursor", index === cursor && document.activeElement === grid);
    });
    const strongest = Math.max(...hidden, 1e-9);
    hiddenCells.forEach((cell, index) => {
      cell.style.background = `rgba(37, 99, 235, ${(hidden[index] / strongest).toFixed(3)})`;
    });
    const guess = probabilities.indexOf(Math.max(...probabilities));
    rows.forEach(({ row, fill, value }, digit) => {
      fill.style.width = `${(100 * probabilities[digit]).toFixed(1)}%`;
      value.textContent = formatNumber(probabilities[digit], 3);
      row.classList.toggle("digits-guess", digit === guess);
    });
    const active = hidden.filter((value) => value > 0).length;
    answerReadout.set(
      `모델의 답: ${guess} (확률 ${formatNumber(probabilities[guess], 3)}).  가운데 층에서 켜진 칸 ${active}개 / 32개`,
    );
  }

  let reported = "";
  function report(text) {
    reported = text;
    trainingReadout.set(text);
  }

  // 붓: 누른 칸은 16으로, 위아래와 양옆 칸은 6씩 더한다. 데이터의 흐릿한 획을 흉내 낸다.
  function paint(index, erase = false) {
    if (erase) {
      pixels[index] = 0;
    } else {
      const row = Math.floor(index / SIDE);
      const column = index % SIDE;
      pixels[index] = 16;
      for (const [rowStep, columnStep] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) {
        const nextRow = row + rowStep;
        const nextColumn = column + columnStep;
        if (nextRow >= 0 && nextRow < SIDE && nextColumn >= 0 && nextColumn < SIDE) {
          const neighbor = nextRow * SIDE + nextColumn;
          pixels[neighbor] = Math.min(16, pixels[neighbor] + 6);
        }
      }
    }
    draw();
  }

  function cellAt(event) {
    const box = grid.getBoundingClientRect();
    const column = Math.floor(((event.clientX - box.left) / box.width) * SIDE);
    const row = Math.floor(((event.clientY - box.top) / box.height) * SIDE);
    if (row < 0 || row >= SIDE || column < 0 || column >= SIDE) {
      return null;
    }
    return row * SIDE + column;
  }

  let lastPainted = null;
  function paintFromPointer(event) {
    const index = cellAt(event);
    if (index !== null && index !== lastPainted) {
      lastPainted = index;
      cursor = index;
      paint(index);
    }
  }
  grid.addEventListener("pointerdown", (event) => {
    grid.setPointerCapture(event.pointerId);
    lastPainted = null;
    paintFromPointer(event);
    event.preventDefault();
  });
  grid.addEventListener("pointermove", (event) => {
    if (grid.hasPointerCapture(event.pointerId)) {
      paintFromPointer(event);
    }
  });
  grid.addEventListener("keydown", (event) => {
    const steps = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -SIDE, ArrowDown: SIDE };
    if (event.key in steps) {
      const next = cursor + steps[event.key];
      const sameRow = Math.floor(next / SIDE) === Math.floor(cursor / SIDE);
      if (next >= 0 && next < SIDE * SIDE && (Math.abs(steps[event.key]) === SIDE || sameRow)) {
        cursor = next;
      }
      draw();
    } else if (event.key === " " || event.key === "Enter") {
      paint(cursor);
    } else if (event.key === "Backspace" || event.key === "Delete") {
      paint(cursor, true);
    } else {
      return;
    }
    event.preventDefault();
  });
  grid.addEventListener("focus", draw);
  grid.addEventListener("blur", draw);

  async function loadData() {
    if (data === null) {
      report("손글씨 숫자 1,797장을 내려받는 중이에요.");
      const text = new TextDecoder().decode(await loadDataFile("data/optdigits.tes"));
      const table = text.trim().split("\n").map((line) => line.split(",").map(Number));
      // 데이터가 쓴 사람과 숫자의 순서대로 들어 있으므로, 나누기 전에 섞는다.
      const shuffle = createRandom(1797);
      for (let index = table.length - 1; index > 0; index--) {
        const other = Math.floor(shuffle() * (index + 1));
        [table[index], table[other]] = [table[other], table[index]];
      }
      const inputs = table.map((row) => Float64Array.from(row.slice(0, 64), (value) => value / 16));
      const answers = table.map((row) => row[64]);
      data = {
        trainingInputs: inputs.slice(0, TRAINING_COUNT),
        trainingAnswers: answers.slice(0, TRAINING_COUNT),
        testInputs: inputs.slice(TRAINING_COUNT),
        testAnswers: answers.slice(TRAINING_COUNT),
      };
    }
    return data;
  }

  function describe() {
    const training = evaluate(network, data.trainingInputs, data.trainingAnswers);
    const test = evaluate(network, data.testInputs, data.testAnswers);
    report(
      `${epoch}바퀴: 손실 ${formatNumber(training.loss, 3)}, 시험용 ${data.testInputs.length}장의 정확도 ${formatNumber(100 * test.accuracy, 1)}%`,
    );
  }

  async function train() {
    if (training) {
      return;
    }
    training = true;
    trainButton.disabled = true;
    try {
      await loadData();
      const target = Math.min(EPOCHS, epoch + 5);
      while (epoch < target) {
        trainEpoch(network, data.trainingInputs, data.trainingAnswers, random);
        epoch += 1;
        describe();
        draw();
        // 한 바퀴마다 화면을 그릴 틈을 준다.
        await new Promise((resolve) => setTimeout(resolve, 60));
      }
      if (epoch >= EPOCHS) {
        report(`${reported}  (${EPOCHS}바퀴를 다 돌았어요.)`);
      }
    } catch (error) {
      report("데이터를 내려받지 못했어요. 인터넷 연결을 확인하고 다시 눌러 보세요.");
    }
    training = false;
    trainButton.disabled = epoch >= EPOCHS;
  }

  const trainButton = createButton(container, { label: "5바퀴 학습시키기", onClick: train });
  createButton(container, {
    label: "시험용 이미지 가져오기",
    async onClick() {
      try {
        await loadData();
      } catch (error) {
        report("데이터를 내려받지 못했어요. 인터넷 연결을 확인하고 다시 눌러 보세요.");
        return;
      }
      const input = data.testInputs[sample % data.testInputs.length];
      const answer = data.testAnswers[sample % data.testInputs.length];
      sample += 1;
      input.forEach((value, index) => {
        pixels[index] = value * 16;
      });
      draw();
      if (!training) {
        report(`시험용 이미지 ${sample}번을 가져왔어요. 정답: ${answer}`);
      }
    },
  });
  createButton(container, {
    label: "지우기",
    onClick() {
      pixels.fill(0);
      draw();
    },
  });
  createButton(container, {
    label: "학습 전으로",
    onClick() {
      if (training) {
        return;
      }
      random = createRandom(28);
      network = createNetwork(random);
      epoch = 0;
      trainButton.disabled = false;
      report("학습 전이에요. 가중치가 난수라서 답이 엉터리예요.");
      draw();
    },
  });

  report("학습 전이에요. 가중치가 난수라서 답이 엉터리예요. \"5바퀴 학습시키기\"를 눌러 보세요.");
  draw();
}
