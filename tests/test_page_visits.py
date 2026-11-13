import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from scripts import update_page_visits as visits


class PageVisitsTests(unittest.TestCase):
    def test_canonical_paths_match_browser_including_index_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, canonical in [("index", "/index.html"), ("topic", "/topic/index.html")]:
                (root / f"{name}.html").write_text(
                    f'<link rel="canonical" href="https://example.com{canonical}">'
                    '<p data-page-visits></p>', encoding="utf-8")
            (root / "search.html").write_text("<p>No counter</p>", encoding="utf-8")
            self.assertEqual(visits.counter_paths(root), ["/index.html", "/topic/index.html"])

    def test_not_found_count_is_read_instead_of_invented(self):
        error = HTTPError("https://example.com", 404, "Not Found", {},
                          io.BytesIO(b'{"count":"0"}'))
        with patch.object(visits, "urlopen", side_effect=error):
            self.assertEqual(visits.fetch_json(error.url, True), {"count": "0"})
        with patch.object(visits, "urlopen", side_effect=URLError("Blocked")):
            with self.assertRaises(URLError):
                visits.fetch_json(error.url, True)

    def test_count_and_timestamp_validation(self):
        for count in ["0", "1234", "1,234", "1\u2009234"]:
            self.assertTrue(visits.valid_entry({"count": count, "updated_at": "2026-11-13T00:00:00Z"}))
        for count in [None, 42, "", "Unavailable", "12,34", "-1"]:
            self.assertFalse(visits.valid_entry({"count": count, "updated_at": "2026-11-13T00:00:00Z"}))
        self.assertFalse(visits.valid_entry({"count": "42", "updated_at": "invalid"}))

    def test_provider_outage_preserves_saved_count_and_original_timestamp(self):
        entry = {"count": "42", "updated_at": "2026-11-12T00:00:00Z"}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "_static").mkdir()
            with patch.object(visits, "counter_paths", return_value=["/topic.html"]), \
                 patch.object(visits.time, "sleep"), \
                 patch.object(visits, "fetch_json", side_effect=[
                     {"counts": {"/topic.html": entry, "/removed.html": entry}},
                     URLError("Unavailable"),
                 ]):
                visits.update_snapshot(root)
            snapshot = json.loads((root / "_static/page-visits.json").read_text())
            self.assertEqual(snapshot["counts"], {"/topic.html": entry})

    def test_refresh_uses_encoded_canonical_paths_and_verified_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "_static").mkdir()
            with patch.object(visits, "counter_paths", return_value=["/topic/index.html"]), \
                 patch.object(visits.time, "sleep"), \
                 patch.object(visits, "fetch_json", side_effect=[{"counts": {}}, {"count": "0"}]) as fetch:
                visits.update_snapshot(root)
            fetch.assert_called_with(visits.COUNTER_URL + "%2Ftopic%2Findex.html.json", True)
            entry = json.loads((root / "_static/page-visits.json").read_text())["counts"]["/topic/index.html"]
            self.assertEqual(entry["count"], "0")
            self.assertTrue(visits.valid_entry(entry))

    def test_outage_stops_requests_and_keeps_newest_available_snapshot(self):
        paths = [f"/{number}.html" for number in range(4)]
        entry = {"count": "42", "updated_at": "2026-11-12T00:00:00Z"}
        newer = {"count": "45", "updated_at": "2026-11-13T00:00:00Z"}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "_static").mkdir()
            output = root / "_static/page-visits.json"
            output.write_text(json.dumps({"counts": {paths[0]: newer}}))
            with patch.object(visits, "counter_paths", return_value=paths), \
                 patch.object(visits.time, "sleep"), \
                 patch.object(visits, "fetch_json", side_effect=[
                     {"counts": dict.fromkeys(paths, entry)},
                     URLError("Unavailable"), URLError("Unavailable"), URLError("Unavailable"),
                 ]) as fetch:
                visits.update_snapshot(root)
            self.assertEqual(fetch.call_count, 4)  # Previous snapshot and three failures.
            counts = json.loads(output.read_text())["counts"]
            self.assertEqual(len(counts), 4)
            self.assertEqual(counts[paths[0]], newer)

    def test_missing_count_fails_without_replacing_previous_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "_static").mkdir()
            output = root / "_static/page-visits.json"
            original = '{"counts": {}}\n'
            output.write_text(original)
            with patch.object(visits, "counter_paths", return_value=["/topic.html"]), \
                 patch.object(visits.time, "sleep"), \
                 patch.object(visits, "fetch_json", side_effect=[{"counts": {}}, {"count": "invalid"}]):
                with self.assertRaisesRegex(ValueError, "No verified count"):
                    visits.update_snapshot(root)
            self.assertEqual(output.read_text(), original)


if __name__ == "__main__":
    unittest.main()
