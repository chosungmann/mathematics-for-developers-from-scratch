# Mathematics for Developers from Scratch

**밑바닥부터 다시 배우는 개발자의 수학: 그림과 파이썬으로 익히는 딥러닝 수학**

A book (written in Korean) for developers who have forgotten almost all of
their mathematics. It rebuilds the mathematics behind deep learning from
notation and functions up to transformers, with many figures, interactive
figures, and Python cells that run in the browser.

This is the 2026 edition, the deep learning volume. Later editions add
volumes on other topics.

- Read online: <https://chosungmann.github.io/mathematics-for-developers-from-scratch/>
- Proposal: [docs/proposal.md](docs/proposal.md)

The first draft is complete: chapters 0 to 36 and appendices A to E. It has
not yet been read end to end by its author; see
[docs/status.md](docs/status.md) for what remains to be checked.

Chapter 28 uses a small public dataset that is not stored in this
repository. Before running the tests, download it with
`python3 scripts/download_data.py`.

## Repository layout

| Path | Contents |
| --- | --- |
| `book/` | mdBook sources for the book, and the JavaScript for the Python cells and interactive figures (`book/src/interactive/`) |
| `examples/` | The Python examples shown in the book, and their tests |
| `scripts/` | Generators for figures and stored outputs, and the data downloader |
| `reference/` | Scripts that record values from PyTorch for the tests to compare against |
| `docs/` | Proposal, plans, and notes |

## Building the book locally

Install [mdBook](https://rust-lang.github.io/mdBook/) 0.4.48, then:

```bash
mdbook serve book --open
```

## License

The source code (`examples/`, `scripts/`, `book/src/interactive/`) is
released under the [MIT License](LICENSE). The book text and figures
(the rest of `book/`, and `docs/`) are not covered by that license; all
rights are reserved by the author.
