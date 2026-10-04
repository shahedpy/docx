#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

run_tests() {
  if [[ -d tests ]]; then
    "$@" -m unittest discover -s tests
  fi
}

case "${1:-}" in
  validate)
    mkdir -p build
    output=$(mktemp -d build/.html-strict.XXXXXX)
    trap 'rm -rf -- "$output"' EXIT
    if [[ -x "venv/bin/python" ]]; then
      venv/bin/python -m sphinx -b html -n -W --keep-going -E source "$output"
      venv/bin/python scripts/validate_docs.py "$output"
      run_tests venv/bin/python
    else
      "${SPHINXBUILD:-sphinx-build}" -b html -n -W --keep-going -E source "$output"
      "${PYTHON:-python3}" scripts/validate_docs.py "$output"
      run_tests "${PYTHON:-python3}"
    fi
    rm -rf -- build/html-strict
    mv -- "$output" build/html-strict
    echo "Validated site: build/html-strict/"
    ;;
  linkcheck)
    if [[ -x "venv/bin/python" ]]; then
      venv/bin/python -m sphinx -b linkcheck source build/linkcheck
    else
      "${SPHINXBUILD:-sphinx-build}" -b linkcheck source build/linkcheck
    fi
    ;;
  *)
    echo "Usage: $0 {validate|linkcheck}" >&2
    exit 2
    ;;
esac
