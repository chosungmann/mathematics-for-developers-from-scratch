// 22장: 칸 하나의 계산 그래프. L = (max(0, w₁x₁ + w₂x₂ + b) − t)².
// 동그라미 안의 위 숫자가 앞으로 계산한 값, 아래 초록 숫자(∇)가 뒤로 구한 그래디언트다.
// 식은 examples/ch22/test_ch22.py가 수치 미분과 대조한다.

import { COLORS, createDiagram, createReadout, createSlider, formatNumber } from "../figure.js";

export function mount(container) {
  const state = { w1: 1, w2: -0.5, bias: 0.5, x1: 2, x2: 1, target: 3 };

  const diagram = createDiagram(container, { width: 720, height: 330 });
  const input = { color: COLORS.muted, fill: "#f3f4f6", radius: 28 };
  const weight = { color: COLORS.orange, fill: "#fef3c7", radius: 28 };
  const nodes = {
    x1: diagram.addNode({ x: 60, y: 50, name: "x₁", ...input }),
    w1: diagram.addNode({ x: 60, y: 130, name: "w₁", ...weight }),
    x2: diagram.addNode({ x: 60, y: 210, name: "x₂", ...input }),
    w2: diagram.addNode({ x: 60, y: 290, name: "w₂", ...weight }),
    p1: diagram.addNode({ x: 210, y: 90, radius: 28, name: "w₁ × x₁" }),
    p2: diagram.addNode({ x: 210, y: 250, radius: 28, name: "w₂ × x₂" }),
    bias: diagram.addNode({ x: 350, y: 290, name: "b", ...weight }),
    z: diagram.addNode({ x: 350, y: 170, radius: 28, name: "z (더하기)" }),
    a: diagram.addNode({ x: 500, y: 170, radius: 28, name: "a = max(0, z)" }),
    L: diagram.addNode({ x: 650, y: 170, radius: 28, name: "L = (a − t)²", color: "#dc2626", fill: "#fee2e2" }),
  };
  for (const [from, to] of [["x1", "p1"], ["w1", "p1"], ["x2", "p2"], ["w2", "p2"], ["p1", "z"], ["p2", "z"], ["bias", "z"], ["z", "a"], ["a", "L"]]) {
    diagram.addEdge(nodes[from], nodes[to]);
  }
  const gateReadout = createReadout(container);
  const adviceReadout = createReadout(container);

  function refresh() {
    const { w1, w2, bias, x1, x2, target } = state;
    const values = { x1, w1, x2, w2, bias, p1: w1 * x1, p2: w2 * x2 };
    values.z = values.p1 + values.p2 + bias;
    values.a = Math.max(0, values.z);
    values.L = (values.a - target) ** 2;
    const gradients = { L: 1 };
    gradients.a = 2 * (values.a - target);
    gradients.z = values.z > 0 ? gradients.a : 0;
    gradients.p1 = gradients.z;
    gradients.p2 = gradients.z;
    gradients.bias = gradients.z;
    gradients.w1 = gradients.p1 * x1;
    gradients.x1 = gradients.p1 * w1;
    gradients.w2 = gradients.p2 * x2;
    gradients.x2 = gradients.p2 * w2;
    for (const [key, node] of Object.entries(nodes)) {
      node.set(formatNumber(values[key], 2));
      node.setNote(`∇ ${formatNumber(gradients[key], 2)}`);
    }
    gateReadout.set(
      values.z > 0
        ? "z가 양수라서 ReLU가 그래디언트를 그대로 통과시켜요."
        : "z가 0 이하라서 ReLU가 그래디언트를 막아요. 그 앞의 그래디언트는 모두 0이에요.",
    );
    const advice = (name, gradient) =>
      Math.abs(gradient) < 1e-9 ? `${name} 그대로` : `${name} ${gradient < 0 ? "키우기" : "줄이기"}`;
    adviceReadout.set(
      values.z > 0 && Math.abs(gradients.a) > 1e-9
        ? `손실을 줄이려면: ${advice("w₁", gradients.w1)}, ${advice("w₂", gradients.w2)}, ${advice("b", gradients.bias)} 돼요.`
        : values.z > 0
          ? "출력이 정답과 같아요. 고칠 것이 없어요."
          : "그래디언트가 모두 0이라 어느 쪽으로 고쳐야 할지 알 수 없어요.",
    );
  }

  const sliders = [
    ["w₁", "w1", -2, 2, 0.5],
    ["w₂", "w2", -2, 2, 0.5],
    ["b", "bias", -2, 2, 0.5],
    ["x₁", "x1", -2, 2, 0.5],
    ["x₂", "x2", -2, 2, 0.5],
    ["정답 t", "target", 0, 4, 0.5],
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
