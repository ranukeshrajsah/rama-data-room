---
title: "EV-000008 — Real-World Evidence: Data Sources, Methods, and Regulatory Context"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000008-real-world-evidence.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000004 (cohort), EV-000014 (bias taxonomy), EV-000019 (pharmacoepidemiology), EV-000015 (evidence hierarchies)"
---
# EV-000008 — Real-World Evidence: Data Sources, Methods, and Regulatory Context

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000004 (cohort), EV-000014 (bias taxonomy), EV-000019 (pharmacoepidemiology), EV-000015 (evidence hierarchies)

## 1. Scope and purpose

Real-world evidence (RWE) is clinical evidence generated from data collected outside the controlled conditions of traditional randomized trials — electronic health records, insurance claims, disease registries, patient-generated data, and pragmatic trials. The U.S. 21st Century Cures Act (2016) defined real-world data (RWD) as data relating to health status and healthcare delivery, and real-world evidence (RWE) as the clinical evidence about the usage and potential benefits/risks of a drug derived from RWD. RWE complements RCTs: trials establish efficacy under ideal conditions; RWE addresses effectiveness, safety, and comparative value in routine practice.

## 2. Data sources

- **Electronic health records (EHR):** diagnoses, prescriptions, labs, notes, imaging; rich clinical detail but fragmented, incomplete, and inconsistent coding.
- **Insurance claims (administrative data):** large populations, longitudinal, relatively standardized (ICD, CPT, NDC codes); lacks clinical detail (labs, symptoms), has selection bias toward insured populations, and "immortal time" issues when exposure inferred from billing.
- **Disease and quality registries:** condition-specific cohorts (cancer registries, cardiac registries, joint registries); deep phenotyping, variable coverage.
- **Pragmatic trials:** randomized trials embedded in routine care with broad eligibility, flexible delivery, and outcomes measured in practice (PRECIS-2 scores these on the explanatory–pragmatic continuum); increasingly use routinely collected data for outcomes.
- **Patient-generated data:** wearables, apps, patient-reported outcomes; high frequency, novel endpoints, uncertain validity.
- **Product and device registries; post-authorization safety studies (PASS).**

## 3. Analytical methods

RWE causal inference requires methods that emulate randomized comparisons:

- **Target trial emulation** (Hernán & Robins): frame the observational question as a hypothetical RCT — define eligibility, treatment strategies, assignment, follow-up, outcome — then mimic trial procedures in observational data (grace periods, cloning, censoring). This is now the methodological standard for treatment-effect estimation from RWD.
- **Propensity-score methods:** matching, stratification, weighting (inverse probability of treatment weighting); balance diagnostics essential.
- **Instrumental variables:** exploit quasi-random variation (physician prescribing preference, geographic access) to address unmeasured confounding; assumptions rarely fully testable.
- **Difference-in-differences and interrupted time series:** policy or exposure changes analyzed over time.
- **Negative controls and falsification endpoints:** test for residual confounding.
- **High-dimensional propensity scores and machine learning** for confounder selection, with risk of overfitting and uninterpretable models.
- **New-user, active-comparator designs:** compare initiators of alternative treatments rather than users vs. non-users, reducing prevalent-user and immortal-time bias.
- **Emulating randomization assumptions:** positivity, consistency, exchangeability — violations common in RWD.

## 4. Regulatory and HTA context

- FDA's Real-World Evidence Program (under Cures Act) evaluates when RWE can support regulatory decisions — including drug approvals based on RWE for rare diseases, postmarket requirements, and label expansions.
- EMA, NICE, CADTH increasingly accept well-conducted RWE for HTA and post-authorization studies.
- Frameworks like ISPOR's good practices, ENCePP (European Network of Centres for Pharmacoepidemiology and Pharmacovigilance), and RECORD reporting standards govern quality.
- 21st Century Cures Act required FDA to establish a framework for evaluating RWE; subsequent guidance documents address study design, data quality, and statistical methods.

## 5. Strengths and limitations

**Strengths:** reflects real-world heterogeneity (all patients, all providers, all settings); captures long-term outcomes and rare adverse events at scale; faster and cheaper than trials; enables comparative effectiveness in populations trials exclude; continuous data streams support safety surveillance; necessary where trials are infeasible (rare diseases, pediatric populations, surgical procedures).

**Limitations:** confounding by indication is pervasive and often unmeasurable; data quality varies (missingness, miscoding, temporal misalignment); channeling bias (patients directed to specific treatments by prognosis); lack of randomization means causal claims require strong assumptions; privacy and governance constraints; results depend heavily on analytic choices; publication bias and selective reporting exist here too; transportability from data-generating systems to new settings is uncertain.

## 6. Relationship to other records

RWE overlaps pharmacoepidemiology (EV-000019) and observational cohort methodology (EV-000004); its distinguishing feature is the emphasis on routinely collected data and regulatory-grade causal inference. Quality appraisal uses ROBINS-I and RECORD; certainty assessment uses GRADE-adapted frameworks recognizing that starting certainty for RWE may differ from classical observational studies.

## 7. Data quality and fitness-for-use assessment

A critical but underdeveloped area is assessing whether RWD sources are fit for their intended analytical purpose. Key dimensions:

- **Completeness:** missing data patterns (missing not at random) can bias results; capture of key variables varies by source.
- **Accuracy:** miscoding, upcoding (severity inflation for reimbursement), and temporal misalignment between exposure and outcome records.
- **Consistency:** coding practices vary across institutions and time; the same clinical event may be coded differently.
- **Provenance:** knowing where data came from, how it was generated, and what transformations were applied.
- **Linkage:** joining datasets (e.g., claims to EHR to registry) expands coverage but introduces linkage errors and privacy constraints.

Regulatory frameworks (FDA's RWE guidance, EMA's ENCePP) increasingly require documented data-quality assessments as part of study validation.

## 8. Safety note

RWE findings — like all observational findings — are associations unless causal inference assumptions are defensibly met. Real-world data does not mean real-world truth; study quality varies enormously. Educational reference only.
