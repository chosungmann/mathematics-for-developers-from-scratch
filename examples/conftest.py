"""테스트가 한 장의 예제를 실행해 그 변수를 들여다볼 수 있게 한다."""

import contextlib
import io
from pathlib import Path

import pytest

EXAMPLES = Path(__file__).resolve().parent


@pytest.fixture
def run_chapter():
    """`run_chapter("ch00")`은 그 장의 예제를 order.txt 순서로 실행한 이름 공간을 돌려준다."""

    def run(chapter_name):
        import os

        os.environ.setdefault("MPLBACKEND", "Agg")
        chapter = EXAMPLES / chapter_name
        namespace = {"__name__": "__main__"}
        for name in (chapter / "order.txt").read_text(encoding="utf-8").split():
            source = (chapter / name).read_text(encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(source, str(chapter / name), "exec"), namespace)
        return namespace

    return run
