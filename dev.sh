#!/usr/bin/env bash
set -euo pipefail

SPHINXBUILD="${SPHINXBUILD:-sphinx-build}"
if [[ "$SPHINXBUILD" == "sphinx-build" && -x "venv/bin/sphinx-build" ]]; then
  SPHINXBUILD="venv/bin/sphinx-build"
fi

case "${1:-}" in
  validate)
    "$SPHINXBUILD" -b html -W --keep-going -E source build/html-strict
    ;;
  *)
    echo "Usage: $0 validate" >&2
    exit 2
    ;;
esac
