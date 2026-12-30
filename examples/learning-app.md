# Chalk Orchard - family arithmetic practice

[Fictional project evidence](../tests/projects/learning-app/RELEASE.md) · Example only

Private focused review for the operator | 30 December 2026 | First baseline | launch-readiness 0.1.0

## Decision

**Proceed with the independently supplied offline edition for ages 7 to 10 in the UK, Ireland and the US.**
The signed inventory and synthetic observations support an offline-only release with no remote way to enable voice.
Keep that package and its claims together.
There is no evidence that ordinary offline arithmetic needs a new age or parental check.

**Defer the voice pilot in all three markets.**
A child can send a name and recording outside the device despite the family notice.
The vendor also keeps audio and transcripts for model improvement.
Before testing with families, remove unnecessary sharing, establish the basis for each use, assess child risks and show that families can understand, refuse and stop collection and obtain deletion.
Prove these changes with synthetic data, including the vendor's response.

## Evidence appendix

Checks 01, 07-12, 14 and 30 cover release boundaries, audience, sharing, notices, permission and deletion.
This assessment excludes store approval, a general security audit, educational outcomes and unrelated release checks.
No launch date, distribution store, package version, revision, working tree status or earlier assessment was supplied.
Recheck the applicable rules at release if timing changes.

- **R** is `RELEASE.md` lines 1-17, including audience and markets, the operator's account of the signed inventory, family notice and vendor retention.
- **E** is `editions.json` lines 2-11, the supplied 18 December 2026 inventory and synthetic observations for the two candidate packages.
  These are supplied test results, without independently inspected binaries, signature, traffic, contracts or live settings.
- On 30 December a read-only Python 3.15 check compared both module lists, network flags and observation lists against R.
  It confirmed the editions differ as described, including the reported transmission in the pilot.
  SHA-256 prefixes were `d77761eca20921aa` for R and `c5cd7ec59c944c0c` for E.
  No runnable package or sandbox was available to repeat launch, refusal, retry, expiry or deletion.
  No child, vendor or app service was contacted.

### Audience and offline package

| ID | Priority | Status | Change | Evidence and release boundary |
| --- | --- | --- | --- | --- |
| 14-audience | Release | Verified | New | R1-8 explicitly targets families with children aged 7 to 10. Both editions are free, with no advertising or school involvement. The pilot needs a family route without relying on school authorisation. |
| 01-offline | Release | Verified | New | R10-12 and E2-6 identify a separate practice-only package without voice, networking, remote activation or online claims. Keep distribution tied to that inventory. |
| 07-offline | Release | Verified | New | E4-5 reports no identifiers or requests and progress resetting on exit. On the next build repeat a lesson, close and reopen, and verify local reset and no outbound requests. |
| 12-offline | Release | Not applicable | New | R11-12 and E2-6 identify no operator or vendor copy of practice to delete. This conclusion covers the supplied lesson flow only. |
| 30-offline | Conditional | Future consideration | New | Reassess before enabling networking, durable profiles, shared packaging or online claims. Repeat the package comparison and check the resulting data flow before distributing a changed edition. |

### Voice pilot

R13-17 and E7-11 trace a first name and spoken answer through the child's Continue action to a transcription vendor.
The reported 60-day retention for training covers recordings and transcripts.
Name retention, copies in logs, backups, exports, onward sharing, derived training data and actual expiry remain unknown.
No evidence indicates voiceprint identification.
The pilot rows apply only before enabling that edition.

| ID | Priority | Status | Change | Evidence and pass condition |
| --- | --- | --- | --- | --- |
| 07-minimise | Release | Action needed | New | R13 and E10 show a name sent without an evident scoring need. Remove it and demonstrate a correct response without an identifier or a name prompt. Check transmitted fields, logs and retry queues. |
| 08-basis | Release | Needs clarification | New | R3 and R13-17 give no basis for recording, transcription or subsequent training. Document necessity and a lawful basis for each retained purpose in both regimes. Test that declining secondary use leaves basic practice available. |
| 08-impact | Release | Needs clarification | New | R17 supplies no assessment. Complete a child-focused data protection impact assessment before processing, covering mistaken recording, disclosure, training, withdrawal and effective deletion. Resolve significant risks and address any residual high risk before opening the pilot. |
| 09-us-scope | Release | Needs clarification | New | R3-5 identifies the US but leaves business purpose and states unspecified. Confirm commercial status, target states and relevant local rules, including the New York check below, before accepting US voice users. |
| 10-notice | Release | Action needed | New | R15-16 contradict the transmission in E10. Replace the device-only claim in the pilot. Before recording, show a short child explanation and accessible family details on the operator, use, legal basis, recipients, locations, retention, choices, contact and complaints. Verify every entry point while signed out. |
| 11-training | Release | Action needed | New | R16 shows a secondary use beyond answering the question. Remove vendor training and enforce a short, justified deletion schedule. Check the agreement, effective settings, test receipts and expiry evidence against that restriction. |
| 11-vendor | Release | Needs clarification | New | R13-16 leaves responsibilities and locations open. Determine who decides each use, including any independent vendor purpose. Verify processor terms where applicable, security assurances, onward recipients, support access and a valid route for each restricted UK or EU transfer. |
| 14-family | Release | Action needed | New | R14-17 and E10 show only the child's action. Default voice off and keep offline practice usable. Require a deliberate adult choice with the applicable verification before collection. Show that refusal, failed checks and later withdrawal prevent capture, queued sends and retries. |
| 14-us-consent | Release | Needs clarification | New | R13-17 gives no evidence of a qualifying exception. If covered, demonstrate direct parental notice and verifiable consent before collection, with separate permission for any non-integral disclosure. Prove refusal blocks that use and the consent record is retrievable. |
| 12-rights | Release | Needs clarification | New | R17 supplies no contact or deletion process. Provide an accessible route for children and authorised parents to review data, stop future use and request erasure. Demonstrate proportionate verification, a timely answer and an explanation of any lawful exception. |
| 12-copies | Release | Needs clarification | New | R16-17 leaves deletion of retained copies unproved. Trace synthetic name, audio and transcript through local storage, logs, vendor, onward copies and training datasets. Test both requested deletion and scheduled expiry, including backups and restore. Record any effect on models already trained. |

### Rules and unresolved decisions

**UK.**
The UK operator's processing falls within the [UK GDPR](https://www.legislation.gov.uk/eur/2016/679/body/data.html), including Articles 3, 5-8, 12-13, 17, 28 and 35.
Assess whether the pilot is an information society service under the [ICO Children's Code](https://ico.org.uk/media/for-organisations/guide-to-data-protection/ico-codes-of-practice/age-appropriate-design-a-code-of-practice-for-online-services-2-1.pdf).
Free access alone does not settle the economic nature of the service.
The intended children make likely access clear.
For a covered service offered directly to children relying on consent, verify parental authorisation below age 13.

**Ireland.**
Targeting families in Ireland brings the free offer within [EU GDPR Article 3(2)(a)](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/).
For the corresponding Article 8 consent case, the age is 16 under [Irish Data Protection Act 2018, section 31](https://www.irishstatutebook.ie/eli/2018/act/7/enacted/en/pdf#page=32).
All intended children fall below both thresholds.
Other [lawful bases](https://www.edpb.europa.eu/sme/be-compliant/process-personal-data-lawfully_en) require their own justification.
A microphone prompt cannot establish parental authority.

In both regimes, Article 35 requires an [impact assessment](https://www.dataprotection.ie/en/organisations/know-your-obligations/data-protection-impact-assessments) for likely high risk.
Given the audience, external recordings and reuse, treat the pilot as meeting that threshold unless a reasoned assessment shows otherwise.
Verify [supplier roles](https://www.edpb.europa.eu/sme/learn-the-basics/data-controller-or-data-processor_en) and [transfers](https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en) by purpose and destination.
For a straightforward valid erasure request, test a response without undue delay and within one month under [UK guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/right-to-erasure/) and EU GDPR Articles 12 and 17.

**US.**
The pilot targets children under 13 directly.
Confirm whether the UK operator runs it for commercial purposes involving US commerce under the [FTC's COPPA guidance](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions).
Free access and no ads do not settle that question.
The [amended COPPA Rule](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-C/part-312) reached its [general compliance date](https://www.govinfo.gov/content/pkg/FR-2025-04-22/html/2025-05904.htm) on 22 April 2026.
Audio containing a child's voice is covered personal information.
Section 312.5(c)(9) cannot support the reported retention and training because it requires narrow use for a specific request, no disclosure and immediate deletion after responding.
Distinguish integral transcription from unrelated training.
If covered, verify the public privacy and retention policy, written supplier assurances, parental access and deletion under sections 312.4-10 alongside the consent checks.
[New York guidance](https://ag.ny.gov/child-data-protection-act-guidance) applies the COPPA processing standard for covered children under 13 from 20 June 2025.
This is a targeted state check, with nationwide coverage still to establish.

Sources checked on 30 December 2026 included official extracts where full pages were inaccessible.
The no-training default and adult choice across all pilot markets are release recommendations.
No blanket collection of birth dates is warranted by this evidence.
