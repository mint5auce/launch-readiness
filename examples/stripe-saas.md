# Loom Ledger - paid web subscriptions

[Fictional project evidence](../tests/projects/stripe-saas/RELEASE.md) · Example only

Private focused review for the operator | 30 December 2026 | First baseline | launch-readiness 0.1.0

## Decision

**Defer consumer sign-ups in the UK, France and California.**
A person starting the trial on 15 January 2027 could face £144 on 22 January despite an offer implying £12 on 29 January.
The only evidenced way out involves email support, and a payment receipt leaves the customer without the agreed subscription terms.
These are findings about the proposal, with no evidence that anyone was billed.

First make the billing settings honour the advertised 14 days and monthly price, or approve a different offer and replace every inconsistent statement before anyone agrees.
Reopen each market only after an isolated rehearsal shows matching terms, informed agreement, confirmation, notices, easy exit and correct refunds, including the local checks below.
A working cancellation button alone would leave UK cooling-off and French withdrawal rights untested.

## Evidence appendix

Checks 20 to 25 cover the offer, contracting, renewals, cancellation, withdrawal and refunds for a direct consumer web sale.
Tax-inclusive prices are supplied facts, with tax registration, remittance, other markets and the rest of the product outside scope.
The analysis assumes an ordinary ongoing software service without a regulated financial or other excluded activity.
Confirm that classification before relying on a sector exception or treating a component as a separate download.

### Supplied evidence and checks

- **R** is `RELEASE.md` lines 1-15, including the complete pre-checkout offer, intended launch, undated user observations and absence of a reminder schedule in the evidence.
- **C** is `checkout.json` lines 2-8, the 18 December 2026 proposed settings.
  The operator supplied no previous review, version, revision, working tree status, deployed checkout or executable test system.
- On 30 December a read-only Python 3.15 check parsed the offer and JSON, compared dates, amounts, intervals and exit settings, and found both the pricing and trial mismatches.
  File SHA-256 prefixes were `fdc8b5c884127309` for R and `182c456d281a7b62` for C.
  At one unit, 14,400 pence is £144 under [Stripe's minor-unit convention](https://docs.stripe.com/currencies).
  The dates above illustrate elapsed trial days from a launch-day start at the same clock time.
  Equal spend over twelve months would still leave a different first charge and commitment.
- The supplied tester found no other exit or withdrawal control and received only a generic receipt.
  No user journey, notice delivery, payment or refund was run here.
  Repeat with synthetic accounts, a test clock and captured messages in an isolated copy of the final setup, including refusal, cancellation just before charging and a failed refund followed by a retry.

### Shared checkout and support

| ID | Priority | Status | Change | Evidence and pass condition |
| --- | --- | --- | --- | --- |
| 20-seller | Release | Verified | New | R3-5 identifies the UK operator as seller and Stripe as processor. Keep the seller visible on the offer, agreement and return instructions. |
| 20-refunds | Release | Needs clarification | New | R9-11 and C6-8 show no refund process. Name a seller contact and show a test refund reaching the original method once, even after retry, with an accurate customer record. |
| 21-offer | Release | Action needed | New | R13-15 and C2-5 conflict. Match the trial, tax-inclusive total, billing interval, first charge date, minimum term, automatic renewal and exit deadline across marketing, checkout, confirmation and first two simulated debits. |
| 21-order | Release | Needs clarification | New | R9-15 omits the final order screen. Show the seller, key terms, local rights and payment obligation prominently before commitment. Preserve the accepted version and prove refusal creates no subscription. |
| 21-confirmation | Release | Action needed | New | R10 and C8 evidence only a receipt. Deliver terms the user can keep before service begins, including renewal, cancellation policy, trial exit, contact and applicable withdrawal information and form. Verify what arrives at sign-up. |
| 21-exit | Release | Action needed | New | R10, R15 and C6-7 show a disabled portal option and email support only. Provide a conspicuous online exit from sign-up onwards, retaining support as a fallback. Verify trial exit prevents payment and later exit stops the next debit while preserving paid access to the agreed end date. |
| 22-faults | Release | Needs clarification | New | R10 and C8 leave faulty-service claims untested. Rehearse a complaint after cooling-off and show the seller applies available performance, correction or price remedies independently of ordinary cancellation. |

The shared tests implement the market rules below and the [UK pricing guidance](https://www.gov.uk/government/publications/price-transparency-cma209/providing-clear-and-accurate-information-about-prices-summary).
Separate defect routes follow the [UK Consumer Rights Act for services](https://www.legislation.gov.uk/ukpga/2015/15/section/54), its [digital content provisions](https://www.legislation.gov.uk/ukpga/2015/15/section/42) where relevant, and [French guidance on digital guarantees](https://www.economie.gouv.fr/files/files/directions_services/dgccrf/Faq/FAQ-garanties.pdf).

### UK

[The 2026 Regulations](https://www.legislation.gov.uk/uksi/2026/1275/pdfs/uksi_20261275_en.pdf) and [government guidance, sections 1-7](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf) put new covered contracts from 1 January 2027 under the subscription regime.
The planned 15 January cohort falls within it.
Earlier agreements stay under the earlier rules and a later renewal alone should not be treated as a new agreement.

| ID | Priority | Status | Change | Evidence and pass condition |
| --- | --- | --- | --- | --- |
| 24-reminders | Release | Needs clarification | New | R11 gives no schedule. State reasonable notice windows up front. Verify durable reminders before paid conversion and the relevant later payments, including an additional earlier reminder when renewing into a year or more. For monthly billing check the last relevant payment in each statutory six-month period. |
| 24-cooling | Release | Needs clarification | New | R10 and C4-8 do not evidence statutory cancellation. Test the initial 14 days after contracting and fresh 14-day rights after trial conversion and qualifying annual renewals. Send a separate durable cooling-off notice on the relevant renewal day or as soon as reasonably practicable. Test extensions for missing information. |
| 24-end | Release | Needs clarification | New | R10 and C6-8 lack end notices. Show clear online instructions and a durable end-date notice within 24 hours of online exit or within three working days for other routes. Test both renewal stop and statutory cancellation. |
| 22-uk-refund | Release | Needs clarification | New | C5-8 gives no evidence of early-start consent or refund calculation. For cooling-off, test full refunds where deduction conditions fail and only supported proportional deductions for services actually supplied. Verify the initial disclosures and express start consent, or required renewal notice, as relevant. Refund promptly within 14 days of cancellation and test missed-notice breach remedies separately. |

### France

Apply the [French distance-sale provisions](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069565/LEGISCTA000032221319/2026-12-23), including L221-5, L221-13 to 14 and L221-18 to 28, and [EU distance-sale guidance](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm).
The [online withdrawal procedure under D221-5](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053303365/) applies to new covered online contracts from 19 June 2026.
French [online termination](https://www.economie.gouv.fr/dgccrf/actualites-dgccrf/resilier-ses-contrats-conclus-sur-internet-est-desormais-plus-facile) is a separate route.
The [CJEU decision in Sofatutor](https://curia.europa.eu/site/upload/docs/application/pdf/2023-10/cp230154en.pdf) makes clear disclosure of the paid price pivotal to relying on a single initial withdrawal period.

| ID | Priority | Status | Change | Evidence and pass condition |
| --- | --- | --- | --- | --- |
| 21-fr-price | Release | Action needed | New | R5, R14 and C3-4 show only sterling. Match the tax-inclusive euro total required by the [French price order](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006883501) to the charge and make the billing currency explicit. Confirm any proposed sterling arrangement locally. |
| 21-fr-exit | Release | Action needed | New | R10 and C6-7 lack a French termination function. Test easy identification, review and submission, followed by acknowledgement and durable confirmation of end date and effects. |
| 21-fr-renewal | Release | Needs clarification | New | C4 shows frequency alone. Establish whether the [fixed-term automatic renewal rule](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046194176/2026-07-02) applies. If so, test a dedicated letter or email highlighting the refusal deadline one to three months before that deadline and the late-notice exit and refund remedy. |
| 22-fr-withdrawal | Release | Needs clarification | New | R9-15 leaves rights unclear. Test 14 days from service contract formation, extensions if notice was omitted and renewed withdrawal at paid conversion where price disclosure was inadequate. Capture express early-start request and acknowledgement about full performance. Verify prompt reimbursement within 14 days of notice, deducting only lawful proportional service costs. |
| 23-fr-function | Release | Action needed | New | R10 and C6-7 evidence no withdrawal function. Show its location before order and keep it visible, direct and free throughout the applicable period. Confirm identity, contract and reply channel, require an explicit withdrawal confirmation, then promptly send a durable copy with declaration, submission date and time. Accept other unequivocal notices too. |

Starting ongoing service does not itself end withdrawal rights.
If a separate download is supplied, verify the applicable prior express consent, acknowledgement of loss and durable confirmation before relying on any content exception.

### California and US federal law

[ROSCA §8403](https://uscode.house.gov/us/usc/t15/chapter110.html) governs online recurring charges.
[California Business and Professions Code §17602](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=17602.) as amended covers this new contract after 1 July 2025.
The [state Attorney General's guidance](https://oag.ca.gov/node/608083) summarises the notice and cancellation rules.

| ID | Priority | Status | Change | Evidence and pass condition |
| --- | --- | --- | --- | --- |
| 25-consent | Release | Needs clarification | New | R9-15 and C2-5 leave the agreement unproved. Show all material terms before billing details and beside the choice. Obtain express informed, affirmative renewal consent before charging. Retrieve proof tied to the terms for three years or one year after termination, whichever is longer. |
| 25-exit | Release | Needs clarification | New | C6-7 does not establish immediate online termination. Test a direct prominent link or a ready-to-send cancellation email requiring no extra information, in the appropriate medium and without delay. Ordinary support email alone proves neither. |
| 25-reminders | Release | Needs clarification | New | R11 supplies no timing evidence. Rehearse annual reminders naming service, cost, frequency and exit for annual or continuous agreements. If the initial term is at least a year, test the separate 15-45 day advance renewal window. Neither proposed trial exceeds the 31-day trigger for the special trial notice. |

All cited material was checked on 30 December 2026, including official published extracts where full French pages were unavailable.
The tests are release recommendations and only the supplied documents were verified.
