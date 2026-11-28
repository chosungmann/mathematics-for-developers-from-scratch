"""저장된 출력이 예제 코드와 어긋나지 않았는지 확인한다."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "scripts" / "generate_outputs.py"


def run_generator(*arguments):
    return subprocess.run(
        [sys.executable, str(GENERATOR), *arguments],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )


def test_stored_outputs_are_current():
    result = run_generator("--check")
    assert result.returncode == 0, result.stdout + result.stderr


def test_check_reports_a_stale_output(tmp_path):
    generated = run_generator("--output-directory", str(tmp_path))
    assert generated.returncode == 0, generated.stdout + generated.stderr

    stale = tmp_path / "playground" / "hello_numpy.txt"
    stale.write_text(stale.read_text(encoding="utf-8") + "손으로 고친 줄\n", encoding="utf-8")

    result = run_generator("--check", "--output-directory", str(tmp_path))
    assert result.returncode == 1
    assert "hello_numpy.txt" in result.stdout


def test_check_reports_a_missing_figure(tmp_path):
    generated = run_generator("--output-directory", str(tmp_path))
    assert generated.returncode == 0, generated.stdout + generated.stderr

    (tmp_path / "playground" / "plot_line.svg").unlink()

    result = run_generator("--check", "--output-directory", str(tmp_path))
    assert result.returncode == 1
    assert "plot_line.svg" in result.stdout
