"""Check a Markdown finding register and reconcile earlier registers, oldest first."""

import argparse
import re
import sys
from pathlib import Path
from typing import NamedTuple

PRIORITIES = {"Release", "Conditional", "Routine"}
OPEN = {"Action needed", "Needs clarification"}
VERIFIED = {"Verified"}
STATUSES = OPEN | VERIFIED | {"Not applicable", "Future consideration"}
ALLOWED = {
    "Still open": OPEN,
    "Resolved and verified": VERIFIED,
    "Partially resolved": OPEN,
    "No longer applicable": {"Not applicable"},
    "Not rechecked": {"Needs clarification"},
    "Superseded": STATUSES,
    "New": STATUSES,
    "Unchanged": VERIFIED | {"Not applicable", "Future consideration"},
    "Regression": {"Action needed"},
}
CHECK = re.compile(r"(?:0[1-9]|[12][0-9]|30)")
ID = re.compile(rf"{CHECK.pattern}-[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
REFERENCE = re.compile(rf"(?<![\w-]){ID.pattern}(?![\w-])")
HEADINGS = ["ID", "Priority", "Status", "Change"]
MODES = ("full", "focused", "changes-only")
NO_CHANGES = "No material changes."


class Finding(NamedTuple):
    priority: str
    status: str
    change: str
    details: str

    @property
    def pending(self):
        return self.status in OPEN and self.change != "Superseded"


def read_register(path, *, allow_empty=False):
    """Read the documented Markdown subset without losing malformed later tables."""
    rows = {}
    header = None
    fence = None
    empty_marker = False
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    lines.append("")  # Close the final table even without a trailing newline.
    for number, line in enumerate(lines, 1):
        line = line.strip()
        where = f"{path}:{number}"
        if fence:
            if line.startswith(fence) and not line.strip(fence[0]):
                fence = None
            continue
        cells = [cell.strip() for cell in line.removeprefix("|").removesuffix("|").split("|")]
        headings = cells[:4] == HEADINGS
        if header and (headings or not line.startswith("|")):
            if number <= header + 2:
                raise ValueError(f"{path}:{header} register missing separator or data rows")
            header = None
        opening = re.match(r"`{3,}|~{3,}", line)
        if opening:
            fence = opening.group()
            continue
        if line == NO_CHANGES:
            empty_marker = True
        if "|" not in line:
            continue
        if headings:
            if not line.startswith("|") or len(cells) < 5 or not all(cells):
                raise ValueError(f"{where} expected leading pipe and evidence after Change")
            header, width = number, len(cells)
            continue
        if header is None:
            # Ignore ordinary comparison tables. Catch near-miss headers and orphan rows.
            looks_like_header = len(set(HEADINGS).intersection(cells)) >= 3
            looks_like_row = (
                len(cells) >= 4 and ID.fullmatch(cells[0])
                and (cells[1] in PRIORITIES or cells[2] in STATUSES or cells[3] in ALLOWED)
            )
            if looks_like_header or looks_like_row:
                raise ValueError(f"{where} expected | ID | Priority | Status | Change | ... |")
            continue
        if len(cells) != width or not all(cells):
            raise ValueError(f"{where} incomplete row or unexpected column count")
        if number == header + 1:
            if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                raise ValueError(f"{where} expected a Markdown separator row")
            continue
        key, priority, status, change, *details = cells
        if not ID.fullmatch(key) or key in rows:
            raise ValueError(f"{where} duplicate or invalid ID {key}")
        if priority not in PRIORITIES or status not in ALLOWED.get(change, set()):
            raise ValueError(f"{where} {key} invalid priority, status or change")
        rows[key] = Finding(priority, status, change, " ".join(details))
    if fence:
        raise ValueError(f"{path} unclosed code fence may hide register rows")
    if empty_marker and rows:
        raise ValueError(f"{path} {NO_CHANGES!r} conflicts with a finding register")
    if not rows and not (allow_empty and empty_marker):
        raise ValueError(f"{path} no register found. Map prose findings manually first.")
    return rows


def transition_error(key, row, register, old, checked):
    """Validate a single observation against previous comparable evidence."""
    if row.change == "Superseded":
        targets = set(REFERENCE.findall(row.details)) - {key}
        if not targets or not targets.issubset(register):
            return "identify the replacement in this register"
        if any(register[t].change == "Superseded" for t in targets):
            return "point directly to current replacements"
    if old is None:
        # Older reviews may only exist in prose. Ask the reviewer to verify those.
        return None
    if row.change == "New":
        return "earlier observation incorrectly labelled new"
    if row.change == "Regression" and (not checked or checked.status != "Verified"):
        return "regression needs a comparable previous pass"
    if row.change == "Unchanged" and (not checked or checked.status != row.status):
        return "cannot change the last assessed status using Unchanged"
    if (checked and checked.status == "Verified"
            and row.change == "Still open" and row.status == "Action needed"):
        return "a failure after a pass should be a Regression or a separate finding"
    return None


def compare(current, baselines, *, mode="full", scope=()):
    """Replay sparse history and require an explicit decision for each in-scope action."""
    if mode not in MODES:
        raise ValueError(f"unknown mode {mode}")
    if (mode == "focused") != bool(scope):
        raise ValueError("provide one or more --scope values only in focused mode")
    for value in scope:
        if not CHECK.fullmatch(value) and not ID.fullmatch(value):
            raise ValueError(f"expected a two-digit check number or exact ID for --scope, got {value!r}")
    if mode == "changes-only" and not any(baselines):
        raise ValueError("changes-only requires a prior register via --baseline")

    def included(key):
        return not scope or key in scope or key[:2] in scope

    history, checked = {}, {}
    errors, reminders, manual = [], [], []
    # An intervening focused or skipped review cannot erase the last assessed
    # state. Validate every recorded transition before accepting it as history.
    for index, previous in enumerate(baselines, 1):
        for key, row in previous.items():
            error = transition_error(key, row, previous, history.get(key), checked.get(key))
            if error:
                errors.append(f"baseline {index}: {key} {error}")
                continue
            history[key] = row
            if row.change != "Not rechecked":
                checked[key] = row

    for key, old in history.items():
        if included(key) and old.pending and key not in current:
            errors.append(f"{key} missing previous action")
    if mode == "focused":
        covered = set(current) | {key[:2] for key in current}
        for value in sorted(set(scope) - covered):
            errors.append(f"{value} missing requested focus")
    for key, row in current.items():
        if not included(key):
            errors.append(f"{key} outside requested focus")
            continue
        old = history.get(key)
        error = transition_error(key, row, current, old, checked.get(key))
        if error:
            errors.append(f"{key} {error}")
            continue
        if not old:
            if row.change != "New":
                manual.append(key)
            continue
        if old.priority != row.priority:
            reminders.append(f"{key} check reason for {old.priority} -> {row.priority}")
        if row.change in {"Resolved and verified", "No longer applicable", "Superseded"}:
            reminders.append(f"{key} confirm scope and evidence for {row.change}")
    if manual:
        example = ", ".join(manual[:4]) + (", ..." if len(manual) > 4 else "")
        reminders.append(f"Manually verify {len(manual)} earlier observations outside "
                         f"these registers ({example})")
    return errors, reminders


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", type=Path)
    parser.add_argument("--baseline", type=Path, action="append", default=[],
                        help="earlier register, repeat in chronological order")
    parser.add_argument("--mode", choices=MODES, default="full",
                        help="changes-only requires a baseline and all pending actions")
    parser.add_argument("--scope", action="append", default=[], metavar="CHECK_OR_ID",
                        help="focused mode only, repeat for multiple checks or IDs (10 or 13-web)")
    args = parser.parse_args()
    try:
        baselines = [read_register(path, allow_empty=i > 0)
                     for i, path in enumerate(args.baseline)]
        current = read_register(args.current, allow_empty=args.mode == "changes-only")
        errors, reminders = compare(current, baselines, mode=args.mode, scope=args.scope)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    for note in reminders:
        print("Review:", note)
    for error in errors:
        print("Error:", error, file=sys.stderr)
    print(f"{args.mode}: {len(current)} findings, {len(baselines)} earlier registers, "
          f"{len(errors)} structural errors. Check substantive evidence separately.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
