// 브라우저 안에서 파이썬을 실행하는 Web Worker.
//
// 받는 메시지: {type: "run", identifier, code}
// 보내는 메시지:
//   {type: "status", identifier, text}
//   {type: "result", identifier, standardOutput, images, error, failure}
//     images:  PNG data URL의 배열 (plt.show()가 불릴 때마다 하나)
//     error:   파이썬 트레이스백 또는 null
//     failure: 파이썬을 내려받지 못했으면 "load", 아니면 null
//
// Pyodide는 모듈 형식의 Worker에서만 동작한다.

import { dataFilesIn, loadDataFile } from "./data_files.js";

// requirements.txt의 NumPy, matplotlib 버전과 함께 바꾼다.
const PYODIDE_VERSION = "314.0.8";
const PYODIDE_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/pyodide.mjs`;

// 한 페이지의 실행 칸은 이름 공간 하나를 함께 쓴다.
// 그림의 크기와 배경은 scripts/generate_outputs.py와 같게 둔다.
const RUNNER_SOURCE = `
import base64
import contextlib
import io
import os
import sys
import traceback
import warnings

os.environ["MPLBACKEND"] = "Agg"

_cell_namespace = {"__name__": "__main__"}


def _collect_figures_on_show(images):
    import matplotlib
    import matplotlib.pyplot as plt

    matplotlib.rcParams["figure.figsize"] = (6.0, 4.0)
    matplotlib.rcParams["figure.facecolor"] = "white"
    matplotlib.rcParams["savefig.facecolor"] = "white"

    def show(*arguments, **keywords):
        for number in plt.get_fignums():
            buffer = io.BytesIO()
            # 그림을 저장하는 동안 matplotlib 자신이 내는 경고는 독자의 코드와
            # 무관하므로 출력에 섞지 않는다.
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                plt.figure(number).savefig(buffer, format="png", dpi=144)
            encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
            images.append("data:image/png;base64," + encoded)
        plt.close("all")

    plt.show = show


def _run_cell(code):
    images = []
    error = None
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured), contextlib.redirect_stderr(captured):
        try:
            if "matplotlib" in code or "matplotlib" in sys.modules:
                _collect_figures_on_show(images)
            exec(compile(code, "<실행 칸>", "exec"), _cell_namespace)
        except BaseException as exception:
            # 이 함수 자신의 프레임은 독자에게 보여 주지 않는다.
            trace = exception.__traceback__
            if trace is not None and trace.tb_next is not None:
                trace = trace.tb_next
            error = "".join(traceback.format_exception(type(exception), exception, trace))
    return captured.getvalue(), images, error
`;

let pyodidePromise = null;

async function loadPython() {
  const { loadPyodide } = await import(PYODIDE_URL);
  const pyodide = await loadPyodide();
  pyodide.runPython(RUNNER_SOURCE);
  return pyodide;
}

self.onmessage = async (event) => {
  const { type, identifier, code } = event.data;
  if (type !== "run") {
    return;
  }

  let pyodide;
  try {
    if (pyodidePromise === null) {
      self.postMessage({ type: "status", identifier, text: "파이썬을 내려받는 중이에요. 처음 한 번만 기다리면 돼요." });
      pyodidePromise = loadPython();
    }
    pyodide = await pyodidePromise;
  } catch (error) {
    pyodidePromise = null;
    self.postMessage({
      type: "result",
      identifier,
      standardOutput: "",
      images: [],
      error: String(error),
      failure: "load",
    });
    return;
  }

  try {
    self.postMessage({ type: "status", identifier, text: "필요한 패키지를 확인하는 중이에요." });
    await pyodide.loadPackagesFromImports(code);
  } catch (error) {
    // 코드에 문법 오류가 있으면 여기서 실패할 수 있다. 실행 단계가 같은
    // 오류를 파이썬의 말로 다시 알려 주므로 넘어간다.
  }

  // 코드가 데이터 파일을 읽으면, 파이썬이 볼 수 있는 자리에 미리 받아 둔다.
  try {
    for (const path of dataFilesIn(code)) {
      if (!pyodide.FS.analyzePath(path).exists) {
        self.postMessage({ type: "status", identifier, text: "데이터를 내려받는 중이에요." });
        const bytes = await loadDataFile(path);
        pyodide.FS.mkdirTree(path.slice(0, path.lastIndexOf("/")));
        pyodide.FS.writeFile(path, bytes);
      }
    }
  } catch (error) {
    self.postMessage({
      type: "result",
      identifier,
      standardOutput: "",
      images: [],
      error: `데이터를 내려받지 못했어요. 인터넷 연결을 확인하고 다시 실행해 보세요.\n${error}`,
      failure: null,
    });
    return;
  }

  self.postMessage({ type: "status", identifier, text: "실행 중이에요." });
  const runCell = pyodide.globals.get("_run_cell");
  const result = runCell(code);
  const [standardOutput, images, error] = result.toJs();
  result.destroy();
  runCell.destroy();
  self.postMessage({
    type: "result",
    identifier,
    standardOutput,
    images,
    error: error ?? null,
    failure: null,
  });
};
