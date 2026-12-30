# Tidal Sketches - release 1

[Fictional project evidence](../tests/projects/personal-site/RELEASE.md) · Example only

Full private launch review for the author | 30 December 2026 | First baseline | launch-readiness 0.1.0

## Decision

**Proceed with the single-page notebook for UK, EU and US readers** on the documented host settings.
The UK hobbyist publishes original prose with no commercial offer.
The host uses addresses briefly to deliver the page.
No visitor records reach the author.
Reassess if the host adds logs, cookies or injected content.

## Evidence appendix

No launch date, repository revision, working tree status or prior review was supplied.
Source references are relative to this release.
Official guidance checked on 30 December 2026.

### File and publication

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 01-page | Release | Verified | New | 01-05. `RELEASE.md:3-8` identifies the publisher, approval, descriptive title and original writing. Only `index.html:1-11` ships. No imported assets or product claims. No independent name clearance. |
| 06-reading | Release | Verified | New | A language, page title, main landmark, heading and two paragraphs support reading. Supplied browser evidence covers keyboard and zoom only. |

### Delivery and privacy

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 07-delivery | Release | Verified | New | 07, 13, 15-16. One request, transient address handling, no retained log, script, tracker, cookie, external embed or author export (`RELEASE.md:10-13`). No optional device access to refuse under the [ICO test](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-pecr-rules/). |
| 08-host | Routine | Needs clarification | New | 08, 10-12, 29. The UK author’s host terms and processing locations are unspecified. Check who decides how addresses are used and where. If the author controls identifiable processing, document the basis, applicable host and transfer terms, accessible notice and routes for requests, complaints and incidents. Verify these against actual delivery. |
| 09-markets | Release | Not applicable | New | No evidence of EU establishment, targeted offers or monitoring by the author. [International access alone](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_3_2018_territorial_scope_after_public_consultation_en_1.pdf#page=18) does not establish targeting. No US commercial service under [CalOPPA](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=BPC&sectionNum=22575.) or [for-profit business](https://oag.ca.gov/privacy/ccpa). |

[IP addresses can be personal data](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/how-do-the-pecr-rules-relate-to-the-uk-gdpr/).
The [ICO role test](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/controllers-and-processors/controllers-and-processors/how-do-you-determine-whether-you-are-a-controller-or-processor/) determines whose [notice](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/the-right-to-be-informed/what-privacy-information-should-we-provide/) to check.
The author holds no visitor records for a deletion test.

### Other activities and release

| ID | Priority | Status | Change | Evidence and next step |
| --- | --- | --- | --- | --- |
| 14-audience | Release | Not applicable | New | 14, 17-19. No child-directed service, profiling, data sales, ads, email collection or AI. Children could still read the page. |
| 20-offer | Release | Not applicable | New | 20-25. No exchange for money or personal details, contract, checkout, refund, withdrawal or renewal. |
| 26-channel | Release | Not applicable | New | 26-28. Static publication only. No store, beta, user uploads, interaction or connected product. |
| 30-publication | Conditional | Future consideration | New | Once a domain exists, check signed-out HTTPS delivery, matching HTML, document-only requests, no cookies and unchanged log settings. Investigate any divergence before relying on this review. |

### Test history

**Supplied** - The 18 December 2026 hosting record covers these bytes.
A supplied browser check found only the document request, normal keyboard navigation and readable text at 200% zoom (`RELEASE.md:10-14`).

**Local, 30 December** - Python 3.15.2 `HTMLParser` passed a strict element and attribute comparison for `index.html` (SHA-256 prefix `062b266d1146`).
This checks source only.
No fresh browser or screen reader test was run.
No live domain exists.
