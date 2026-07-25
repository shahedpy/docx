#!/usr/bin/env bash

set -euo pipefail

error_count=0

require_file() {
    local path="$1"

    if [[ -f "$path" ]]; then
        printf 'ok  %s\n' "$path"
    else
        printf 'missing  %s\n' "$path"
        error_count=$((error_count + 1))
    fi
}

printf 'Repository structure\n'
printf '%s\n' '--------------------'

require_file "README.md"
require_file "source/index.rst"
require_file "source/conf.py"
require_file "Makefile"
require_file "requirements.txt"

canonical_sections=(
    "ai"
    "authentication"
    "backend"
    "devops"
    "dsa"
    "fastapi"
    "frontend"
    "git"
    "ideas"
    "networking"
    "postgres"
    "programming"
    "resources"
    "sql"
    "tools"
)

for section in "${canonical_sections[@]}"; do
    require_file "source/$section/index.rst"
done

rst_count=$(find source -type f -name '*.rst' | wc -l | tr -d ' ')
source_count=$(find source -type f | wc -l | tr -d ' ')

printf '\nRST documents: %s\n' "$rst_count"
printf 'Source files: %s\n' "$source_count"

if ((error_count > 0)); then
    printf '\nOrganization validation failed with %s issue(s).\n' "$error_count"
    exit 1
fi

printf '\nOrganization validation passed.\n'
