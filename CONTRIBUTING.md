# Contributing to Launch Readiness

Start with a decision the skill got wrong or could not explain.
Use a small fictional example containing only the evidence a reviewer would actually see.
Never include private project reports, credentials, customer records, invitation links or employer material.

## Propose a check

- Identify the affected product, distribution channel, jurisdiction, trigger and relevant date.
- Distinguish a legal obligation, platform term, licence condition and recommended practice.
  Provide primary evidence including the specific section, exceptions and commencement or transition dates.
- Describe a passing case, a case needing action and any legitimate reason to leave the topic out.
  Explain how someone could verify the result locally.
- Prefer extending an existing [topic](references/checks.md).
  Keep the existing numbers and previously issued finding IDs stable.
  Document any format or continuity changes and include migration tests.

Use the [maintenance procedure](references/sources.md) for changed references.
Review the destination and its relevance manually before changing the inventory digest.
Report a broken link with its topic and an official replacement when available.
HTTP success alone cannot establish applicability.

## Validate from a source copy

Use a fresh virtual environment with Python 3.9 or newer.
The development validator uses PyYAML.
The installed review checkers need only the standard library.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -B -m unittest discover -s tests -v
python -B scripts/validate.py
python -B scripts/check_sources.py
```

The GitHub workflow runs these checks on Python 3.9 and 3.14.
It never runs a model, checks external links, submits product data or publishes a release.
For maintenance, use `python -B scripts/check_sources.py --online` only when access to the approved public addresses is appropriate.
A normal offline run lists advisory items without failing on link availability.
Use `--strict` to require review of all reminders.

For behavioural changes, run the [independent exercises](tests/evaluate.md).
Give the reviewing agent only the skill and case inputs.
Compare its output with the expected decisions afterwards.
Explain changes to a decision in the contribution, especially if an earlier action is dropped, scoped down or resolved.
Check the example commands in [the README](README.md) and confirm the examples contain only invented data.
Avoid turning case-specific choices into universal rules.

## Preparing a version

Set `metadata.version` in `SKILL.md` and update the version shown in the README.
Use a leading `v` for the public version label.
Keep old reports tied to the version that produced them.
Review unreadable or stale references and document any remaining constraints.
Run the checks in a clean source copy.
Use `python -B scripts/validate.py --package` to build a versioned ZIP under `dist/` and print its SHA-256 digest.
It includes only the skill instructions, interface, licence, references and review checkers.
The command refuses to overwrite an existing archive.
Inspect the distribution and try loading it in a fresh project.
Tagging, publishing and any external announcements are separate maintainer decisions.
