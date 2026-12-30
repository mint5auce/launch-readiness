"""Local preflight tests using only synthetic values."""
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_shareable import inspect, main


class Shareable(unittest.TestCase):
    def test_indicators(self):
        for value in (
            "/home/demo/test", "/Users/example/Desktop", r"C:\draft\notes",
            "../private.md", "file:///notes", "[Report](../../report.md)",
            "person@example.invalid", "person&#64;example.org", "mailto:team",
            "test.internal", "10.1.2.3", "TEAM-309", "13-export", "ab465da2",
            "https://example.org/private?user=name", "https://private/path",
            "[a](http://example.org)", "![preview](https://example.org/a)",
            "<!-- internal -->", "[link]: https://example.org/x", "\u200b",
            "src/Foo.swift:10", "12.34567, -12.1234", "https://[incomplete", "https://example.org:bad",
            "| ID | Priority | Status | Change | Check |",
        ):
            with self.subTest(value=value):
                self.assertTrue(list(inspect(value)))

    def test_public_advice_and_simple_official_link(self):
        summary = ("# Shareable summary - 30 December 2026\n"
                   "Check the [guidance](https://example.org/help/guidance).\n"
                   "The phone app needs a working notice before invitations.")
        self.assertFalse(list(inspect(summary)))

    def test_trial_and_retention_periods_are_not_finding_ids(self):
        self.assertFalse(list(inspect("14-day trial with a 30-day retention limit")))
        self.assertTrue(list(inspect("See 14-children and 30-launch.")))

    def test_restricted_terms_case_and_encoding(self):
        self.assertEqual(list(inspect("Release\nLemon%20Grove", ["leMON grove"])),
                         [(2, "restricted phrase")])

    def test_command_avoids_echoing_private_data_even_on_read_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            terms = folder / "internal-team"
            terms.write_text("Example Person\n", encoding="utf-8")
            draft = folder / "sensitive-name"
            for body, code in [(None, 2), ("", 2), ("Example Person", 1),
                               ("unit@example.invalid", 1), ("Proceed.", 0)]:
                if body is not None:
                    draft.write_text(body, encoding="utf-8")
                output = StringIO()
                argv = ["check_shareable", str(draft), "--terms-file", str(terms)]
                with patch.object(sys, "argv", argv), redirect_stdout(output), redirect_stderr(output):
                    self.assertEqual(main(), code)
                for item in [tmp, "Example Person", "unit@example.invalid", "sensitive-name"]:
                    self.assertNotIn(item, output.getvalue())


if __name__ == "__main__":
    unittest.main()
