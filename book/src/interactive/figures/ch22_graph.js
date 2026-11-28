// 22장: 계산 그래프 L = (a × b + a)² 위로 값이 앞으로, 그래디언트가 뒤로 흐르는 모습을
// 한 단계씩 따라간다. 뒤로 가는 규칙은 examples/ch22/by_hand.py와 같고,
// examples/ch22/test_ch22.py가 확인한다.

import { COLORS, createButton, createDiagram, createReadout, createSlider, formatNumber } from "../figure.js";

function show(value) {
  return formatNumber(value, Number.isInteger(value) ? 0 : 2);
}

export function mount(container) {
  let a = 2;
  let b = 3;
  let step = 0;

  const diagram = createDiagram(container, { width: 700, height: 290 });
  const nodes = {
    a: diagram.addNode({ x: 80, y: 190, radius: 34, name: "a", color: COLORS.orange, fill: "#fef3c7" }),
    b: diagram.addNode({ x: 80, y: 70, radius: 34, name: "b", color: COLORS.orange, fill: "#fef3c7" }),
    d: diagram.addNode({ x: 280, y: 70, radius: 34, name: "d = a × b" }),
    e: diagram.addNode({ x: 460, y: 130, radius: 34, name: "e = d + a" }),
    L: diagram.addNode({ x: 630, y: 130, radius: 34, name: "L = e²", color: "#dc2626", fill: "#fee2e2" }),
  };
  diagram.addEdge(nodes.b, nodes.d);
  diagram.addEdge(nodes.a, nodes.d);
  diagram.addEdge(nodes.d, nodes.e);
  diagram.addEdge(nodes.a, nodes.e);
  diagram.addEdge(nodes.e, nodes.L);
  const stageReadout = createReadout(container);
  const explanation = createReadout(container);

  function refresh() {
    const d = a * b;
    const e = d + a;
    const loss = e * e;
    const gradientE = 2 * e;
    const gradientD = gradientE;
    const firstPath = gradientE;
    const secondPath = gradientD * b;
    const gradientB = gradientD * a;

    // 단계마다 화면에 보일 것과 설명. 0~3은 앞으로, 4~8은 뒤로.
    const stages = [
      { text: "입력 a와 b가 정해졌어요. '한 단계'를 눌러 앞으로 계산해요.", values: [], gradients: {}, focus: [] },
      { text: `앞으로: d = a × b = ${show(a)} × ${show(b)} = ${show(d)}`, values: ["d"], gradients: {}, focus: ["d"] },
      { text: `앞으로: e = d + a = ${show(d)} + ${show(a)} = ${show(e)}`, values: ["d", "e"], gradients: {}, focus: ["e"] },
      { text: `앞으로: L = e² = ${show(loss)}. 값을 다 구했어요. 이제 거꾸로 가요.`, values: ["d", "e", "L"], gradients: {}, focus: ["L"] },
      { text: "뒤로: 출발점. L을 L로 미분하면 1이에요.", gradients: { L: 1 }, focus: ["L"] },
      { text: `뒤로: 제곱의 기울기는 2e. dL/de = 1 × 2 × ${show(e)} = ${show(gradientE)}`, gradients: { L: 1, e: gradientE }, focus: ["e"] },
      {
        text: `뒤로: 덧셈은 그래디언트를 양쪽에 그대로 넘겨요. d에 ${show(gradientD)}, a에 ${show(firstPath)}`,
        gradients: { L: 1, e: gradientE, d: gradientD, a: firstPath },
        focus: ["d", "a"],
      },
      {
        text: `뒤로: 곱셈은 상대방의 값을 곱해요. b에 ${show(gradientD)} × a = ${show(gradientB)}`,
        gradients: { L: 1, e: gradientE, d: gradientD, a: firstPath, b: gradientB },
        focus: ["b"],
      },
      {
        text: `뒤로: a로 가는 또 하나의 길. ${show(gradientD)} × b = ${show(secondPath)}. 앞의 것에 더하면 ${show(firstPath)} + ${show(secondPath)} = ${show(firstPath + secondPath)}`,
        gradients: { L: 1, e: gradientE, d: gradientD, a: firstPath + secondPath, b: gradientB },
        focus: ["a"],
      },
    ];
    const stage = stages[step];
    const values = { a, b, d, e, L: loss };
    const visible = step >= 3 ? ["d", "e", "L"] : stage.values;
    for (const [key, node] of Object.entries(nodes)) {
      const known = key === "a" || key === "b" || visible.includes(key);
      node.set(known ? show(values[key]) : "?");
      node.setNote(key in stage.gradients ? `∇ ${show(stage.gradients[key])}` : "");
      node.setHighlighted(stage.focus.includes(key));
    }
    stageReadout.set(step === 0 ? "시작" : step <= 3 ? `앞으로 ${step} / 3` : `뒤로 ${step - 3} / 5`);
    explanation.set(stage.text);
    nextButton.disabled = step >= stages.length - 1;
  }

  createSlider(container, {
    label: "a",
    minimum: -3,
    maximum: 3,
    step: 0.5,
    value: a,
    onInput(value) {
      a = value;
      refresh();
    },
  });
  createSlider(container, {
    label: "b",
    minimum: -3,
    maximum: 3,
    step: 0.5,
    value: b,
    onInput(value) {
      b = value;
      refresh();
    },
  });
  const nextButton = createButton(container, {
    label: "한 단계",
    onClick() {
      step = Math.min(8, step + 1);
      refresh();
    },
  });
  createButton(container, {
    label: "끝까지",
    onClick() {
      step = 8;
      refresh();
    },
  });
  createButton(container, {
    label: "처음부터",
    onClick() {
      step = 0;
      refresh();
    },
  });
  refresh();
}
