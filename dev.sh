#!/usr/bin/env bash
set -euo pipefail

SPHINXBUILD="${SPHINXBUILD:-sphinx-build}"
if [[ "$SPHINXBUILD" == "sphinx-build" && -x "venv/bin/sphinx-build" ]]; then
  SPHINXBUILD="venv/bin/sphinx-build"
fi

PYTHON="${PYTHON:-python3}"
if [[ "$PYTHON" == "python3" && -x "venv/bin/python" ]]; then
  PYTHON="venv/bin/python"
fi

case "${1:-}" in
  validate)
    "$PYTHON" scripts/svg_connectors.py
    "$PYTHON" scripts/svg_infographic_layout.py
    "$SPHINXBUILD" -b html -W --keep-going -E source build/html-strict
    ;;
  *)
    echo "Usage: $0 validate" >&2
    exit 2
    ;;
esac
