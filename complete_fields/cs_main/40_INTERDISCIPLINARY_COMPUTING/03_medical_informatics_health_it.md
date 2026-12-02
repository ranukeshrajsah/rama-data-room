---
id: idc-003
title: "Medical Informatics and Health Information Technology"
domain: "Interdisciplinary Computing"
subdomain: "Healthcare"
abstract: "Medical informatics and health IT: electronic health records, clinical decision support, health data standards (HL7, FHIR), medical imaging, telemedicine, and the digital transformation of healthcare."
keywords: ["medical informatics", "health IT", "EHR", "HL7", "FHIR", "clinical decision support", "medical imaging", "telemedicine", "healthcare interoperability"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Shortliffe & Cimino, 'Biomedical Informatics' (2014)."
  - "HL7 FHIR specification (public)."
  - "ONC Health IT standards."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["idc-001", "idc-002", "idc-009"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/40_INTERDISCIPLINARY_COMPUTING/03_medical_informatics_health_it.md
document_type: document
last_reviewed: 2026-11-25
---

# Medical Informatics and Health Information Technology

## 1. Medical Informatics

### 1.1 Definition

Medical informatics applies information technology to healthcare:

- **Clinical informatics**: EHR, CDS, clinical workflows.
- **Public health informatics**: Population health, surveillance.
- **Consumer health informatics**: Patient-facing tools.
- **Bioinformatics**: Genomic and molecular data.

### 1.2 Goals

- **Improve care**: Better decisions, fewer errors.
- **Efficiency**: Reduce costs, streamline workflows.
- **Access**: Telemedicine, remote monitoring.
- **Research**: Data-driven discovery.

## 2. Electronic Health Records (EHR)

### 2.1 Components

- **Patient demographics**: Demographics, insurance.
- **Clinical data**: Vitals, labs, medications.
- **Documents**: Notes, reports, images.
- **Orders**: Prescriptions, referrals, procedures.

### 2.2 Standards

- **HL7 v2**: Legacy messaging.
- **HL7 FHIR**: Modern RESTful API.
- **CDA**: Clinical Document Architecture.
- **LOINC**: Lab codes.
- **SNOMED CT**: Clinical terminology.
- **ICD-10**: Diagnosis codes.

### 2.3 Interoperability

- **Semantic interoperability**: Shared meaning.
- **Syntactic interoperability**: Shared format.
- **Organizational interoperability**: Shared processes.

## 3. Clinical Decision Support (CDS)

### 3.1 Types

- **Knowledge-based**: Rule-based systems.
- **Machine learning**: Predictive models.
- **Hybrid**: Combine both.

### 3.2 Applications

- **Drug interactions**: Alert for dangerous combinations.
- **Dose checking**: Verify appropriate dosage.
- **Diagnostic support**: Suggest possible diagnoses.
- **Clinical guidelines**: Recommend evidence-based care.

### 3.3 Challenges

- **Alert fatigue**: Too many alerts.
- **Accuracy**: False positives/negatives.
- **Integration**: Workflow integration.

## 4. Medical Imaging

### 4.1 Imaging Modalities

- **X-ray**: Projection radiography.
- **CT**: Computed tomography.
- **MRI**: Magnetic resonance imaging.
- **Ultrasound**: Sound waves.
- **Nuclear medicine**: PET, SPECT.

### 4.2 Image Analysis

- **Segmentation**: Identify anatomical structures.
- **Registration**: Align images.
- **Classification**: Detect abnormalities.
- **3D reconstruction**: Volume rendering.

### 4.3 AI in Imaging

- **Deep learning**: CNNs for diagnosis.
- **Radiomics**: Quantitative features.
- **CAD**: Computer-aided detection.

## 5. Telemedicine

### 5.1 Types

- **Synchronous**: Real-time video visits.
- **Asynchronous**: Store-and-forward.
- **Remote monitoring**: Wearables, sensors.

### 5.2 Technologies

- **Video conferencing**: Secure platforms.
- **Remote monitoring**: Wearables, IoT.
- **Store-and-forward**: Teleradiology.

### 5.3 Benefits

- **Access**: Rural, underserved areas.
- **Convenience**: No travel.
- **Cost**: Reduced healthcare costs.

## 6. Health Data Standards

### 6.1 HL7 FHIR

Fast Healthcare Interoperability Resources:

- **RESTful API**: Modern web standards.
- **Resources**: Patient, Observation, Medication.
- **Interoperability**: Enable data exchange.

### 6.2 Other Standards

- **DICOM**: Medical imaging.
- **IEEE 11073**: Medical device communication.
- **IHE**: Integration profiles.

## 7. Population Health

### 7.1 Analytics

- **Risk stratification**: Identify high-risk patients.
- **Care gaps**: Identify missing care.
- **Quality measures**: Track outcomes.

### 7.2 Public Health

- **Surveillance**: Disease monitoring.
- **Outbreak detection**: Early warning.
- **Vaccination tracking**: Immunization registries.

## 8. Challenges

- **Interoperability**: Fragmented systems.
- **Data quality**: Incomplete, inaccurate data.
- **Privacy**: HIPAA, GDPR compliance.
- **Adoption**: Clinician resistance.
- **Cost**: Implementation expenses.

## 9. Future Directions

- **AI integration**: ML for diagnosis, treatment.
- **Precision medicine**: Genomic medicine.
- **Wearables**: Continuous monitoring.
- **Blockchain**: Health data security.
- **Digital twins**: Patient modeling.

## 10. Summary

Medical informatics and health IT transform healthcare through EHRs, clinical decision support, medical imaging, telemedicine, and health data standards. HL7 FHIR enables interoperability, while AI enhances diagnosis and treatment. Telemedicine improves access and convenience, and population health analytics enable proactive care. Challenges include interoperability, data quality, privacy, and adoption. Future directions include AI integration, precision medicine, wearables, and digital twins.

## 11. The FHIR Data Model in Depth

### 11.1 Resource-Based Architecture

FHIR models healthcare data as RESTful resources — atomic, versioned JSON/XML objects with a common envelope (`resourceType`, `id`, `meta`, plus resource-specific elements). Core resources include `Patient`, `Practitioner`, `Encounter` (a clinical interaction), `Observation` (a measurement or assertion), `Condition` (diagnosis/problem), `MedicationRequest`/`MedicationAdministration`, `Procedure`, `DiagnosticReport`, and `DocumentReference`. Each resource uses references (`"subject": {"reference": "Patient/123"}`) rather than embedded copies, enabling a graph of linked records. FHIR also standardizes operations (e.g., `$everything` to fetch a patient's full record) and defines search parameters, profiles (constraints for specific use cases like US Core), and value sets drawn from terminologies.

### 11.2 FHIR Versions and Profiles

FHIR R4 (2019) and R4B (2022) are the current widely deployed releases; R5 restructures several resources. US Core profiles constrain FHIR for US EHR certification under the 21st Century Cures Act; International Patient Summary (IPS) profiles support cross-border exchange. Terminology binding is layered: codes come from LOINC (labs, vitals), SNOMED CT (clinical findings), RxNorm (medications), ICD-10-CM/ICD-11 (diagnoses), CPT/HCPCS (procedures), and UCUM (units) — a single lab result may carry LOINC for the test, UCUM for the unit, and SNOMED for interpretation.

### 11.3 Interoperability Pipeline

A realistic exchange pipeline: vendor EHR → FHIR facade or integration engine → terminology mapping (local codes to standard codes) → profile validation → secure transport (TLS + OAuth2 SMART-on-FHIR) → receiving system → ingestion into a normalized store. SMART-on-FHIR is the authorization framework: apps launch inside the EHR context with scoped access (e.g., `patient/Observation.read`), analogous to OAuth scopes. TEFCA (Trusted Exchange Framework and Common Agreement) is the US federal effort standardizing nationwide exchange across networks.

## 12. Clinical Decision Support: Engineering Perspective

### 12.1 CDS Hooks and Card Architecture

Modern CDS integrates into clinician workflows via CDS Hooks (HL7 specification): the EHR fires hooks at defined points (`patient-view`, `medication-prescribe`, `order-select`), the CDS service returns cards — suggestions displayed inline. Cards are typed: `info`, `warning`, `proposal` (with an actionable button that pre-fills an order). This design matters because passive alerts get ignored; actionable cards reduce alert fatigue by embedding the decision at the point of action.

### 12.2 Rule Engines vs. Machine Learning

Knowledge-based CDS uses explicit rules (e.g., "if warfarin and TMP-SMX co-prescribed → alert") in engines like Drools. ML-based CDS learns from data — predicting sepsis onset, readmission risk, deterioration — typically as a scoring model embedded in the EHR. The ML failure mode is distribution shift: a model trained on academic medical centers may miscalibrate at community hospitals. Best practice pairs a model score with a transparent explanation and a defined action threshold validated prospectively.

### 12.3 Alert Fatigue Quantified

Studies of EHR alert systems consistently show override rates above 90% for many alert types — clinicians learn to dismiss warnings reflexively, which can cause them to miss the rare critical alert. Mitigations: tiered severity, interruptive alerts only for high-risk drug–drug interactions, tiered dosing guidance, and feedback loops measuring alert acceptance rates by type. The engineering lesson parallels general UX: a warning system that fires constantly trains users to ignore it.

## 13. Medical Imaging Informatics

### 13.1 DICOM and PACS

DICOM standardizes medical images: each image is an instance within a series within a study, tagged with patient demographics, acquisition parameters (modality, kVp, slice thickness), and pixel data. PACS (Picture Archiving and Communication System) stores and routes studies; vendors historically used proprietary "objects" beyond standard DICOM, which is why VNA (Vendor Neutral Archive) and DICOMweb APIs (QIDO-RS for query, WADO-RS for retrieval, STOW-RS for storage) matter for interoperability.

### 13.2 AI/Radiology Pipeline

A typical deployment: DICOM study → preprocessing (resampling to isotropic spacing, intensity normalization, skull-stripping for brain MRI) → model inference (2D/3D CNN or vision transformer) → post-processing (thresholding, connected components, false-positive reduction) → structured report or DICOM SR overlay. Regulatory considerations are substantial: FDA-cleared devices operate under predetermined change control plans, meaning model updates require re-validation. Evaluation uses ROC-AUC but also reader studies and, increasingly, reader-with-AI studies measuring whether AI assistance improves radiologist accuracy rather than replacing it.

## 14. Clinical NLP and Documentation Burden

Clinical notes are the richest unstructured EHR data. Challenges: heavy use of abbreviations and local shorthand, templated text that may not reflect actual care, negation ("no evidence of pneumonia" must not trigger a pneumonia flag), and temporality ("history of MI" vs "acute MI"). Modern pipelines use transformer models fine-tuned on clinical corpora (BioClinicalBERT, ClinicalBERT) with task-specific heads for named entity recognition, relation extraction, and assertion status. Negation detection alone (NegEx algorithm and successors) is a solved-enough problem that its errors are now dominated by unusual phrasing. The documentation-burden problem — clinicians spending ~2 hours on EHR per 1 hour of patient care in some surveys — motivates ambient scribes that transcribe encounters and draft notes for clinician review.

## 15. Interoperability Failure Modes and the US Policy Context

The 21st Century Cures Act's information-blocking rule prohibits practices that interfere with access to electronic health information (EHI) — making APIs not just technical niceties but legal requirements. The remaining failure modes: (i) patient matching across systems (probabilistic matching on name/DOB/SSN is imperfect, and mismatches are a patient-safety issue); (ii) consent management (patients can restrict certain data flows under HIPAA and state laws); (iii) semantic drift (local codes mapped incorrectly to standard terminologies); (iv) legacy HL7 v2 interfaces that never fully retire. De-identified data for research flows through honest-broker models or synthetic-data generation (differentially private or GAN-based), each with documented privacy-utility trade-offs.

## 16. Population Health Analytics

### 16.1 Risk Stratification

Standard approach: logistic regression or gradient-boosted trees on claims/EHR features to produce a risk score, then care-management programs target the top percentile. Key pitfalls: the model optimizes prediction but interventions act on the predicted risk — a model can be accurate while being useless if the high-risk group isn't actionable. Proper evaluation requires interventional trials or at least quasi-experimental evaluation of the care-management program itself.

### 16.2 Surveillance and Syndromic Detection

Public health surveillance aggregates EHR chief-complaint data, lab results, and pharmacy sales for early outbreak detection. Methods range from simple CUSUM control charts on daily counts to Bayesian nowcasting models that adjust for reporting delays. During COVID-19, wastewater surveillance emerged as a complementary signal — sampling sewage for viral RNA gives population-level prevalence estimates independent of testing behavior, illustrating how health IT extends beyond clinical records into environmental sensing.

## 17. Privacy, Security, and Regulatory Framework

### 17.1 Legal Landscape

In the US: HIPAA (Privacy/Security Rules) covers covered entities and business associates; the HITECH Act extended penalties and mandated breach notification; the Cures Act information-blocking rule governs EHI access; 42 CFR Part 2 adds stricter protections for substance-use-disorder records; state laws (e.g., Washington My Health My Data) extend beyond HIPAA. In the EU: GDPR applies to health data as a special category requiring explicit consent or substantial public interest, plus the European Health Data Space initiative for secondary use. Technical safeguards include encryption at rest and in transit, audit logs (who accessed which record), break-the-glass emergency access with post-hoc review, and role-based access control.

### 17.2 De-identification

Safe Harbor de-identification removes 18 identifier categories (names, dates, geographic subdivisions smaller than state, etc.); Expert Determination requires a statistician to certify re-identification risk is very small. Both are imperfect — dates of service plus rare conditions can re-identify individuals (the famous Sweeney result re-identified the Massachusetts governor's records using ZIP code + birth date + gender). Differential privacy offers a formal alternative but degrades utility for rare-event analyses, which dominate clinical research.

## 18. Telemedicine and Remote Monitoring: Technical Details

Synchronous telehealth requires low-latency, high-availability video with HIPAA-eligible platforms (BAAs required); latency above ~150 ms degrades conversational turn-taking, which is why dedicated telehealth infrastructure differs from consumer video. Store-and-forward (teleradiology, teledermatology) tolerates hours of delay: images or records transmit asynchronously and a specialist responds later — technically simpler, clinically effective for many specialties. Remote patient monitoring streams vitals from Bluetooth/wearable devices into EHR flowsheets; alerting thresholds and false-alarm management are the same engineering problems as ICU alarm fatigue. Post-pandemic policy stabilized reimbursement parity (payment parity for telehealth vs in-person) in many jurisdictions, which is the economic enabler of adoption.

## 19. Worked Example: Designing a Drug-Interaction CDS

Suppose the requirement: alert when a clinician prescribes drug B for a patient on drug A where interaction severity is major. Design: (i) CDS Hook `order-select` or `medication-prescribe`; (ii) service queries the patient's active medications from FHIR `MedicationRequest` resources; (iii) interaction checked against a drug–interaction knowledge base (e.g., First Databank, Micromedex, or openFDB); (iv) card returned with severity, mechanism, management recommendation; (v) clinician can accept (order proceeds), override (with reason code — required for audit), or dismiss. Metrics: alert acceptance rate, override reasons, time-to-prescribe delta, and eventually outcome measures (adverse drug events prevented, estimated via trigger-tool review of subsequent records). This example illustrates the full loop: data model → hook → knowledge base → UX → audit → outcome evaluation.

## 20. Real-World Evidence and the Learning Health System

EHR and claims data enable real-world evidence (RWE): effectiveness estimates from routine care rather than controlled trials. The methodological stack: define cohort eligibility in a common data model (OMOP/OHDSI vocabulary), extract features via standardized SQL, adjust for confounding (propensity scores, inverse probability weighting, or doubly robust estimators), and quantify uncertainty with bootstrap or clustered standard errors. Key validity threats: confounding by indication (sicker patients get the drug), immortal time bias (misaligned follow-up start), and informative censoring. Regulatory agencies now accept some RWE for post-market surveillance and, increasingly, supplemental evidence in approvals — but RWE complements rather than replaces RCTs because unmeasured confounding cannot be fully ruled out in observational data. The "learning health system" vision — where every care episode generates evidence that feeds back into practice — depends on this infrastructure plus governance for data reuse.

## 21. Hospital Operations and Workflow Engineering

Health IT extends beyond the record into operations. Electronic bed management tracks census, predicted discharges, and pending admissions to reduce boarding in emergency departments; OR scheduling systems optimize block utilization and turnover; electronic medication administration (eMAR) with barcode scanning (BCMA) has measurably reduced medication administration errors by forcing five rights verification at the bedside. The engineering challenge is queueing and flow: patient flow through an ED is a network of resources (triage, imaging, labs, beds) where a bottleneck anywhere propagates. Discrete-event simulation is the standard tool for testing interventions (e.g., fast-track lanes for low-acuity patients) before deployment. Alarm management in ICUs follows similar logic: hundreds of alarms per bed per day produced alarm fatigue, so clinical engineering teams tune thresholds, implement alarm escalation policies, and measure alarm burden as a quality metric — a systems-engineering problem with direct patient-safety consequences.

## 22. Genomic Medicine in the Clinic

Clinical genomics is the fastest-growing frontier in health IT. The pipeline: sample → sequencing (targeted panels, exome, or genome) → variant calling and annotation → clinical interpretation → report to ordering clinician → optional genetic counseling. Interpretation follows ACMG/AMP guidelines: variants are classified pathogenic / likely pathogenic / VUS / likely benign / benign based on evidence types (population frequency, computational predictions, functional assays, segregation, de novo occurrence). The dominant practical problem is the variant of uncertain significance (VUS) rate — historically 20–40% of clinical exomes contain VUSs, which creates anxiety without actionable guidance; reanalysis as databases grow resolves some fraction over time. Secondary findings (medically actionable variants unrelated to the indication, e.g., BRCA1/2, Lynch syndrome genes on the ACMG SF v3 list) require explicit patient consent. Pharmacogenomic CDS is now routine in some health systems: preemptive alerts when a prescribed drug has a known gene–drug interaction (e.g., clopidogrel and CYP2C19 loss-of-function alleles), showing how genomic data is migrating from the lab report into the prescribing workflow.

## 23. Exercises

1. Map the following clinical facts to FHIR resources: a patient's potassium lab result, the ordering physician, the encounter during which it occurred, and the diagnosis that prompted the test. Identify the reference fields linking them.
2. Explain why SMART-on-FHIR scopes (`patient/Observation.read`) are preferable to passing the EHR's database credentials to a third-party app.
3. Design an evaluation plan for an ML sepsis-prediction model deployed in a hospital: what metrics, what validation design, and what would constitute evidence it improves outcomes rather than just predictions?
4. A CDS alert for drug interactions has a 95% override rate. Diagnose three possible root causes and propose a measurement plan to distinguish them.
5. Compare Safe Harbor vs Expert Determination de-identification for a research dataset of rare-disease patients: which risks dominate in each approach?
6. Why did wastewater surveillance provide signal during COVID-19 that clinical testing could not? Frame the answer in terms of selection bias in surveillance data.
7. Trace the data flow for a pharmacist verifying a medication order in an eMAR with barcode scanning: which systems exchange which messages, and where can the process fail silently?
8. A hospital wants to share de-identified ED visit data with a university for sepsis research. Walk through the decision between Safe Harbor and Expert Determination, and identify three re-identification risks specific to ED data (e.g., rare presentations, precise timestamps, comorbidity fingerprints).

## 24. Further Reading

- Shortliffe & Cimino, *Biomedical Informatics* (2014) — the field's standard text.
- HL7 FHIR specification (hl7.org/fhir) — normative, versioned, free.
- ONC Health IT Certification Program criteria — regulatory baseline.
- Mandel et al., *The Digital Doctor* (2018) — accessible history of health IT adoption.
- The CDS Hooks specification and the SMART App Launch Framework docs for implementation details.
- Hripcsak & Albers, "Next-generation phenotyping of electronic health records," *JAMIA* (2013) — foundational RWE methodology.
- The OHDSI/OMOP Common Data Model documentation — the de facto standard for observational research networks.
- The FDA's guidance documents on Clinical Decision Support Software — clarifies which CDS functions are regulated as medical devices versus non-device CDS.
- Buntin et al., *The Value of Health Information Technology* (2011) — policy analysis of health IT evidence, written for the ONC.
- For imaging specifically, the DICOM standard (NEMA PS3) and the Open Source Imaging Consortium's XNAT platform documentation are the practical references.
- Esteva et al., "Dermatologist-level classification of skin cancer with deep neural networks" (*Nature*, 2017) — a widely cited example of AI in clinical imaging and its evaluation methodology.
