"""Source maintenance tests. Only the simulated request handler can be called."""

import contextlib
import io
import sys
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_sources as sources


class Inventory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.checks = (sources.DIRECTORY / "checks.md").read_text(encoding="utf-8")
        cls.register = (sources.DIRECTORY / "sources.md").read_text(encoding="utf-8")
        cls.rows = sources.inventory(cls.checks, cls.register)
        cls.sample = next(iter(cls.rows))

    def test_no_request_by_default(self):
        with patch.object(sys, "argv", ["check_sources"]), patch.object(
            sources, "check_link"
        ) as request, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sources.main(), 0)
        request.assert_not_called()

    def test_unreviewed_changes_cannot_select_new_destinations(self):
        url = "https://unreviewed.example/info"
        edited = self.checks.replace(self.sample, url)
        with self.assertRaises(ValueError):
            sources.inventory(edited, self.register)
        with self.assertRaisesRegex(ValueError, "changed inventory"):
            sources.inventory(edited, self.register.replace(self.sample, url))

    def test_duplicate_entry_cannot_shadow_prior_review(self):
        row = next(line for line in self.register.splitlines() if self.sample in line)
        with self.assertRaisesRegex(ValueError, "duplicate URL"):
            sources.inventory(self.checks, self.register + "\n" + row)

    def test_network_only_on_request_and_does_not_certify_content(self):
        with patch.object(sys, "argv", ["check_sources", "--online"]), patch.object(
            sources, "check_link", return_value="403"
        ) as request, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sources.main(), 0)
        self.assertCountEqual([call.args[0] for call in request.call_args_list], self.rows)

    def test_no_redirect_requests(self):
        self.assertIsNone(sources.NoRedirect().redirect_request(
            None, None, 301, "Moved", {}, "https://unreviewed.example/"
        ))


class Reminders(unittest.TestCase):
    def reminders(self, checked="2026-01-01", status="200",
                  reviewed="2026-01-01", live=None):
        rows = {"https://example.org/": (checked, status, reviewed, "Topic")}
        request = None if live is None else lambda url: live
        return list(sources.check_rows(rows, date(2026, 1, 1), request))

    def test_review_is_separate_from_link_check(self):
        self.assertEqual(self.reminders(), [])
        self.assertIn("missing content review", self.reminders(reviewed="-", live="200")[0])
        self.assertIn("missing HTTP", self.reminders(checked="-")[0])
        self.assertIn("90 days", self.reminders(reviewed="2025-10-03")[0])
        self.assertEqual(self.reminders(checked="2025-10-04"), [])

    def test_inaccessible_sources_and_changed_results(self):
        for status in ["403", "202", "301", "404", "error", "-"]:
            with self.subTest(status=status):
                self.assertTrue(self.reminders(status=status))
                self.assertIn("changed", self.reminders(live=status)[0])

    def test_malformed_or_future_dates(self):
        for value in ["2025-13-01", "20260101", "2026-01-02"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.reminders(reviewed=value)


if __name__ == "__main__":
    unittest.main()
