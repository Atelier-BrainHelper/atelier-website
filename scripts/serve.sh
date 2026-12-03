#!/usr/bin/env bash
#
# Builds the website and serves it on http://localhost:8000, to see it as
# GitHub Pages will show it (a page opened as a file can't load its fonts).
#
# Usage, from anywhere in the repository:
#
#   scripts/serve.sh            the compressed site
#   scripts/serve.sh --readable the assembled site, not compressed

set -euo pipefail
cd "$(dirname "$0")/.."

scripts/build.sh "${1:-}"
printf '\nServing dist/ on http://localhost:8000 (Ctrl+C to stop)\n'
python3 -m http.server 8000 --directory dist
