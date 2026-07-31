#!/usr/bin/env python3
"""Normalize and validate reusable SVG arrow-marker geometry."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SVG_ROOT = ROOT / "source"
CSS_RULE_RE = re.compile(r"([.#][\w.-]+\s*)\{([^{}]*)\}")

MARKER_REPLACEMENTS = {
    '<marker id="arrowhead" markerWidth="12" markerHeight="12" refX="11" refY="6" orient="auto" markerUnits="userSpaceOnUse">':
        '<marker id="arrowhead" viewBox="-1 -1 14 14" markerWidth="14" markerHeight="14" refX="12" refY="6" orient="auto" markerUnits="userSpaceOnUse">',
    '<marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto" markerUnits="userSpaceOnUse">':
        '<marker id="arrow" viewBox="-1 -1 10 8" markerWidth="10" markerHeight="8" refX="8" refY="3" orient="auto" markerUnits="userSpaceOnUse">',
}


def normalize(text: str) -> str:
    for old, new in MARKER_REPLACEMENTS.items():
        text = text.replace(old, new)

    def normalize_declaration(match: re.Match[str]) -> str:
        selector, body = match.groups()
        if "marker-end:" in body:
            body = body.replace("stroke-linecap:round", "stroke-linecap:butt")
        return f"{selector}{{{body}}}"

    return CSS_RULE_RE.sub(normalize_declaration, text)


def validation_errors(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    for marker in re.findall(r"<marker\b[^>]*>", text):
        marker_id = re.search(r'\bid="([^"]+)"', marker)
        label = marker_id.group(1) if marker_id else "unnamed"
        if "viewBox=" not in marker:
            errors.append(f"marker {label!r} has no padded viewBox")
        if 'markerUnits="userSpaceOnUse"' not in marker:
            errors.append(f"marker {label!r} must use userSpaceOnUse units")

    for selector, body in CSS_RULE_RE.findall(text):
        if "marker-end:" in body and "stroke-linecap:round" in body:
            errors.append(f"connector selector {selector.strip()!r} uses a round line cap")

    normalized = normalize(text)
    if normalized != text:
        errors.append("connector geometry is not normalized; run with --write")
    return [f"{path.relative_to(ROOT)}: {error}" for error in errors]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="normalize SVG files in place")
    args = parser.parse_args()

    changed = 0
    errors: list[str] = []
    for path in sorted(SVG_ROOT.rglob("*.svg")):
        text = path.read_text(encoding="utf-8")
        normalized = normalize(text)
        if args.write and normalized != text:
            path.write_text(normalized, encoding="utf-8")
            text = normalized
            changed += 1
        errors.extend(validation_errors(path, text))

    if errors:
        print("SVG connector validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    action = "Normalized" if args.write else "Validated"
    suffix = f"; updated {changed}" if args.write else ""
    print(f"{action} SVG connectors in {len(list(SVG_ROOT.rglob('*.svg')))} files{suffix}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
