---
title: "EV-000011 — Health Economics and Economic Evaluation: QALY, ICER, and Cost-Effectiveness Analysis"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/evidence/EV-000011-health-economics-qaly-icer.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`evidence/`"
status: Active
last_verified: 2026-11-25
cross_references: "EV-000003 (GRADE), EV-000018 (guidelines), EV-000008 (real-world evidence)"
---
# EV-000011 — Health Economics and Economic Evaluation: QALY, ICER, and Cost-Effectiveness Analysis

**Record type:** Evidence-methodology reference
**Corpus archive:** `evidence/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** EV-000003 (GRADE), EV-000018 (guidelines), EV-000008 (real-world evidence)

## 1. Scope and purpose

Health economics evaluates the allocation of scarce healthcare resources by comparing the costs and consequences of alternative interventions. Economic evaluation sits alongside clinical evidence in health technology assessment (HTA) — bodies such as NICE (UK), CADTH (Canada), PBAC (Australia), and IQWiG (Germany) require economic evidence alongside clinical efficacy for reimbursement decisions. This record covers the principal methods: cost-minimization, cost-effectiveness, cost-utility, and cost-benefit analysis, with emphasis on the QALY and ICER.












## 2. Forms of economic evaluation

- **Cost-minimization analysis (CMA):** used when interventions have equivalent outcomes; compares costs only. Rarely justified — equivalence assumptions are strong.
- **Cost-effectiveness analysis (CEA):** compares costs per unit of natural clinical outcome (e.g., cost per case prevented, cost per life-year gained, cost per symptomatic day avoided). Single-outcome CEA cannot compare across disease areas.
- **Cost-utility analysis (CUA):** compares costs per quality-adjusted life-year (QALY) — the dominant HTA method because it enables comparison across diseases and interventions. One QALY = one year in perfect health.
- **Cost-benefit analysis (CBA):** monetizes all outcomes (including life and health) in currency units; requires controversial valuation of human life and health states; used for regulatory impact analysis and public health interventions where CUA is impractical.
- **Cost-consequence analysis:** reports costs and multiple outcomes without a single summary measure; descriptive rather than decision-analytic.

## 3. The QALY

A QALY integrates mortality and morbidity into a single metric: years of life lived weighted by health-related quality of life.

- **Utility weights** range from 0 (dead) to 1 (perfect health); states worse than death can be valued negatively in some instruments.
- **Measurement methods:** direct techniques (standard gamble — the certainty-equivalent method; time trade-off) derive utilities from individual preferences; indirect methods (EQ-5D, SF-6D, HUI) map health-state descriptions to population-derived preference weights. EQ-5D is the most widely used and required by NICE.
- **Calculation:** QALYs = time in each health state × utility weight; summed over the time horizon.
- **Controversies:** whose preferences count (patients vs. general population); whether QALYs discriminate against disabled people (a year with disability counts less); sensitivity of results to utility instrument choice; ethical objections to treating all QALYs as equal regardless of who receives them.

## 4. The ICER

The incremental cost-effectiveness ratio is the primary summary measure:

**ICER = (Cost_new − Cost_standard) / (Effect_new − Effect_standard)**

- ICER below the willingness-to-pay threshold → new intervention is cost-effective.
- Interpretation requires the cost-effectiveness plane: quadrants I–IV depending on whether new treatment is more/less costly and more/less effective.
- **Dominance:** an intervention that is both cheaper and more effective dominates; one that is both costlier and less effective is dominated.
- **Extended dominance:** an intervention dominated by a weighted average of two others.
- **Thresholds:** NICE uses £20,000–30,000 per QALY (flexible up to ~£50,000 for end-of-life or highly innovative treatments); WHO-CHOICE suggests 1–3× GDP per capita per DALY averted as a rough benchmark; US has no universal threshold though $50,000–150,000/QALY is commonly referenced in literature.
- **Uncertainty:** probabilistic sensitivity analysis (Monte Carlo simulation over parameter distributions) produces cost-effectiveness acceptability curves showing the probability an intervention is cost-effective at each threshold; deterministic sensitivity analysis varies one parameter at a time.

![Standard normal PDF vs empirical histogram](assets/normal.png) <!-- asset:medicine_master_corpus-normal.png -->

![Monte Carlo π estimate (n=20000)](assets/monte_carlo.png) <!-- asset:medicine_master_corpus-monte_carlo.png -->

## 5. Modeling approaches

- **Decision trees:** simple branching models for short-term decisions.
- **Markov models / state-transition models:** patients transition between health states over cycles; the standard for chronic diseases (diabetes, cardiovascular disease); require transition probabilities and cycle length justification.
- **Partitioned survival and individual patient simulation (microsimulation):** used in oncology and when heterogeneity matters.
- **Dynamic transmission models:** infectious disease interventions where effects propagate through populations.
- **Required elements:** time horizon (lifetime preferred), discounting, perspective, data sources (trial vs. real-world vs. literature), and explicit uncertainty characterization.

## 6. Key methodological decisions

- **Perspective:** societal (includes productivity, informal care, patient costs), healthcare system/payer (direct medical costs only), or patient. Perspective choice dramatically affects results.
- **Discounting:** future costs and effects discounted to present value; rates typically 3–5% per year (NICE: 3.5%; some argue differential discounting of costs and effects); controversial because it discriminates against future generations.
- **Time horizon:** should capture all relevant costs and effects — often lifetime for chronic disease.
- **Handling uncertainty:** probabilistic sensitivity analysis is standard; value-of-information analysis determines whether further research is worth its cost.

## 7. Strengths and limitations

**Strengths:** makes resource allocation explicit and comparable; reveals when effective treatments are not affordable; supports priority setting; integrates clinical and economic evidence for HTA; identifies interventions that are both more effective and cost-saving.

**Limitations:** QALY measurement is contested; models depend on assumptions and extrapolations; perspective and threshold choices are value-laden; economic evidence quality often poor in trials (cost data collected inconsistently); real-world cost data sparse; distributional equity effects invisible in aggregate ICERs; publication bias toward favorable economic evaluations.

## 8. Safety note

Economic evaluation informs resource allocation at population level; it should not be used to deny individual patients effective care without ethical safeguards. Educational reference only.
