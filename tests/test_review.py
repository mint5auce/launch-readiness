"""Repeat-review scenarios for the bundled register checker, using only Python."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from check_review import Finding, compare, read_register

OPEN = Finding("Release", "Action needed", "Still open", "Select one record by default")
CLOSED = Finding("Release", "Verified", "Resolved and verified", "Signed build exports one")
HOLD = Finding("Release", "Needs clarification", "Not rechecked", "Archive unavailable")
EARLY = {"13-share": OPEN, "10-form": OPEN}
LATEST = {"10-form": CLOSED}


class History(unittest.TestCase):
    def test_older_action_cannot_disappear_into_newer_summary(self):
        problems, _ = compare({"10-form": CLOSED}, [EARLY, LATEST])
        self.assertEqual(len(problems), 1)
        self.assertIn("13-share", problems[0])

    def test_earlier_closure_survives_newer_omission(self):
        self.assertFalse(compare({"13-share": HOLD}, [EARLY, LATEST])[0])

    def test_newer_reopening_wins(self):
        regression = {"10-form": OPEN._replace(change="Regression")}
        problems, _ = compare({}, [LATEST, regression])
        self.assertEqual(problems, ["10-form missing previous action"])

    def test_an_unchecked_action_survives_to_the_next_review(self):
        self.assertTrue(compare({}, [{"13-share": HOLD}])[0])

    def test_partial_fix_needs_further_tracking(self):
        partial = OPEN._replace(change="Partially resolved")
        self.assertTrue(compare({}, [{"13-share": partial}])[0])

    def test_resolved_action_requires_a_pass(self):
        self.assertFalse(compare({"13-share": CLOSED}, [{"13-share": OPEN}])[0])
        self.assertTrue(compare({"13-share": CLOSED._replace(change="Unchanged")},
                                [{"13-share": OPEN}])[0])

    def test_only_a_previously_passing_control_can_regress(self):
        now = {"10-form": OPEN._replace(change="Regression")}
        self.assertFalse(compare(now, [LATEST])[0])
        self.assertTrue(compare(now, [{"10-form": HOLD}])[0])

    def test_replacement_must_be_present_and_cannot_form_a_cycle(self):
        split = {"13-share": OPEN._replace(change="Superseded", details="13-web and 13-mac")}
        self.assertTrue(compare(split, [])[0])
        split.update({"13-web": HOLD, "13-mac": OPEN})
        self.assertFalse(compare(split, [])[0])
        split["13-web"] = OPEN._replace(change="Superseded", details="13-share")
        self.assertTrue(compare(split, [])[0])

    def test_line_numbers_and_dates_are_not_replacements(self):
        explanation = "A15, B4, C15-17. See 2026-12-30 and lines 12-21. Split into 12-contacts."
        current = {"12-prior": OPEN._replace(change="Superseded", details=explanation),
                   "12-contacts": HOLD}
        self.assertFalse(compare(current, [])[0])

    def test_priority_change_prompts_explanation(self):
        current = {"13-share": HOLD._replace(priority="Routine")}
        errors, notes = compare(current, [{"13-share": OPEN}])
        self.assertFalse(errors)
        self.assertTrue(notes)

    def test_prose_history_gives_one_reminder_without_masking_errors(self):
        errors, notes = compare({f"10-site-{n}": HOLD for n in range(20)}, [EARLY])
        self.assertEqual(len(errors), 2)
        self.assertEqual(len(notes), 1)
        self.assertIn("20", notes[0])

    def test_relabelled_history_is_identified(self):
        self.assertTrue(compare({"10-form": OPEN._replace(change="New")}, [LATEST])[0])

    def test_regression_uses_last_pass_across_skips_and_omissions(self):
        past = [LATEST, {"10-form": HOLD}, {}, {"10-form": HOLD}]
        failure = {"10-form": OPEN._replace(change="Regression")}
        self.assertFalse(compare(failure, past)[0])
        self.assertFalse(compare({"10-form": CLOSED._replace(change="Unchanged")}, past)[0])
        self.assertTrue(compare({"10-form": OPEN}, past)[0])

    def test_a_real_failure_between_pass_and_skip_stays_open(self):
        past = [LATEST, {"10-form": OPEN._replace(change="Regression")}, {"10-form": HOLD}]
        self.assertFalse(compare({"10-form": OPEN}, past)[0])
        self.assertTrue(compare({"10-form": OPEN._replace(change="Regression")}, past)[0])

    def test_invalid_intermediate_close_never_erases_pending_action(self):
        false_pass = {"10-form": CLOSED._replace(change="Unchanged")}
        past = [{"10-form": OPEN}, {"10-form": HOLD}, false_pass]
        errors, _ = compare({}, past)
        self.assertTrue(any("baseline 3" in message for message in errors))
        self.assertTrue(any("missing previous action" in message for message in errors))
        self.assertTrue(compare(LATEST, past)[0])

    def test_invalid_intermediate_replacement_is_rejected(self):
        previous = {"10-form": OPEN._replace(change="Superseded", details="Now 10-website")}
        self.assertTrue(compare({}, [LATEST, previous])[0])

    def test_focused_review_only_requires_matching_outstanding_actions(self):
        earlier = {**EARLY, "13-storage": OPEN, "19-provider": HOLD}
        args = dict(mode="focused", scope=["10", "13-share"])
        self.assertFalse(compare(EARLY, [earlier], **args)[0])
        self.assertTrue(compare({"10-form": OPEN}, [earlier], **args)[0])
        self.assertTrue(compare(earlier, [earlier], **args)[0])

    def test_first_focused_review_must_cover_every_requested_topic_and_id(self):
        row = OPEN._replace(change="New")
        current = {"13-share": row}
        for missing in ("10", "13-storage"):
            with self.subTest(missing=missing):
                errors, _ = compare(current, [], mode="focused", scope=["13", missing])
                self.assertTrue(any(missing in e for e in errors))
        current["10-form"] = row._replace(status="Not applicable", details="No form in the build")
        self.assertFalse(compare(current, [], mode="focused", scope=["13", "10-form"])[0])

    def test_changes_only_skips_passes_and_requires_prior_actions(self):
        past = [EARLY, LATEST]
        self.assertFalse(compare({"13-share": OPEN}, past, mode="changes-only")[0])
        self.assertTrue(compare({}, past, mode="changes-only")[0])
        self.assertFalse(compare({}, [LATEST], mode="changes-only")[0])
        with self.assertRaises(ValueError):
            compare({}, [], mode="changes-only")


class Markdown(unittest.TestCase):
    header = "| ID | Priority | Status | Change | Detail |\n|---|---|---|---|---|\n"

    def parse(self, body):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "review.md"
            path.write_text(body, encoding="utf-8")
            return read_register(path)

    def table(self, finding, key="13-share"):
        return self.header + "| " + " | ".join([key, *finding]) + " |\n"

    def test_separate_components_with_examples_and_prose(self):
        body = ("~~~\n" + self.table(OPEN) + "~~~\n" + self.table(CLOSED)
                + "\nNotes\n" + self.table(HOLD, "10-web"))
        self.assertEqual(self.parse(body), {"13-share": CLOSED, "10-web": HOLD})

    def test_invalid_or_ambiguous_tables_do_not_silently_pass(self):
        for body in ["legacy prose", self.table(OPEN) + self.table(CLOSED),
                     self.table(OPEN._replace(details="")), self.table(OPEN, "31-data"),
                     self.table(CLOSED._replace(status="Needs clarification")),
                     self.table(CLOSED._replace(change="No longer applicable")),
                     self.table(CLOSED._replace(change="Not rechecked"))]:
            with self.subTest(body=body), self.assertRaises(ValueError):
                self.parse(body)

    def test_removed_trigger_is_distinct_from_verified_fix(self):
        row = HOLD._replace(status="Not applicable", change="No longer applicable")
        self.assertFalse(compare({}, [self.parse(self.table(row))])[0])

    def test_malformed_second_table_cannot_be_silently_ignored(self):
        first = self.table(OPEN)
        second = self.table(HOLD, "10-form")
        for malformed in [second.replace("Status", "State"),
                          second.replace("Change", "Changes"),
                          second.replace("| ID", "ID"),
                          second.replace("| 10-form", "10-form"),
                          second.replace(self.header, ""),
                          second.replace(self.header, "| Unexpected | shape |\n"),
                          second.replace("|---|---|---|---|---|\n", ""),
                          self.header, self.header.splitlines()[0]]:
            with self.subTest(table=malformed), self.assertRaises(ValueError):
                self.parse(first + "\n" + malformed)

    def test_examples_inside_a_longer_fence_are_not_findings(self):
        doc = "````text\n```\n" + self.table(OPEN) + "```\n````\n" + self.table(CLOSED)
        self.assertEqual(self.parse(doc), {"13-share": CLOSED})
        with self.assertRaises(ValueError):
            self.parse(self.table(CLOSED) + "\n~~~\n" + self.table(OPEN))

    def test_valid_evidence_table_is_ignored(self):
        doc = "| Scope | Prior | Status | Comment |\n|---|---|---|---|\n| Op | 1 | 2 | 3 |\n"
        self.assertEqual(self.parse(doc + "\n" + self.table(OPEN)), {"13-share": OPEN})

    def run_checker(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPTS / "check_review.py"), *args],
                              capture_output=True, text=True)

    def test_cli_changes_only_marker_cannot_bypass_real_actions(self):
        with tempfile.TemporaryDirectory() as directory:
            baseline = Path(directory) / "beta 1.md"
            current = Path(directory) / "beta 2.md"
            baseline.write_text(self.table(CLOSED), encoding="utf-8")
            current.write_text("No material changes.\n", encoding="utf-8")
            args = [current, "--mode", "changes-only", "--baseline", baseline]
            self.assertEqual(self.run_checker(*args).returncode, 0)
            self.assertEqual(self.run_checker(current).returncode, 2)
            baseline.write_text(self.table(OPEN), encoding="utf-8")
            self.assertEqual(self.run_checker(*args).returncode, 1)
            current.write_text("No material changes.\n" + self.table(HOLD), encoding="utf-8")
            self.assertEqual(self.run_checker(*args).returncode, 2)

    def test_cli_modes_validate_scope_and_baseline(self):
        with tempfile.TemporaryDirectory() as directory:
            file = Path(directory) / "report.md"
            new = OPEN._replace(change="New")
            file.write_text(self.table(new) + "\n" + self.table(new, "10-form"), encoding="utf-8")
            self.assertEqual(self.run_checker(file).returncode, 0)
            self.assertEqual(self.run_checker(file, "--mode", "focused", "--scope", "13",
                                              "--scope", "10-form").returncode, 0)
            self.assertEqual(self.run_checker(file, "--mode", "focused", "--scope", "10").returncode, 1)
            for args in [["--mode", "focused"], ["--mode", "focused", "--scope", "31"],
                         ["--mode", "focused", "--scope", "13-"],
                         ["--mode", "changes-only"], ["--scope", "13"]]:
                with self.subTest(args=args):
                    self.assertEqual(self.run_checker(file, *args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
