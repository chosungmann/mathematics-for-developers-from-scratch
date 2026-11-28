"""예제를 실행해 책에 싣는 출력을 만든다.

`examples/<장 이름>/order.txt`에 적힌 순서대로, 한 장의 예제를 하나의 이름
공간에서 이어서 실행한다. 브라우저의 실행 칸이 변수를 공유하는 것과 같게
하려는 것이다. 표준 출력은 `<예제 이름>.txt`로, `plt.show()`가 불린 그림은
`<예제 이름>.svg`로 저장한다.

    python3 scripts/generate_outputs.py           출력을 다시 쓴다
    python3 scripts/generate_outputs.py --check   쓰지 않고, 저장된 것과 다르면 실패한다
"""

import argparse
import contextlib
import io
import os
import sys
import tempfile
from pathlib import Path

os.environ["MPLBACKEND"] = "Agg"

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
DEFAULT_OUTPUT_DIRECTORY = ROOT / "book" / "src" / "output"
FIGURE_SIZE = (6.0, 4.0)


def save_figure_on_show(figure_path):
    """`plt.show()`를 현재 그림을 SVG로 저장하고 닫는 함수로 바꾼다."""
    import matplotlib
    import matplotlib.pyplot as plt

    # 같은 코드는 언제 실행해도 같은 파일을 내야 한다.
    matplotlib.rcParams["svg.hashsalt"] = "mathematics_for_developers_from_scratch"
    matplotlib.rcParams["figure.figsize"] = FIGURE_SIZE
    matplotlib.rcParams["figure.facecolor"] = "white"
    matplotlib.rcParams["savefig.facecolor"] = "white"

    def show(*arguments, **keywords):
        plt.savefig(figure_path, format="svg", metadata={"Date": None})
        plt.close("all")

    plt.show = show


def generate(output_directory):
    """모든 예제를 실행하고, 만든 파일의 목록을 돌려준다."""
    written = []
    for order_file in sorted(EXAMPLES.glob("*/order.txt")):
        chapter = order_file.parent
        namespace = {"__name__": "__main__"}
        for name in order_file.read_text(encoding="utf-8").split():
            source_path = chapter / name
            source = source_path.read_text(encoding="utf-8")
            target = output_directory / chapter.name / source_path.stem
            target.parent.mkdir(parents=True, exist_ok=True)

            figure_path = target.with_suffix(".svg")
            if "matplotlib" in source:
                save_figure_on_show(figure_path)

            captured = io.StringIO()
            with contextlib.redirect_stdout(captured):
                exec(compile(source, str(source_path), "exec"), namespace)

            text_path = target.with_suffix(".txt")
            text_path.write_text(captured.getvalue(), encoding="utf-8")
            written.append(text_path)
            if figure_path.exists():
                written.append(figure_path)
    return written


def check(output_directory):
    """저장된 출력이 지금의 예제와 맞지 않으면 그 파일들을 돌려준다.

    글자 출력은 바이트까지 같아야 한다. 그림은 있는지만 본다. 그림 파일은
    글꼴과 플랫폼에 따라 바이트가 달라질 수 있기 때문이다.
    """
    problems = []
    with tempfile.TemporaryDirectory() as temporary:
        fresh_directory = Path(temporary)
        fresh = {path.relative_to(fresh_directory) for path in generate(fresh_directory)}
        stored = {
            path.relative_to(output_directory)
            for path in output_directory.rglob("*")
            if path.suffix in {".txt", ".svg"}
        }
        for relative in sorted(fresh - stored):
            problems.append(f"없음: {relative}")
        for relative in sorted(stored - fresh):
            problems.append(f"예제가 없는 출력: {relative}")
        for relative in sorted(fresh & stored):
            if relative.suffix != ".txt":
                continue
            if (fresh_directory / relative).read_bytes() != (output_directory / relative).read_bytes():
                problems.append(f"다름: {relative}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output-directory", type=Path, default=DEFAULT_OUTPUT_DIRECTORY)
    arguments = parser.parse_args()

    if arguments.check:
        problems = check(arguments.output_directory)
        for problem in problems:
            print(problem)
        if problems:
            print("python3 scripts/generate_outputs.py 를 실행해 출력을 다시 만드세요.")
            return 1
        return 0

    for path in generate(arguments.output_directory):
        print(path.relative_to(arguments.output_directory))
    return 0


if __name__ == "__main__":
    sys.exit(main())
