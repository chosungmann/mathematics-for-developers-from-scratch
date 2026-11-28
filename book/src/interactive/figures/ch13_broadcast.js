// 13장: 모양 두 개를 넣으면 브로드캐스팅이 되는지, 되면 결과의 모양이 무엇인지 보여 준다.
// 규칙은 examples/ch13/test_ch13.py의 broadcast 함수와 같고, 그 테스트가 NumPy와 대조한다.

import { createButton, createPanel, createTextInput, htmlElement } from "../figure.js";

// "4, 3" 같은 글자를 [4, 3]으로 바꾼다. 읽을 수 없으면 null을 돌려준다.
function parse(text) {
  const cleaned = text.replace(/[()\s]/g, "").replace(/,$/, "");
  if (cleaned === "") {
    return [];
  }
  const sizes = cleaned.split(",").map((piece) => Number(piece));
  if (sizes.some((size) => !Number.isInteger(size) || size < 1 || size > 9999) || sizes.length > 6) {
    return null;
  }
  return sizes;
}

function show(shape) {
  if (shape.length === 1) {
    return `(${shape[0]},)`;
  }
  return `(${shape.join(", ")})`;
}

const EXAMPLES = [
  ["4, 3", "3"],
  ["4, 3", "4"],
  ["3, 1", "4"],
  ["3, 1", "3"],
  ["16, 3, 32, 32", "3, 1, 1"],
  ["8, 5, 64", "64"],
];

export function mount(container) {
  const panel = createPanel(container);
  panel.classList.add("broadcast-figure");
  const table = htmlElement("div", "broadcast-table");
  const verdict = htmlElement("div", "broadcast-verdict");
  panel.append(table, verdict);

  let firstText = "4, 3";
  let secondText = "3";

  function cell(text, className = "") {
    return htmlElement("div", `broadcast-cell ${className}`, text);
  }

  function refresh() {
    const first = parse(firstText);
    const second = parse(secondText);
    table.replaceChildren();
    verdict.className = "broadcast-verdict";
    if (first === null || second === null) {
      verdict.textContent = "모양은 1 이상의 정수를 쉼표로 나눠 적어요. 예: 4, 3";
      return;
    }
    const length = Math.max(first.length, second.length, 1);
    table.style.gridTemplateColumns = `auto repeat(${length}, minmax(2.6em, auto))`;
    const result = [];
    const notes = [];
    let possible = true;
    const rows = { first: [], second: [] };
    for (let position = 0; position < length; position++) {
      const offset = length - position;
      const a = offset <= first.length ? first[first.length - offset] : null;
      const b = offset <= second.length ? second[second.length - offset] : null;
      const sizeA = a ?? 1;
      const sizeB = b ?? 1;
      const fine = sizeA === sizeB || sizeA === 1 || sizeB === 1;
      possible = possible && fine;
      result.push(fine ? Math.max(sizeA, sizeB) : null);
      rows.first.push(a === null ? cell("(1)", "broadcast-missing") : cell(String(a)));
      rows.second.push(b === null ? cell("(1)", "broadcast-missing") : cell(String(b)));
      notes.push(
        !fine
          ? cell("다르다", "broadcast-problem")
          : sizeA === sizeB
            ? cell(a === null || b === null ? "1로 본다" : "같다", "broadcast-note")
            : cell(a === null || b === null ? "없음 → 1" : "1이 늘어남", "broadcast-note"),
      );
    }
    table.append(cell("A", "broadcast-name"), ...rows.first);
    table.append(cell("B", "broadcast-name"), ...rows.second);
    table.append(cell("", "broadcast-name"), ...notes);
    table.append(
      cell("결과", "broadcast-name"),
      ...result.map((size) => (size === null ? cell("✗", "broadcast-problem") : cell(String(size), "broadcast-result"))),
    );
    if (possible) {
      verdict.textContent = `A ${show(first)}, B ${show(second)} → 결과 ${show(result)}`;
    } else {
      verdict.textContent = "이 둘은 브로드캐스팅할 수 없어요. 둘 다 1이 아닌데 크기가 다른 축이 있어요.";
      verdict.classList.add("broadcast-problem");
    }
  }

  const firstInput = createTextInput(container, {
    label: "A의 모양",
    value: firstText,
    onInput(value) {
      firstText = value;
      refresh();
    },
  });
  const secondInput = createTextInput(container, {
    label: "B의 모양",
    value: secondText,
    onInput(value) {
      secondText = value;
      refresh();
    },
  });
  let exampleIndex = 0;
  createButton(container, {
    label: "다른 예",
    onClick() {
      exampleIndex = (exampleIndex + 1) % EXAMPLES.length;
      [firstText, secondText] = EXAMPLES[exampleIndex];
      firstInput.set(firstText);
      secondInput.set(secondText);
      refresh();
    },
  });
  refresh();
}
