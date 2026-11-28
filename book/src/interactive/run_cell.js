// 실행 칸: 책 안에서 파이썬 코드를 고치고 실행한다.
//
// 원고에서는 이렇게 쓴다 (빈 줄을 지켜야 한다).
//
//   <div class="run-cell">
//
//   ```python
//   코드
//   ```
//
//   ```text
//   저장된 출력
//   ```
//
//   ![그림 설명](저장된 그림)
//
//   </div>
//
// 첫 코드 블록이 코드, 둘째가 저장된 출력이다. 그림은 있을 때만 쓴다.
// 자바스크립트가 꺼져 있으면 코드와 저장된 출력이 그대로 보인다.

const WORKER_URL = new URL("python_worker.js", import.meta.url);

let worker = null;
let nextIdentifier = 1;
const pending = new Map();
const cells = [];

function ensureWorker() {
  if (worker !== null) {
    return worker;
  }
  worker = new Worker(WORKER_URL, { type: "module" });
  worker.onmessage = (event) => {
    const message = event.data;
    const request = pending.get(message.identifier);
    if (request === undefined) {
      return;
    }
    if (message.type === "status") {
      request.cell.setStatus(message.text);
    } else if (message.type === "result") {
      pending.delete(message.identifier);
      request.resolve(message);
    }
  };
  worker.onerror = (event) => {
    event.preventDefault();
    failAll("load", "파이썬 실행기를 시작하지 못했어요.");
  };
  return worker;
}

// Worker를 없앤다. 파이썬의 변수도 함께 사라지므로 모든 칸을 실행 전으로 돌린다.
function discardWorker() {
  if (worker !== null) {
    worker.terminate();
    worker = null;
  }
  for (const cell of cells) {
    cell.executed = false;
  }
}

function failAll(failure, text) {
  const requests = [...pending.values()];
  pending.clear();
  discardWorker();
  for (const request of requests) {
    request.resolve({ standardOutput: "", images: [], error: text, failure });
  }
}

function runInWorker(cell, code) {
  return new Promise((resolve) => {
    const identifier = nextIdentifier++;
    pending.set(identifier, { cell, resolve });
    ensureWorker().postMessage({ type: "run", identifier, code });
  });
}

function setBusy(busy) {
  for (const cell of cells) {
    cell.runButton.disabled = busy;
    cell.resetButton.disabled = busy;
    cell.stopButton.disabled = !busy;
  }
}

// 이 칸보다 위에 있고 아직 실행하지 않은 칸을 먼저 차례로 실행한다.
async function runUpTo(target) {
  setBusy(true);
  try {
    for (const cell of cells) {
      if (cell !== target && cell.executed) {
        continue;
      }
      const result = await runInWorker(cell, cell.editor.value);
      if (result.failure === "stopped") {
        cell.setStatus("중지했어요. 변수가 모두 지워져서, 다시 실행하면 위 칸부터 시작해요.");
        return;
      }
      if (result.failure === "load") {
        discardWorker();
        cell.setStatus(
          "파이썬을 내려받지 못했어요. 인터넷 연결을 확인하고 다시 실행해 보세요. 아래는 미리 계산해 둔 결과예요.",
          true,
        );
        return;
      }
      cell.showResult(result);
      if (result.error !== null) {
        cell.setStatus(
          cell === target ? "오류가 났어요. 코드를 고쳐서 다시 실행해 보세요." : "이 칸에서 오류가 나서 아래 칸은 실행하지 않았어요.",
          true,
        );
        return;
      }
      cell.executed = true;
      cell.setStatus("");
      if (cell === target) {
        return;
      }
    }
  } finally {
    setBusy(false);
  }
}

function stop() {
  failAll("stopped", "");
}

function resizeEditor(editor) {
  editor.style.height = "auto";
  editor.style.height = editor.scrollHeight + 2 + "px";
}

function createButton(text, onClick) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = text;
  button.addEventListener("click", onClick);
  return button;
}

function mount(container) {
  const blocks = container.querySelectorAll(":scope > pre");
  if (blocks.length === 0) {
    return;
  }
  const codeBlock = blocks[0];
  const storedOutputBlock = blocks.length > 1 ? blocks[1] : null;
  const storedFigure = container.querySelector(":scope > p > img");

  const originalCode = codeBlock.querySelector("code").textContent.replace(/\n$/, "");
  const originalOutput = storedOutputBlock ? storedOutputBlock.querySelector("code").textContent : "";

  const editor = document.createElement("textarea");
  editor.className = "run-cell-editor";
  editor.value = originalCode;
  editor.spellcheck = false;
  editor.autocapitalize = "off";
  editor.autocomplete = "off";
  editor.setAttribute("autocorrect", "off");
  editor.setAttribute("aria-label", "파이썬 코드");
  editor.wrap = "off";

  const toolbar = document.createElement("div");
  toolbar.className = "run-cell-toolbar";
  const status = document.createElement("span");
  status.className = "run-cell-status";
  status.setAttribute("role", "status");

  const output = document.createElement("pre");
  output.className = "run-cell-output";
  const outputText = document.createElement("span");
  const outputError = document.createElement("span");
  outputError.className = "run-cell-error";
  output.append(outputText, outputError);

  const figures = document.createElement("div");
  figures.className = "run-cell-figures";
  const storedFigureParagraph = storedFigure ? storedFigure.parentElement : null;

  const cell = {
    editor,
    executed: false,
    setStatus(text, isProblem = false) {
      status.textContent = text;
      status.classList.toggle("run-cell-problem", isProblem);
    },
    showResult(result) {
      outputText.textContent = result.standardOutput;
      outputError.textContent = result.error ?? "";
      output.hidden = result.standardOutput === "" && result.error === null;
      figures.replaceChildren(
        ...result.images.map((source) => {
          const image = document.createElement("img");
          image.src = source;
          image.alt = "코드가 그린 그래프";
          return image;
        }),
      );
      if (storedFigureParagraph) {
        storedFigureParagraph.hidden = true;
      }
    },
    showStored() {
      outputText.textContent = originalOutput;
      outputError.textContent = "";
      output.hidden = originalOutput === "";
      figures.replaceChildren();
      if (storedFigureParagraph) {
        storedFigureParagraph.hidden = false;
      }
    },
  };

  cell.runButton = createButton("실행", () => runUpTo(cell));
  cell.runButton.className = "run-cell-run";
  cell.stopButton = createButton("중지", stop);
  cell.stopButton.disabled = true;
  cell.resetButton = createButton("처음으로", () => {
    editor.value = originalCode;
    resizeEditor(editor);
    cell.executed = false;
    cell.showStored();
    cell.setStatus("");
  });
  toolbar.append(cell.runButton, cell.stopButton, cell.resetButton, status);

  editor.addEventListener("input", () => {
    // 고친 칸은 다시 실행해야 한다. 아래 칸을 실행할 때 이 칸부터 다시 돈다.
    cell.executed = false;
    resizeEditor(editor);
  });
  editor.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && event.shiftKey) {
      event.preventDefault();
      if (!cell.runButton.disabled) {
        runUpTo(cell);
      }
    } else if (event.key === "Tab" && !event.shiftKey && !event.altKey && !event.ctrlKey && !event.metaKey) {
      event.preventDefault();
      editor.setRangeText("    ", editor.selectionStart, editor.selectionEnd, "end");
      editor.dispatchEvent(new Event("input"));
    }
  });

  codeBlock.replaceWith(editor);
  editor.after(toolbar);
  if (storedOutputBlock) {
    storedOutputBlock.replaceWith(output);
  } else {
    toolbar.after(output);
  }
  output.after(figures);
  cell.showStored();
  resizeEditor(editor);
  container.classList.add("run-cell-ready");
  cells.push(cell);
}

export function mountAll(root) {
  for (const container of root.querySelectorAll(".run-cell")) {
    mount(container);
  }
}
