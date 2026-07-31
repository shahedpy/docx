#!/usr/bin/env python3
"""Normalize and validate numbered badges in SVG infographic cards."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SVG_ROOT = ROOT / "source"
GROUP_RE = re.compile(r"(<g(?:\s[^>]*)?>)(.*?)</g>", re.DOTALL)


def attribute(element: str, name: str) -> str | None:
    match = re.search(rf'\b{name}="([^"]+)"', element)
    return match.group(1) if match else None


def format_number(number: float) -> str:
    return str(int(number)) if number.is_integer() else str(number)


def expected_badge_x(group: str) -> float | None:
    card = re.search(r'<rect\b[^>]*class="[^"]*\bcard\b[^"]*"[^>]*/?>', group)
    if card:
        x = attribute(card.group(0), "x")
        width = attribute(card.group(0), "width")
        if x is not None and width is not None:
            return float(x) + float(width) / 2

    diamond = re.search(r'<path\b[^>]*\bd="M\s*([-+]?\d+(?:\.\d+)?)\b[^>]*class="[^"]*\bcard\b[^"]*"[^>]*/?>', group)
    if diamond:
        return float(diamond.group(1))
    return None


def normalize_group(group: str) -> str:
    circle = re.search(r'<circle\b[^>]*class="[^"]*\bbadge\b[^"]*"[^>]*/?>', group)
    badge_text = re.search(r'<text\b[^>]*class="[^"]*\bbadge-text\b[^"]*"[^>]*>', group)
    if not circle or not badge_text:
        return group

    expected = expected_badge_x(group)
    if expected is None:
        return group
    value = format_number(expected)

    normalized_circle = re.sub(r'\bcx="[^"]+"', f'cx="{value}"', circle.group(0), count=1)
    normalized_text = re.sub(r'\bx="[^"]+"', f'x="{value}"', badge_text.group(0), count=1)
    group = group[:circle.start()] + normalized_circle + group[circle.end():]

    badge_text = re.search(r'<text\b[^>]*class="[^"]*\bbadge-text\b[^"]*"[^>]*>', group)
    assert badge_text is not None
    return group[:badge_text.start()] + normalized_text + group[badge_text.end():]


def normalize(text: str) -> str:
    return GROUP_RE.sub(
        lambda match: f"{match.group(1)}{normalize_group(match.group(2))}</g>", text
    )


def validation_errors(path: Path, text: str) -> list[str]:
    errors: list[str] = []
    for index, match in enumerate(GROUP_RE.finditer(text), start=1):
        group = match.group(2)
        circles = re.findall(r'<circle\b[^>]*class="[^"]*\bbadge\b[^"]*"[^>]*/?>', group)
        labels = re.findall(r'<text\b[^>]*class="[^"]*\bbadge-text\b[^"]*"[^>]*>', group)
        if not circles and not labels:
            continue
        if len(circles) != 1 or len(labels) != 1:
            errors.append(f"group {index} must contain exactly one badge and one badge numeral")
            continue

        expected = expected_badge_x(group)
        if expected is None:
            errors.append(f"group {index} has a badge but no supported card geometry")
            continue
        circle_x = attribute(circles[0], "cx")
        label_x = attribute(labels[0], "x")
        if circle_x is None or label_x is None:
            errors.append(f"group {index} badge and numeral need explicit horizontal coordinates")
            continue
        if abs(float(circle_x) - expected) > 0.01 or abs(float(label_x) - expected) > 0.01:
            errors.append(f"group {index} badge is not centered at x={format_number(expected)}")

    if normalize(text) != text:
        errors.append("badge layout is not normalized; run with --write")
    return [f"{path.relative_to(ROOT)}: {error}" for error in errors]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="center card badges in place")
    args = parser.parse_args()

    paths = sorted(SVG_ROOT.rglob("*.svg"))
    changed = 0
    errors: list[str] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        normalized = normalize(text)
        if args.write and normalized != text:
            path.write_text(normalized, encoding="utf-8")
            text = normalized
            changed += 1
        errors.extend(validation_errors(path, text))

    if errors:
        print("SVG infographic layout validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    action = "Normalized" if args.write else "Validated"
    suffix = f"; updated {changed}" if args.write else ""
    print(f"{action} infographic layout in {len(paths)} SVG files{suffix}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
