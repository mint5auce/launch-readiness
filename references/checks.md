# Release checks and primary sources

These IDs correspond to the UK, EU and US app launch checklist.
Use the questions to guide inspection.
Treat the links as starting points for current research.
For link upkeep and dates, see the [source maintenance record](sources.md).
Check current versions and follow local implementing measures, licences and platform terms for the actual product.

## Every release

### 01 · Define what people will receive

Compare release notes with actual targets, installation scripts, packaged resources, feature flags, default settings and enabled remote services.
Look for differences between local, beta and public builds.

### 02 · Name the responsible person or business

Identify the seller, data controller, support channel and parties to licences and store agreements.
Check published terms, default store terms and contact details.
Flag entity, insurance or advice questions only where the arrangements matter.
[UK business structures](https://www.gov.uk/set-up-business) · [Apple’s standard licence](https://developer.apple.com/help/app-store-connect/manage-app-information/provide-a-custom-license-agreement)

### 03 · Check names and original work

Check product and developer names, similar goods and services, marks and existing market use in target territories.
Look for design provenance, ownership and contributor or contractor rights.
A quick search cannot clear a brand.
[UK IPO](https://www.gov.uk/search-for-trademark) · [EU trade marks](https://www.tmdn.org/tmview/) · [US clearance](https://www.uspto.gov/trademarks/search/comprehensive-clearance-search-similar-trademarks)

### 04 · Check the files you actually ship

Reconcile bundled code, linked libraries, transitive dependencies, fonts, icons, media, recordings, example data and firmware against evidence of rights for each channel.
Check derivatives and commercial use, required notices, source, relinking or machine-readable data offers.
A download URL or credit alone cannot prove redistribution rights.
[Copyright](https://www.gov.uk/using-somebody-elses-intellectual-property/copyright) · [Code licences](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) · [Database example](https://opendatacommons.org/licenses/odbl/1-0/)

### 05 · Support every public claim

Compare claims about privacy, offline use, supported devices, performance, accuracy and outcomes with evidence for that version.
Check simulations, testimonials, incentivised reviews and commercial relationships.
[UK advertising](https://www.asa.org.uk/type/non_broadcast/code_section/03.html) · [EU practices](https://europa.eu/youreurope/citizens/consumers/unfair-treatment/unfair-commercial-practices/index_en.htm) · [US reviews](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)

### 06 · Test accessibility on everyday tasks

Review accessible sign-up, refusal, payment, support and cancellation paths.
Distinguish observed usability from obligations under local rules, including any EU microenterprise service exemption.
[Great Britain](https://www.gov.uk/government/publications/equality-act-guidance/disability-quick-start-guide-for-service-providers-html) · [EU Accessibility Act](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=legissum%3A4403933) · [US ADA](https://www.ada.gov/resources/web-guidance/)

## Personal data and support

### 07 · Trace one complete session

Follow a typical action and a refusal from UI to storage and outbound calls.
Identify purposes, recipients, identifiers, location precision, logs, crash reports, backups, exports and local copies.
Check minimisation and how expiry actually occurs.
[UK minimisation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/data-minimisation/) · [EU basics](https://www.edpb.europa.eu/sme/learn-the-basics/data-protection-basics_en)

### 08 · Check UK and EU scope separately

Test establishment, offering and monitoring separately for the UK and the EU.
Map each purpose to a lawful basis and any additional conditions.
Check high-risk assessments, representative, data protection officer and UK fee requirements where relevant.
[UK assessment](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/data-protection-impact-assessments-dpias/when-do-we-need-to-do-a-dpia/) · [UK fee](https://ico.org.uk/for-organisations/data-protection-fee/data-protection-fee/exemptions) · [EU GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/) · [Lawful basis](https://ico.org.uk/consent)

### 09 · Check the relevant US states

Check activities, states, thresholds, exemptions and sensitive data categories.
Consider online privacy notice rules independently of comprehensive privacy laws.
Recheck state figures and effective dates on every review.
[CalOPPA](https://oag.ca.gov/privacy/facts/online-privacy/privacy-policy) · [CCPA scope](https://cppa.ca.gov/pdf/business_comply.pdf) · [Current thresholds](https://cppa.ca.gov/regulations/cpi_adjustment) · [Washington health data](https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy)

### 10 · Open the privacy notice where data is requested

Check access while signed out from the app, store, forms and website.
Verify the final destination, product, contact and notice version even on HTTP success.
Compare actual purposes, legal bases, recipients, retention, transfers, rights and changes with the text.
[UK notice checklist](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/the-right-to-be-informed/what-privacy-information-should-we-provide/) · [California guidance](https://oag.ca.gov/node/45148)

### 11 · Review suppliers and transfers

Distinguish processors from independent controllers.
Check agreements, onward sharing, international safeguards and support access.
A storage region alone does not establish processing locations.
[UK transfers](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/international-transfers/a-brief-guide-to-international-transfers/) · [EU transfers](https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en)

### 12 · Rehearse a request and a complaint

Look for workable access, correction, objection, consent withdrawal, deletion and complaint routes.
Check deadlines, identification limits, justified exceptions and how provider copies are handled.
Keep complaints distinct from rights requests.
[UK rights](https://ico.org.uk/for-the-public/your-right-to-get-your-data-deleted) · [UK complaints](https://ico.org.uk/for-organisations/how-to-deal-with-data-protection-complaints/what-do-we-do-when-we-receive-a-complaint/) · [EU Article 12](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/)

### 13 · Protect stored and shared information

Review documented access restrictions and proportionate data protection in transit, at rest and on removable media.
Check recovery arrangements, defaults, private fields in exported files and whether disconnect, revoke and delete have different effects.
[ICO encryption](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/security/a-guide-to-data-security/encryption/) · [FTC security guide](https://www.ftc.gov/business-guidance/resources/start-security-guide-business)

## Optional features and audiences

### 14 · If children may use the service

Check likely access by children in the UK, local consent thresholds for applicable online services in EU countries and US COPPA triggers including actual knowledge.
Consider parental notice and consent where required.
Avoid blanket collection of dates of birth.
[UK Children’s Code](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/services-covered-by-this-code/) · [UK consent](https://ico.org.uk/consent) · [EU ages](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/legal-grounds-processing-data/are-there-any-specific-safeguards-data-about-children_en) · [US COPPA](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions)

### 15 · If you use third-party services

Check external fonts, embedded media, third-party SDKs, tag managers, session replay and form recording.
Distinguish a call site from an enabled service and interaction recording from product playback.
Consider local interception rules and separate consent where needed.
[Remote font ruling](https://www.gesetze-bayern.de/Content/Document/Y-300-Z-BECKRS-B-2022-N-612?hl=true) · [California §631](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=PEN&sectionNum=631.) · [US court example](https://cdn.ca9.uscourts.gov/datastore/memoranda/2022/05/31/21-16351.pdf)

### 16 · If you store or read data on a device

Review cookies, pixels, local storage and equivalent device access before choice, after refusal and after withdrawal.
Verify the purpose and conditions of any UK PECR exception and each national EU implementation.
Check any required objection route.
[UK exceptions](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/) · [EU ePrivacy](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02002L0058-20091219)

### 17 · If you sell or share data or target adverts

Check state definitions of sale, sharing and targeted advertising, including age-specific restrictions.
Verify applicable opt-outs, downstream effects and universal preference signals such as Global Privacy Control.
[California GPC](https://oag.ca.gov/news/press-releases/attorney-general-bonta-nationwide-partners-announce-bipartisan-privacy-sweep) · [Colorado](https://coag.gov/resources/colorado-privacy-act/)

### 18 · If you email people

Separate support, research and beta contact from promotions.
Check UK and EU consent or customer exceptions and US commercial message requirements for sender, subject, ad disclosure, postal address and opt-out.
Look for evidence that stop requests are honoured.
[UK PECR](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/how-do-we-comply-with-the-pecr-electronic-mail-marketing-rules/) · [EU Article 13](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02002L0058-20091219) · [US CAN-SPAM](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)

### 19 · If you offer AI or publish synthetic content

Distinguish AI-assisted development, local scripted examples, live inference and public synthetic media.
Review first-send disclosure, explicit permission where required, provider terms, included history, cost, retention, training and exports.
Determine the EU role, applicability date and relevant interaction, marking or disclosure duties.
[EU Article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) · [Apple §5.1.2](https://developer.apple.com/app-store/review/guidelines/) · [EU scope](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2)

## Sales, trials and renewals

### 20 · Identify who takes payment and handles returns

Identify the contracting seller, store, processor and refund route.
Check tax responsibility for each channel.
Consider zero-price digital contracts involving personal information and third-party billing separately from a developer subscription.
[UK digital VAT](https://www.gov.uk/guidance/the-vat-rules-if-you-supply-digital-services-to-private-consumers) · [EU cross-border VAT](https://europa.eu/youreurope/business/finance-and-tax/vat/cross-border-vat/index_en.htm) · [Apple refunds](https://support.apple.com/en-gb/118223)

### 21 · Show the full offer before commitment

Compare marketing, checkout and confirmation for total price, required charges, duration, conversion, renewals and cancellation.
Identify what terms were shown when the user agreed.
[UK pricing](https://www.gov.uk/government/publications/price-transparency-cma209/providing-clear-and-accurate-information-about-prices-summary) · [EU distance sales](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm) · [US recurring payments](https://uscode.house.gov/us/usc/t15/chapter110.html)

### 22 · For UK and EU sales, check withdrawal rights

Distinguish ongoing services from downloads, the ordinary cooling-off period from faulty-content remedies, and withdrawal from stopping renewal.
Check early performance, express agreement, acknowledgement and durable confirmation.
[UK online sales](https://www.gov.uk/online-and-distance-selling-for-businesses/online-selling) · [UK remedies](https://www.legislation.gov.uk/ukpga/2015/15/section/42) · [EU consumer rights](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02011L0083-20260927) · [EU sales guidance](https://europa.eu/youreurope/business/selling-in-eu/selling-goods-services/ecommerce-distance-selling/index_en.htm)

### 23 · For EU online contracts, test withdrawal

Check the applicable national rules, start date and scope of online withdrawal rights.
Look for a visible function during the applicable period, confirmation and a dated receipt the consumer can keep.
[EU withdrawal function](https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32023L2673)

### 24 · For UK subscriptions, check the start date

Compare contract start and renewal dates against commencement and transitional rules.
Check reminders, cooling-off, online exit and confirmation for covered subscriptions.
[UK subscription guidance](https://assets.publishing.service.gov.uk/media/6b198c6032c9f5eec411ecb6/subscription-contracts-rules-guidance.pdf) · [Regulations](https://www.legislation.gov.uk/uksi/2026/1275/made)

### 25 · For US online renewals, check federal and state rules

Check federal online negative-option requirements and relevant state auto-renewal laws.
Look for clear nearby terms, informed consent, records, notices and an effective cancellation path.
[US ROSCA §8403](https://uscode.house.gov/us/usc/t15/chapter110.html) · [California renewals](https://oag.ca.gov/node/608083)

## Distribution and release decision

### 26 · If you distribute through an app store or beta

Check applicable store privacy disclosures, permission prompts, account deletion where accounts are created, age ratings and beta distribution restrictions.
Separate external approval, purchase rules and tester information handling from technical packaging checks.
[Apple review](https://developer.apple.com/app-store/review/guidelines/) · [TestFlight §7.4](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) · [Play data](https://support.google.com/googleplay/android-developer/answer/10144311) · [Play deletion](https://support.google.com/googleplay/android-developer/answer/13327111?hl=en) · [Apple privacy labels](https://developer.apple.com/app-store/app-privacy-details/)

### 27 · If you host uploads or let users share with others

Identify whether a service hosts content, permits user interaction or only handles local files.
Check applicable UK and EU intermediary obligations and any relevant US copyright safe-harbour conditions including agent renewal and takedown processes.
[UK scope](https://www.ofcom.org.uk/os-toolkit/regulation-checker/regulation-checker) · [EU DSA](https://digital-strategy.ec.europa.eu/en/faqs/digital-services-act-questions-and-answers) · [US DMCA](https://www.copyright.gov/512/)

### 28 · If you distribute connected software or equipment

Distinguish supplying a product from documenting compatibility with hardware.
Check distribution rights, clean release images, support lifetime, update responsibilities, user-visible local sharing and applicable product safety or reporting rules.
Check reporting and main compliance dates separately.
[UK product rules](https://www.gov.uk/guidance/regulations-consumer-connectable-product-security) · [EU Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) · [EU reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)

### 29 · Prepare for a data incident

Check contact ownership, recording and response plans, including different controller, processor, authority and individual notification duties.
Verify risk thresholds and clocks per jurisdiction and sector.
[UK ICO](https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide/) · [EU EDPB](https://www.edpb.europa.eu/sme/assess-the-risks/data-breaches_en) · [US FTC](https://www.ftc.gov/business-guidance/resources/data-breach-response-guide-business)

### 30 · Decide what can ship

Connect each significant issue to the affected build, feature or channel.
Check whether an exclusion is supported by actual packaging, claims and user flows.
Record remaining evidence and what would change the recommendation.
