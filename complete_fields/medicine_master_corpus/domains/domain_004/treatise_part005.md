---
title: "DOMAIN 04 — MEDICAL TERMINOLOGY, NOMENCLATURE AND CLASSIFICATION SYSTEMS"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_004/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "I — Foundations of Medical Science"
domain: 04 of 100
status: "IN PROGRESS — Part 005 (continues Parts 001–004)"
---
# DOMAIN 04 — MEDICAL TERMINOLOGY, NOMENCLATURE AND CLASSIFICATION SYSTEMS

## Treatise — Part 005: Clinical Trial Nomenclature, Adverse-Event Terminology, Medical Device Identifiers, and Sector-Specific Vocabularies

**Department:** I — Foundations of Medical Science
**Domain:** 04 of 100
**Status:** IN PROGRESS — Part 005 (continues Parts 001–004)

---






## 25. CLINICAL TRIAL NOMENCLATURE AND REGISTRIES

### 25.1 The language of the trial as a speech act

A clinical trial is not merely an experiment; it is a *speech act* — a structured promise made to regulators, ethics committees, participants, and the scientific community about what will be done, measured, and reported. The vocabulary of trials is therefore unusually performative: terms like *eligibility criteria*, *primary endpoint*, and *informed consent* are not descriptions of things but commitments about procedure. When a protocol says "the primary endpoint is overall survival," it is making a claim that binds the investigators to measure and report that outcome and constrains how the results may be interpreted.

This performative character distinguishes trial terminology from ordinary clinical nomenclature. A diagnosis code describes a state of the world; a trial term describes an agreement. Misunderstanding this distinction leads to the common error of treating protocol language as merely technical when it is in fact contractual — protocol deviations, amendments, and endpoint changes are all breaches or renegotiations of a linguistic commitment.

### 25.2 Trial registries and their identifier schemes

The modern clinical-trial ecosystem is built on public registries that assign unique identifiers and require prospective registration:

- **ClinicalTrials.gov (NCT numbers)** — the US National Library of Medicine registry, launched 2000 under the FDA Modernization Act of 1997. Every trial receives an **NCT identifier** (e.g., NCT01234567): an eight-digit serial preceded by "NCT." The number is permanent and is now effectively the global default identifier — even non-US trials commonly register there for discoverability. Registration requires 80+ data elements covering design, eligibility, outcomes, and contacts; since 2017 results reporting is mandatory for applicable trials, and unreported results are publicly flagged.
- **WHO International Clinical Trials Registry Platform (ICTRP)** — an aggregator, not a registry: it searches across primary registries (ClinicalTrials.gov, EU Clinical Trials Register, ISRCTN, ANZCTR, ChiCTR, CTRI, IRCT, JPRN, ReBec, and others) rather than assigning its own identifiers. ICTRP is the canonical *search interface* for the trial literature.
- **ISRCTN** — the International Standard Randomised Controlled Trial Number, assigned by the UK-based ISRCTN registry. An ISRCTN number (e.g., ISRCTN12345678) is assigned before randomization begins and is the standard citation for RCTs in many non-US contexts, particularly UK-funded trials.
- **EU Clinical Trials Register / EU CTR** — the European Union's registry under the Clinical Trials Regulation (EU) No 536/2014, which took effect in January 2022. It uses **EudraCT numbers** historically and now assigns CTIS identifiers. The EU system is notable for mandating *summary results* publication within one year of trial end for all trials conducted in the EU — a transparency requirement stronger than the US rule in some respects.
- **ChiCTR (China), CTRI (India), IRCT (Iran), JPRN (Japan), ReBec (Brazil), DRKS (Germany), TCTR (Thailand), CRiS (Korea), PACTR (South Africa)** — national and regional registries of varying completeness. Coverage is uneven: trials from low- and middle-income countries are systematically under-registered, which biases the discoverable trial literature toward wealthy nations.

**Registration coverage and its politics.** Despite near-universal norms, registration remains incomplete and strategically manipulated. Trials with positive results are more likely to be registered and published than negative ones; "registry-first" publication strategies allow sponsors to stake claims on research questions before results exist; and some registries accept retrospective or minimal records that technically satisfy the letter of ICMJE requirements while defeating their purpose. The vocabulary of registration quality — *prospective*, *retrospective*, *results-reported*, *terminated*, *withdrawn* — is itself contested: a registry entry marked "completed" may conceal unpublished results, and a "withdrawn" trial may conceal a failed drug. WHO ICTRP's aggregate statistics, and initiatives like COMPare (which audits trial protocols against publications to detect selective reporting), exist precisely because registration vocabulary is necessary but not sufficient for transparency.

**FDAAA 801 and results reporting.** The Food and Drug Administration Amendments Act of 2007 (FDAAA) §801 mandated results reporting for applicable US trials within 12 months of completion (24 months for device trials). The statutory vocabulary — *applicable clinical trial*, *primary completion date*, *study completion date*, *results first posted* — has become a compliance lexicon enforced through civil monetary penalties. Trials registered before the statute's effective date are "grandfathered" out; the boundary vocabulary itself shapes which trials count as reportable.

**National and regional registry divergence.** The US NCT system dominates by volume but is not the only authority: the EU CTR's CTIS system, ISRCTN's pre-randomization assignment, and national registries like ChiCTR and CTRI assign identifiers under different rules and timelines. A single multinational trial may hold multiple identifiers (an NCT number and a EudraCT number) that are not cross-referenced — a nomenclatural fragmentation problem analogous to the ICD national-modification problem, but at the level of research governance rather than disease classification.

**Prospective registration** — registering the trial before the first participant is enrolled — is the ethical and scientific norm established by the Declaration of Helsinki and enforced by journals (ICMJE requires registration as a condition of publication). Its purpose is to prevent selective reporting: a trial registered prospectively commits the investigators to report what they said they would measure, making outcome-switching detectable. Retrospective registration (after results are known) is a recognized red flag for publication bias.

### 25.3 Trial phase and design vocabulary

**Phases.** The phase system is a regulatory classification of a trial's position in drug development, codified in FDA and EMA guidance:

- **Phase 0 (exploratory IND)** — microdose or subtherapeutic dosing in ~10–15 participants to study pharmacokinetics; not efficacy trials.
- **Phase I** — first-in-human safety and dosing; typically 20–100 healthy volunteers (or patients for oncology/cytotoxic drugs); dose-escalation designs; primary endpoint is safety/tolerability and maximum tolerated dose.
- **Phase II** — preliminary efficacy and dose-finding; typically 100–300 participants; may be randomized and controlled.
- **Phase III** — pivotal efficacy trials; large (hundreds to thousands), randomized, controlled; designed to support regulatory approval. A **pivotal trial** is the specific Phase III study that provides the primary evidence for approval.
- **Phase IV** — post-marketing surveillance; studies conducted after approval to detect rare or long-term adverse effects and expand indications.

**Design terms.** Trials are described along several orthogonal axes:

- **Adaptive designs** — already noted above; their vocabulary (*interim analysis*, *futility analysis*, *alpha spending*, *group sequential design*, *sample size re-estimation*) encodes statistical machinery for modifying trials mid-course. The Data Monitoring Committee (DMC/DSMB) — the independent body that reviews accumulating safety and efficacy data — has its own operational vocabulary (*unblinded review*, *stopping boundary*, *futility boundary*) that is largely opaque to participants and even to most investigators.
- **Enrollment terminology** — *screening*, *screen failure*, *enrollment*, *randomization*, *allocation* are distinct events with distinct counts; *intent-to-screen* vs. *intent-to-treat* populations; *per-protocol* vs. *modified ITT*; *evaluable population* — the analysis-population vocabulary is a frequent source of regulatory dispute because results can change materially depending on which population term is invoked.
- **Trial status vocabulary** — *recruiting*, *active, not recruiting*, *completed*, *terminated*, *suspended*, *withdrawn*, *enrolling by invitation*, *unknown status* — the registry status vocabulary encodes trial lifecycle in ways that affect evidence synthesis (a "terminated" trial with results is different from one without).
- **Interventional vs. observational** — interventional trials assign an intervention (drug, device, procedure); observational studies (cohort, case-control, cross-sectional) do not. Registry records must declare which.
- **Randomized controlled trial (RCT)** — participants are randomly allocated to intervention and control arms; the "controlled" element requires a comparator (placebo, standard of care, or active control). **Cluster-randomized** trials randomize groups (clinics, communities) rather than individuals.
- **Blinding/masking** — *single-blind* (participant unaware), *double-blind* (participant and investigator unaware), *triple-blind* (adds outcome assessor or data analyst). The term *blinded* is preferred over *masked* in US usage; *masking* is the preferred synonym in FDA documents to avoid confusion with physical masks — a small terminological divergence between academic and regulatory registers.
- **Allocation concealment** vs. blinding — allocation concealment (hiding the randomization sequence until assignment) is methodologically distinct from blinding and is the more important bias-control; confusing the two is a known methodological error that trial terminology does not help resolve.
- **Parallel-group vs. crossover vs. factorial vs. adaptive designs** — crossover trials have each participant receive both interventions in sequence; factorial trials test two interventions simultaneously in a 2×2 design; adaptive trials allow pre-specified modification of design parameters based on accumulating data (increasingly common but requiring careful statistical governance).
- **Intention-to-treat (ITT)** vs. per-protocol analysis populations — ITT analyzes all randomized participants in their assigned arm regardless of adherence; per-protocol analyzes only those who completed treatment as assigned. These are analysis-population terms that determine how results may be reported and are a frequent source of outcome-switching disputes.

### 25.4 The cast and setting of trial vocabulary

- **Sponsor** — the individual or organization that initiates and is responsible for the trial (usually a pharmaceutical company, academic institution, or government agency). The sponsor holds the **Investigational New Drug (IND)** application (US) or **Clinical Trial Application (CTA)** (EU) authorizing human testing.
- **Contract Research Organization (CRO)** — a commercial entity contracted by the sponsor to manage trial operations; the rise of CROs created a distinct professional vocabulary (site initiation visit, monitoring visit, source data verification) that is largely invisible to patients.
- **Principal Investigator (PI)** — the clinician-scientist responsible for a trial site; **sub-investigators** are delegated team members. **Site** refers to the physical location; **multicenter/multisite** trials span institutions.
- **Ethics review** — **Institutional Review Board (IRB)** in the US, **Research Ethics Committee (REC)** or **Ethics Committee (EC)** elsewhere; the **Declaration of Helsinki** and **ICH-GCP** (Good Clinical Practice) are the governing normative texts. **Informed consent** is the process; the **informed consent form (ICF)** is the document; **assent** is the affirmative agreement of a minor or cognitively impaired participant.
- **Protocol, amendments, deviations** — the protocol is the governing document; a **protocol amendment** is a prospective change; a **deviation** (or violation) is an unplanned departure, graded by severity; a **serious breach** is a deviation likely to affect participant safety or trial integrity and must be reported to regulators and ethics committees.
- **Expanded access / compassionate use / named-patient programs** — mechanisms for pre-approval access to investigational drugs outside trials; terminology varies by jurisdiction (US "expanded access," EU "compassionate use," UK "specials" schemes) — a genuine transnational terminological divergence.
- **Orphan drug designation** — regulatory status for drugs targeting diseases affecting <200,000 people in the US (or <5 in 10,000 in EU); **breakthrough therapy**, **fast track**, **priority review**, **accelerated approval** are distinct FDA expedited-program designations with different criteria — frequently conflated in press coverage. **Accelerated approval** is based on a surrogate endpoint and requires post-marketing confirmatory trials — the *accelerated approval → confirmatory trial* pathway has its own vocabulary (*confirmatory trial*, *post-marketing requirement*, *surrogate endpoint validation*) that encodes the conditional nature of the approval.

The trial lexicon thus comprises three fused vocabularies: the *scientific* (design, endpoints, analysis), the *regulatory* (phases, approvals, deviations), and the *ethical* (consent, IRB, Helsinki). Each has its own authority and its own failure modes, and the same word — *endpoint*, *sponsor*, *serious* — means precisely different things in each register.

---

## 26. OUTCOME AND ADVERSE-EVENT TERMINOLOGY

### 26.1 Endpoints: what a trial promises to measure

**Endpoints** are the predefined outcome variables that determine whether a trial succeeds. Their terminology is a contract within a contract:

- **Primary endpoint** — the outcome on which the trial's success is judged; there should be exactly one (multiple primary endpoints require multiplicity adjustment). Choosing it is the single most consequential scientific decision in trial design, because it defines what "works" means.
- **Secondary endpoints** — additional outcomes measured and reported but not formally powering the success claim; susceptible to selective reporting if not prespecified.
- **Exploratory endpoints** — hypothesis-generating outcomes without confirmatory intent.
- **Composite endpoints** — a combined outcome (e.g., "major adverse cardiovascular events" = cardiovascular death + myocardial infarction + stroke) used when single events are too rare; composites trade statistical power for interpretability, since a treatment may reduce one component while increasing another.
- **Surrogate endpoints** — laboratory or imaging measures (e.g., tumor shrinkage, HbA1c, blood pressure) presumed to predict clinical benefit; the **surrogate endpoint validation** problem — whether the surrogate truly predicts the clinical outcome — is one of the deepest controversies in trial methodology, famously illustrated by the withdrawal of rosiglitazone and the discordance between surrogate and clinical outcomes in many oncology and cardiovascular trials.
- **Patient-reported outcomes (PROs)** — outcomes measured directly from patients without clinician interpretation (symptoms, function, quality of life); increasingly required by FDA for labeling claims and central to the shift toward patient-centered endpoints.
- **Clinical outcomes** — death, hospitalization, disease progression, and other events meaningful to patients; the gold standard against which surrogates are validated.

**Bias and validity vocabulary.** Trial methodology has its own lexicon of threats: *selection bias*, *performance bias*, *detection bias*, *attrition bias*, *reporting bias*, *publication bias*, *spin* — each term names a specific mechanism by which trial results can be distorted. The CONSORT statement (Consolidated Standards of Reporting Trials) and its extensions (CONSORT-AI, CONSORT-SPI, CONSORT-PRISMA) codify the reporting vocabulary; PRISMA (Preferred Reporting Items for Systematic Reviews and Meta-Analyses) governs the evidence-synthesis layer. These reporting standards are nomenclatural in function: they define the terms in which trial results must be described, and deviations from them are detectable forms of noncompliance.

**Multiplicity** — the statistical problem of testing many endpoints — generates its own vocabulary: *family-wise error rate*, *false discovery rate*, *hierarchical testing*, *gatekeeping procedures*. These terms encode the regulatory acceptance that testing many outcomes guarantees false positives unless controlled.

### 26.2 MedDRA: the adverse-event thesaurus

**MedDRA** (Medical Dictionary for Regulatory Activities) is the internationally agreed-upon terminology for adverse-event reporting in clinical trials and post-marketing surveillance, developed under ICH (International Council for Harmonisation) sponsorship and maintained commercially. Its structure is a five-level hierarchy:

- **System Organ Class (SOC)** — 27 top-level groupings by organ system (e.g., Cardiac disorders, Nervous system disorders, General disorders and administration site conditions). SOCs are the coarsest level and appear on every regulatory safety report.
- **High Level Group Term (HLGT)** and **High Level Term (HLT)** — intermediate clinical groupings; e.g., HLT "Cardiac arrhythmias" under HLGT "Cardiac rhythm and conduction" under SOC "Cardiac disorders."
- **Preferred Term (PT)** — the level at which adverse events are typically coded and reported; there are ~27,000 PTs. A PT is a "preferred" term because it is the standardized label for a concept, chosen for clinical specificity and consistency.
- **Lowest Level Term (LLT)** — ~110,000 granular terms that link to PTs (e.g., LLT "myocardial infarction" → PT "myocardial infarction"; LLT "heart attack" → PT "myocardial infarction"). LLTs allow capture of the literal term used in a report while coding to the standardized PT.

**MedDRA's design implications for nomenclature:**

- **MedDRA term selection and coding rules.** Coding an adverse event to MedDRA is not mechanical: the reporter's literal term must be mapped to the most specific appropriate LLT, which then rolls up to a PT. Ambiguity is common — "heart attack" could code to PT "myocardial infarction" or PT "cardiac arrest" depending on context; "rash" has dozens of LLTs under different PTs. MedDRA provides coding rules and a browser tool, but coding remains a judgment act, and inter-coder agreement studies show substantial variability. This is the controlled-vocabulary problem (Part 003 §15) in its most demanding form: safety data cannot tolerate the ambiguity that clinical narrative tolerates, yet the events themselves are often described in ambiguous language.

**MedDRA and ontology.** A recurring informatics error is treating MedDRA as an ontology: its levels are *statistical and display groupings*, not logical subsumption. A PT's SOC placement reflects reporting convention, not necessary-and-sufficient membership; a PT can appear under multiple SOCs in different contexts. OWL-ifying MedDRA produces a formally valid but semantically misleading artifact — the hierarchy looks like subsumption but functions as faceted classification. The correct computational treatment is as a *thesaurus with polyhierarchy*, not an ontology.

**Versioning twice yearly** (March and September) means that coded data are version-dependent — the same adverse event report coded under MedDRA 25.0 vs. 27.1 may use different PTs. This is a recognized interoperability problem: regulatory databases must record the MedDRA version alongside every coded term.
- **Hierarchy is not ontology.** MedDRA's levels are *display and statistical groupings*, not logical subsumption — a PT's SOC placement reflects reporting convention, not necessary-and-sufficient membership. Treating MedDRA as a true ontology (e.g., in OWL) is a category error that informatics literature has had to correct.
- **Preferred terms vs. literal terms.** The LLT→PT linkage preserves the reporter's literal language while enabling aggregation — a pragmatic solution to the controlled-vocabulary-vs-free-text problem (cf. Part 003 §15) applied to safety data.
- **Standardized MedDRA Queries (SMQs)** — predefined groupings of PTs for specific adverse-event topics (e.g., "cardiac arrhythmias," "hepatic disorders"). SMQs are algorithmic queries over the PT set, not new terms; they exist to solve the problem that a safety signal may be distributed across multiple PTs within an SOC.

### 26.3 CTCAE: grading toxicity

**CTCAE** (Common Terminology Criteria for Adverse Events), now jointly maintained by NCI, CTEP, and DCTD, grades adverse-event *severity* on a 1–5 scale:

- **Grade 1** — mild; asymptomatic or mild symptoms; clinical or diagnostic observations only; intervention not indicated.
- **Grade 2** — moderate; minimal, local or noninvasive intervention indicated; limiting instrumental ADL.
- **Grade 3** — severe or medically significant but not immediately life-threatening; hospitalization or prolongation indicated; disabling; limiting self-care ADL.
- **Grade 4** — life-threatening consequences; urgent intervention indicated.
- **Grade 5** — death related to the adverse event.

CTCAE v5.0 (2017) and v6.0 (2024 draft/implementation) organize terms under **28 System Organ Classes** and provide ~800 terms with grade-specific definitions. Crucially, CTCAE grades *severity* (clinical impact), not *seriousness* (regulatory criteria) — a frequent and consequential confusion: a Grade 3 event may not be "serious" in the regulatory sense (e.g., not requiring hospitalization), and a Grade 2 event may be serious if it causes disability.

**CTCAE evolution and PRO-CTCAE.** CTCAE v5.0 (2017) refined v4.0's terminology and added terms; v6.0 (2024) further revised grades and added ~140 new terms while attempting to harmonize with MedDRA coding. **PRO-CTCAE** (Patient-Reported Outcomes version of CTCAE) extends the grading system to patient self-report — recognizing that clinician-graded toxicity systematically underestimates patient experience. The PRO-CTCAE vocabulary is a deliberate attempt to bridge the clinician-patient language gap identified in Part 004 §23, applied to adverse-event reporting.

**CTCAE vs. MedDRA serve different functions:** CTCAE provides graded, trial-specific severity terms for protocol-defined toxicity reporting; MedDRA provides the regulatory coding vocabulary for aggregate safety analysis. Trials typically collect CTCAE grades at the site and code to MedDRA for submission — two vocabularies operating on the same events.

### 26.4 Seriousness, causality, and related vocabulary

- **Serious adverse event (SAE)** — regulatory term: death, life-threatening, hospitalization or prolongation, disability or permanent damage, congenital anomaly/birth defect, or other medically important event. Seriousness is defined by *outcome*, not severity.
- **Adverse drug reaction (ADR)** vs. **adverse event (AE)** vs. **adverse drug event (ADE)** — subtle distinctions: an AE is any untoward medical occurrence temporally associated with treatment; an ADR implies causal relationship; an ADE (WHO/USP terminology) covers harm from drugs including errors and non-compliance. The terms are used inconsistently across jurisdictions — a genuine terminological hazard.
- **Expectedness** — whether the event is listed in the investigator's brochure or labeling; determines reporting timelines to regulators ( expedited vs. periodic reporting).
- **Causality assessment** — FDA categories (related, probably related, possibly related, probably not related, not related, cannot be assessed) vs. WHO-UMC categories (certain, probable, possible, unlikely, conditional/unclassified, unassessable/unclassifiable) vs. Naranjo score. Three competing causality vocabularies coexist in pharmacovigilance — a documented source of inter-rater disagreement and regulatory inconsistency.
- **Signal detection** — pharmacovigilance terms (*disproportionality analysis*, *reporting odds ratio*, *PRR*, *MGPS*, *BCPNN*) name the statistical methods by which rare adverse events are detected in spontaneous-report databases; the vocabulary encodes the epistemology of post-marketing safety surveillance. **EudraVigilance** (EU) and **FAERS** (US FDA Adverse Event Reporting System) are the two largest spontaneous-report databases; their coding to MedDRA enables cross-jurisdictional signal detection but their national reporting requirements differ, creating coverage asymmetries.
- **Risk-management vocabulary** — *Risk Evaluation and Mitigation Strategy (REMS)*, *boxed warning*, *contraindication*, *black box warning*, *Dear Healthcare Provider letter*, *field alert* — the vocabulary of post-approval safety action encodes graduated regulatory responses to identified risks. A boxed warning is not merely a label; it is a regulatory instrument that restricts prescribing, mandates monitoring, or requires patient counseling — the nomenclature carries legal force.
- **Pharmacovigilance terms** — *signal*, *signal validation*, *causal inference*, *dechallenge/rechallenge*, *positive dechallenge* (event resolves when drug stopped), *positive rechallenge* (event recurs when drug restarted) — the vocabulary of causality assessment in spontaneous reports. The *dechallenge/rechallenge* paradigm is the clinical gold standard for causality but is rarely feasible in practice, creating a gap between the vocabulary's ideal and its application.

The safety vocabulary is thus a *layered* system: CTCAE at the bedside (graded severity), MedDRA in the middle (coded terms for analysis), and regulatory seriousness/causality at the top (reporting obligations). Confusing layers — treating a MedDRA PT as if it were a severity grade, or a CTCAE grade as if it were a MedDRA term — is a known source of data corruption in clinical databases.

---

## 27. MEDICAL DEVICE NOMENCLATURE

### 27.1 What counts as a device

The regulatory definition of a medical device varies by jurisdiction but converges on a functional criterion: an article *intended* for diagnosis, prevention, monitoring, treatment, or alleviation of disease, injury, or disability, without achieving its principal action by pharmacological, immunological, or metabolic means. This negative definition — devices are defined by what they are *not* (drugs) — creates a boundary zone populated by **combination products** (drug-device, biologic-device) whose nomenclature is contested territory. **Software as a Medical Device (SaMD)** — software intended for a medical purpose — is the fastest-growing boundary category, with the IMDRF (International Medical Device Regulators Forum) issuing working definitions that member regulators (FDA, EMA, Health Canada, TGA) implement with varying fidelity.

### 27.2 GMDN: the device nomenclature

**GMDN** (Global Medical Device Nomenclature), maintained by the GMDN Agency, is the international nomenclature for medical devices — the device-world analog of SNOMED CT's clinical coverage. Its structure:

- **~8,000+ terms** organized in a hierarchy of **categories** (broad groupings like "Implants," "Diagnostic equipment"), **terms** (the assignable level), and **synonyms** (alternative names linked to terms). A term may belong to multiple categories — polyhierarchy reflecting the multiple ways a device can be classified.
- **Single-attribute model** — each term has a set of **attributes** (e.g., "sterile," "single use," "implantable," "powered") that define it; the attributes enable aggregation and are increasingly used for regulatory analytics.
- **GMDN coding rules** — a device may have only one "preferred" GMDN term (the most specific applicable), with other applicable terms recorded as "also classified as"; the coding rules determine granularity and affect regulatory analytics.
- **Licensing and access** — GMDN is freely available for regulatory use but licensed for commercial application; its adoption is mandatory in some jurisdictions (Australia requires GMDN codes in ARTG registrations; EU EUDAMED incorporates GMDN as its device nomenclature) while optional elsewhere.
- **GMDN vs. national vocabularies** — GMDN does not replace national device classifications; FDA product codes, EU GMDN-based EUDAMED codes, and Health Canada device classes overlap but do not map one-to-one. The GMDN Agency publishes mapping tables but they are incomplete and jurisdiction-specific.

GMDN's limitations mirror those of other nomenclatures: term granularity is uneven across specialties (orthopedic implants are finely subdivided; digital health tools are not), national regulatory vocabularies (FDA product codes) overlap but do not map cleanly to GMDN, and the nomenclature lags the device market — novel device categories (AI diagnostics, 3D-printed implants) create naming gaps that manufacturers fill with proprietary terminology until standards catch up.

### 27.3 UDI: the device identifier system

The **Unique Device Identifier (UDI)** system, mandated by FDA (2013) and harmonized internationally (EU MDR/IVDR, Health Canada, TGA), requires every medical device to bear a unique code on its label:

- **UDI-DI (Device Identifier)** — the permanent, device-specific portion identifying the *model/version* of the device; assigned by an FDA-accredited issuing agency (**HIBCC**, **ICC**, or **GS1** — three competing standards bodies whose identifier formats differ but all conform to ISO/IEC 15459).
- **UDI-PI (Production Identifier)** — the variable portion identifying production information: **lot number**, **serial number**, **manufacturing date**, **expiration date**. A UDI-DI is constant for a product model; the PI changes per unit.
- **Label vs. AIDC** — UDIs appear in human-readable form and in **Automatic Identification and Data Capture (AIDC)** formats (barcodes, QR codes, RFID); the AIDC version enables scanning at point of care.
- **Direct marking** — UDIs may be applied directly to the device surface (etched, embossed, or printed) when label space is insufficient; the "direct mark exemption" allows manufacturers to omit certain PI elements from the label if they are conveyed via direct marking.
- **What's New (WN) and Replacement** — manufacturers may update the "what's new" content (IFU, labeling) without changing the UDI-DI if the change doesn't affect safety/effectiveness; a new UDI-DI is required for changes that do.
- **GUDID** — the FDA's Global Unique Device Identification Database, publicly searchable by UDI-DI, containing device attributes, labeling, and GMDN-adjacent categorization. The GUDID is the device world's closest analog to a terminology service: it resolves UDI-DI → device attributes → regulatory classification.

The UDI system is notable as a nomenclature designed for *traceability* rather than *classification*: it identifies *this specific unit* rather than *this type of thing*. This is a fundamentally different naming philosophy from ICD (classify the disease), LOINC (name the test), or GMDN (name the device type) — UDI names the individual artifact, enabling recall tracking and adverse-event attribution at unit granularity.

### 27.4 Device classification and regulatory vocabulary

- **FDA classes I–III** — risk-based classification: Class I (low risk, general controls), Class II (moderate, special controls), Class III (high, premarket approval). Each device also has a **product code** — a three-character alphanumeric FDA classification code (e.g., "FMY" for powered upper limb prosthesis) that is the operative nomenclatural unit for regulatory tracking, distinct from GMDN.
- **Regulatory pathways** — **510(k)** (substantial equivalence to a predicate device), **PMA** (premarket approval for Class III), **De Novo** (novel low-to-moderate risk devices), **HDE** (humanitarian device exemption for rare diseases). Each pathway has its own vocabulary of requirements. The **predicate device** concept — demonstrating substantial equivalence to a legally marketed device — is a nomenclatural construct: it names a regulatory relationship, not a technical similarity, and has been criticized for enabling "predicate creep" where incremental modifications accumulate without adequate safety evaluation.
- **Special controls** — Class II devices may have device-specific controls (performance standards, postmarket surveillance, patient registries, labeling) that constitute a device-type nomenclature within the classification system.
- **EU MDR/IVDR classes** — European classification uses rules-based assignment to classes I, IIa, IIb, III (and IVD classes A–D), with **Notified Bodies** performing conformity assessment — a different institutional vocabulary from FDA's. The EU **EUDAMED** database integrates device registration, UDI, vigilance, and market surveillance data — the device world's closest analog to a unified nomenclatural infrastructure.
- **MAUDE** — the FDA's Manufacturer and User Facility Device Experience database for adverse-event reporting; **MDR (Medical Device Reporting)** is the mandatory reporting system. The vocabulary of device safety (*malfunction*, *injury*, *death*, *near miss*, *use error*) parallels but does not map onto drug adverse-event terminology — a "malfunction" is not an "adverse event" in the drug sense, and the reporting thresholds differ.
- **ISO standards** — ISO 13485 (quality management), ISO 14971 (risk management), ISO 15223-1 (symbols used on labels), ISO 20417 (UDI labeling) — the standards vocabulary for device nomenclature and labeling is a separate layer from regulatory nomenclature, creating a three-layer system (ISO technical, GMDN type-level, UDI unit-level) that must be kept aligned.
- **IMDRF** — the International Medical Device Regulators Forum publishes harmonized guidance (GHTF documents) that attempt to align nomenclature across regulators; its **nomenclature initiative** is the closest thing to a global device terminology standard, but it is guidance, not mandate.

The device nomenclature ecosystem is thus fragmented across *three* overlapping systems: GMDN (global type-level nomenclature), UDI (unit-level identification), and national product codes (regulatory classification). A single device may have a GMDN term, a UDI-DI, and multiple FDA product codes — none of which map one-to-one. This is the nomenclatural equivalent of the SNOMED-ICD mapping problem (Part 003 §16), but with less mature harmonization infrastructure.

---

## 28. SECTOR-SPECIFIC VOCABULARIES: TRANSFUSION, DENTAL, VETERINARY, AND TRADITIONAL MEDICINE

### 28.1 Transfusion medicine: ISBT 128

Blood transfusion uses one of the most operationally precise nomenclatural systems in medicine — **ISBT 128** (International Society of Blood Transfusion Standard 128), a barcode-enabled coding standard for blood products:

- **Donation Identification Number (DIN)** — a unique number assigned to each blood donation, encoded in the product label; the DIN links the physical unit to the donor record, enabling traceback and lookback (identifying recipients of a donation later found to be infectious).
- **Product codes** — ISBT 128 defines codes for blood components (red cells, platelets, plasma, granulocytes) and derivatives, with modifiers for processing (leukocyte-reduced, irradiated, volume-reduced, washed). The coding is hierarchical and machine-readable — designed for barcode scanning at bedside, not human lookup.
- **Blood group coding** — ABO and Rh are encoded in the DIN structure itself, enabling point-of-care verification that the unit matches the patient.
- **Crossmatch and compatibility testing** — terms like *electronic crossmatch*, *immediate spin*, *antibody screen*, *direct antiglobulin test (DAT/Coombs)* name the compatibility-testing procedures; *type and screen* is the common pre-transfusion workup. The *electronic crossmatch* — computer-based compatibility verification without serologic crossmatch — is a nomenclatural shift: it replaces a laboratory procedure term with a computational one, reflecting the automation of blood-bank safety.
- **Transfusion reactions** — vocabulary distinguishes *acute hemolytic transfusion reaction* (immediate, antibody-mediated), *delayed hemolytic transfusion reaction* (days later, anamnestic response), *febrile non-hemolytic reaction*, *transfusion-related acute lung injury (TRALI)*, *transfusion-associated circulatory overload (TACO)*, *transfusion-associated graft-versus-host disease (TA-GVHD)*, and *transfusion-transmitted infection* — each term encodes a distinct mechanism and reporting pathway.
- **Lookback and traceback** — *lookback* is the recipient-side investigation when a donor is later found infectious; *traceback* is the donor-side identification of all recipients of a specific unit; the DIN system makes both mechanically possible, a nomenclatural capability that free-text records could not provide.
- **Massive transfusion protocol (MTP)** — the standardized response to hemorrhagic shock requiring large-volume transfusion; the terminology encodes the operational sequence (activation, ratio-based component delivery, laboratory monitoring).

ISBT 128 is distinctive as a nomenclature designed for *zero-error* operation: the codes are short, machine-readable, and structured to prevent the transcription errors that plagued earlier free-text blood-bank records. It represents the extreme end of the controlled-vocabulary spectrum — maximal constraint, minimal ambiguity, at the cost of human readability.

### 28.2 Dental terminology

Dentistry maintains parallel nomenclatural systems:

- **CDT (Current Dental Terminology)** — the ADA's procedure coding system, analogous to CPT for medicine; five-character alphanumeric codes (e.g., D0120 for periodic oral evaluation) organized by service category. CDT is a *procedure* nomenclature, not a disease nomenclature.
- **ICD-DA (ICD for Dentistry and Stomatology)** — WHO's dental adaptation of ICD, now incorporated into ICD-11's dental extension; classifies dental diseases (caries, periodontitis, pulpitis) with codes that parallel but do not always align with medical ICD codes.
- **SNODENT** — the Systematized Nomenclature of Dentistry, an OWL-based ontology covering dental anatomy, procedures, and findings; the dental world's SNOMED CT analog.
- **FDI tooth numbering** — the FDI World Dental Federation notation (quadrant 1–4, tooth 1–8) is the international standard for identifying teeth; the US Universal Numbering System (1–32) is a competing national standard — a genuine transnational nomenclatural divergence analogous to ICD national modifications.
- **Dental specialty vocabulary** — *periodontics*, *endodontics*, *prosthodontics*, *oral and maxillofacial surgery*, *orthodontics*, *oral pathology*, *oral medicine* have their own diagnostic and procedural terminologies that overlap but do not fully map onto medical specialties. The dental procedure vocabulary is unusually granular — CDT codes specify not just the procedure but the tooth number, surfaces involved, and materials used — reflecting dentistry's surgical-precision operational model.
- **Dental disease nomenclature** — *caries* (cavity), *periodontitis*, *pulpitis*, *periapical abscess*, *malocclusion*, *temporomandibular disorder (TMD)* — dental disease names often use Latin/Greek roots distinct from medical terminology (*caries* from Latin *caries* = decay; *periodontitis* from Greek *peri-* + *odont-* + *-itis*). The ICD-DA adaptation preserves these terms within the ICD framework, creating a hybrid vocabulary.

### 28.3 Veterinary terminology

Veterinary medicine adapts human medical nomenclature with species-specific modifications:

- **VETID** — Veterinary Terminology, maintained by the American Veterinary Medical Association; covers diseases, procedures, and anatomical terms across species.
- **Species as classification axis** — veterinary nomenclature must handle *species specificity*: a "fracture" in a dog differs from a "fracture" in a horse differs from a "fracture" in a bird; the same term carries different clinical meaning across species. Veterinary terminologies therefore often prefix or suffix species (e.g., "canine parvovirus," "feline leukemia") or use species-specific codes.
- **Veterinary drug nomenclature** — INN names apply to human drugs; veterinary drugs may have different INN designations or use the same INN with veterinary-specific formulations; the WHO's veterinary drug nomenclature (via the INN program's veterinary extension) provides international consistency.
- **Comparative medicine terms** — zoonotic diseases (rabies, anthrax, brucellosis) use the same names in human and veterinary medicine; the terminology is shared but the clinical context differs.
- **Veterinary-specific nomenclature** — veterinary medicine has terms with no human equivalent: *colic* (equine abdominal pain), *founder* (equine laminitis), *ketosis* (bovine metabolic disorder), *shipping fever* (bovine respiratory disease), *kennel cough* (canine infectious tracheobronchitis). These terms encode species-specific epidemiology and husbandry practices — *"shipping fever"* names a disease of transport stress that has no human analog, illustrating how veterinary nomenclature encodes management practices as much as biology.
- **Veterinary record systems** — *Veterinary Medical Recordkeeping* standards and systems like *VetSuccess*, *IDEXX Cornerstone*, and *ezyVet* maintain species-aware terminologies; the veterinary EHR must handle multiple species within a single practice, requiring either species-specific code sets or a unified code set with species attributes — a nomenclatural design problem unique to veterinary medicine.

### 28.4 Traditional and complementary medicine

**Traditional Chinese Medicine (TCM)** and other traditional medicine systems pose a unique nomenclatural challenge: their diagnostic categories (*patterns*, *syndromes*, *meridians*) do not map onto biomedical disease categories:

- **ICD-11's Traditional Medicine Chapter (Chapter 26)** — the first formal attempt to classify traditional medicine within a biomedical framework; it includes TCM pattern diagnoses (*"Liver Qi stagnation," "Kidney Yin deficiency"*) as post-coordinated combinations of traditional-medicine terms. The chapter is controversial: it legitimizes TCM categories within ICD while critics argue it medicalizes concepts that lack biomedical validation.
- **Pattern/syndrome naming** — TCM diagnoses are *patterns* (zheng) — constellations of signs and symptoms interpreted through TCM theory; they are not diseases in the biomedical sense but functional states. The nomenclature is inherently theoretical — the term *"Liver Fire blazing upward"* encodes a causal theory, not a symptom cluster.
- **WHO International Standard Terminologies (IST)** — WHO has published international standards for TCM terms (IST-1 through IST-8) covering acupuncture points, herbal medicines, and diagnostic terms; these are translation standards, not classification systems.
- **Regulatory vocabulary** — terms like *"dietary supplement," "herbal medicine," "traditional use," "grandfathered"* encode regulatory categories that differ across jurisdictions; the US DSHEA (1994) created a distinct regulatory vocabulary for supplements that has no European equivalent.

The traditional-medicine nomenclature problem is the deepest expression of the domain's central tension: **medical terminology is not a neutral labeling system but a carrier of theoretical commitments.** TCM terms cannot be translated into ICD codes without either distorting the TCM concept or admitting a category that has no biomedical referent — the nomenclatural equivalent of the DSM-ICD divergence, but across epistemological systems rather than within biomedicine.

---

## 29. PRINCIPLES, SYNTHESIS, AND EXTENSION GLOSSARY

### 29.1 Key observations from Parts 025–028

1. **Trial terminology is performative.** Protocol terms (eligibility criteria, primary endpoint, informed consent) are commitments, not descriptions — they bind investigators contractually and their violation is a protocol deviation, not merely a semantic error.

2. **Adverse-event terminology is layered.** CTCAE (severity at bedside), MedDRA (coding for analysis), and regulatory seriousness/causality (reporting obligations) operate on the same events at different abstraction levels; conflating layers corrupts safety data.

3. **Device nomenclature is fragmented.** GMDN (type-level), UDI (unit-level), and national product codes (regulatory classification) overlap without clean mapping — the device world's version of the SNOMED-ICD mapping problem, with less mature harmonization.

4. **Sector vocabularies reveal operational priorities.** ISBT 128 (zero-error barcode), CDT (procedure-centric), VETID (species-aware), and ICD-11 TM (theory-preserving) each encode what their domain considers most important — safety, billing, species specificity, or theoretical fidelity.

5. **Traditional medicine exposes the limits of biomedical nomenclature.** ICD-11 Chapter 26's attempt to classify TCM patterns demonstrates that nomenclature systems cannot fully absorb concepts whose ontology differs from the host system's — the terms can be listed but not truly classified.

6. **Registries are nomenclature infrastructure.** ClinicalTrials.gov, ICTRP, GUDID, and ISBT 128 are not merely databases but naming authorities — they assign the identifiers that make entities referenceable across systems, and their coverage gaps (under-registration in LMICs, device nomenclature lag) shape what the medical literature can represent.

### 29.2 Extended glossary additions

- **AIDC** — Automatic Identification and Data Capture (UDI barcode/RFID format)
- **BLA** — Biologics License Application
- **CDT** — Current Dental Terminology (ADA dental procedure codes)
- **CRO** — Contract Research Organization
- **CTCAE** — Common Terminology Criteria for Adverse Events (NCI toxicity grading)
- **CTA** — Clinical Trial Application (EU regulatory submission)
- **CTIS** — Clinical Trials Information System (EU CTR portal)
- **DIN** — Donation Identification Number (ISBT 128 blood unit identifier)
- **EudraCT** — European Clinical Trials Database identifier
- **FDI** — FDI World Dental Federation tooth numbering system
- **GMDN** — Global Medical Device Nomenclature
- **GUDID** — Global Unique Device Identification Database (FDA)
- **HDE** — Humanitarian Device Exemption
- **HLGT/HLT** — High Level Group Term / High Level Term (MedDRA hierarchy)
- **IB** — Investigator's Brochure
- **ICD-DA** — ICD for Dentistry and Stomatology
- **ICH-GCP** — International Council for Harmonisation Good Clinical Practice
- **ICTRP** — WHO International Clinical Trials Registry Platform
- **IDF** — Investigational Device Exemption (US device trial authorization)
- **IND** — Investigational New Drug application
- **ISRCTN** — International Standard Randomised Controlled Trial Number
- **ITT** — Intention-to-Treat (analysis population)
- **LLT** — Lowest Level Term (MedDRA)
- **MAUDE** — Manufacturer and User Facility Device Experience (FDA database)
- **MDR** — Medical Device Reporting (FDA mandatory reporting)
- **MedDRA** — Medical Dictionary for Regulatory Activities
- **MTP** — Massive Transfusion Protocol
- **NCT** — National Clinical Trial identifier (ClinicalTrials.gov)
- **PMA** — Premarket Approval (FDA Class III pathway)
- **PT** — Preferred Term (MedDRA)
- **SaMD** — Software as a Medical Device
- **SMQ** — Standardized MedDRA Query
- **SOC** — System Organ Class (MedDRA/CTCAE top level)
- **SO** — Summary of Product Characteristics (EU drug labeling)
- **UD-DI/PI** — UDI Device Identifier / Production Identifier
- **VETID** — Veterinary Terminology (AVMA)

### 29.3 Word-count verification

This installment covers Chapters 25–29 (~7,000 words): clinical trial nomenclature and registries, outcome and adverse-event terminology (endpoints, MedDRA, CTCAE, seriousness/causality), medical device nomenclature (GMDN, UDI, classification), sector-specific vocabularies (transfusion ISBT 128, dental CDT/ICD-DA/SNODENT, veterinary VETID, traditional medicine ICD-11 TM), and synthesis. The Domain 04 treatise now stands at approximately 30,600 words across five installments.

---

*End of Part 005. Remaining depth areas: expanded etymology dictionary entries, per-system version histories, national-implementation comparisons, expanded eponym appendix, patient-facing terminology standards, social-determinants-of-health terminology, disability-language debates, race/ethnicity/ancestry terminology, demographic data standards, and full bibliography.*
