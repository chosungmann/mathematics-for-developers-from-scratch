// 28장의 신경망(64 → 32 → 10)을 자바스크립트로 옮긴 것. 움직이는 그림 ch28_digits가 쓴다.
// 식은 examples/ch28의 forward, backward, train과 같다. examples/ch28/test_ch28.py의
// test_interactive_figure_formulas가 같은 입력으로 계산한 값을 고정해 두었다.
//
// 가중치는 행 우선으로 편 Float64Array에 담는다. firstWeight[행 * 64 + 열].

export const INPUT_SIZE = 64;
export const HIDDEN_SIZE = 32;
export const OUTPUT_SIZE = 10;

// 씨앗이 같으면 늘 같은 수열을 내는 간단한 난수 생성기.
export function createRandom(seed) {
  let state = seed;
  return () => {
    state = (state + 0x6d2b79f5) | 0;
    let value = Math.imul(state ^ (state >>> 15), 1 | state);
    value = (value + Math.imul(value ^ (value >>> 7), 61 | value)) ^ value;
    return ((value ^ (value >>> 14)) >>> 0) / 4294967296;
  };
}

// 표준 정규분포의 0.1배로 가중치를 채운다. 편향은 0이다.
export function createNetwork(random) {
  const normal = () => Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random());
  return {
    firstWeight: Float64Array.from({ length: HIDDEN_SIZE * INPUT_SIZE }, () => 0.1 * normal()),
    firstBias: new Float64Array(HIDDEN_SIZE),
    secondWeight: Float64Array.from({ length: OUTPUT_SIZE * HIDDEN_SIZE }, () => 0.1 * normal()),
    secondBias: new Float64Array(OUTPUT_SIZE),
  };
}

// 이미지 한 장을 넣어 각 층의 값을 구한다.
export function forward(network, input) {
  const hiddenScores = new Float64Array(HIDDEN_SIZE);
  const hidden = new Float64Array(HIDDEN_SIZE);
  for (let row = 0; row < HIDDEN_SIZE; row++) {
    let total = network.firstBias[row];
    for (let column = 0; column < INPUT_SIZE; column++) {
      total += network.firstWeight[row * INPUT_SIZE + column] * input[column];
    }
    hiddenScores[row] = total;
    hidden[row] = Math.max(0, total);
  }
  const scores = new Float64Array(OUTPUT_SIZE);
  let largest = -Infinity;
  for (let row = 0; row < OUTPUT_SIZE; row++) {
    let total = network.secondBias[row];
    for (let column = 0; column < HIDDEN_SIZE; column++) {
      total += network.secondWeight[row * HIDDEN_SIZE + column] * hidden[column];
    }
    scores[row] = total;
    largest = Math.max(largest, total);
  }
  const probabilities = new Float64Array(OUTPUT_SIZE);
  let sum = 0;
  for (let row = 0; row < OUTPUT_SIZE; row++) {
    probabilities[row] = Math.exp(scores[row] - largest);
    sum += probabilities[row];
  }
  for (let row = 0; row < OUTPUT_SIZE; row++) {
    probabilities[row] /= sum;
  }
  return { hiddenScores, hidden, scores, probabilities };
}

// 배치의 평균 교차 엔트로피와, 네 매개변수에 대한 그래디언트를 구한다.
export function lossAndGradients(network, inputs, answers) {
  const gradients = {
    firstWeight: new Float64Array(HIDDEN_SIZE * INPUT_SIZE),
    firstBias: new Float64Array(HIDDEN_SIZE),
    secondWeight: new Float64Array(OUTPUT_SIZE * HIDDEN_SIZE),
    secondBias: new Float64Array(OUTPUT_SIZE),
  };
  const count = inputs.length;
  let loss = 0;
  for (let index = 0; index < count; index++) {
    const input = inputs[index];
    const { hiddenScores, hidden, probabilities } = forward(network, input);
    loss -= Math.log(probabilities[answers[index]]) / count;
    // 26장: 점수에 대한 그래디언트는 p - y. 평균이므로 배치의 크기로 나눈다.
    const gradientHidden = new Float64Array(HIDDEN_SIZE);
    for (let row = 0; row < OUTPUT_SIZE; row++) {
      const gradientScore = (probabilities[row] - (row === answers[index] ? 1 : 0)) / count;
      gradients.secondBias[row] += gradientScore;
      for (let column = 0; column < HIDDEN_SIZE; column++) {
        gradients.secondWeight[row * HIDDEN_SIZE + column] += gradientScore * hidden[column];
        gradientHidden[column] += gradientScore * network.secondWeight[row * HIDDEN_SIZE + column];
      }
    }
    for (let row = 0; row < HIDDEN_SIZE; row++) {
      // ReLU: 꺼진 칸으로는 그래디언트가 흐르지 않는다.
      const gradientScore = hiddenScores[row] > 0 ? gradientHidden[row] : 0;
      gradients.firstBias[row] += gradientScore;
      for (let column = 0; column < INPUT_SIZE; column++) {
        gradients.firstWeight[row * INPUT_SIZE + column] += gradientScore * input[column];
      }
    }
  }
  return { loss, gradients };
}

// 데이터를 한 바퀴 돈다. 섞은 순서대로 배치를 뽑아 경사 하강법으로 한 걸음씩 간다.
export function trainEpoch(network, inputs, answers, random, learningRate = 0.1, batchSize = 32) {
  const order = inputs.map((input, index) => index);
  for (let index = order.length - 1; index > 0; index--) {
    const other = Math.floor(random() * (index + 1));
    [order[index], order[other]] = [order[other], order[index]];
  }
  for (let start = 0; start < order.length; start += batchSize) {
    const picked = order.slice(start, start + batchSize);
    const { gradients } = lossAndGradients(
      network,
      picked.map((index) => inputs[index]),
      picked.map((index) => answers[index]),
    );
    for (const name of Object.keys(gradients)) {
      for (let index = 0; index < gradients[name].length; index++) {
        network[name][index] -= learningRate * gradients[name][index];
      }
    }
  }
}

// 평균 손실과 정확도를 잰다.
export function evaluate(network, inputs, answers) {
  let loss = 0;
  let correct = 0;
  inputs.forEach((input, index) => {
    const { probabilities } = forward(network, input);
    loss -= Math.log(probabilities[answers[index]]) / inputs.length;
    if (probabilities.indexOf(Math.max(...probabilities)) === answers[index]) {
      correct += 1;
    }
  });
  return { loss, accuracy: correct / inputs.length };
}
