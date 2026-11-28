// 35장: 랭크를 낮추며 그림이 뭉개지는 정도를 본다.
// 왼쪽은 64 × 64 원본, 오른쪽은 큰 특잇값 k개만 남긴 근사다. 아래 그래프는 특잇값 64개의 크기다
// (세로축은 10의 몇 제곱인가).
// 그림은 examples/ch35/picture.py의 picture와 같은 식으로 만든다. 특잇값 분해는 야코비
// 방법으로 구하고, examples/ch35/test_ch35.py가 고정해 둔 NumPy의 값과 대조한다.

import { COLORS, createPanel, createPlane, createReadout, createSlider, formatNumber, htmlElement } from "../figure.js";

const SIZE = 64;

// 식으로 그린 흑백 그림. 줄 우선으로 편 Float64Array(64 × 64)를 돌려준다.
export function picture() {
  const image = new Float64Array(SIZE * SIZE);
  for (let i = 0; i < SIZE; i++) {
    for (let j = 0; j < SIZE; j++) {
      const row = i / (SIZE - 1);
      const column = j / (SIZE - 1);
      let value = 0.25 + 0.3 * column;
      if ((row - 0.38) * (row - 0.38) + (column - 0.36) * (column - 0.36) < 0.22 * 0.22) {
        value += 0.6;
      }
      if (Math.abs(row - column - 0.2) < 0.04) {
        value += 0.4;
      }
      if (row > 0.7 && row < 0.88 && column > 0.55 && column < 0.92) {
        value -= 0.2;
      }
      image[i * SIZE + j] = value;
    }
  }
  return image;
}

// 한쪽 야코비 방법으로 정사각 행렬의 특잇값 분해를 구한다.
// 열들이 서로 수직이 될 때까지 두 열씩 돌린다. 끝나면 열의 길이가 특잇값이다.
// 돌려주는 것: 특잇값(큰 순서), 왼쪽 벡터들(열), 오른쪽 벡터들(열).
export function decompose(matrix, size) {
  const work = Float64Array.from(matrix);
  const rotation = new Float64Array(size * size);
  for (let index = 0; index < size; index++) {
    rotation[index * size + index] = 1;
  }
  for (let sweep = 0; sweep < 60; sweep++) {
    let changed = 0;
    for (let p = 0; p < size - 1; p++) {
      for (let q = p + 1; q < size; q++) {
        let alpha = 0;
        let beta = 0;
        let gamma = 0;
        for (let row = 0; row < size; row++) {
          const a = work[row * size + p];
          const b = work[row * size + q];
          alpha += a * a;
          beta += b * b;
          gamma += a * b;
        }
        if (Math.abs(gamma) <= 1e-15 * Math.sqrt(alpha * beta)) {
          continue;
        }
        changed += 1;
        const zeta = (beta - alpha) / (2 * gamma);
        const tangent = Math.sign(zeta || 1) / (Math.abs(zeta) + Math.sqrt(1 + zeta * zeta));
        const cosine = 1 / Math.sqrt(1 + tangent * tangent);
        const sine = cosine * tangent;
        for (let row = 0; row < size; row++) {
          const a = work[row * size + p];
          const b = work[row * size + q];
          work[row * size + p] = cosine * a - sine * b;
          work[row * size + q] = sine * a + cosine * b;
          const c = rotation[row * size + p];
          const d = rotation[row * size + q];
          rotation[row * size + p] = cosine * c - sine * d;
          rotation[row * size + q] = sine * c + cosine * d;
        }
      }
    }
    if (changed === 0) {
      break;
    }
  }
  const lengths = Array.from({ length: size }, (unused, column) => {
    let total = 0;
    for (let row = 0; row < size; row++) {
      total += work[row * size + column] ** 2;
    }
    return Math.sqrt(total);
  });
  const order = lengths.map((length, column) => column).sort((first, second) => lengths[second] - lengths[first]);
  return {
    strengths: order.map((column) => lengths[column]),
    // 왼쪽 벡터는 work의 열을 길이로 나눈 것이다. 곱할 때 다시 길이를 곱하므로 work의 열을 그대로 둔다.
    scaledLeft: order.map((column) => Float64Array.from({ length: size }, (unused, row) => work[row * size + column])),
    right: order.map((column) => Float64Array.from({ length: size }, (unused, row) => rotation[row * size + column])),
  };
}

// 큰 특잇값 count개의 조각을 더한 근사.
export function lowRank(decomposition, count, size) {
  const result = new Float64Array(size * size);
  for (let piece = 0; piece < count; piece++) {
    const left = decomposition.scaledLeft[piece];
    const right = decomposition.right[piece];
    for (let row = 0; row < size; row++) {
      for (let column = 0; column < size; column++) {
        result[row * size + column] += left[row] * right[column];
      }
    }
  }
  return result;
}

function paint(canvas, image) {
  const context = canvas.getContext("2d");
  const pixels = context.createImageData(SIZE, SIZE);
  for (let index = 0; index < SIZE * SIZE; index++) {
    const shade = Math.max(0, Math.min(255, Math.round((image[index] / 1.4) * 255)));
    pixels.data[4 * index] = shade;
    pixels.data[4 * index + 1] = shade;
    pixels.data[4 * index + 2] = shade;
    pixels.data[4 * index + 3] = 255;
  }
  context.putImageData(pixels, 0, 0);
}

export function mount(container) {
  const image = picture();
  const decomposition = decompose(image, SIZE);
  const norm = Math.sqrt(image.reduce((sum, value) => sum + value * value, 0));
  let count = 4;

  const panel = createPanel(container);
  panel.classList.add("low-rank-figure");
  const canvases = ["원본 (64 × 64)", "근사"].map((title) => {
    const column = htmlElement("div", "low-rank-column");
    const label = htmlElement("div", "low-rank-title", title);
    const canvas = document.createElement("canvas");
    canvas.width = SIZE;
    canvas.height = SIZE;
    canvas.className = "low-rank-canvas";
    canvas.setAttribute("role", "img");
    column.append(label, canvas);
    panel.append(column);
    return { label, canvas };
  });
  canvases[0].canvas.setAttribute("aria-label", "원본 그림: 밝아지는 바탕 위에 원반, 비스듬한 띠, 어두운 네모");
  paint(canvases[0].canvas, image);

  const plane = createPlane(container, { xRange: [0, 65], yRange: [-2.2, 1.8], aspectRatio: 2.6 });
  const all = plane.addPath({ color: "#cbd5e1", width: 1.5, dots: true });
  const kept = plane.addPath({ color: COLORS.orange, width: 2, dots: true });
  plane.addLabel({ x: 22, y: 1.3, text: "특잇값의 크기 (10의 몇 제곱). 주황색이 남긴 것", color: COLORS.muted });
  const points = decomposition.strengths.map((strength, index) => [index + 1, Math.max(-2.2, Math.log10(Math.max(strength, 1e-300)))]);
  all.set(points);
  const storageReadout = createReadout(container);
  const errorReadout = createReadout(container);

  function draw() {
    const approximation = lowRank(decomposition, count, SIZE);
    paint(canvases[1].canvas, approximation);
    canvases[1].label.textContent = `조각 ${count}개로 만든 근사`;
    canvases[1].canvas.setAttribute("aria-label", `큰 특잇값 ${count}개만 남긴 근사 그림`);
    kept.set(points.slice(0, count));
    let squared = 0;
    for (let index = 0; index < SIZE * SIZE; index++) {
      squared += (image[index] - approximation[index]) ** 2;
    }
    const stored = count * (2 * SIZE + 1);
    storageReadout.set(`저장할 숫자: ${count} × (64 + 64 + 1) = ${stored}개.  원본은 4096개 (${formatNumber((100 * stored) / 4096, 1)}%)`);
    errorReadout.set(`원본과의 차이: ${formatNumber((100 * Math.sqrt(squared)) / norm, 2)}%`);
  }

  createSlider(container, {
    label: "남길 조각의 수 (랭크)",
    minimum: 1,
    maximum: SIZE,
    step: 1,
    value: count,
    format: (value) => `${value}개`,
    onInput(value) {
      count = value;
      draw();
    },
  });
  draw();
}
