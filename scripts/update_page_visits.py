#!/usr/bin/env python3
"""Publish read-only GoatCounter counts with the built static site.

Only public counter GET endpoints are used; no page visits are recorded here.
See https://www.goatcounter.com/help/visitor-counter for the JSON contract.
"""

import argparse
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit
from urllib.request import urlopen


COUNTER_URL = "https://docx.goatcounter.com/counter/"
PREVIOUS_URL = "https://docx.hridoy.com.bd/_static/page-visits.json"


def valid_entry(entry):
    if not isinstance(entry, dict):
        return False
    count = entry.get("count")
    if not isinstance(count, str) or not re.fullmatch(r"[0-9]+(?:[,\s][0-9]{3})*", count):
        return False
    try:
        updated = datetime.fromisoformat(entry["updated_at"].replace("Z", "+00:00"))
        return updated.tzinfo is not None
    except (KeyError, TypeError, ValueError, AttributeError):
        return False


def fetch_json(url, allow_not_found=False):
    try:
        response = urlopen(url, timeout=10)
    except HTTPError as exc:
        # An unseen path has a real zero-count JSON response with HTTP 404.
        if not (allow_not_found and exc.code == 404):
            raise
        response = exc
    with response:
        return json.load(response)


class CounterPage(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.canonical = None
        self.has_counter = False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href")
        if "data-page-visits" in attrs:
            self.has_counter = True


def counter_paths(root):
    paths = set()
    for html in sorted(root.rglob("*.html")):
        page = CounterPage(html.read_text(encoding="utf-8"))
        if page.has_counter:
            if not page.canonical:
                raise ValueError(f"Missing canonical URL: {html}")
            url = urlsplit(page.canonical)
            paths.add(url.path + ("?" + url.query if url.query else ""))
    if not paths:
        raise ValueError("No built pages with visit counters found")
    return sorted(paths)


def update_snapshot(root):
    paths = counter_paths(root)
    output = root / "_static" / "page-visits.json"
    counts = {}
    if output.exists():
        counts.update(json.loads(output.read_text(encoding="utf-8")).get("counts", {}))
    try:
        previous = fetch_json(PREVIOUS_URL)
        for path, entry in previous.get("counts", {}).items():
            if valid_entry(entry):
                current = counts.get(path)
                if not valid_entry(current) or (
                    datetime.fromisoformat(entry["updated_at"].replace("Z", "+00:00")) >
                    datetime.fromisoformat(current["updated_at"].replace("Z", "+00:00"))
                ):
                    counts[path] = entry
    except (OSError, URLError, ValueError, AttributeError) as exc:
        print(f"Previous published snapshot unavailable: {exc}")
    counts = {path: counts[path] for path in paths if valid_entry(counts.get(path))}

    refreshed = 0
    failures = 0
    for path in paths:
        # Keep requests below the provider's documented four-per-second limit.
        time.sleep(0.35)
        try:
            data = fetch_json(COUNTER_URL + quote(path, safe="") + ".json", True)
            entry = {
                "count": data.get("count"),
                "updated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            }
            if not valid_entry(entry):
                raise ValueError("Invalid public counter response")
            counts[path] = entry
            refreshed += 1
            failures = 0
            if refreshed % 25 == 0:
                print(f"Refreshed {refreshed}/{len(paths)} saved counts.", flush=True)
        except (OSError, URLError, ValueError, AttributeError) as exc:
            print(f"Keeping saved count for {path}: {exc}")
            failures += 1
            if failures >= 3:
                print("Stopping requests after three consecutive provider failures.")
                break

    missing = set(paths) - counts.keys()
    if missing:
        raise ValueError(f"No verified count for {len(missing)} pages; snapshot not published")
    # An outage retains verified counts and their original timestamps, never a
    # fabricated zero. Write atomically only when every counter has a fallback.
    temporary = output.with_suffix(".tmp")
    temporary.write_text(json.dumps({"counts": counts}, ensure_ascii=False, indent=2) + "\n",
                         encoding="utf-8")
    temporary.replace(output)
    print(f"Published {len(counts)} saved counts ({refreshed} refreshed).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, help="Built HTML directory, e.g. build/html-strict")
    args = parser.parse_args()
    try:
        update_snapshot(args.site)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Page visit snapshot failed: {exc}\n")


if __name__ == "__main__":
    main()
