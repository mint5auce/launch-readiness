# Source maintenance

This is a maintenance record for the [30 review topics](checks.md).
Keep it outside project reports.
Dates use YYYY-MM-DD.

- **Request** records when the link checker last requested the exact URL.
  **HTTP** records its direct result.
  Automated reads can receive a challenge (202), refusal (403) or redirect while the publication remains available through other channels.
  Check each advisory before replacing a source.
- **Reviewed** records a separate reading of the relevant public material for the topic in the last column.
  This can use official publisher extracts, an alternative rendering of the same legislation or a regulator’s publication even if the direct request was blocked.
  It establishes relevance only for that topic and date.
  Confirm the current text, exceptions and local applicability for each real launch.
  Use a dash for unknown dates or results.

From the skill directory, run `python3 -B scripts/check_sources.py` to check the register locally.
Use `--as-of YYYY-MM-DD` for replaying an offline check.
Missing or 90-day-old dates and non-200 responses produce reminders.
Ninety days is a maintenance interval, with no legal significance.
Use `--strict` to make reminders fail the command.
An inventory mismatch or malformed date always fails.

Only use `--online` when permitted to contact the listed public sources.
It requests each approved address once, without redirects, credentials, project data or updates to this file.
It flags response changes but cannot detect all edits at a stable URL.
After checking results, manually update the request date and status, using `error` for a failed connection.
Update Reviewed and the topic note only after checking the publication itself.

When adding or replacing links, review every changed destination for relevance and public accessibility.
Use only direct HTTPS URLs, without user data or tracking parameters.
Update both documents and run the offline checker.
It will print the new inventory digest after the two lists agree.
Check the URL changes before updating `APPROVED` in `scripts/check_sources.py`.
Run the offline tests before another network check.

| Source | Request | HTTP | Reviewed | Topic checked |
| --- | --- | --- | --- | --- |
| [02 UK business structures](https://www.gov.uk/set-up-business) | 2026-12-30 | 200 | 2026-12-30 | Sole trader and company options |
| [02 Apple’s standard licence](https://developer.apple.com/help/app-store-connect/manage-app-information/provide-a-custom-license-agreement) | 2026-12-30 | 200 | 2026-12-30 | Default agreement and custom licence coverage |
| [03 UK IPO](https://www.gov.uk/search-for-trademark) | 2026-12-30 | 200 | 2026-12-30 | Similar UK marks |
| [03 EU trade marks](https://www.tmdn.org/tmview/) | 2026-12-30 | 200 | - | Dynamic search portal, no query submitted |
| [03 US clearance](https://www.uspto.gov/trademarks/search/comprehensive-clearance-search-similar-trademarks) | 2026-12-30 | 200 | 2026-12-30 | Similar marks and related goods or services |
| [04 Copyright](https://www.gov.uk/using-somebody-elses-intellectual-property/copyright) | 2026-12-30 | 200 | 2026-12-30 | Permission and who may grant it |
| [04 Code licences](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) | 2026-12-30 | 200 | 2026-12-30 | Repository reuse and licensing |
| [04 Database example](https://opendatacommons.org/licenses/odbl/1-0/) | 2026-12-30 | 403 | 2026-12-30 | ODbL 4.6 derivative access |
| [05 UK advertising](https://www.asa.org.uk/type/non_broadcast/code_section/03.html) | 2026-12-30 | 403 | 2026-12-30 | Evidence for objective advertising claims |
| [05 EU practices](https://europa.eu/youreurope/citizens/consumers/unfair-treatment/unfair-commercial-practices/index_en.htm) | 2026-12-30 | 200 | 2026-12-30 | Misleading practices and consumer redress |
| [05 US reviews](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) | 2026-12-30 | 403 | 2026-12-30 | Reviews, testimonials and deceptive conduct |
| [06 Great Britain](https://www.gov.uk/government/publications/equality-act-guidance/disability-quick-start-guide-for-service-providers-html) | 2026-12-30 | 200 | 2026-12-30 | Reasonable adjustments for service providers |
| [06 EU Accessibility Act](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=legissum%3A4403933) | 2026-12-30 | 202 | 2026-12-30 | Covered services and microenterprise exemption |
| [06 US ADA](https://www.ada.gov/resources/web-guidance/) | 2026-12-30 | 200 | 2026-12-30 | Scope and accessible web content |
| [07 UK minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/) | 2026-12-30 | 403 | 2026-12-30 | Relevance and necessity of personal data |
| [07 EU basics](https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_en) | 2026-12-30 | 200 | 2026-12-30 | Processing principles |
| [08 UK assessment](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/when-do-we-need-to-do-a-dpia/) | 2026-12-30 | 403 | 2026-12-30 | High-risk processing and DPIA decisions |
| [08 UK fee](https://ico.org.uk/for-organisations/data-protection-fee/data-protection-fee/exemptions) | 2026-12-30 | 403 | 2026-12-30 | Exempt purposes and fee scope |
| [08,12 EU GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) | 2026-12-30 | 202 | 2026-12-30 | GDPR scope and Article 12 response periods |
| [08,14 Lawful basis](https://ico.org.uk/consent) | 2026-12-30 | 403 | 2026-12-30 | Lawful bases beyond consent |
| [09 CalOPPA](https://oag.ca.gov/privacy/facts/online-privacy/privacy-policy) | 2026-12-30 | 200 | 2026-12-30 | Commercial sites and California privacy notices |
| [09 CCPA scope](https://cppa.ca.gov/pdf/business_comply.pdf) | 2026-12-30 | 200 | 2026-12-30 | Business scope and thresholds, check latest figures separately |
| [09 Current thresholds](https://cppa.ca.gov/regulations/cpi_adjustment) | 2026-12-30 | 200 | 2026-12-30 | Threshold changes effective January 2027 |
| [09 Washington health data](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy) | 2026-12-30 | 200 | 2026-12-30 | State health data outside HIPAA |
| [10 UK notice checklist](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/the-right-to-be-informed/what-privacy-information-should-we-provide/) | 2026-12-30 | 403 | 2026-12-30 | Recipients and purpose disclosures |
| [10 California guidance](https://oag.ca.gov/node/45148) | 2026-12-30 | 200 | 2026-12-30 | Tracking disclosures and Do Not Track |
| [11 UK transfers](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/international-transfers/a-brief-guide-to-international-transfers/) | 2026-12-30 | 403 | 2026-12-30 | Restricted transfers, safeguards and exceptions |
| [11 EU transfers](https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en) | 2026-12-30 | 200 | 2026-12-30 | Adequacy and safeguards |
| [12 UK rights](https://ico.org.uk/for-the-public/your-right-to-get-your-data-deleted) | 2026-12-30 | 403 | 2026-12-30 | Erasure response and identification |
| [12 UK complaints](https://ico.org.uk/for-organisations/how-to-deal-with-data-protection-complaints/what-do-we-do-when-we-receive-a-complaint/) | 2026-12-30 | 403 | 2026-12-30 | Complaint acknowledgement and investigation |
| [13 ICO encryption](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/security/a-guide-to-data-security/encryption/) | 2026-12-30 | 403 | 2026-12-30 | Appropriateness of encryption |
| [13 FTC security guide](https://www.ftc.gov/business-guidance/resources/start-security-guide-business) | 2026-12-30 | 403 | 2026-12-30 | Access and retention practices |
| [14 UK Children’s Code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/services-covered-by-this-code/) | 2026-12-30 | 403 | 2026-12-30 | Likely access by children |
| [14 EU ages](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/legal-grounds-processing-data/are-there-any-specific-safeguards-data-about-children_en) | 2026-12-30 | 200 | 2026-12-30 | Parental consent and national variation |
| [14 US COPPA](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions) | 2026-12-30 | 403 | 2026-12-30 | Child-directed services and actual knowledge |
| [15 Remote font ruling](https://www.gesetze-bayern.de/Content/Document/Y-300-Z-BECKRS-B-2022-N-612?hl=true) | 2026-12-30 | 200 | 2026-12-30 | Remote font and IP disclosure in this case |
| [15 California §631](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=631.) | 2026-12-30 | 403 | 2026-12-30 | Scope and parties to intercepted communication |
| [15 US court example](https://cdn.ca9.uscourts.gov/datastore/memoranda/2022/05/31/21-16351.pdf) | 2026-12-30 | 200 | 2026-12-30 | Timing of consent in a non-precedential case |
| [16 UK exceptions](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/) | 2026-12-30 | 403 | 2026-12-30 | Conditions and objections for statistical uses |
| [16,18 EU ePrivacy](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02002L0058-20091219) | 2026-12-30 | 202 | 2026-12-30 | Directive 2002/58/EC and direct marketing |
| [17 California GPC](https://oag.ca.gov/news/press-releases/attorney-general-bonta-nationwide-partners-announce-bipartisan-privacy-sweep) | 2026-12-30 | 200 | 2026-12-30 | Opt-out requests and preference signals |
| [17 Colorado](https://coag.gov/resources/colorado-privacy-act/) | 2026-12-30 | 202 | 2026-12-30 | Universal opt-out and scope |
| [18 UK PECR](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/how-do-we-comply-with-the-pecr-electronic-mail-marketing-rules/) | 2026-12-30 | 403 | 2026-12-30 | Subscriber consent and soft opt-in conditions |
| [18 US CAN-SPAM](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business) | 2026-12-30 | 403 | 2026-12-30 | Commercial email and opt-out handling |
| [19 EU Article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) | 2026-12-30 | 200 | 2026-12-30 | Article 50 transparency and transition dates |
| [19,26 Apple §5.1.2](https://developer.apple.com/app-store/review/guidelines/) | 2026-12-30 | 200 | 2026-12-30 | Data sharing with third-party AI and permission |
| [19 EU scope](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2) | 2026-12-30 | 200 | 2026-12-30 | AI Act territorial and role scope |
| [20 UK digital VAT](https://www.gov.uk/guidance/the-vat-rules-if-you-supply-digital-services-to-private-consumers) | 2026-12-30 | 200 | 2026-12-30 | Place of supply for digital services |
| [20 EU cross-border VAT](https://europa.eu/youreurope/business/finance-and-tax/vat/cross-border-vat/index_en.htm) | 2026-12-30 | 200 | 2026-12-30 | Cross-border VAT and electronic services |
| [20 Apple refunds](https://support.apple.com/en-gb/118223) | 2026-12-30 | 200 | 2026-12-30 | Store refund route and eligibility |
| [21 UK pricing](https://www.gov.uk/government/publications/price-transparency-cma209/providing-clear-and-accurate-information-about-prices-summary) | 2026-12-30 | 200 | 2026-12-30 | Total price before purchase |
| [21,22 EU distance sales](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm) | 2026-12-30 | 200 | 2026-12-30 | Distance contracts and withdrawal exceptions |
| [21,25 US recurring payments](https://uscode.house.gov/us/usc/t15/chapter110.html) | 2026-12-30 | 200 | 2026-12-30 | ROSCA section 8403 negative options |
| [22 UK online sales](https://www.gov.uk/online-and-distance-selling-for-businesses/online-selling) | 2026-12-30 | 200 | 2026-12-30 | Online sale information |
| [22 UK remedies](https://www.legislation.gov.uk/ukpga/2015/15/section/42) | 2026-12-30 | 200 | 2026-12-30 | Faulty digital content and remedies |
| [22 EU consumer rights](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02011L0083-20260927) | 2026-12-30 | 202 | 2026-12-30 | Article 3(1a) digital services involving personal data |
| [23 EU withdrawal function](https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32023L2673) | 2026-12-30 | 202 | 2026-12-30 | Article 11a online withdrawal |
| [24 UK subscription guidance](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf) | 2026-12-30 | 200 | 2026-12-30 | Subscription start date and transition |
| [24 Regulations](https://www.legislation.gov.uk/uksi/2026/1275/made) | 2026-12-30 | 200 | 2026-12-30 | Commencement of the subscription regulations |
| [25 California renewals](https://oag.ca.gov/node/608083) | 2026-12-30 | 200 | 2026-12-30 | Cancellation and renewal offers |
| [26 TestFlight §7.4](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) | 2026-12-30 | 200 | 2026-12-30 | External testing, free participation and contact rights |
| [26 Play data](https://support.google.com/googleplay/android-developer/answer/10144311) | 2026-12-30 | 200 | 2026-12-30 | Play data disclosure and retention |
| [26 Play deletion](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en) | 2026-12-30 | 200 | 2026-12-30 | Account creation and deletion routes |
| [26 Apple privacy labels](https://developer.apple.com/app-store/app-privacy-details/) | 2026-12-30 | 200 | 2026-12-30 | Data collection and off-device retention |
| [27 UK scope](https://www.ofcom.org.uk/os-toolkit/regulation-checker/regulation-checker) | 2026-12-30 | 403 | 2026-12-30 | UK online service scope |
| [27 EU DSA](https://digital-strategy.ec.europa.eu/en/faqs/digital-services-act-questions-and-answers) | 2026-12-30 | 200 | 2026-12-30 | Covered platforms and differentiated obligations |
| [27 US DMCA](https://www.copyright.gov/512/) | 2026-12-30 | 403 | 2026-12-30 | Section 512 designated agents and takedowns |
| [28 UK product rules](https://www.gov.uk/guidance/regulations-consumer-connectable-product-security) | 2026-12-30 | 200 | 2026-12-30 | Manufacturers, importers and distributors |
| [28 EU Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) | 2026-12-30 | 200 | 2026-12-30 | Main and reporting commencement dates |
| [28 EU reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) | 2026-12-30 | 200 | 2026-12-30 | Manufacturer reporting triggers |
| [29 UK ICO](https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/) | 2026-12-30 | 403 | 2026-12-30 | Controller notification and awareness |
| [29 EU EDPB](https://www.edpb.europa.eu/sme/assess-the-risks/data-breaches_en) | 2026-12-30 | 200 | 2026-12-30 | Risk thresholds for notices |
| [29 US FTC](https://www.ftc.gov/business-guidance/resources/data-breach-response-guide-business) | 2026-12-30 | 403 | 2026-12-30 | Affected parties and state considerations |
