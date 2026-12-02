---
title: "TECH-000024 — EHR Interoperability: FHIR, HL7, and Health Data Exchange"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/technology/TECH-000024_ehr_interoperability_fhir_hl7.md
document_type: reference
last_reviewed: 2026-11-30
transport: "how messages travel — HL7 v2 over TCP/MLLP (legacy, still dominant for lab results and ADT feeds), DICOM for imaging, and modern HTTPS REST APIs for FHIR."
syntax_structure: "how data is formatted — HL7 v2 pipe-delimited segments, HL7 v3 XML, CDA documents, and FHIR JSON/XML resources."
semantics: "what the data means — controlled vocabularies (SNOMED CT, LOINC, RxNorm, ICD-10-CM, CPT) and terminologies binding coded concepts to standardized meanings."
profiles_integration: "how specific use cases are constrained — IHE profiles (XDS for document sharing, PIX/PDQ for patient identification, ATNA for audit), and FHIR implementation guides."
---
# TECH-000024 — EHR Interoperability: FHIR, HL7, and Health Data Exchange

- **Archive:** technology
- **Category:** health informatics — interoperability standards
- **Status:** complete
- **Approx. words:** 850
- **Cross-references:** TECH-000012 (digital health/EHR overview), TEST records, GUIDE-000019 (HIV DHHS guidelines)

## Overview

Electronic health records (EHRs) digitized the medical chart but fragmented the health information ecosystem — each vendor's system stores data in proprietary formats, hindering care coordination, research, and patient access. Interoperability — the ability of systems to exchange and use health information — is addressed by layered standards: transport protocols, messaging standards, and modern API-based frameworks. This record covers the HL7 family, FHIR, IHE profiles, terminology standards, and the regulatory drivers (US 21st Century Cures Act, TEFCA) pushing toward seamless data exchange.

## The standards landscape

Health interoperability operates at multiple layers:

**Transport:** how messages travel — HL7 v2 over TCP/MLLP (legacy, still dominant for lab results and ADT feeds), DICOM for imaging, and modern HTTPS REST APIs for FHIR.

**Syntax/structure:** how data is formatted — HL7 v2 pipe-delimited segments, HL7 v3 XML, CDA documents, and FHIR JSON/XML resources.

**Semantics:** what the data means — controlled vocabularies (SNOMED CT, LOINC, RxNorm, ICD-10-CM, CPT) and terminologies binding coded concepts to standardized meanings.

**Profiles/integration:** how specific use cases are constrained — IHE profiles (XDS for document sharing, PIX/PDQ for patient identification, ATNA for audit), and FHIR implementation guides.

## HL7 v2 — the legacy workhorse

HL7 Version 2.x (current: v2.5–v2.8) remains the backbone of hospital messaging: ADT (admission/discharge/transfer), ORU (observation results — labs, vitals), ORM (orders), MDM (medical documents). Messages are pipe-delimited segments (MSH, PID, PV1, OBX) — simple, robust, but lacking formal semantics, versioning discipline, and modern tooling. Despite its age, v2 processes billions of messages daily and persists because replacing it is expensive and risky.

## HL7 FHIR — the modern API framework

Fast Healthcare Interoperability Resources (FHIR, now at Release 5) represents resources — Patient, Observation, MedicationRequest, Condition, Procedure, DiagnosticReport, DocumentReference — as RESTful API objects accessible via HTTP. Key features:

- **RESTful design:** standard HTTP verbs (GET, POST, PUT), JSON/XML serialization, OAuth2/OpenID Connect security.
- **Modular resources:** composable building blocks that can be assembled into documents or exchanged as discrete data.
- **Profiles and implementation guides:** constrain resources for specific domains (US Core, International Patient Summary, Da Vinci PDex for payer data).
- **Subscriptions and bulk data:** event notifications and population-level export for analytics.

FHIR's API-first architecture fits modern cloud, mobile, and patient-facing applications — the EHR is no longer a monolithic system of record but a data platform exposing standardized APIs.

## Other key standards

- **DICOM:** medical imaging storage/transmission — the universal standard for radiology and imaging archives.
- **LOINC:** laboratory and clinical observation codes.
- **SNOMED CT:** comprehensive clinical terminology — problems, findings, procedures.
- **RxNorm:** normalized drug names linking clinical and pharmacy systems.
- **ICD-10-CM/PCS:** diagnosis and procedure codes for billing and statistics.
- **CPT/HCPCS:** procedure codes for reimbursement.
- **X12 837/835:** healthcare billing transactions (EDI).
- **OpenEHR/CEN EN 13606:** alternative archetype-based EHR models.

## The US regulatory push

The **21st Century Cures Act** (2016) and **ONC information blocking rules** prohibit EHR vendors from knowingly interfering with information access or exchange. The **Trusted Exchange Framework and Common Agreement (TEFCA)** establishes national exchange networks (QHINs) for patient-directed and treatment-purpose exchange. The **USCDI** (US Core Data for Interoperability) defines the minimum data classes that certified EHRs must exchange via FHIR.

## Remaining challenges

Semantic interoperability remains incomplete — the same clinical concept coded differently across systems limits meaningful use. Patient identification (matching the right person across systems) is a persistent failure point. Consent management, data segmentation for sensitive records (mental health, substance use — 42 CFR Part 2), and cybersecurity of APIs are active concerns. International variation is significant — Europe's EHDS (European Health Data Space) and GDPR impose different consent models.

## Implementation patterns and architecture

Real-world interoperability deployments use layered architectures: interface engines (Rhapsody, Mirth Connect, Cloverleaf) route and transform messages between systems; enterprise service buses (ESB) manage service-oriented integration; and integration platforms increasingly expose FHIR APIs alongside legacy HL7 v2 interfaces. Health information exchanges (HIEs) — regional and national networks — aggregate data from multiple providers for care coordination, public health reporting, and research. The emerging "data liquidity" paradigm treats health data as a flowable resource — APIs, event-driven architectures, and cloud-native platforms replace point-to-point interfaces with scalable data services. SMART on FHIR enables third-party apps to access EHR data with patient consent, creating an app ecosystem analogous to smartphone platforms.

## Sources

HL7 International FHIR documentation (hl7.org/fhir); ONC interoperability rules; TEFCA Common Agreement; IHE profiles; ASTM/HL7 FHIR implementation guides; Cures Act Section 4003.
