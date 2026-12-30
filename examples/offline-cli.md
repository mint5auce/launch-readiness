# Line Tally 1.0 - free source archive

[Fictional project evidence](../tests/projects/offline-cli/RELEASE.md) · Example only

Full private launch review for the developer | 30 December 2026 | First baseline | launch-readiness 0.1.0

## Decision

**Proceed in the UK, EU and US.**
Ship the reviewed `tally.py` and complete `LICENSE` together.
The utility meets both specified counting examples and preserves file contents.
It ignores lines containing only whitespace.
The developer plans worldwide distribution.

## Evidence appendix

No launch date, revision, working tree status or earlier review supplied.
Official sources checked on 30 December 2026.

### Source and rights

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 01-archive | Release | Verified | New | 01-03. The sole UK developer reports ownership, approval and a descriptive name checked in intended channels (`RELEASE.md:1-8`). No independent trademark search. Users provide Python. No paid support. |
| 04-notices | Release | Verified | New | The [MIT terms](https://opensource.org/license/mit) require copyright and permission notices in copies or substantial portions. Both appear in `LICENSE:3-13`. Only standard library imports (`tally.py:2-3`). No bundled interpreter, assets or additional libraries. |
| 05-count | Release | Verified | New | The examples in `RELEASE.md:9-12` pass. `tally.py:10-11` strips whitespace before counting. |
| 06-help | Routine | Verified | New | Keyboard commands and plain text help worked. Consider saying “non-blank lines” in help and copy. Check that a spaces-only line followed by text is described and counted as one. |

### Local file handling

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 07-input | Release | Verified | New | 07, 13, 16. The user selects a path. Existing file permissions govern UTF-8 reads. A count goes to standard output. Errors can show paths locally. No copying, upload, tracking or deletion (`tally.py:6-15`). |
| 08-processing | Release | Not applicable | New | 08-12, 29. No file data or telemetry reaches the UK developer from any region. No supplier transfers or user records for access, deletion or incident tests. No commercial website in this release under [California’s separate notice test](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=22575.). |
| 14-features | Release | Not applicable | New | 14-15, 17-19. General-purpose local tool without an online child service, external SDKs, advertising, data sales, email programme or AI. |

### Distribution

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 20-pricing | Release | Not applicable | New | 20-25. No payment or exchange for personal data, checkout, refund, withdrawal, trial or renewal. |
| 26-source | Release | Not applicable | New | 26-28. No store, beta, user hosting or [UK connectable equipment](https://www.gov.uk/guidance/regulations-consumer-connectable-product-security). One non-commercial developer, no monetisation or organisational steward under [EU open-source guidance](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source). |
| 30-package | Conditional | Future consideration | New | Recheck both files and any additions after repackaging. Before commercial supply, review [EU reporting from 11 September 2026 and main duties from 11 December 2027](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act). |

### Test history

**Supplied, 18 December 2026** - `RELEASE.md:13` records a matching two-file archive.
No archive or live download was available for independent comparison.
Current SHA-256 prefixes are `586fca09c371` for the script and `694fea859c7f` for the licence.

**Local, 30 December 2026** - Ran a scratch copy with `python3 -I -B -S tally.py FILE` on Darwin 27.2.0, Python 3.15.2, using synthetic read-only files.
Counts were 0 for empty, 2 for blank then two lines, 1 for whitespace then text and 2 for Unicode with CRLF and no final newline.
Missing and invalid UTF-8 inputs exited 1 with tracebacks and no count.
A subsequent valid run returned 1.
File bytes, modification times and directory entries were unchanged.
Screen readers and other platforms were untested.
