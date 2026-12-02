---
title: "DOMAIN 087 — MEDICAL INFORMATICS, HEALTH INFORMATION SYSTEMS AND DIGITAL MEDICINE"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_087/treatise_part007.md
document_type: treatise
last_reviewed: 2026-11-30
---
# DOMAIN 087 — MEDICAL INFORMATICS, HEALTH INFORMATION SYSTEMS AND DIGITAL MEDICINE

## Treatise — PART 007: DEEP DIVE V — ANALYTICS, RESEARCH, PAYER EXCHANGE AND THE SYNTHESIS ARCHIVE

**Continuation of** `treatise_part001.md` (Chapters 0–13), `treatise_part002.md` (Chapters 14–24), `treatise_part003.md` (Chapters 25–26), `treatise_part004.md` (Chapters 27–31), `treatise_part005.md` (Chapters 32–37) and `treatise_part006.md` (Chapters 38–43). This installment turns outward from the clinical core: patient-facing systems and consumer health informatics, clinical quality measurement and population analytics, revenue-cycle and payer interoperability, research informatics and learning health systems, emerging health-data types, and the synthesis archive that consolidates the domain's reference material. Chapter numbering continues; these are reference-depth chapters for patient-access teams, quality analysts, revenue-cycle informaticists, research informaticists, data architects and governance reviewers.

---

## 44. CONSUMER HEALTH INFORMATICS AND PATIENT-FACING SYSTEMS

### 44.1 The patient portal as a production system

The patient portal is no longer a convenience feature; in many jurisdictions it is a regulated channel for access to electronic health information. A production portal is a complex system: identity proofing, proxy management, appointment scheduling, secure messaging, document access, result release, billing, forms, immunization records, care-team communication and increasingly third-party app authorization. Its architecture must balance three competing demands: patient autonomy, clinical workflow protection and security.

Identity proofing is the foundation. Portal access requires stronger assurance than a username and password: identity verification may use demographic matching, knowledge-based authentication, government ID verification, authenticator applications or in-person proofing. Once identity is established, the system must manage **proxy access** — parents for minor children, guardians for incapacitated adults, caregivers with limited authority, and ex-partners or estranged relatives whose access must be restricted. Proxy relationships are not binary; they may be scoped by data type, time period or clinical sensitivity. A portal that cannot represent "grandmother may see appointments but not mental-health notes" is both clinically unsafe and legally inadequate.

The portal also creates a **bidirectional workflow**. Patients send messages, request refills, upload documents, complete forms and ask questions; clinicians must triage, respond and document. Unmanaged, this channel becomes a burnout vector and a patient-safety risk: a message describing chest pain may sit unread for days if the inbox is not structured. Mature portals therefore use triage protocols, urgency indicators, role-based routing, response-time expectations, escalation paths and integration with the clinical record. A patient message is not merely customer support; it is a clinical communication channel that requires clinical governance.

### 44.2 Patient-mediated exchange and the app ecosystem

The 21st Century Cures Act information-blocking framework and CMS interoperability rules accelerated patient-mediated exchange: patients can authorize third-party applications to access their records through SMART on FHIR APIs. This shifts the trust model. In provider-mediated exchange, the institution controls data flow; in patient-mediated exchange, the patient is the principal who grants, scopes and revokes access. The technical implementation is OAuth 2.0 with SMART scopes, but the governance problem is larger: patients must understand what they are authorizing, apps must handle sensitive data responsibly, and providers must distinguish clinical apps from wellness apps that may not meet the same evidentiary standards.

The app ecosystem creates a new attack surface and a new data-quality problem. Apps may request broad scopes (`patient/*.read`) when narrower access would suffice; they may cache data insecurely; they may combine clinical data with advertising or sell derived data; or they may present algorithmic insights without clinical validation. Health systems cannot control app behavior, but they can influence it through API design, consent UX, scope granularity, developer agreements and patient education. The informatics role is to make authorization legible: patients should see what data will be shared, with whom, for what purpose and for how long, and should be able to revoke access without penalty.

### 44.3 Patient-generated health data and device integration

Patient-generated health data (PGHD) includes data from wearables, home monitoring devices, patient-reported outcomes, symptom diaries, connected scales, blood-pressure cuffs and continuous glucose monitors. Integration challenges are technical and clinical. Technically, PGHD arrives through proprietary APIs, device clouds, mobile apps or patient uploads; formats vary; timestamps may be inconsistent; units may be ambiguous; and missingness is common. Clinically, not every PGHD stream deserves the same response: a single elevated blood-pressure reading from an unvalidated device is different from a week of validated cuff readings transmitted automatically.

A production PGHD architecture therefore requires **device registries**, **data-quality scoring**, **clinician-configurable thresholds**, **acknowledgement workflows** and **provenance preservation**. Data should carry device class, certification status, sampling method, user context and confidence. Alerts should distinguish actionable signals from noise; trends may be more useful than point values. The EHR should integrate PGHD as a distinct data class, not as if it were equivalent to laboratory results or clinician-entered vitals.

PGHD also raises reimbursement and liability questions. Remote monitoring may be billable under specific CPT codes when clinical staff review data and respond to alerts; a consumer wellness stream may have no clinical authority. Information systems must encode **intended use**, **order status**, **review responsibility** and **documentation requirements** so that reimbursement and liability align with actual clinical work.

### 44.4 The digital front door and access equity

Consumer health informatics increasingly begins before the clinical encounter: online scheduling, digital intake, pre-visit questionnaires, telehealth waiting rooms, payment portals and post-visit follow-up. The "digital front door" can improve access or worsen disparities. Patients without broadband, smartphones, digital literacy or English proficiency may be excluded if digital channels become mandatory. Equitable design therefore requires parallel channels — phone, in-person, paper — and digital tools that accommodate low literacy, disability, language and connectivity constraints.

Scheduling systems illustrate the tension. Online scheduling improves convenience and reduces phone volume but can worsen access if templates are designed for ideal patients rather than real demand. Open-access scheduling, waitlists, overbooking algorithms and no-show prediction can improve utilization but may disadvantage patients who cannot navigate complex interfaces or who lack transportation. Equity metrics — completion rates by age, language, insurance status, geography and digital access — should be part of portal and scheduling evaluation.

### 44.5 Results release, transparency and clinical workflow

Immediate release of test results to patients — mandated or encouraged by information-blocking rules — improves transparency but creates workflow consequences. A patient may see an abnormal result before the clinician has reviewed it; a pathology result may be released before the oncology visit; a sensitive result (HIV, genetic finding, mental-health assessment) may require special handling. EHRs therefore implement **release rules**: automatic release for routine results, delayed release pending clinician review for sensitive categories, and manual release for results requiring counseling.

The informatics challenge is to make release rules clinically coherent. A result released too early without context can cause anxiety; a result held too long can violate access rights; a result released to the wrong proxy can cause harm. Release rules should be specialty-specific, evidence-informed and audited. Patient-facing explanations — plain-language result descriptions, reference ranges, next steps — reduce harm but must be clinically accurate and updated with evidence.

### 44.6 Evaluating consumer health informatics

Consumer health IT should be evaluated like clinical software: usability, safety, equity, outcomes and cost. Metrics include portal activation and sustained use, message volume and response times, appointment self-scheduling rates, digital-intake completion, no-show rates, patient satisfaction, clinician burden, security incidents and health outcomes where measurable. The risk is measuring engagement without measuring value: high portal login rates do not prove better care; low login rates do not prove failure if vulnerable patients use phone or in-person channels effectively. Evaluation should therefore segment by population and compare digital and non-digital pathways.

### 44.7 Governance of the patient-facing channel

Patient-facing systems require governance distinct from clinical operations. A portal release can change what patients see, how they communicate and what data they can export; a scheduling change can alter access patterns; a results-release rule can affect clinical workflow. Governance must therefore include patient representatives, privacy officers, clinicians, operations leaders and informaticians. Decisions should specify intended users, permitted data, consent mechanics, escalation paths, accessibility requirements and rollback plans.

The patient-facing channel also creates a **feedback asymmetry**: patients may report problems through support tickets rather than clinical safety channels, so safety signals can be diluted. Mature programs route portal messages, app complaints and digital-access failures into the same incident and safety taxonomy used for clinical systems. A patient who cannot access a discharge summary may be experiencing an information-blocking violation; a proxy who sees the wrong chart may be experiencing a privacy breach. Consumer health informatics is therefore not a marketing layer; it is a regulated clinical-information channel.

### 44.8 Secondary use and consumer-generated research data

Consumer platforms generate data that may be valuable for research, public health and quality improvement, but the governance is different from clinical data. Wearable data may be noisy, device-dependent and collected outside clinical oversight; app-reported symptoms may be subject to selection bias; social-media or search data may lack clinical validation. Informatics must therefore classify consumer data by **provenance**, **intended use** and **evidentiary status** rather than assuming that digital exhaust is automatically clinical evidence.

When consumer data enters research or public-health pipelines, it requires explicit consent, data-quality assessment and linkage governance. A patient may consent to share wearable data with their clinician but not with a research sponsor; a public-health authority may need aggregate syndromic data but not individual identifiers. The platform must support granular consent scopes and purpose-bound access so that consumer data is not repurposed without authorization. The same principles apply to patient-facing apps: data collected for one purpose should not silently support another.

Finally, consumer health informatics must address **digital determinants of health**. Access to technology, connectivity, literacy and digital trust shapes who benefits from patient-facing tools. Evaluation should therefore include equity metrics — activation and outcomes by age, language, insurance status, geography and disability — and programs should invest in digital navigation support, multilingual interfaces and low-bandwidth options where needed.

---

## 45. CLINICAL QUALITY MEASUREMENT AND POPULATION ANALYTICS

### 45.1 The anatomy of a quality measure

Quality measurement translates clinical evidence into countable data. A measure typically has a **denominator** (the population eligible for the intervention), **numerator** (those who received it), **exclusions** (patients for whom the measure does not apply), and **data source** (claims, EHR, registry or hybrid). Process measures assess whether care was delivered correctly (e.g., aspirin prescribed at discharge for myocardial infarction); outcome measures assess results (e.g., readmission rates); structural measures assess capabilities (e.g., EHR certified, registry participation).

Measure engineering begins with **eligibility logic**. A measure that counts "patients with diabetes" must define which diabetes codes count, which encounters qualify, how comorbidities are identified and how exclusions are operationalized. Small differences in logic produce different denominators and different scores. The same patient can be counted differently by two vendors implementing "the same" measure because of coding variation, encounter attribution or timing rules. This is why measure specifications must be versioned, tested and maintained like software.

### 45.2 eCQMs, FHIR and automated quality reporting

Electronic clinical quality measures (eCQMs) are the CMS/ONC mechanism for automated quality reporting from EHRs. eCQMs are expressed in standards such as Clinical Quality Language (CQL) and executed against FHIR or QRDA data. The pipeline is: extract patient data → apply measure logic → generate Quality Data Model (QDM) or QRDA output → submit to registry or CMS. Engineering challenges include data completeness (missing medications, uncoded conditions), timing (measurement period boundaries), logic correctness (CQL bugs), performance (large-population queries) and validation (test cases against known cohorts).

FHIR is increasingly the substrate for eCQMs because it provides standardized resources and APIs. However, FHIR does not eliminate measure-engineering problems; it moves them. A FHIR Observation may lack the clinical context a CQL expression needs; a MedicationRequest may not indicate whether the medication was actually taken; an Encounter may not capture the attribution logic a measure assumes. Quality reporting therefore requires **data reconciliation** between clinical reality and measure specification — a task that is part programming, part clinical informatics and part policy interpretation.

### 45.3 Registries, benchmarks and population analytics

Beyond regulatory reporting, quality measurement supports internal improvement. Registries — disease-specific (cancer, trauma, stroke), procedure-specific (joint replacement, cardiac surgery) and population-specific (diabetes, hypertension) — aggregate data across sites to benchmark performance, identify outliers and support collaborative learning. National registries such as the National Surgical Quality Improvement Program, Society of Thoracic Surgeons registry and American College of Cardiology registries demonstrate how standardized data collection can drive quality improvement.

Internal analytics extends registries to operational dashboards: sepsis bundle compliance, stroke door-to-needle time, catheter-associated infection rates, readmission risk, medication reconciliation completion and care-gap closure. These dashboards must be **actionable**: they should identify the specific patients or processes needing attention, not merely display aggregate scores. A dashboard showing "sepsis bundle compliance 78%" is less useful than a list of patients who missed lactate measurement or antibiotic timing.

### 45.4 Measure governance and unintended consequences

Quality measures are not neutral; they shape behavior. Goodhart's law applies: when a measure becomes a target, it ceases to be a good measure. Measures can produce unintended consequences: clinicians may avoid high-risk patients to improve scores; documentation may be optimized for measure capture rather than clinical accuracy; measure specifications may lag evidence and perpetuate outdated practice. Governance therefore must include measure review, clinician input, fairness analysis (does the measure penalize safety-net providers serving complex populations?) and outcome validation (does measure performance correlate with actual quality?).

Measure burden is also a real cost. Each measure requires data extraction, validation, reporting and maintenance. The proliferation of overlapping measures across CMS, commercial payers, accreditation bodies and internal programs creates redundant work. Informatics can reduce burden through automated extraction, shared data infrastructure and measure harmonization, but cannot eliminate the underlying policy complexity.

### 45.5 Population analytics operations

Population analytics operationalizes measurement into care management. The pipeline: identify population → risk-stratify → assign care gaps → outreach → close loop → measure outcome. Technology includes registries, outreach engines (calls, texts, portal messages), care-gap dashboards, referral tracking and closed-loop communication with specialists. The hardest problem is not analytics but **workflow**: a care-gap list is useless if no one owns the outreach, if referrals are lost, or if patients cannot act on recommendations.

Analytics must also respect privacy and equity. Population segmentation by race, language, insurance or geography can reveal disparities but also risks stigmatization if used for resource allocation without clinical context. De-identified analytics for research must meet the same rigor described in Chapter 38; operational analytics for care management operates under treatment authority but still requires minimum-necessary access and audit.

### 45.6 Improvement science and measurement operations

Quality measurement becomes valuable only when it drives improvement. The operational loop is: define the outcome → measure baseline → identify gaps → design intervention → implement → monitor → iterate. Informatics supports each step through registries, dashboards, CDS prompts, outreach workflows and outcome tracking. The difference between measurement and improvement is ownership: a measure without an accountable improvement team is a report, not a program.

Improvement science adds rigor: plan-do-study-act cycles, statistical process control, cohort comparison and honest interpretation of small samples. A sepsis-bundle improvement project should track not only compliance but also unintended effects — antibiotic overuse, alert burden, documentation distortion — because the measure may improve while the system worsens. Measurement operations therefore include data-quality monitoring, denominator validation, measure-version control and periodic review of whether the measure still reflects current evidence.

Finally, measurement must be communicated carefully. Public reporting, pay-for-performance and internal dashboards all shape behavior. Clinicians should understand how measures are calculated, what data are used and how to appeal or correct errors. Transparency is not only ethical; it improves data quality because clinicians can identify and fix documentation or coding problems that distort measurement.

### 45.7 Equity analytics and disparity measurement

Quality analytics increasingly includes disparity measurement: whether outcomes differ by race, ethnicity, language, insurance, geography or social determinants. This requires careful methodology. Small cohorts can produce unstable estimates; missing race/ethnicity data can bias comparisons; social determinants may be inferred rather than directly measured; and aggregate reporting can stigmatize communities if not paired with intervention. Informatics should support stratified analysis, uncertainty reporting and small-cell suppression where privacy requires.

Equity analytics also requires **actionable linkage**. Identifying a disparity is only the first step; the system must support root-cause analysis, intervention design and outcome tracking. A dashboard showing higher readmission rates for a language group is useful only if paired with interpreter-use data, follow-up scheduling barriers and care-navigation resources. Measurement should therefore connect to improvement workflows rather than ending at reporting.

The governance challenge is avoiding **measurement harm**. If disparity metrics are used punitively without support for improvement, providers may avoid high-risk populations or manipulate data. Mature programs combine measurement with resources, technical assistance and accountability that focuses on system improvement rather than blame. Equity analytics is therefore both a technical capability and an organizational commitment.

---

## 46. REVENUE CYCLE AND PAYER INTEROPERABILITY

### 46.1 Revenue cycle as an information system

Revenue cycle informatics manages the data flow from clinical activity to payment: charge capture, coding, claims submission, eligibility verification, prior authorization, denial management, payment posting and accounts receivable. In the US, this is a massive information system layered on top of clinical care. Errors at any stage — missed charge, wrong code, incomplete documentation, delayed authorization — produce revenue loss, compliance risk or patient financial harm.

The clinical–administrative boundary (Chapter 31) is where revenue-cycle informatics meets clinical documentation. Clinical documentation must support medical necessity, support code assignment and withstand audit; coding must translate clinical narrative into billable codes; claims must pass scrubber rules before submission. Informatics tools include charge-capture engines, clinical documentation improvement (CDI) analytics, computer-assisted coding (CAC), claims scrubbing, denial prediction and prior-authorization automation.

### 46.2 Claims plumbing: X12 and FHIR

US healthcare claims historically use X12 EDI (837 institutional claims, 837 professional claims, 835 remittance advice, 270/271 eligibility, 278 prior authorization). X12 is powerful but arcane: segment hierarchies, composite data elements, code lists and implementation guides create steep learning curves. FHIR is now being used for payer exchange through Da Vinci implementation guides: CRD (Coverage Requirements Discovery), DTR (Documentation Templates and Rules), PAS (Prior Authorization Support), PDex (Payer Data Exchange) and HRex (Health Record Exchange).

FHIR payer exchange changes the interaction model. Instead of batch X12 transactions, FHIR APIs can provide real-time eligibility checks, prior-authorization requests with structured documentation, and claims-status queries. However, adoption is uneven: many payers still require X12 for claims submission, and FHIR APIs may be limited to patient-access or provider-access use cases. The engineering reality is hybrid: FHIR for new APIs, X12 for legacy claims, and translation layers where needed.

### 46.3 Prior authorization and utilization management

Prior authorization is one of the most burdensome administrative processes in US healthcare. Clinicians submit requests; payers review; approvals, denials and peer-to-peer reviews follow. Informatics opportunities include: automated eligibility and benefits checks, documentation-requirement discovery (CRD/DTR), structured prior-authorization requests (PAS), clinical criteria libraries (interQual, MCG), and AI-assisted review. The goal is not to eliminate prior authorization but to make it faster, more transparent and less duplicative.

The clinical risk is that utilization management can delay necessary care. Informatics must therefore distinguish **administrative friction** (duplicative paperwork, missing documentation) from **clinical appropriateness review** (evidence-based denial). Metrics should include time-to-authorization, denial rates, appeal rates, peer-to-peer rates and patient harm associated with delays. Automation should reduce administrative burden without weakening clinical review.

### 46.4 Denial management, underpayment and coding integrity

Denials are a major revenue-cycle cost. Common denial reasons include missing prior authorization, incorrect coding, medical-necessity disputes, timely-filing issues and duplicate claims. Informatics supports denial prediction (identifying claims likely to be denied before submission), denial classification (categorizing denial reasons), appeal automation (generating appeal letters with clinical documentation) and root-cause analysis (identifying systemic issues).

Coding integrity is the counterpart: upcoding (billing for more than was done) and downcoding (billing for less) are both compliance risks. Clinical documentation must support code assignment; CDI programs review charts for missed diagnoses and procedures; CAC tools suggest codes from documentation. The informatics challenge is to improve coding accuracy without creating documentation burden or encouraging "note bloat" for billing purposes.

### 46.5 Value-based care and risk adjustment

Value-based contracts shift payment from fee-for-service to outcomes and total cost of care. Informatics supports this through: attribution logic (assigning patients to provider groups), quality measurement (Chapter 45), risk adjustment (adjusting payments for patient complexity), care-gap closure and population health analytics. Risk adjustment is particularly complex: it uses diagnosis codes (HCCs in Medicare Advantage) to predict expected costs; documentation must accurately reflect patient complexity without upcoding. Informatics must reconcile clinical accuracy, coding integrity and payment fairness.

The data infrastructure for value-based care is the same CDW and FHIR APIs described earlier, but the governance is different: attribution rules, quality benchmarks, risk-adjustment models and contract terms are negotiated among payers, providers and regulators. Informatics provides the measurement layer; policy determines the incentives.

### 46.6 Patient financial experience and price transparency

Revenue-cycle informatics increasingly includes the patient's financial experience: estimates, bills, payment plans, financial assistance and price transparency. The No Surprises Act and hospital price-transparency rules require disclosure of standard charges and good-faith estimates for uninsured/self-pay patients. Informatics supports this through chargemaster management, estimate engines, financial-counseling workflows and patient-facing billing portals.

The engineering challenge is accuracy. A price estimate depends on the planned procedure, provider, facility, payer contract, medical necessity and actual utilization; estimates can be wrong if the procedure changes or complications arise. Systems must therefore distinguish estimates from bills, document assumptions and provide appeal pathways. Patient-facing price tools that oversimplify can create confusion or distrust; the goal is transparent, understandable financial information integrated with clinical context.

Payer data exchange also affects patients directly. Payer-to-payer APIs allow patients to move coverage without losing records; patient-access APIs allow patients to see claims alongside clinical data. Integrating claims and clinical data gives patients a fuller picture of care but requires careful reconciliation: claims may lag clinical events, coding may differ from clinical documentation, and prior-authorization data may reveal utilization-management decisions patients should understand.

### 46.7 Interoperability testing and conformance operations

Payer interoperability fails most often at the implementation layer, not the standard layer. A FHIR endpoint may be technically conformant yet clinically unusable: required profiles missing, value sets unbound, search performance inadequate, pagination inconsistent or error semantics unclear. Conformance testing must therefore be **use-case driven**: test the specific workflows the organization needs — eligibility, prior authorization, claims status, patient access — rather than generic API smoke tests.

Operational monitoring is equally important. Payer APIs have uptime, latency and error-rate expectations; production monitoring should track availability, response times, error categories, retry rates and data-quality issues. Interface queues for X12 transactions need the same dead-letter, replay and alerting discipline as clinical interfaces. A denied claim or delayed authorization can become a patient-safety event if it delays necessary care; revenue-cycle telemetry should therefore feed into the same incident-management system as clinical safety events.

Finally, payer interoperability requires **contractual and governance alignment**. APIs may be available but rate-limited, undocumented or subject to change without notice; data-use terms may restrict secondary use; and patient-consent requirements may differ by state or payer. Informatics teams should maintain payer capability inventories, test evidence, data dictionaries and escalation paths so that interoperability is a managed capability rather than an assumed feature.

---

## 47. RESEARCH INFORMATICS AND LEARNING HEALTH SYSTEMS

### 47.1 The research data lifecycle

Research informatics manages data from question to publication: protocol design, regulatory approval, consent, recruitment, data capture, quality control, analysis, reporting and data sharing. In clinical research, data must be **fit for purpose**: it must support the research question, meet regulatory requirements, protect participant privacy and be auditable. The same EHR data used for care may not be suitable for research without additional governance, consent or de-identification.

The research data lifecycle begins with **protocol and consent**. Electronic consent (eConsent) systems capture participant agreement digitally, with version control, comprehension checks and re-consent workflows. Institutional Review Board (IRB) systems manage protocol approval, amendments and continuing review. Clinical trial management systems (CTMS) track enrollment, visits, adverse events and site performance. Electronic data capture (EDC) systems collect structured research data with validation rules, audit trails and query management.

### 47.2 EHR-integrated research and pragmatic trials

Modern trials increasingly use EHR data for recruitment, eligibility screening and outcomes. FHIR APIs enable trial matching: identifying patients who meet inclusion/exclusion criteria for a study. Embedded pragmatic trials use routine care data rather than separate research data collection, reducing burden and improving generalizability. However, EHR data may be incomplete, inconsistently coded or subject to documentation bias; research protocols must specify how EHR data will be validated and supplemented.

The governance challenge is **dual-use data**: the same patient record may support care, quality measurement, research and public health. Consent for research may be broad (future research) or specific (this study only); data use agreements specify permitted purposes; IRB approval may be required for some uses but not others. Informatics must maintain **purpose-bound access** so that research data is not inadvertently used for care decisions or commercial purposes without authorization.

### 47.3 Real-world evidence and federated analytics

Real-world evidence (RWE) uses data from routine care, registries and claims to evaluate treatment effectiveness, safety and comparative effectiveness. OMOP/OHDSI enables federated analytics: the same analysis code runs against multiple OMOP-conformant data sources without centralizing raw data. This preserves privacy while enabling large-scale studies. Challenges include vocabulary mapping (each site's local codes must map to OMOP concepts), data quality variation, temporal alignment and governance of multi-site data use.

FHIR-native research platforms are emerging: research queries execute against FHIR APIs, returning only de-identified or aggregated results. The advantage is alignment with operational data standards; the disadvantage is that FHIR resources may not capture research-specific concepts (e.g., precise adverse-event timing, concomitant medications, protocol deviations). Hybrid approaches — FHIR for identification, specialized research databases for detailed data — are common.

### 47.4 Biospecimens, genomics and data integration

Biospecimen informatics tracks samples from collection to analysis: specimen type, collection time, processing, storage, aliquoting, chain of custody and linkage to clinical data. Genomic data adds scale and complexity: variant calls, expression data, imaging genomics and pharmacogenomics require specialized pipelines and ontologies. Integration with clinical data enables precision-medicine research but raises consent, privacy and incidental-findings issues.

The informatics infrastructure must support **longitudinal linkage**: genomic data linked to phenotypes, treatments and outcomes over time. This requires stable identifiers, consent for future use, data-security controls for genetic information (GINA, GDPR special category) and governance for return of results. As genomic testing becomes routine, the boundary between clinical care and research blurs: a clinically ordered test may generate research-usable data; a research finding may inform clinical care.

### 47.5 The learning health system loop

A learning health system continuously improves care through data: measure outcomes → identify variation → test interventions → evaluate results → update practice. Informatics provides the infrastructure: data capture, analytics, decision support and feedback loops. The loop is not automatic; it requires governance, resources and culture. A sepsis bundle improvement project might use EHR data to identify missed elements, CDS to prompt compliance, outcomes data to evaluate impact and governance to sustain the change. The informatician's role is to close the loop — ensuring that data insights translate into clinical action and that action is measured for effect.

### 47.6 Research ethics, data sharing and governance

Research informatics must reconcile scientific openness with privacy and trust. Data-sharing agreements specify permitted uses, required security controls, attribution requirements and restrictions on re-identification attempts. Public repositories such as dbGaP, controlled-access datasets and federated networks implement different governance models; the choice depends on sensitivity, identifiability and intended use. Genomic data, in particular, may remain identifiable even after removing direct identifiers because relatives can be implicated; consent and governance must account for family-level implications.

Incidental findings create another governance problem. A research genome may reveal a clinically actionable variant unrelated to the study question; a research imaging study may reveal an incidental tumor. Protocols must specify whether and how findings are returned, who bears responsibility for follow-up and how clinical care integrates research discoveries. Informatics supports this through structured findings management, clinician notification workflows and audit trails documenting disclosure decisions.

Finally, research informatics must address **reproducibility**. Analyses should be documented with code, data versions, parameter settings and environment details; results should be interpretable by others. The same rigor applied to clinical safety applies to research: a model trained on biased data, a cohort defined by flawed logic or a missing-data assumption can produce conclusions that mislead clinical practice. Informatics governance therefore extends beyond privacy to **scientific integrity**.

### 47.7 Data quality and provenance in research

Research data quality is stricter than operational data quality because errors propagate into publications and clinical guidelines. A cohort defined by a flawed ICD-code list, a missing-data assumption that ignores informative missingness or a temporal misalignment between exposure and outcome can invalidate a study. Informatics must therefore support **cohort validation**: comparing EHR-derived cohorts against chart review or external sources, measuring sensitivity and specificity of phenotype algorithms and documenting known limitations.

Provenance is equally critical. Research datasets should record data source, extraction date, transformation logic, terminology version and consent scope. If a dataset is reused years later, provenance allows others to assess whether the data still supports the original conclusions. Lineage documentation also supports regulatory inspection and data-sharing agreements: researchers must be able to demonstrate what data were used, how they were obtained and who had access.

Finally, research informatics should support **negative results and null findings**. Data infrastructure often emphasizes successful analyses; less attention is paid to documenting failed approaches, unexpected nulls or replication failures. Preserving these results—through registered reports, data repositories and shared code—improves scientific efficiency and reduces publication bias. Informatics can facilitate this by making analysis pipelines reusable and by supporting negative-result repositories as first-class outputs.

---

## 48. EMERGING HEALTH DATA TYPES AND PLATFORM ARCHITECTURE

### 48.1 The expanding data universe

Health data is expanding beyond traditional clinical records. Emerging types include: continuous physiological waveforms (ECG, EEG, SpO2) from wearables and monitors; medical imaging beyond radiology (pathology whole-slide images, dermatology photos, retinal scans); genomic and multi-omics data; microbiome data; environmental exposures (air quality, temperature, neighborhood deprivation); social determinants (housing instability, food insecurity, transportation barriers); patient-reported outcomes; and unstructured data from audio, video and natural language.

Each new data type requires representation, governance and integration decisions. Waveforms are high-frequency time series requiring specialized storage and analysis; images require DICOM or similar standards; genomic data requires variant annotation and consent frameworks; environmental and social data require linkage methodologies and privacy protections; unstructured data requires NLP or human review. The platform must not assume that "more data" automatically means "better care" — data must be clinically meaningful, quality-assured and actionable.

### 48.2 The health data fabric

The emerging architecture is a **health data fabric**: a governed layer that integrates heterogeneous data sources, enforces access policy, preserves provenance and exposes standardized APIs. Components include: data ingestion (HL7 v2, FHIR, DICOM, file drops, APIs); data normalization (terminology mapping, unit conversion, temporal alignment); data storage (relational, document, time-series, object stores); data governance (consent, access control, audit, retention); and data services (search, analytics, CDS, reporting).

The fabric must support **data contracts**: agreements specifying what data is available, in what format, with what quality, under what terms. A FHIR API may promise Observation resources but not guarantee that all lab results are coded to LOINC; a claims feed may promise CPT codes but not clinical detail. Data contracts make these limitations explicit and testable.

### 48.3 AI-ready data and the boundary with Domain 088

AI-ready data requires standardized concepts, consistent temporality, documented provenance, dense longitudinal coverage and governance for model training and evaluation. Domain 088 covers the algorithms; this domain covers the data substrate. The informatics responsibilities are: ensure data quality (completeness, accuracy, timeliness); standardize representations (terminologies, units, timestamps); document lineage (where data came from, how it was transformed); manage consent (what data can be used for model training); and monitor drift (how data changes over time affect model inputs).

The boundary is important: a FHIR Observation with a LOINC code and UCUM units is AI-ready; a free-text lab result in a scanned PDF is not. The informatician's task is to make data legible to algorithms without losing clinical meaning or violating privacy. This includes de-identification for training, federated learning for privacy-preserving model development, and continuous monitoring for bias and drift.

### 48.4 The future trajectory

Several forces are reshaping health-data infrastructure. **FHIR-native architectures** are replacing HL7 v2/CDA for new integrations; **event-driven exchange** (Subscriptions, TEFCA) moves from batch polling to real-time streams; **patient-mediated exchange** shifts control to patients; **AI-ready data** becomes the expected input format; **post-quantum cryptography** will require re-engineering security layers; and **synthetic data** may enable research without privacy risk. The through-line is that health data is becoming an ecosystem — standards, governance, apps, analytics and clinical workflows all interact — and the informatician's role is to navigate this ecosystem while preserving clinical meaning, patient trust and safety.

### 48.5 Platform economics and sustainability

Health-data platforms are expensive to build and maintain. The economics include licensing (terminology servers, interface engines, analytics platforms), infrastructure (cloud vs on-premise), personnel (interface analysts, terminology specialists, data engineers, privacy officers), governance overhead and continuous change (standards updates, code-system releases, vendor upgrades). Sustainability requires clear prioritization: not every data source, interface or app deserves equal investment.

The platform should be evaluated by **clinical leverage**: does it enable safer care, better outcomes, reduced burden or improved access? A beautiful data lake that no clinician uses is waste; a simple interface that prevents medication errors is high value. Portfolio management (Chapter 40) applies here: data assets should have owners, quality metrics, usage analytics and retirement criteria. Technical debt accumulates when platforms are built for projects rather than enduring capabilities; sustainable architecture invests in reusable services — terminology servers, identity services, consent services, audit infrastructure — rather than one-off pipelines.

Finally, platform governance must balance innovation and stability. New data types and AI applications will arrive faster than governance can review; the platform needs sandbox environments, staged rollout, monitoring and rollback so that innovation does not compromise production safety. The goal is not to slow change but to make change safe, measurable and reversible.

### 48.6 Standards evolution and migration discipline

Health-data standards evolve continuously: FHIR releases add resources and tighten profiles; code systems add concepts and deprecate others; implementation guides version independently; regulatory requirements change on political timelines. Migration is therefore a permanent engineering discipline. Organizations must inventory dependencies, maintain version-aware interfaces, test upgrades in staging environments and communicate breaking changes to downstream consumers.

The practical approach is **semantic versioning** for internal APIs and **capability negotiation** for external standards. A FHIR server should publish a CapabilityStatement declaring supported resources, profiles and operations; clients should adapt rather than assume. For legacy HL7 v2 interfaces, version negotiation and site-specific guides require explicit documentation; for DICOM, transfer syntaxes and SOP classes must be negotiated; for X12, implementation guides define segment usage that varies by payer.

Migration debt accumulates when organizations defer upgrades: a system on FHIR R4 may need R5 features; a terminology server on an old SNOMED release may lack required concepts; an interface engine on HL7 v2.3.1 may struggle with newer message types. The informatics response is to treat standards maintenance as a budgeted capability — with dedicated staff, testing infrastructure and governance — rather than an ad hoc project triggered by a vendor deadline.

---

## 49. REFERENCE ARCHIVE — GLOSSARY, TABLES AND SYNTHESIS

### 49.1 Consolidated glossary

The following terms recur across the treatise and are collected here for reference:

- **ADT** — Admission, Discharge, Transfer; patient-movement events in HL7 v2 and EHR workflows.
- **BCMA** — Barcode Medication Administration; bedside scanning of patient and medication to verify the five rights.
- **C-CDA** — Consolidated Clinical Document Architecture; the XML-based document format used for HIE exchange.
- **CDS** — Clinical Decision Support; rules or services that provide evidence-based guidance at the point of care.
- **CDW** — Clinical Data Warehouse; repository for secondary use of clinical data.
- **CPOE** — Computerized Provider Order Entry; electronic ordering of medications, labs, imaging and procedures.
- **DICOM** — Digital Imaging and Communications in Medicine; standard for medical images and metadata.
- **eCQM** — Electronic Clinical Quality Measure; automated quality measure using EHR data.
- **EHR/EMR/PHR** — Electronic Health Record / Electronic Medical Record / Personal Health Record; related but distinct record concepts.
- **FHIR** — Fast Healthcare Interoperability Resources; modern RESTful standard for health data exchange.
- **HIE** — Health Information Exchange; electronic sharing of health information across organizations.
- **HIPAA** — Health Insurance Portability and Accountability Act; US privacy/security law.
- **HL7 v2/v3** — Health Level Seven messaging standards; v2 is pipe-delimited, v3 is XML/RIM-based.
- **IG** — Implementation Guide; domain-specific profile of a base standard (e.g., US Core, Da Vinci).
- **LOINC** — Logical Observation Identifiers Names and Codes; terminology for laboratory and clinical observations.
- **MPI** — Master Patient Index; enterprise patient-identity management system.
- **NLP** — Natural Language Processing; extraction of structured data from clinical text.
- **OMOP** — Observational Medical Outcomes Partnership; common data model for research.
- **PHI** — Protected Health Information; individually identifiable health data under HIPAA.
- **PGHD** — Patient-Generated Health Data; data from wearables, apps and patient reports.
- **RBAC/ABAC** — Role-Based / Attribute-Based Access Control; authorization models.
- **RWE** — Real-World Evidence; evidence from routine care data.
- **SMART** — Substitutable Medical Applications, Reusable Technologies; OAuth-based authorization for health apps.
- **SNOMED CT** — Systematized Nomenclature of Medicine Clinical Terms; comprehensive clinical terminology.
- **TEFCA** — Trusted Exchange Framework and Common Agreement; US national health-information exchange framework.
- **UCUM** — Unified Code for Units of Measure; standard for unambiguous units.

### 49.2 Standards and code systems table

| Standard | Type | Primary use | Key engineering notes |
|---|---|---|---|
| SNOMED CT | Terminology | Clinical concepts, problems, findings | RF2 release files, post-coordination, refsets, ICD-10-CM mapping |
| LOINC | Terminology | Lab tests, observations, documents | Six-axis model, RELMA terminology server, document codes |
| ICD-10-CM/ICD-11 | Classification | Diagnosis coding, billing, morbidity | Rubric hierarchy, billing-specific distinctions, WHO vs US versions |
| RxNorm | Terminology | Drug normalization | RXCUI, TTY hierarchy, ingredient→product relationships |
| NDC | Identifier | Drug products/packages | 11-digit billing-level code, many NDCs per RxNorm concept |
| CVX | Code set | Vaccines | Compact vaccine codes for immunization registries |
| CPT/HCPCS | Code sets | Procedures/services | AMA-licensed CPT, CMS HCPCS, billing identifiers |
| UCUM | Units | Quantitative results | Unambiguous unit codes for FHIR `valueQuantity` |
| HL7 v2 | Messaging | ADT, orders, results, scheduling | Pipe-delimited, MLLP transport, site-specific guides |
| CDA/C-CDA | Document | Clinical notes, HIE exchange | XML header/body/narrative, LOINC document codes |
| DICOM | Imaging | Images, metadata, workflow | IODs, UIDs, DIMSE/DICOMweb, transfer syntaxes |
| FHIR | API/Resource | Modern exchange | JSON/XML resources, profiles, operations, SMART auth |
| X12 | EDI | Claims, eligibility, remittance | 837/835/270/271/278, segment hierarchies |
| NCPDP SCRIPT | Pharmacy | e-Prescribing | NewRx, RxChange, RxFill, controlled-substance extensions |

### 49.3 Interoperability and regulatory frameworks

**Interoperability levels** (Chapter 7): foundational (transport connectivity), structural (message format agreement), semantic (shared meaning via terminologies), organizational (governance, policy, workflow alignment). Most production exchange achieves structural; semantic remains partial; organizational is the hardest.

**Exchange models**: query-based/federated (XCA, FHIR `$everything`), push-based/aggregated (XDS.b, HIE repository), publish-subscribe (FHIR Subscriptions), directed exchange (Direct, FHIR messaging). TEFCA/QHINs implement hybrid models at national scale.

**Regulatory frameworks**: HIPAA Privacy/Security Rules; HITECH breach notification; 21st Century Cures Act information blocking; ONC certification; CMS interoperability rules; GDPR; EHDS; 42 CFR Part 2; state health-privacy laws; FDA SaMD for clinical AI.

### 49.4 FHIR resource categories

FHIR resources group into domains: patient and demographics (`Patient`, `RelatedPerson`), clinical (`Condition`, `Observation`, `Procedure`, `AllergyIntolerance`, `Immunization`), encounters (`Encounter`, `EpisodeOfCare`), orders (`ServiceRequest`, `MedicationRequest`), results (`Observation`, `DiagnosticReport`), documents (`DocumentReference`, `Composition`), care coordination (`CarePlan`, `CareTeam`, `Consent`), devices (`Device`, `DeviceMetric`), financial (`Coverage`, `Claim`, `ExplanationOfBenefit`), quality (`Measure`, `MeasureReport`), research (`ResearchStudy`, `ResearchSubject`), and infrastructure (`Bundle`, `OperationOutcome`, `CapabilityStatement`, `Subscription`).

### 49.5 Cross-domain synthesis

Domain 087 sits at the intersection of clinical medicine, computer science, data science, law and health policy. It depends on Domains 1–20 for clinical context, 31–35 for diagnostics and imaging data, 66–70 for pharmacology and medication safety, 76–80 for epidemiology and population health, 86 for device integration, 88 for AI algorithms, 89 for telehealth platforms, 92–95 for health policy and regulation, and 96–100 for emerging medicine. Its unique contribution is the **information layer**: the standards, systems, workflows and governance that make health data trustworthy, interoperable and actionable.

The domain's central lesson is that health information systems are **sociotechnical systems**. Technology alone does not improve care; it must be embedded in workflows, governed by policy, staffed by competent users and continuously improved through data. The informatician's role is to translate clinical reality into computable representations without losing clinical meaning — and to ensure that the systems built on those representations remain safe, equitable and trustworthy as they scale.

### 49.6 Canonical references and further reading

This treatise synthesizes standards and literature from: HL7 International (FHIR, CDA, v2/v3), NLM (SNOMED CT, LOINC, RxNorm, UCUM), CMS (ICD-10-CM, quality measures), CDC (CVX, public-health reporting), NCPDP (pharmacy standards), DICOM/NEMA (imaging), IHE (implementation profiles), ONC (certification, information blocking), AHRQ (patient safety), ECRI and ISMP (health-IT hazards), OHDSI/OMOP (research data model), and peer-reviewed literature on EHR safety, alert fatigue, implementation science and health-data privacy. For primary-source detail, consult the standards bodies' official specifications, implementation guides and testing tools; for safety evidence, consult AHRQ PSO Common Formats, ECRI hazards reports and ISMP guidelines; for research methods, consult OHDSI documentation and the NIH Clinical and Translational Science Awards literature.
