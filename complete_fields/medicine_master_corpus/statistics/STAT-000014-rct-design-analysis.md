---
title: "STAT-000014 — Randomized Controlled Trial Design and Analysis: ITT, Per-Protocol, and Interim Analyses"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000014-rct-design-analysis.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000005 (multiple testing), STAT-000006 (Bayesian inference), STAT-000010 (survival), STAT-000013 (sample size), EV-000001 (RCTs), EV-000016 (p-values)"
---
# STAT-000014 — Randomized Controlled Trial Design and Analysis: ITT, Per-Protocol, and Interim Analyses

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000003 (confidence intervals), STAT-000004 (hypothesis testing), STAT-000005 (multiple testing), STAT-000006 (Bayesian inference), STAT-000010 (survival), STAT-000013 (sample size), EV-000001 (RCTs), EV-000016 (p-values)

## 1. Scope and purpose

This record covers the statistical machinery specific to randomized controlled trials: analysis populations, handling of protocol deviations and missing data, interim analyses and early stopping, multiplicity control across endpoints, and adaptive designs. For trial design and reporting standards (SPIRIT, CONSORT), see EV-000001.

## 2. Analysis populations

- **Intention-to-treat (ITT):** all randomized participants analyzed in their assigned treatment group, regardless of adherence, crossover, or dropout. Preserves the benefits of randomization (baseline comparability) and estimates the *effect of assignment* — the policy-relevant estimand. ITT is the primary analysis in superiority trials.
- **Per-protocol (PP):** only participants who adhered to the protocol as specified. Estimates the *effect of treatment received under ideal conditions*; susceptible to selection bias because adherence correlates with prognosis. PP is supportive/secondary, not primary.
- **As-treated:** analyzed by treatment actually received — similar biases to PP; used when treatment switching is the estimand of interest (e.g., treatment-policy vs. hypothetical estimands in ICH E9(R1) framework).
- **Modified ITT:** all randomized participants with at least one post-baseline measurement — pragmatic variant when full ITT is infeasible.

The **estimand framework** (ICH E9(R1)) formalizes what is being estimated: treatment condition, population, variable, intercurrent event strategy (treatment policy, hypothetical, composite, while-on-treatment), and population-level summary.

## 3. Missing data in trials

- **Missing completely at random (MCAR):** missingness unrelated to data — complete-case analysis unbiased but inefficient.
- **Missing at random (MAR):** missingness depends on observed data — multiple imputation or maximum likelihood valid.
- **Missing not at random (MNAR):** depends on unobserved values — requires sensitivity analysis or pattern-mixture models.

Standard approaches: multiple imputation (see STAT-000016), inverse probability weighting, mixed models for repeated measures (MMRM — preferred for longitudinal continuous outcomes). "Last observation carried forward" is discouraged (assumes implausible missingness mechanism). Sensitivity analyses should explore departures from MAR.

## 4. Interim analyses and early stopping

- **Group-sequential designs:** pre-specified looks at accumulating data with adjusted significance boundaries (O'Brien–Fleming: conservative early, liberal late; Pocock: constant boundary; Lan–DeMets alpha-spending: flexible timing).
- **Spending functions** allocate Type I error across looks; the maximum α is preserved.
- **Futility stopping:** conditional power or beta-spending rules for stopping when the trial is unlikely to succeed.
- **Error spending for harm:** independent monitoring for safety may use separate boundaries.
- **Data monitoring committees (DMCs)** review unblinded interim data; stopping rules must be pre-specified to avoid operational bias.
- **Sample size re-estimation:** blinded (variance-only) re-estimation is safe; unblinded re-estimation requires careful control of Type I error.

## 5. Multiplicity in trials

- **Multiple endpoints:** gatekeeping procedures, hierarchical testing (test primary first; secondaries only if primary significant), or graphical approaches.
- **Multiple treatment arms:** Dunnett's test (each arm vs. control) or gatekeeping.
- **Subgroup analyses:** pre-specified only; multiplicity-adjusted or labeled exploratory.
- **Interim + final:** alpha spending handles the sequential aspect; endpoint multiplicity handled separately.

## 6. Adaptive designs

- **Response-adaptive randomization:** allocation probabilities shift toward better-performing arms — requires careful Type I error control and can compromise estimation.
- **Seamless phase II/III:** transition from dose-finding to confirmatory within one trial.
- **Platform trials:** shared control arm across multiple interventions with pre-specified rules for adding/dropping arms (e.g., REMAP-CAP, I-SPY 2).
- All adaptive features must be pre-specified; unplanned adaptations invalidate confirmatory claims.

## 7. Analysis methods by outcome type

- **Continuous:** t-test, ANOVA, linear regression adjusting for stratification factors; MMRM for longitudinal.
- **Binary:** chi-square, logistic regression; risk differences/RRs with CIs.
- **Time-to-event:** log-rank test and Cox model (see STAT-000010); RMST as robust alternative.
- **Ordinal:** proportional odds models.
- **Count:** Poisson/negative binomial regression.
- **Adjust for stratification factors** used in randomization; covariate adjustment improves precision when prognostic.

## 8. Reporting and appraisal

CONSORT 2010 checklist covers flow diagram, analysis populations, missing data, interim analyses. Statistical analysis plan (SAP) should be finalized before unblinding. See EV-000001 for appraisal tools (Cochran RoB 2).

## 9. Safety note

Trial results inform treatment decisions affecting millions; rigorous adherence to pre-specified analysis plans is essential for trustworthy evidence.
