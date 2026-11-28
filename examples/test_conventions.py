"""모든 장의 예제가 지켜야 하는 약속을 확인한다."""

from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent


def test_plotting_examples_import_matplotlib_themselves():
    # 출력 생성기와 브라우저의 실행 칸은 소스에 "matplotlib"이 있는지 보고 그림을 준비한다.
    # 앞 예제가 가져온 plt에 기대면 그림이 저장되지 않는다(24장에서 겪음).
    for path in sorted(EXAMPLES.glob("ch*/*.py")):
        source = path.read_text(encoding="utf-8")
        if "plt." in source and not path.name.startswith("test_"):
            assert "import matplotlib.pyplot as plt" in source, path


def test_every_example_is_listed_in_order():
    for chapter in sorted(EXAMPLES.glob("ch*")):
        listed = set((chapter / "order.txt").read_text(encoding="utf-8").split())
        present = {path.name for path in chapter.glob("*.py") if not path.name.startswith("test_")}
        assert listed == present, chapter.name


def test_order_matches_the_run_cells_in_the_manuscript():
    # 브라우저는 실행 칸을 본문에 나오는 순서대로 실행하고, 출력 생성기는 order.txt의
    # 순서대로 실행한다. 둘이 다르면 저장된 출력이 독자가 보는 것과 달라질 수 있다.
    import re

    book = EXAMPLES.parent / "book" / "src"
    for chapter in sorted(EXAMPLES.glob("ch*")):
        pattern = re.compile(r"examples/%s/(\w+\.py)" % chapter.name)
        pages = [page for page in book.rglob("*.md") if pattern.search(page.read_text(encoding="utf-8"))]
        pages = [page for page in pages if page.name != "d_solutions.md"]
        assert len(pages) == 1, (chapter.name, pages)
        included = pattern.findall(pages[0].read_text(encoding="utf-8"))
        listed = (chapter / "order.txt").read_text(encoding="utf-8").split()
        assert included == listed, chapter.name


def test_every_chapter_feeds_the_summary_appendix():
    # 부록 C는 각 장의 "세 줄 요약"을 불러와 보여 준다. 장마다 요약에 표시가 있고,
    # 부록이 모든 장을 불러오는지 확인한다.
    import re

    book = EXAMPLES.parent / "book" / "src"
    contents = (book / "SUMMARY.md").read_text(encoding="utf-8")
    chapters = re.findall(r"\(((?:part\d/)?ch\d\d_[a-z_]+\.md)\)", contents)
    assert len(chapters) == 37
    appendix = (book / "appendix" / "c_summary.md").read_text(encoding="utf-8")
    for chapter in chapters:
        text = (book / chapter).read_text(encoding="utf-8")
        assert text.count("<!-- ANCHOR: summary -->") == 1, chapter
        assert text.count("<!-- ANCHOR_END: summary -->") == 1, chapter
        assert "{{#include ../%s:summary}}" % chapter in appendix, chapter
    # 목차에 빈 링크가 남아 있지 않다.
    assert "]()" not in contents
