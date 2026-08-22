#!/usr/bin/env bash
set -euo pipefail

case "${1:-}" in
  validate)
    if [[ -x "venv/bin/python" ]]; then
      venv/bin/python -m sphinx -b html -W --keep-going -E source build/html-strict
    else
      "${SPHINXBUILD:-sphinx-build}" -b html -W --keep-going -E source build/html-strict
    fi
    ;;
  *)
    echo "Usage: $0 validate" >&2
    exit 2
    ;;
esac
