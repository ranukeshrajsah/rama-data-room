---
title: "DOMAIN 087 — PROGRESS RECORD"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_087/PROGRESS.md
document_type: meta
last_reviewed: 2026-11-30
domain: "Medical Informatics, Health Information Systems and Digital Medicine"
department: "XVIII — Medical Technology and Digital Health"
target: "~75,000 words"
status: IN PROGRESS
---
# DOMAIN 087 — PROGRESS RECORD

**Domain:** Medical Informatics, Health Information Systems and Digital Medicine
**Department:** XVIII — Medical Technology and Digital Health
**Target:** ~75,000 words
**Status:** IN PROGRESS

## Installments

| Part | File | Chapters covered | Words (approx) | Status |
|------|------|------------------|----------------|--------|
| 001 | treatise_part001.md | Ch 0–13 (charter, foundations, history, system anatomy, workflow, architectures, standards, interoperability, EHR, documentation, CPOE, CDS, imaging, LIS) | ~6,100 | complete |
| 002 | treatise_part002.md | Ch 14–24 (HIE, repositories/analytics, predictive modeling, specialty informatics, privacy/security, telehealth, human factors, implementation, safety, special populations, future directions) | ~5,600 | complete |
| 003 | treatise_part003.md | Deep Dive I (Ch 25–26: EHR architecture engineering detail; clinical documentation mechanics and record law) | ~3,000 | complete |
| 004 | treatise_part004.md | Deep Dive II (Ch 27–31: CPOE internals, order sets, CDS engine/alert fatigue, medication safety chain, ancillary systems, clinical–administrative boundary) | ~7,000 | complete |
| 005 | treatise_part005.md | Deep Dive III (Ch 32–37: terminology internals, HL7 v2/CDA/DICOM plumbing, FHIR implementation, SMART, exchange infrastructure, national frameworks, standards ecosystem) | ~6,850 | complete |
| 006 | treatise_part006.md | Deep Dive IV (Ch 38–43: privacy/security engineering, human factors/workflow science, health IT governance/portfolio management, implementation science/change management, health IT safety engineering, special populations/global health/digital medicine) | ~7,034 | complete |
| 007 | treatise_part007.md | Deep Dive V (Ch 44–49: consumer health informatics/patient-facing systems, quality measurement/population analytics, revenue cycle/payer interoperability, research informatics/learning health systems, emerging data types/platform architecture, reference archive) | ~6,907 | complete |

**Total words written:** ~42,500 | **Remaining to ~75,000 target:** ~32,500

## Completed sections (through Part 007)
- Domain charter, scope and method; blueprint alignment notes (CG-01..CG-23 mapped to 25 chapters)
- Ch 1: Definition, scope and foundations of medical informatics (subdisciplines, adjacent fields)
- Ch 2: Historical development (paper records → COSTAR/VistA → Epic/Cerner → HL7/DICOM/SNOMED/LOINC → Meaningful Use → FHIR/TEFCA)
- Ch 3: Healthcare delivery system as information environment (settings, clinical team as information workers, data exhaust, regulatory architecture)
- Ch 4: Clinical workflow and information flow (order-to-result, medication, referral loops; process mining; interruption science)
- Ch 5: Data models, architectures and engineering mechanisms (relational/document/EAV/ontology/event models; monolith/SOA/cloud/federated; CDWs; security engineering; terminology services)
- Ch 6: Health data standards — SNOMED CT, LOINC, ICD-10-CM/ICD-11, RxNorm, NDC, CVX, CPT/HCPCS, UCUM, HL7 v2/v3/CDA, DICOM, FHIR, X12, NCPDP
- Ch 7: Interoperability — four levels, exchange patterns, SMART on FHIR, TEFCA/QHINs, identity resolution
- Ch 8: EHR systems — definition vs EMR/PHR, functional architecture, market (Epic/Oracle Health/MEDITECH/athenahealth/VistA), socio-technical systems, lifecycle/economics
- Ch 9: Clinical documentation — burden, pathologies (copy-forward, templates, speech-to-text), CDI, structured vs unstructured, clinical NLP
- Ch 10: CPOE and e-prescribing — evidence, order sets, NCPDP SCRIPT
- Ch 11: Clinical decision support — types, Five Rights, alert fatigue, evaluation, FDA/ONC frameworks
- Ch 12: Medical imaging informatics — PACS/RIS/modalities, DICOM, workflow, advanced imaging informatics
- Ch 13: Laboratory information systems — pre/analytical/post-analytical phases, interfaces, data quality, diagnostics informatics
- Ch 14: Health information exchange — models (query/federated/push), patient access APIs, 21st Century Cures Act, identity resolution, TEFCA, EHDS
- Ch 15: Clinical data repositories — i2b2, OMOP/OHDSI, Clarity/Caboodle, cloud platforms, FHIR-native lakes, NLP, FAIR governance
- Ch 16: Predictive modeling and AI-ready infrastructure — validation/bias/drift, deployment governance (algorithms themselves → Domain 088)
- Ch 17: Population health, public health, nursing, pharmacy, clinical genomics informatics + research/revenue-cycle/perioperative/EM informatics
- Ch 18: Privacy/security/ethics — HIPAA/HITECH/Cures/GDPR/GINA, cybersecurity, de-identification (Safe Harbor/Expert Determination, differential privacy), blockchain, breach economics
- Ch 19: Telehealth and digital medicine — RPM, digital therapeutics, hospital-at-home, PGHD
- Ch 20: Human factors and usability — cognitive load, interruption, heuristics, evaluation methods, burnout
- Ch 21: Implementation, governance, education — implementation science, vendor market/lock-in, informatics workforce and certifications
- Ch 22: System failures and health IT safety — alert fatigue, copy-forward, MPI failures, downtime, safety testing (ECRI/ISMP/AHRQ), underreporting
- Ch 23: Special populations — pediatrics, geriatrics, behavioral health (42 CFR Part 2), global health (OpenMRS)
- Ch 24: Future directions — FHIR-native architectures, RWE/learning health systems, PGHD, ambient documentation, digital twins, post-quantum security, synthetic data, policy frontier
- Ch 25: EHR architecture engineering (MPI, encounter layer, orders/results lifecycle, documentation layer, results-notification, billing, patient-facing, analytics layers; inpatient/ambulatory architectures; interface engines; downtime resilience)
- Ch 26: Clinical documentation mechanics (note types, templates/macros, copy-forward pathology, attestation/co-signatures, legal record, ROI, 42 CFR Part 2, psychotherapy notes/minors, proxy/deceased/research use, de-identification)
- Ch 27: CPOE engineering (orderable object/state machine, search/favorites/ranking, order sets + governance, verification/transmission, conditional ordering/protocols)
- Ch 28: CDS internals (pipeline, knowledge representations, alert tiering/suppression/personalization, alert fatigue evidence + mitigations, medication-specific checks)
- Ch 29: Medication safety chain (SCRIPT/EPCS/PDMP, pharmacy systems, medication reconciliation, BCMA/smart pumps, surveillance)
- Ch 30: Ancillary systems (LIS specimen lifecycle + autoverification + critical values, RIS/PACS reporting workflow, device integration middleware + alarm management + early warning, nursing flowsheets/care plans/handoff, interface validation)
- Ch 31: Clinical–administrative boundary (charge capture/CDM, CDI, quality measures/eCQMs, prior auth/UM, revenue cycle, X12 flows, risk adjustment)
- Ch 32: Terminology internals (concepts/hierarchies/attributes, SNOMED RF2 + post-coordination + ICD map, LOINC axes, ICD/RxNorm/NDC/CVX/CPT/HCPCS/UCUM, terminology services + mapping engineering)
- Ch 33: Messaging/document standards (HL7 v2 anatomy + flows + ACK, CDA/C-CDA structure, DICOM IOD/UID/DIMSE/DICOMweb/SR)
- Ch 34: FHIR implementation (resource model, profiles/extensions, REST API + operations, Bundles, Subscriptions/CDS Hooks, SMART on FHIR, IGs + conformance)
- Ch 35: Exchange infrastructure (interface engines/MLLP, XCA/XDS.b/Direct/QHIN-TEFCA, deterministic/probabilistic patient matching + MPI, data quality/provenance)
- Ch 36: National/regional frameworks (federated vs centralized vs hybrid, RHIOs/specialty networks, EHDS, OpenHIE, cross-border/IPS)
- Ch 37: Standards ecosystem (SDOs, testing/certification/connectathons, reference implementations, implementation gap, future trajectory)
- Ch 38: Privacy/security engineering (data classification, IAM/RBAC/ABAC/consent/segmentation, de-identification and re-identification, encryption/zero trust, security operations and incident response)
- Ch 39: Human factors and workflow science (cognitive load, metrics, usability methods, clinical interface patterns, sociotechnical workflow redesign)
- Ch 40: Health IT governance and portfolio management (governance structures, build/configure/extend, vendor management, release management)
- Ch 41: Implementation science and change management (failure modes, lifecycle, adoption, benefits realization)
- Ch 42: Health IT safety engineering and incident management (systems safety, failure modes, proactive testing, reporting and organizational learning)
- Ch 43: Special populations, global health and digital medicine (pediatric/geriatric/behavioral-health requirements, OpenMRS/DHIS2-style systems, PGHD and digital medicine governance, data sovereignty/portability)
- Ch 44: Consumer health informatics and patient-facing systems (portal architecture, SMART app ecosystem, PGHD/device integration, digital front door/equity, results release, secondary use)
- Ch 45: Clinical quality measurement and population analytics (measure anatomy, eCQMs/FHIR, registries/benchmarks, measure governance, improvement science, equity analytics)
- Ch 46: Revenue cycle and payer interoperability (claims lifecycle, X12/FHIR, prior authorization/Da Vinci, denials/coding, risk adjustment/value-based care, price transparency, conformance operations)
- Ch 47: Research informatics and learning health systems (research lifecycle, EHR-integrated/pragmatic trials, RWE/federated analytics, biospecimens/genomics, learning loops, ethics/provenance)
- Ch 48: Emerging health data types and platform architecture (waveforms/imaging/genomics/environmental/social data, health data fabric, AI-ready data boundary, platform economics, standards migration)
- Ch 49: Reference archive (consolidated glossary, standards/code-system table, interoperability/regulatory frameworks, FHIR resource categories, cross-domain synthesis, canonical references)

## Remaining
- Synthesis/reference archive now exists in Part 007 (Ch 49); future installments should deepen rather than duplicate it
- Deepening pass: expand chapters toward the full ~75,000-word target (~32,500 words remain)
- Add detailed subtopics: expanded FHIR resource catalog, terminology mapping tables, CDS rule examples, EHR build/configuration deep-dives, case material, expanded historical episodes, verified bibliography
