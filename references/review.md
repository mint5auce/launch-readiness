# Evidence and reporting procedure

## Reconcile the scope before drawing conclusions

1. Record the release, channel, target regions, observation date and baseline paths.
   Identify the last comparable build, separately for each component.
   Capture local changes relevant to this review without disclosing personal or configuration data.
2. Read the entire relevant history, including recommendations embedded in tables, test notes and appendices.
   Make a working list of the union of earlier actions and safeguards with their report dates and locations.
   Treat prior assessments as leads to verify.
   A summary that omitted a concern does not cancel it.
3. Match by control, component, channel and pass condition.
   Reuse the oldest stable ID.
   Give legacy prose findings IDs and cite the old section or lines.
   When a heading combines distinct actions, map it to the individual IDs.
   For full and changes-only reviews include every earlier open action, using Not rechecked when evidence is unavailable.
   For a changes-only report list each pending ID once with a compact remedy, reason and retest.
   Include new issues, resolutions and affected safeguards even when a code diff is empty.
   For a deliberately focused review, reconcile the requested subset and say what was excluded.
4. Check changed behaviour and look for new issues independently.
   Distinguish new evidence, an old observation newly reported, and an actual deterioration.
   A dirty tree with the same commit can contain different code.

## Verify each material claim

Record the source of each observation using plain labels or a defined key.

| Evidence | Include |
| --- | --- |
| Source | Revision, relevant local changes and file with lines or symbol |
| Package | Build or archive identity, observed contents and limits of any match |
| Automated test | Dated command or named suite and filter, environment, fixture, result and omissions |
| Runtime | Version, device, interaction and observed result |
| Live | Date, public destination, final product identity and behaviour |
| Supplied | Document, owner statement, earlier review or test record, date and unresolved assumptions |

Keep regulatory and contractual sources alongside the decisions they support.
State what is a recommendation, platform term or legal question.
A reference to a test plan describes intended coverage only.

Compare previous tests with those available today.
Prioritise relevant, low-cost local tests with synthetic inputs, including refusal, failure and recovery where material.
Read scripts and setup hooks before running them.
Use isolated copies or scratch directories if a test writes state.
Avoid network services, personal data, key stores, live hardware and changes to the checkout.
Skip unsafe or impractical cases and state the precise constraint.
Record the minimum safe retest, expected result and affected decision.
Distinguish a repeated named test from a comparable substitute when historical names are missing.
Mark stale results with a reason such as a changed build, target or configuration.
Keep a failure separate from an inability to run the test.
Do not promote local results to proof of a live configuration.

## Write the two layers

**Decision.** State what may proceed for whom, which channels should wait, and the few actions or evidence needed to change that decision.
Summarise material changes against each requested baseline.
Separate optional features from whole-release blockers and preserve genuine safeguards.

**Evidence appendix.** Include versions, sources, test history, exclusions and a finding register.
For a full review account for each checklist topic with an observation, specific uncertainty or supported reason for exclusion.
The checklist numbers alone do not establish coverage.
Group related rows by component and use short source keys linked to the detailed evidence if useful.
Place explanations in nearby prose to keep the table readable.
Give each action a concrete remedy and observable pass condition, including the scope of any exclusion.
Retain named leads, exact privacy defaults, affected copies and precise alternatives.
Preserve independent checks when suggesting a new remedy.
For example, preventing duplicate records still leaves the need to verify deletion of existing copies.
Avoid reproducing private records or secret values.

For saved private Markdown reports, use one or more tables with these first four columns and any additional evidence columns.
Use plain cell values and a stable lowercase ID beginning with the two-digit primary check, a hyphen and a letter.
Use only letters, digits and single hyphens in the remaining ID.
Keep a leading pipe on each table line and avoid literal pipes inside cells.

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 10-web | Release | Verified | Resolved and verified | Live check W2 reached the correct signed-out notice after redirects |
| 10-mobile | Release | Needs clarification | Not rechecked | No current build available. Open the notice from first launch and confirm the same product and version |

Priority is Release, Conditional or Routine.
For Conditional, name the activity that triggers the check.
Explain changes in priority, remedy or release impact in the evidence column or nearby text.
For a first review use New for first observations.
Keep the current status independent of change since the previous review.
Use Still open only for what you actually rechecked, such as an unchanged export setting.
If earlier evidence called for a live rehearsal and this run could only read a test plan, use Not rechecked for that rehearsal.
When evidence changes during a run, pin each observation to its snapshot and repeat the affected check where practical.

| Change | Required basis |
| --- | --- |
| Still open | Rechecked and the issue or missing proof persists |
| Resolved and verified | The original pass condition was met for the named scope, supported by fresh evidence and Verified status |
| Partially resolved | Identify exactly which part passed and what remains |
| No longer applicable | Current evidence removes the trigger for this scope, with Not applicable status |
| Not rechecked | Preserve the previous observation and remedy, state why and what would settle it, use Needs clarification for current uncertainty |
| Superseded | Give the replacement ID or IDs in the row and explain why the earlier action changed |
| New | First recorded observation, with any known history made clear |
| Unchanged | A previously verified safeguard or unchanged exclusion was rechecked |
| Regression | Identify the previously passing control and current counterexample on comparable scopes |

## Final checks

Compare the old and new actions in both directions.
Trace every earlier open item to a disposition, every claimed closure to evidence and every serious recommendation to the decision or its stated conditions.
Check conflicting statuses, unsupported assertions, weakened remedies and stops that do not match the affected channel.
Keep closed history in earlier reports without indefinitely repeating it unless the issue returns or the comparison requires it.

For saved Markdown, run the bundled checker from the skill directory when Python 3.9 or later is available.
Run the following commands with actual paths appropriate to the review.
Pass earlier private registers oldest first, including intervening shorter reviews.
Read every warning and resolve errors before delivering the report.
Choose the command matching the scope.

```sh
python3 -B scripts/check_review.py current.md --baseline earlier.md --baseline latest.md
python3 -B scripts/check_review.py focused.md --mode focused --scope 10 --scope 13-export --baseline earlier.md
python3 -B scripts/check_review.py delta.md --mode changes-only --baseline earlier.md --baseline latest.md
```

Omit baseline arguments for a first full or focused review.
Focused scope values are two-digit primary check numbers or exact finding IDs, repeated as necessary.
Include at least one row for every requested topic and a matching row for each exact ID, even on a first review.
Mark a reviewed exclusion with an evidence-based row.
A changes-only report requires a baseline.
Only if no material changes or pending actions remain, use the standalone line `No material changes.` instead of a table and explain what was compared.
Record the current evidence and constraints even in that case.
A skipped check cannot reset the most recent comparable pass.
An invalid intermediate transition must be reconciled against the original evidence without rewriting the earlier report.
If history is invalid or no script can run, explicitly document that limitation and compare by hand.
For older prose, manually map its findings in the appendix.
A temporary register of outstanding IDs from that mapping can also serve as a baseline.
The checker detects structural gaps and inconsistent transitions.
Use its reminders to verify closures, priority changes and observations from prose baselines.
Exclude evaluation documents and fixture reports from project release history.
Read the evidence to judge the adequacy of the mapping, recommendations and tests.
Never count a structural pass as substantive verification.
