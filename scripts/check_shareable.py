"""Offline preflight for a shareable Markdown summary. Never prints matching text."""

import argparse
import html
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

# These are indicators for review, not a complete classifier.
RULES = {
    "local path": r"(?i)(?:file:|(?<![\w/:])(?:[a-z]:[\\/]|\\\\|~/|\.\.?/|/)[^\s)]+)",
    "contact address": r"[\w.+-]+@[\w.-]+|(?i:mailto:|tel:)",
    "network address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b|\[[\da-fA-F:]*:[\da-fA-F:]+\]",
    "private hostname": r"(?i)\b(?:localhost|[\w.-]+\.(?:internal|local|corp|invalid|test))\b",
    "internal identifier": r"\b(?:[A-Z]{2,}-\d+|[a-fA-F0-9]{7,64}|(?:0[1-9]|[12][0-9]|30)-(?!(?:second|minute|hour|day|week|month|year)s?\b)[a-z][a-z0-9-]*)\b",
    "source location": r"(?i)\b[\w.-]+\.(?:swift|kt|py|rb|js|ts|tsx|yaml|plist|cpp|java)(?::\d+)?\b",
    "coordinates": r"(?<![\d.])-?\d{1,2}\.\d{3,}\s*,\s*-?\d{1,3}\.\d{3,}\b",
    "private register": r"\|\s*ID\s*\|\s*Priority\s*\|\s*Status\s*\|",
    "hidden or embedded content": r"<!--|!\[|<[/!?a-zA-Z]|[\u200b-\u200f\u202a-\u202e\u2066-\u2069]",
    "reference definition": r"^\s*\[[^]]+\]:",
    "non-public link": r"(?i)\]\(\s*(?!https://|#)|(?<![\w+.-])(?!https://)[a-z][\w+.-]*://",
}
URL = re.compile(r"https://[^\s<>()]*", re.I)


def normalise(text):
    return unicodedata.normalize("NFKC", unquote(html.unescape(text)))


def inspect(text, terms=()):
    """Return only line numbers and warning categories."""
    folded = [normalise(t.strip()).casefold() for t in terms if t.strip()]
    for number, line in enumerate(normalise(text).splitlines(), 1):
        for category, pattern in RULES.items():
            if re.search(pattern, line):
                yield number, category
        if any(t in line.casefold() for t in folded):
            yield number, "restricted phrase"
        for match in URL.finditer(line):
            try:
                url = urlsplit(match.group())
                if (not url.hostname or "." not in url.hostname or url.username is not None
                        or url.port is not None or url.query or url.fragment or "\\" in url.netloc):
                    yield number, "review link destination"
            except ValueError:
                yield number, "invalid link"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("summary", type=Path)
    cli.add_argument("--terms-file", type=Path, help="optional local restricted phrases, one per line")
    args = cli.parse_args()
    try:
        text = args.summary.read_text(encoding="utf-8-sig")
        terms = args.terms_file.read_text(encoding="utf-8-sig").splitlines() if args.terms_file else ()
    except (OSError, UnicodeError):
        print("Cannot read the summary or terms as UTF-8.", file=sys.stderr)
        return 2
    if not text.strip():
        print("Empty summary.", file=sys.stderr)
        return 2
    warnings = list(inspect(text, terms))
    for number, category in warnings:
        print(f"Line {number}: {category}", file=sys.stderr)
    print(f"{len(warnings)} warnings. Manually check the audience, facts, names, links and filename.")
    return int(bool(warnings))


if __name__ == "__main__":
    sys.exit(main())
