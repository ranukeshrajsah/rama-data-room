---
title: "EV-000009 — N-of-1 Trials: Single-Patient Experimental Designs"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000009-n-of-1-trials.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000001 (RCTs), EV-000016 (statistical inference), EV-000015 (evidence hierarchies)"
---
# EV-000009 — N-of-1 Trials: Single-Patient Experimental Designs

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000001 (RCTs), EV-000016 (statistical inference), EV-000015 (evidence hierarchies)

## 1. Scope and purpose

An N-of-1 trial is a randomized, controlled experiment conducted in a single patient, using multiple alternating periods of treatment and control to determine whether an intervention works for that specific individual. It is the clinical analogue of the single-subject experimental design (SCED) from psychology and education research, and it sits at the boundary between clinical care and research. N-of-1 trials are uniquely suited to chronic, stable conditions with reversible treatments where population-average trial results may not predict individual response.

## 2. When N-of-1 trials are appropriate

- Condition is chronic and stable enough for repeated measurement.
- Treatment effect is expected to be reversible (washout feasible).
- The outcome can be measured repeatedly and reliably (patient-reported outcomes, symptom scores, physiological measures).
- The question is about an individual's response to a specific treatment (e.g., which of two antihypertensives controls this patient's blood pressure best).
- Multiple treatments or doses can be compared within the same patient, controlling for all patient-level confounders.
- Population trials are infeasible, unethical, or have yielded inconclusive subgroup results.

Typical applications: migraine prophylaxis, ADHD medication selection in children, chronic pain management, statin intolerance evaluation, insomnia treatment, IBS dietary interventions.

## 3. Design elements

- **Randomization of treatment order:** periods are assigned randomly (ABAB, ABA, or randomized block designs) to avoid time trends masquerading as treatment effects.
- **Blinding:** double-blind where possible (placebo or active comparator); open-label N-of-1 trials have substantially weaker validity.
- **Washout periods:** sufficient time between treatment periods for drug effects to clear; duration depends on pharmacokinetics and outcome measurement lag.
- **Pre-specified outcome and analysis:** primary outcome, measurement frequency, and decision rule defined before starting; avoids post-hoc rationalization.
- **Duration:** typically 2–6 treatment periods per arm; longer if outcome variability is high.
- **Adherence monitoring:** pill counts, electronic monitoring, diaries.
- **Aggregation across patients:** series of N-of-1 trials can be aggregated statistically (meta-analysis of single-patient trials) to produce population estimates — combining individual precision with population generalizability.

## 4. Statistical analysis

- **Visual analysis:** time-series plots of outcome by period are the primary tool; trends, level shifts, and overlap assessed graphically.
- **Statistical tests:** t-tests, Mann-Whitney, or mixed-effects models comparing treatment vs. control periods; must account for autocorrelation in repeated measures.
- **Randomization tests:** exact tests based on the randomization distribution — particularly appropriate for small samples and non-normal data.
- **Bayesian approaches:** sequential monitoring of posterior probability of benefit supports early stopping decisions.
- **Effect size:** difference in means or proportions between periods, with confidence intervals.

## 5. Strengths and limitations

**Strengths:** perfect control of patient-level confounding (each patient is their own control); directly answers the individual clinical question; feasible when population trials cannot answer subgroup questions; low cost relative to RCTs; high ecological validity; educational for patients; aggregation across patients yields rigorous evidence.

**Limitations:** only feasible for stable, reversible conditions; carryover and period effects can confound; requires patient commitment and health literacy; blinding often impractical for behavioral interventions; generalizability to other patients is limited unless aggregated formally; publication bias (negative N-of-1 results rarely published); ethical questions when placebo periods involve symptomatic suffering; regulatory acceptance limited.

## 6. Reporting and standards

- **CENT 2015** (CONSORT Extension for N-of-1 Trials) — 14-item checklist covering design, methods, results, discussion.
- **SCRIBE 2016** — for SCED reporting in behavioral research.
- Aggregation frameworks (e.g., Duan's hierarchical model, Bayesian hierarchical pooling) standardize multi-patient synthesis.

## 7. Relationship to other designs

N-of-1 trials invert the usual evidence pyramid: the unit of inference is the individual, not the population. They are best understood as precision-medicine tools nested within broader evidence ecosystems — a positive N-of-1 result establishes efficacy for that patient even if population evidence is weak, while aggregated N-of-1 series contribute to population inference.

## 8. Aggregation and knowledge generation

Individual N-of-1 trials gain scientific value when aggregated. Several approaches exist:

- **Formal meta-analysis of N-of-1 trials:** each trial contributes an effect estimate; standard random-effects meta-analysis applies.
- **Bayesian hierarchical models:** partial pooling across patients, borrowing strength while preserving individual estimates — particularly suited to N-of-1 series.
- **SCED meta-analysis:** standardized mean difference effect sizes computed per participant, aggregated across studies.
- **Practical aggregation:** clinician networks (e.g., N-of-1 networks in ADHD, migraine) pool anonymized trial results to build population evidence while preserving individual precision.

This aggregation transforms N-of-1 trials from isolated clinical exercises into a legitimate evidence-generation strategy — combining the causal rigor of randomization with the generalizability of population synthesis.

## 9. Safety note

N-of-1 trials involve experimental treatment in individual patients; placebo/control periods should not expose patients to unacceptable risk. Medical supervision is required. Educational reference only.
