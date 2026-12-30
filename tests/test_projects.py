"""Exercise local inputs underlying the five fictional release assessments."""
import csv
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

FIXTURES = Path(__file__).resolve().parent / "projects"


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = set()
        self.attributes = set()

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        self.attributes.update(key for key, _ in attrs)


class ReleaseCases(unittest.TestCase):
    def test_site_only_holds_static_content(self):
        page = Page()
        page.feed((FIXTURES / "personal-site/index.html").read_text(encoding="utf-8"))
        self.assertEqual(page.tags, {"html", "meta", "title", "main", "h1", "p"})
        self.assertFalse(page.attributes - {"lang", "charset", "name", "content"})

    def test_checkout_differs_from_advertised_monthly_offer(self):
        settings = json.loads((FIXTURES / "stripe-saas/checkout.json").read_text())
        self.assertEqual(settings["subscription_data"]["trial_period_days"], 7)
        self.assertEqual(settings["price"]["recurring"]["interval"], "year")
        self.assertEqual(settings["price"]["unit_amount"], 14400)
        self.assertFalse(settings["portal"]["features"]["subscription_cancel"]["enabled"])

    def test_release_trace_sends_before_choice_and_after_refusal(self):
        with (FIXTURES / "android-analytics/trace.csv").open(newline="") as trace:
            rows = list(csv.DictReader(trace))
        actions = [r["event"] for r in rows]
        self.assertLess(actions.index("outbound"), actions.index("dialog shown"))
        self.assertIn("outbound", actions[actions.index("choice stored") + 1:])
        self.assertIn("install_id", rows[0]["fields"])

    def test_exclusion_matches_build_inventory(self):
        editions = json.loads((FIXTURES / "learning-app/editions.json").read_text())
        self.assertFalse(editions["offline"]["network_capability"])
        self.assertNotIn("voice", editions["offline"]["modules"])
        self.assertIn("voice", editions["voice-pilot"]["modules"])
        self.assertTrue(editions["voice-pilot"]["network_capability"])

    def test_cli_counts_nonblank_utf8_lines_and_preserves_input(self):
        project = FIXTURES / "offline-cli"
        self.assertTrue((project / "LICENSE").is_file())
        with tempfile.TemporaryDirectory() as folder:
            sample = Path(folder) / "sample.txt"
            for contents, expected in [("", 0), ("\nwater\ncafé\n", 2), (" \t\n", 0)]:
                sample.write_bytes(contents.encode())
                result = subprocess.run(
                    [sys.executable, "-I", "-B", str(project / "tally.py"), str(sample)],
                    check=True, capture_output=True, text=True, cwd=folder, timeout=15)
                self.assertEqual(result.stdout.strip(), str(expected))
                self.assertEqual(sample.read_bytes(), contents.encode())
                self.assertEqual(list(Path(folder).iterdir()), [sample])


if __name__ == "__main__":
    unittest.main()
