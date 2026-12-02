---
title: "EV-000003 — GRADE: Grading of Recommendations Assessment, Development and Evaluation"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000003-grade-framework.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000002 (systematic reviews), EV-000015 (evidence hierarchies), EV-000018 (guidelines)"
---
# EV-000003 — GRADE: Grading of Recommendations Assessment, Development and Evaluation

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000002 (systematic reviews), EV-000015 (evidence hierarchies), EV-000018 (guidelines)

## 1. Scope and purpose

GRADE (Grading of Recommendations Assessment, Development and Evaluation) is the dominant framework for rating the certainty of evidence and the strength of recommendations in health care. Developed at McMaster University and now used by WHO, NICE, and major guideline bodies, GRADE separates two distinct judgments: how confident we are in the evidence (certainty), and what we should do about it (recommendation strength). This separation is GRADE's central contribution — high-certainty evidence can support weak recommendations, and low-certainty evidence can support strong recommendations when the stakes justify action.

## 2. Certainty of evidence

GRADE rates certainty in four levels for each outcome:

- **High:** very confident the true effect is close to the estimate; further research unlikely to change confidence.
- **Moderate:** moderately confident; true effect likely close but may differ meaningfully.
- **Low:** limited confidence; true effect may differ substantially.
- **Very low:** very little confidence; the estimate may be far from the truth.

Ratings start by design: **randomized trials begin at high certainty; observational studies begin at low certainty**. Certainty is then adjusted by five domains for **downgrading**:

1. **Risk of bias:** flaws in study design/execution that distort estimates (use RoB 2 for RCTs, ROBINS-I for observational studies; see EV-000014).
2. **Inconsistency:** unexplained heterogeneity in direction or magnitude of effects across studies (I², overlapping vs. non-overlapping CIs, subgroup contradictions).
3. **Indirectness:** evidence does not directly answer the question — different population, intervention, comparator, outcome, or setting (PICO mismatch).
4. **Imprecision:** wide confidence intervals or small event counts that fail to exclude important benefit or harm; judged by whether CIs cross decision thresholds, not by p-values alone. Optimal information size (OIS) is a rule of thumb.
5. **Publication bias:** suspected when small positive trials dominate and large trials are missing; assessed via funnel plots and trial-registration checks.

And three domains for **upgrading** observational evidence:

1. **Large magnitude of effect** (e.g., RR >2 or <0.5 from consistent evidence).
2. **Dose-response gradient.**
3. **All plausible confounding would reduce (not increase) the observed effect** — e.g., residual confounding likely biases toward null, so observed association may underestimate truth.

## 3. Evidence-to-decision (EtD) framework

GRADE's recommendation process weighs seven criteria:

- Certainty of evidence
- Balance of desirable vs. undesirable effects (magnitude, number needed to treat/harm)
- Values and preferences of patients
- Cost and resource use (cost-effectiveness, affordability, opportunity cost)
- Equity, acceptability, feasibility
- Whether the intervention is a new technology vs. established practice

Panel judgments produce recommendations as **strong** ("we recommend") or **conditional/weak** ("we suggest"), and direction (for/against). Strong recommendations imply most patients should receive the intervention; conditional implies shared decision-making is appropriate.

## 4. GRADE in practice

- **Summary of Findings (SoF) tables** present absolute and relative effects per outcome with certainty ratings — the standard format in Cochrane reviews.
- **GRADEpro software** (McMaster) automates certainty rating workflows.
- **GRADE for diagnostic tests, prognostic models, and non-randomized evidence** — extensions adapt the framework to different evidence types.
- **Living guidelines** use GRADE with continuous evidence surveillance (e.g., MAGIC evidence ecosystem, BMJ rapid recommendations).
- **GRADE for network meta-analysis** provides guidance on rating certainty in NMA.

## 5. Strengths and limitations

**Strengths:** transparent, explicit, and widely adopted; forces explicit trade-offs; separates certainty from recommendation strength; accommodates non-RCT evidence through upgrading; standardizes guideline methodology globally; supported by software and training infrastructure.

**Limitations:** rating requires judgment — inter-rater reliability is imperfect, particularly for inconsistency and imprecision; starting-certainty defaults can be debated (some argue well-conducted observational studies deserve higher starts); publication bias assessment is unreliable when few studies exist; the framework does not resolve conflicts between panel values and evidence; complexity limits use outside guideline development.

## 6. GRADE variants and extensions

The core GRADE framework has been adapted for contexts beyond standard intervention reviews:

- **GRADE for diagnostic test accuracy:** rates certainty for sensitivity/specificity evidence; thresholds for rating down differ (imprecision judged against clinically important differences in accuracy).
- **GRADE for prognostic evidence and prediction models:** addresses certainty for association and prediction rather than intervention effects.
- **GRADE for non-randomized studies of interventions (NRSI):** ROBINS-I risk-of-bias integration; upgrading criteria apply when residual confounding likely biases toward null.
- **GRADE-CERQual:** rates confidence in qualitative evidence synthesis — the qualitative counterpart used in EtD for values and implementation questions.
- **GRADE for network meta-analysis:** additional domains address intransitivity, incoherence, and comparison-level risk of bias.

## 7. Relationship to other frameworks

GRADE complements rather than replaces evidence hierarchies (EV-000015): the hierarchy suggests where evidence typically comes from; GRADE rates how much confidence each piece deserves regardless of design label. GRADE also underpins guideline development (EV-000018) and is increasingly embedded in health technology assessment bodies (NICE, CADTH, PBAC).

## 7. Safety note

GRADE ratings inform, but do not replace, clinical judgment. Strong recommendations reflect panel consensus given stated criteria, not mandates for individual patients.
