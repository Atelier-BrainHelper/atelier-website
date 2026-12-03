#!/usr/bin/env bash
#
# Builds the website that GitHub Pages serves, in dist/:
#
#   1. assemble   one page from the readable sources in src/ (scripts/build.py)
#   2. compress   HTML, CSS, JavaScript and SVG with minify
#
# minify is one program with no dependencies (MIT licence):
# `brew install minify` on macOS, or a release from
# https://github.com/tdewolff/minify/releases.
#
# Usage, from anywhere in the repository:
#
#   scripts/build.sh            the compressed site, as GitHub Pages serves it
#   scripts/build.sh --readable the assembled site, not compressed (to debug)

set -euo pipefail
cd "$(dirname "$0")/.."

step() { printf '\n\033[1m==> %s\033[0m\n' "$1"; }

step "Assembling"
python3 scripts/build.py dist

if [ "${1:-}" = "--readable" ]; then
    exit 0
fi

if ! command -v minify >/dev/null; then
    echo "error: minify not found. Install it with 'brew install minify' (see the top of this script)."
    exit 1
fi

step "Compressing"
before=$(wc -c < dist/index.html)
minify --html-keep-document-tags --html-keep-end-tags -o dist/index.html dist/index.html
after=$(wc -c < dist/index.html)
echo "index.html: $before -> $after bytes ($(gzip -9c dist/index.html | wc -c | tr -d ' ') once gzipped)"

printf '\n\033[1;32mBuilt dist/.\033[0m\n'
