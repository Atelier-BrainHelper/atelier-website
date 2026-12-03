#!/usr/bin/env bash
#
# Runs every check that must pass before a commit in atelier-website, on
# the page assembled from src/ (not compressed, so errors stay readable):
#
#   1. files   every local file the page points to exists
#   2. icons   every icon the page uses is in its SVG sprite
#   3. hosts   the page loads nothing from hosts other than the allowed ones
#
# Usage, from anywhere in the repository:
#
#   scripts/check.sh

set -euo pipefail
cd "$(dirname "$0")/.."

assembled=$(mktemp -d)
trap 'rm -rf "$assembled"' EXIT

printf '\n\033[1m==> %s\033[0m\n' "Page"
python3 scripts/build.py "$assembled" >/dev/null
python3 scripts/check-page.py "$assembled/index.html"

printf '\n\033[1;32mAll checks passed.\033[0m\n'
