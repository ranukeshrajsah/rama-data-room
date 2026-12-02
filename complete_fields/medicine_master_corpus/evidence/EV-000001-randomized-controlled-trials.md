---
title: "EV-000001 — Randomized Controlled Trials: Design, Conduct, and Appraisal"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000001-randomized-controlled-trials.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/` (EV- prefix = evidence-methodology records; not listed in MASTER_BLUEPRINT §3, assigned here as the archive's working convention)"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000003 (GRADE), EV-000014 (bias taxonomy), EV-000015 (evidence hierarchies), EV-000016 (p-values), statistics archive"
---
# EV-000001 — Randomized Controlled Trials: Design, Conduct, and Appraisal

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/` (EV- prefix = evidence-methodology records; not listed in MASTER_BLUEPRINT §3, assigned here as the archive's working convention)
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000003 (GRADE), EV-000014 (bias taxonomy), EV-000015 (evidence hierarchies), EV-000016 (p-values), statistics archive

## 1. Scope and purpose

A randomized controlled trial (RCT) is an interventional epidemiological study in which participants are allocated to treatment or control by chance, minimizing confounding and selection bias. RCTs are the canonical design for estimating causal effects of interventions and anchor modern evidence-based medicine. This record covers parallel-group RCT design, key methodological elements, reporting standards, appraisal tools, and limitations.

## 2. Core design elements

- **Eligibility criteria:** precise inclusion/exclusion criteria define the target population and generalizability. Overly restrictive criteria improve internal validity but reduce external validity.
- **Randomization:** allocation by chance ensures that, in expectation, groups are comparable on measured and unmeasured prognostic factors. True randomization requires adequate concealment of the allocation sequence (central randomization, sealed opaque envelopes) — sequence generation without concealment can be subverted by recruiters.
- **Blinding/masking:** participants, clinicians, outcome assessors, and analysts may be blinded. Double-blinding is ideal for subjective outcomes and drug trials; open-label designs require objective endpoints or blinded adjudication. Blinding of participants also controls the placebo effect and expectation bias.
- **Intervention and comparator:** interventions should be standardized and described sufficiently for replication. Active comparators are preferable to placebo when effective standard care exists (ethically required); placebo-controlled trials remain valid when no effective treatment exists or when placebo is added to standard care in both arms.
- **Outcomes:** pre-specified primary and secondary endpoints chosen before unblinding. Composite endpoints, surrogate endpoints, and patient-reported outcomes each carry trade-offs (see §8).
- **Sample size and power:** calculated a priori from the minimal clinically important difference, assumed effect size, variance, α, and desired power (typically 80–90%).
- **Analysis:** intention-to-treat (ITT) is the primary analysis — all randomized participants analyzed in their assigned arm regardless of adherence, preserving randomization benefits. Per-protocol analysis is secondary and subject to selection bias. Missing data require principled handling (multiple imputation, inverse probability weighting); "last observation carried forward" is now discouraged.

## 3. Variants

- **Parallel-group:** most common; each participant receives one arm.
- **Crossover:** each participant receives all arms in sequence with washout periods. Efficient for stable chronic conditions with reversible effects; risks carryover and period effects.
- **Factorial:** two or more interventions evaluated simultaneously (e.g., 2×2 designs testing each intervention and their interaction).
- **Cluster-randomized:** randomization by group (clinic, school, village) — required when individual randomization is impractical or risks contamination; requires cluster-robust analysis accounting for intra-cluster correlation.
- **Adaptive and group-sequential:** pre-specified rules for interim looks, sample-size re-estimation, or arm dropping; must control type I error (alpha spending).
- **Pragmatic/explanatory spectrum:** PRECIS-2 framework rates trials on eligibility, recruitment, setting, flexibility of delivery, follow-up, and primary outcome along the explanatory–pragmatic continuum.

## 4. Strengths and limitations

**Strengths:** randomization balances confounders in expectation; blinding reduces performance and detection bias; ITT preserves allocation benefits; produces the least-biased estimates of average treatment effects under ideal conditions; foundation of regulatory approval.

**Limitations:** high cost and long duration; ethical constraints limit randomization for harmful exposures or inequitable access; many trials are underpowered for rare outcomes and adverse events; strict eligibility reduces generalizability (efficacy vs. effectiveness gap); surrogate endpoints may not predict patient-important outcomes; publication bias and selective reporting distort the literature; equipoise requirement can make trials of established-effective treatments infeasible.

## 5. Reporting standards

- **SPIRIT 2013** — protocol checklist for trial registration and design transparency.
- **CONSORT 2010** — 25-item reporting checklist covering title, abstract, methods (randomization, blinding, statistics), results (flow diagram, outcomes, harms), and discussion; extension statements exist for cluster trials, non-inferiority, pragmatic trials, and harms.
- Trial registration (ClinicalTrials.gov, ISRCTN, WHO ICTRP) before enrollment is a universal ethical norm; selective outcome switching after registration is detectable and constitutes reporting bias.

## 6. Appraisal tools

- **Cochrane Risk of Bias 2 (RoB 2)** — assesses bias in five domains: randomization process, deviations from intended interventions, missing outcome data, measurement of outcome, selection of reported result; produces Low/Some concerns/High judgments.
- **Jadad scale** — older, simpler 5-point scale; largely superseded by RoB tools.
- **Cochrane Handbook** — governs systematic reviews of RCTs.

## 7. Relationship to other designs

RCTs rank highest in traditional evidence hierarchies for treatment efficacy (EV-000015) but are not universally superior: harms are often better detected in large observational datasets (EV-000021/pharmacoepidemiology records), diagnostic accuracy requires different designs (EV-000006), and causal inference in non-randomizable contexts relies on observational methods with causal inference frameworks (target trial emulation).

## 8. Open questions

Platform and basket trials (EV-000010) challenge the conventional single-question RCT; Bayesian monitoring (EV-000017) is gaining adoption; decentralized and virtual trials raise new validity questions; the "replication crisis" in some fields raises questions about publication incentives distorting the RCT evidence base.

## 9. Safety note

This record describes research methodology for educational purposes and is not medical advice. Trial results should never be applied to individual patients without clinical judgment and current guideline review.
