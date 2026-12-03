#!/usr/bin/env bash
#
# Runs every check that must pass before a commit in atelier-website:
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

printf '\n\033[1m==> %s\033[0m\n' "Page"
python3 scripts/check-page.py index.html

printf '\n\033[1;32mAll checks passed.\033[0m\n'
