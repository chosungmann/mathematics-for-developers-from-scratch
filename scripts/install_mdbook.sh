#!/bin/sh
# Install the tools that build the book on a GitHub Actions Linux runner:
# mdBook from its release page, and mdbook-katex from source, because it
# publishes no prebuilt binary for the version that pairs with mdBook 0.4.
# The workflows cache ~/.cargo/bin/mdbook-katex so it is compiled only once.
set -eu

: "${MDBOOK_VERSION:?set MDBOOK_VERSION}"
: "${MDBOOK_KATEX_VERSION:?set MDBOOK_KATEX_VERSION}"

mkdir -p "$HOME/.local/bin"
url="https://github.com/rust-lang/mdBook/releases/download/v${MDBOOK_VERSION}/mdbook-v${MDBOOK_VERSION}-x86_64-unknown-linux-gnu.tar.gz"
curl -sSfL "$url" | tar -xz -C "$HOME/.local/bin"

if ! "$HOME/.cargo/bin/mdbook-katex" --version 2>/dev/null | grep -q "$MDBOOK_KATEX_VERSION"; then
    cargo install mdbook-katex --version "$MDBOOK_KATEX_VERSION" --locked
fi

if [ -n "${GITHUB_PATH:-}" ]; then
    echo "$HOME/.local/bin" >> "$GITHUB_PATH"
    echo "$HOME/.cargo/bin" >> "$GITHUB_PATH"
fi
