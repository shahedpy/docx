#!/usr/bin/env bash

set -euo pipefail

project_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$project_dir"

if [[ -x "venv/bin/sphinx-build" ]]; then
    sphinx_cmd="venv/bin/sphinx-build"
else
    sphinx_cmd="sphinx-build"
fi

build_docs() {
    "$sphinx_cmd" -W --keep-going -b html source build/html
}

validate_structure() {
    bash scripts/validate_organization.sh
}

validate_all() {
    validate_structure
    build_docs
}

show_help() {
    printf '%s\n' \
        "Usage: ./dev.sh <command>" \
        "" \
        "Commands:" \
        "  build      Build Sphinx with warnings treated as errors" \
        "  structure  Validate the repository layout" \
        "  validate   Validate the layout and build the site" \
        "  help       Show this help"
}

case "${1:-help}" in
    build)
        build_docs
        ;;
    structure)
        validate_structure
        ;;
    validate)
        validate_all
        ;;
    help|--help|-h)
        show_help
        ;;
    *)
        printf 'Unknown command: %s\n\n' "$1" >&2
        show_help >&2
        exit 1
        ;;
esac
