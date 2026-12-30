# Cairn Counter - Android build 42

[Fictional project evidence](../tests/projects/android-analytics/RELEASE.md) · Example only

**Defer Google Play distribution to adults in the UK and Germany.**
Build 42 sends an installation ID before the consent prompt and again on relaunch after refusal.
Release once a signed candidate honours “No analytics until you opt in” and its Play disclosures cover actual collection, including optional analytics.
The Help link now passes.

Private changes-only review · 30 December 2026 · launch-readiness 0.1.0

## Release actions

| ID | Priority | Status | Change | Evidence and pass condition |
| --- | --- | --- | --- | --- |
| 15-startup | Release | Action needed | Regression | Build 40 passed, 41 skipped and 42 failed. Keep analytics off until explicit acceptance, including ID access, event queues and startup sends. Pass the signed capture below. |
| 26-play | Release | Action needed | Still open | Build 41 omitted build 40’s reconciliation request. The supplied “No data collected” answer contradicts the trace and 30-day provider retention. Match the Console preview to signed captures, provider terms and the notice. |
| 10-help | Release | Verified | Resolved and verified | Builds 40 and 41 linked the wrong product. The supplied signed build 42 test opened Cairn Counter’s 18 December notice from Help before sign-in (`RELEASE.md:11`). This verifies the destination only. |

## Evidence and retest

- **10 December 2026** - `build-40.md:3-10` records silence on clean launch, after refusal and on relaunch with the same release variant and capture procedure.
- **14 December 2026** - `build-41.md:3-9` reports no signed build or SDK capture and confirms the wrong Help link in source.
  The first failing build is unknown.
- **30 December 2026** - The release SDK sends `open` unconditionally and gates only screen events (`RELEASE.md:3-10`, `Startup.kt:2-5`).
  A local Python check of synthetic `trace.csv:2-5` found one outbound `open+install_id` before the dialog and one on relaunch after stored refusal.
  No screen payload appears in this trace.

**Repeat build 40’s capture on the signed candidate.**
Expect no analytics before choice, on dismissal, after refusal or withdrawal, including relaunch and reconnect.
Verify counting still works and only disclosed events begin after acceptance.
Check ID storage, easy withdrawal and provider expiry of test data.

No source revision, working-tree history, package, device or Console access was available.
I could not repeat device tests or verify live disclosures and provider settings.
Scope covers startup, telemetry and Help in the two named markets only.

## Rules checked on 30 December 2026

**Google Play.**
[Data safety guidance](https://support.google.com/googleplay/android-developer/answer/10787469) counts off-device SDK transfers even after opt-in.
Thirty-day storage rules out ephemeral processing.
Declare Device or other IDs and App interactions for Analytics if retained.
Mark optional only if everyone can decline and still use the app.
Processing solely on developer instructions may exempt sharing, while collection still counts.
Check all covered versions and align recipients, retention and deletion with [Play’s privacy policy requirements](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en).

**Device access.**
The trace shows transmission but leaves the ID’s storage and retrieval unverified.
For such access, [Germany’s TDDDG §25](https://www.gesetze-im-internet.de/ttdsg/__25.html) requires informed consent unless solely for transmission or strictly necessary for a requested service.
Neither appears to fit optional analytics.
The [UK PECR statistical exception](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/) is unproven given the retained identifiers, unclear aggregation and ineffective refusal.
Keep the promised opt-in in both markets.
