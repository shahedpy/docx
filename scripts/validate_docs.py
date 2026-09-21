#!/usr/bin/env python3
"""Check generated local links and self-contained SVG assets after Sphinx builds."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])


def check_html(root):
    pages = {p: Page(p.read_text(encoding="utf-8")) for p in root.rglob("*.html")}
    errors = set()
    count = 0
    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            count += 1
            if not url.path:
                target = path
            elif url.path.startswith("/"):
                target = root / unquote(url.path.lstrip("/"))
            else:
                target = path.parent / unquote(url.path)
            target = target.resolve()
            if not target.is_relative_to(root):
                reason = "target escapes the site directory"
            else:
                if target.is_dir():
                    target /= "index.html"
                if not target.exists():
                    reason = "missing target"
                elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                    reason = "missing anchor"
                else:
                    continue
            errors.add(f"{path.relative_to(root)}: {reason}: {link}")
    if not pages:
        errors.add(f"No HTML pages found in {root}")
    print(f"Checked {len(pages)} HTML files and {count} local links/assets.")
    return errors


def check_svg(source):
    errors = set()
    paths = sorted(source.rglob("*.svg"))
    namespace = {"svg": "http://www.w3.org/2000/svg"}
    for path in paths:
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            errors.add(f"{path}: invalid XML: {exc}")
            continue
        if not root.get("viewBox"):
            errors.add(f"{path}: missing viewBox")
        for name in ("title", "desc"):
            if not (root.findtext(f"svg:{name}", namespaces=namespace) or "").strip():
                errors.add(f"{path}: missing {name}")
        for node in root.iter():
            if node.tag.rsplit("}", 1)[-1] == "script":
                errors.add(f"{path}: scripts are not allowed")
            for key, value in node.attrib.items():
                if key.rsplit("}", 1)[-1] == "href" and not value.startswith(("#", "data:")):
                    errors.add(f"{path}: external dependency: {value}")
    print(f"Checked XML, accessibility metadata, and embedded dependencies in {len(paths)} SVGs.")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--source", type=Path, default=Path("source"))
    args = parser.parse_args()
    errors = check_html(args.html.resolve()) | check_svg(args.source)
    for error in sorted(errors):
        print(error)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
