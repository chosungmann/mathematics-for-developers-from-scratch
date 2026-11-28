// 16장: 칸 하나의 손실을 가중치로 미분한다. w → z → a → L 로 이어지는 세 단계의
// 기울기를 곱하면 dL/dw가 된다. 식은 examples/ch16/test_ch16.py가 수치 미분과 대조한다.

import { COLORS, createDiagram, createReadout, createSlider, formatNumber } from "../figure.js";

function sigmoid(x) {
  return 1 / (1 + Math.exp(-x));
}

export function mount(container) {
  const state = { weight: 0.5, bias: 0, input: 2, target: 1 };

  const diagram = createDiagram(container, { width: 700, height: 190 });
  const nodes = {
    weight: diagram.addNode({ x: 70, y: 80, radius: 34, name: "가중치 w", color: COLORS.orange, fill: "#fef3c7" }),
    z: diagram.addNode({ x: 257, y: 80, radius: 34, name: "z = wx + b" }),
    a: diagram.addNode({ x: 443, y: 80, radius: 34, name: "a = σ(z)" }),
    loss: diagram.addNode({ x: 630, y: 80, radius: 34, name: "손실 (a − t)²", color: "#dc2626", fill: "#fee2e2" }),
  };
  const edges = [
    diagram.addEdge(nodes.weight, nodes.z, { labelPosition: 0.5, labelOffset: -12 }),
    diagram.addEdge(nodes.z, nodes.a, { labelPosition: 0.5, labelOffset: -12 }),
    diagram.addEdge(nodes.a, nodes.loss, { labelPosition: 0.5, labelOffset: -12 }),
  ];
  const product = createReadout(container);
  const prediction = createReadout(container);
  const direction = createReadout(container);

  function lossFor(weight) {
    return (sigmoid(weight * state.input + state.bias) - state.target) ** 2;
  }

  function refresh() {
    const z = state.weight * state.input + state.bias;
    const a = sigmoid(z);
    const loss = (a - state.target) ** 2;
    const zByWeight = state.input;
    const aByZ = a * (1 - a);
    const lossByA = 2 * (a - state.target);
    const gradient = lossByA * aByZ * zByWeight;
    nodes.weight.set(formatNumber(state.weight, 2));
    nodes.z.set(formatNumber(z, 2));
    nodes.a.set(formatNumber(a, 3));
    nodes.loss.set(formatNumber(loss, 4));
    edges[0].set(`× ${formatNumber(zByWeight, 2)}`);
    edges[1].set(`× ${formatNumber(aByZ, 3)}`);
    edges[2].set(`× ${formatNumber(lossByA, 3)}`);
    product.set(`dL/dw = ${formatNumber(zByWeight, 2)} × ${formatNumber(aByZ, 3)} × ${formatNumber(lossByA, 3)} = ${formatNumber(gradient, 4)}`);
    const step = 0.01;
    prediction.set(
      `w를 0.01 올리면 손실은 약 ${formatNumber(gradient * step, 5)}만큼 변한다는 예측.  실제 변화: ${formatNumber(lossFor(state.weight + step) - loss, 5)}`,
    );
    direction.set(
      Math.abs(gradient) < 1e-4
        ? "기울기가 거의 0이에요. 어느 쪽으로 가도 손실이 거의 안 변해요."
        : gradient < 0
          ? "기울기가 음수예요. w를 키우면 손실이 줄어요."
          : "기울기가 양수예요. w를 줄이면 손실이 줄어요.",
    );
  }

  const sliders = [
    ["가중치 w", "weight", -3, 3, 0.1],
    ["편향 b", "bias", -3, 3, 0.1],
    ["입력 x", "input", -3, 3, 0.5],
    ["정답 t", "target", 0, 1, 0.1],
  ];
  for (const [label, key, minimum, maximum, step] of sliders) {
    createSlider(container, {
      label,
      minimum,
      maximum,
      step,
      value: state[key],
      onInput(value) {
        state[key] = value;
        refresh();
      },
    });
  }
  refresh();
}
