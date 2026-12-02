---
title: "META-000005 — Terminology and Glossary Master List"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/archives/META-000005-terminology-glossary-master-list.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`archives/` (META- prefix = meta/organizational records)"
status: "Active — seed version; expansion ongoing"
last_verified: 2026-11-25
cross_references: "MASTER_BLUEPRINT.md §§4–5; META-000007 (uncertainty flagging), META-000011 (archive schema); domain_01 treatise glossary (Ch 23 synthesis)"
---
# META-000005 — Terminology and Glossary Master List

**Record type:** Meta/organizational reference
**Corpus archive:** `archives/` (META- prefix = meta/organizational records)
**Status:** Active — seed version; expansion ongoing
**Last verified:** 2026-11-25
**Cross-references:** MASTER_BLUEPRINT.md §§4–5; META-000007 (uncertainty flagging), META-000011 (archive schema); domain_01 treatise glossary (Ch 23 synthesis)

## 1. Purpose and scope

Medical corpora fail readers in two predictable ways: inconsistent use of the same term across domains, and unexplained jargon imported from basic science into clinical chapters. This record is the corpus's controlled-vocabulary reference: it fixes preferred terms, flags deprecated or ambiguous synonyms, and points to where fuller definitions live. It is a *master list* — it governs usage, it does not replace domain glossaries (each treatise's Ch 23 synthesis carries its own glossary for domain-specific terms).

## 2. Conventions governing this list

- **Preferred term** is the form used in new corpus text; synonyms are permitted on first mention only ("heart attack (myocardial infarction)") and thereafter the preferred form is used.
- **Case:** disease names lowercase unless eponymous (Alzheimer disease, not Alzheimer's disease — follow current style: possessive-free preferred); genes italicized (*BRCA1*), proteins roman (BRCA1); drugs use generic names, brand names only in parentheses on first mention where clinically relevant.
- **Units:** SI units preferred in scientific text; conventional clinical units (mg/dL, mmHg) retained where they are the clinical standard, with SI equivalents on first use.
- **Abbreviations:** spelled out on first use per document; common abbreviations (DNA, RNA, HIV, COPD) may be used thereafter. Corpus-wide abbreviation conflicts are resolved here (e.g., "MI" avoided — ambiguous between myocardial infarction and mitral insufficiency; write the term out).

## 3. Foundational terminology (Domain I dependencies)

Terms established in domain_001 and assumed corpus-wide:

- **Health** — WHO 1948 definition acknowledged as contested; corpus uses "state of complete physical, mental and social well-being" as the canonical framing while noting operational critiques.
- **Disease** — departure from health; corpus distinguishes disease (clinical entity), illness (lived experience), and sickness (social role) per medical-sociology convention.
- **Evidence-based medicine (EBM)** — conscientious, explicit, judicious use of current best evidence in decisions about individual patients (Sackett formulation).
- **Diagnosis** — the process and product of clinical reasoning; distinguished from screening (applied to asymptomatic populations) and case-finding.
- **Sensitivity / specificity / likelihood ratio / predictive value** — fixed definitions per domain_001 Ch 19 deep dive; corpus-wide usage must not conflate.
- **Bias, confounding, effect modification** — defined per domain_001 Ch 10 and EV-000014; usage must respect the distinctions.
- **Level of evidence / certainty** — per EV-000003 (GRADE) and META-000006.

## 4. Cross-domain term families

**Cardiovascular:** "myocardial infarction" preferred over "heart attack" in scientific text; "acute coronary syndrome" is the umbrella term; "heart failure" requires phenotype qualifier (HFrEF/HFpEF) where relevant.

**Endocrine/metabolic:** "type 2 diabetes" / "type 1 diabetes" (not "adult-onset"/"juvenile" — deprecated); "diabetic kidney disease" preferred over "diabetic nephropathy" in guideline-aligned text.

**Respiratory:** "COPD" defined as post-bronchodilator FEV₁/FVC <0.70; "asthma" per GINA; "obstructive sleep apnea" spelled out once then OSA.

**Infectious disease:** organism names italicized binomials (*Mycobacterium tuberculosis*); "antimicrobial" umbrella covers antibacterial/antiviral/antifungal/antiparasitic; "colonization" vs "infection" distinction mandatory.

**Pharmacology:** generic names; "adverse drug reaction" (ADR) vs "adverse event" (AE) distinguished; "off-label" defined.

**Genetics/molecular:** HGNC gene symbols; "variant" vs "mutation" — "mutation" reserved for disease-causing change of established effect; ACMG/AMP terminology for variant classification.

## 5. Deprecated or discouraged terms

- "Morbid obesity" → "obesity" with BMI class; person-first constructions preferred ("person with obesity").
- "Retardation"/"mental retardation" → "intellectual disability" (current preferred).
- "Vulnerable populations" → specify the actual vulnerability dimension.
- "Noncompliant" → describe the behavior ("missed doses") — compliance framing is discouraged.
- Brand-name-only drug references; "natural" as a safety claim; "cure" for chronic disease management.

## 6. Additional term families (seed expansion)

**Critical care:** "ARDS" requires Berlin-definition qualifier (mild/moderate/severe by P/F ratio); "sepsis" and "septic shock" per Sepsis-3 definitions; "mechanical ventilation" settings described by mode, not vendor names.

**Obstetrics/pediatrics:** gestational age recorded as weeks+days; pediatric drug dosing weight/age/BSA-specified; "neonate" (<28 days), "infant" (<1 yr), "child" (<18 or per jurisdiction) defined once per document.

**Oncology:** histology-specific nomenclature (e.g., "invasive ductal carcinoma, no special type"); stage recorded by AJCC/TNM edition year; "response" requires criteria named (RECIST 1.1, iRECIST, Lugano).

**Radiology/pathology:** laterality always stated; "grade" requires the grading system named (e.g., Gleason, Nottingham, BI-RADS); immunohistochemistry reported with antibody clone where relevant.

## 7. Relationship to domain glossaries

This master list sits above the domain level: it fixes terms whose misuse would propagate corpus-wide (diagnostic-test metrics, evidence terminology, drug-naming conventions). Domain-specific terms — e.g., "LET" in trauma, "curb-65" in pneumonia — are defined in the owning domain's Ch 23 glossary and are not duplicated here. When a domain glossary and this list conflict, this list wins for the contested term; the conflict is logged as a known issue if unresolved. Treatise authors should check this list during drafting, not only at audit, since terminology drift compounds across 100 domains.

## 8. Governance

New terms or usage disputes are resolved by: (1) check this list; (2) check the relevant domain treatise glossary; (3) check EV- records for methodological terms; (4) if unresolved, add to META-000012 unresolved-questions register with the disputed forms. Changes to this list are logged in CORPUS_LOG.md. This seed covers ~120 terms; the full master list target is ~500 terms across all 20 departments, prioritized by cross-domain usage frequency.
