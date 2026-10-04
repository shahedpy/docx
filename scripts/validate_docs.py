#!/usr/bin/env python3
"""Check generated local links and self-contained SVG assets after Sphinx builds."""

import argparse
from collections import Counter
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.errors = []
        self.headings = []
        self.main_depth = 0
        self.depth = 0
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            if attrs["id"] in self.ids:
                self.errors.append(f"duplicate id: {attrs['id']}")
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "img" and "alt" not in attrs:
            self.errors.append("image has no alt attribute")
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.depth += 1
        if attrs.get("role") == "main" or tag == "main":
            self.main_depth = self.depth
        if self.main_depth and re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))

    def handle_endtag(self, tag):
        if self.main_depth == self.depth:
            self.main_depth = 0
        self.depth -= 1

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.handle_endtag(tag)


def check_html(root):
    root = root.resolve()
    pages = {p: Page(p.read_text(encoding="utf-8")) for p in root.rglob("*.html")}
    errors = set()
    count = 0
    for path, page in pages.items():
        for issue in page.errors:
            errors.add(f"{path.relative_to(root)}: {issue}")
        if page.headings.count(1) > 1:
            errors.add(f"{path.relative_to(root)}: multiple main h1 headings")
        for previous, current in zip(page.headings, page.headings[1:]):
            if current > previous + 1:
                errors.add(f"{path.relative_to(root)}: heading jumps from h{previous} to h{current}")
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
        try:
            box = [float(value) for value in root.get("viewBox", "").replace(",", " ").split()]
            if len(box) != 4 or not all(math.isfinite(value) for value in box) or min(box[2:]) <= 0:
                raise ValueError
        except ValueError:
            errors.add(f"{path}: invalid or missing viewBox")
        if root.get("role") != "img":
            errors.add(f"{path}: missing role=img")
        ids = [node.get("id") for node in root.iter() if node.get("id")]
        for name, count in Counter(ids).items():
            if count > 1:
                errors.add(f"{path}: duplicate id: {name}")
        for name in root.get("aria-labelledby", "").split():
            if name not in ids:
                errors.add(f"{path}: missing accessible label: {name}")
        for name in ("title", "desc"):
            if not (root.findtext(f"svg:{name}", namespaces=namespace) or "").strip():
                errors.add(f"{path}: missing {name}")
        for node in root.iter():
            tag = node.tag.rsplit("}", 1)[-1]
            if tag == "script":
                errors.add(f"{path}: scripts are not allowed")
            for key, value in node.attrib.items():
                if key.startswith("on"):
                    errors.add(f"{path}: event handlers are not allowed")
                if key.rsplit("}", 1)[-1] == "href" and not value.startswith(("#", "data:")):
                    errors.add(f"{path}: external dependency: {value}")
                if key.rsplit("}", 1)[-1] == "href" and value.startswith("#") and value[1:] not in ids:
                    errors.add(f"{path}: missing SVG reference: {value}")
            values = list(node.attrib.values())
            if tag == "style":
                values.append(node.text or "")
                if re.search(r"@import\b", node.text or "", re.IGNORECASE):
                    errors.add(f"{path}: external stylesheet dependency")
            for value in values:
                for _, reference in re.findall(r"url\(\s*(['\"]?)([^)'\"]+)\1\s*\)", value, re.IGNORECASE):
                    reference = reference.strip()
                    if not reference.startswith("#"):
                        errors.add(f"{path}: external dependency: {reference}")
                    elif reference[1:] not in ids:
                        errors.add(f"{path}: missing SVG reference: {reference}")
    print(f"Checked XML, accessibility metadata, and embedded dependencies in {len(paths)} SVGs.")
    return errors


def check_navigation(root):
    path = root / "navigation.json"
    if not path.is_file():
        return {"Missing generated navigation.json"}
    manifest = json.loads(path.read_text(encoding="utf-8"))
    documents = set(manifest["documents"])
    children = manifest["children"]
    reachable = set()
    pending = [manifest["root"]]
    while pending:
        name = pending.pop()
        if name in reachable:
            continue
        reachable.add(name)
        pending.extend(children.get(name, []))
    errors = {f"Unreachable document: {name}" for name in documents - reachable - set(manifest["orphans"])}
    for parent, names in children.items():
        for name in names:
            if name not in documents:
                errors.add(f"Missing navigation target: {parent} -> {name}")
    print(f"Checked navigation for {len(documents)} source pages ({len(manifest['orphans'])} explicit orphans).")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("--source", type=Path, default=Path("source"))
    args = parser.parse_args()
    errors = check_html(args.html.resolve()) | check_svg(args.source) | check_navigation(args.html.resolve())
    for error in sorted(errors):
        print(error)
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
