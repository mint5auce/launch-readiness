"""Read the public reference inventory, optionally checking the approved links."""

import argparse
import hashlib
import re
import sys
from datetime import date
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

DIRECTORY = Path(__file__).resolve().parents[1] / "references"
# Pin exact public destinations. A modified document cannot select a new request target.
APPROVED = "7026e9b2b40af3591353a75e76832ce680df206eeedcb5c2ce2a968f0a0ddada"
MAX_AGE = 90


def inventory(checks, register):
    """Validate link membership before allowing any network activity."""
    urls = set(re.findall(r"\]\(([^)]+)\)", checks)) - {"sources.md"}
    rows = {}
    for number, line in enumerate(register.splitlines(), 1):
        if not line.startswith("| ") or line.startswith(("| Source |", "| ---")):
            continue
        cells = [part.strip() for part in line.strip("|").split("|")]
        link = re.fullmatch(r"\[[^\]]+\]\((https://[^)]+)\)", cells[0])
        if not link or len(cells) != 5:
            raise ValueError(f"sources.md:{number} malformed source row")
        url = link[1]
        if url in rows:
            raise ValueError(f"sources.md:{number} duplicate URL")
        checked, status, reviewed, note = cells[1:]
        if not re.fullmatch(r"[1-5]\d\d|error|-", status):
            raise ValueError(f"sources.md:{number} invalid HTTP result")
        if reviewed not in {"", "-"} and not note:
            raise ValueError(f"sources.md:{number} missing review topic")
        rows[url] = (checked, status, reviewed, note)
    if not urls or urls != rows.keys():
        raise ValueError(f"checklist and source register differ ({len(urls - rows.keys())} "
                         f"new, {len(rows.keys() - urls)} removed links)")
    digest = hashlib.sha256("\n".join(sorted(urls)).encode()).hexdigest()
    if digest != APPROVED:
        raise ValueError(f"changed inventory, review destinations before approving {digest}")
    return rows


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def check_link(url):
    """Fetch only status headers, without proxy settings or redirect requests."""
    opener = build_opener(ProxyHandler({}), NoRedirect())
    try:
        with opener.open(Request(url), timeout=8) as response:
            return str(response.status)
    except HTTPError as error:
        error.close()
        return str(error.code)
    except (OSError, HTTPException):
        return "error"


def check_rows(rows, today, request=None):
    """Issue reminders independently for content and HTTP checks."""
    for url, (checked, status, reviewed, _) in rows.items():
        notes = []
        for kind, value in (("HTTP check", checked), ("content review", reviewed)):
            if value in {"", "-"}:
                notes.append(f"missing {kind} date")
                continue
            try:
                recorded = date.fromisoformat(value)
            except ValueError:
                raise ValueError(f"{url} invalid {kind} date, use YYYY-MM-DD") from None
            if value != recorded.isoformat():
                raise ValueError(f"{url} invalid {kind} date, use YYYY-MM-DD")
            age = (today - recorded).days
            if age < 0:
                raise ValueError(f"{url} future {kind} date")
            if age >= MAX_AGE:
                notes.append(f"{kind} {age} days old")
        if status != "200":
            notes.append(f"recorded HTTP {status}, check manually")
        if request:
            current = request(url)
            if current != status:
                notes.append(f"HTTP result changed from {status} to {current}")
            elif current != "200":
                notes.append(f"live result {current}")
        if notes:
            yield f"{url} - {', '.join(notes)}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today(),
                        help="reference date for an offline check (YYYY-MM-DD)")
    parser.add_argument("--online", action="store_true",
                        help="request each approved public URL once without redirects")
    parser.add_argument("--strict", action="store_true", help="fail on maintenance reminders")
    args = parser.parse_args()
    if args.online and args.as_of != date.today():
        parser.error("online checks use today's date")
    try:
        rows = inventory((DIRECTORY / "checks.md").read_text(encoding="utf-8"),
                         (DIRECTORY / "sources.md").read_text(encoding="utf-8"))
        # Validate all dates before starting the first request.
        advice = list(check_rows(rows, args.as_of))
        if args.online:
            advice = list(check_rows(rows, args.as_of, check_link))
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    for item in advice:
        print(item)
    mode = "online" if args.online else "offline"
    print(f"{len(rows)} links, {len(advice)} to review ({mode}, {args.as_of}). "
          "HTTP status alone cannot verify content.")
    return int(args.strict and bool(advice))


if __name__ == "__main__":
    sys.exit(main())
