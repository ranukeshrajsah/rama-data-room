---
title: "STAT-000021 — Cost-Effectiveness Analysis and Decision-Analytic Methods"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/statistics/STAT-000021-cost-effectiveness.md
document_type: reference
last_reviewed: 2026-11-25
corpus_archive: "`statistics/`"
status: Active
last_verified: 2026-11-25
cross_references: "STAT-000003 (confidence intervals), STAT-000011 (meta-analysis), STAT-000013 (sample size), STAT-000020 (ML evaluation), EV-000003 (GRADE)"
---
# STAT-000021 — Cost-Effectiveness Analysis and Decision-Analytic Methods

**Record type:** Biostatistics reference
**Corpus archive:** `statistics/`
**Status:** Active
**Last verified:** 2026-11-25
**Cross-references:** STAT-000003 (confidence intervals), STAT-000011 (meta-analysis), STAT-000013 (sample size), STAT-000020 (ML evaluation), EV-000003 (GRADE)

## 1. Scope and purpose

Cost-effectiveness analysis (CEA) evaluates whether health interventions provide value for money by comparing costs and health outcomes across alternatives. It informs reimbursement decisions (NICE, ICER, PBAC), clinical guideline prioritization, and health system resource allocation. This record covers the analytical framework, outcome measures, modeling approaches, and uncertainty analysis.

## 2. Analytical perspectives and frameworks

- **Perspective:** whose costs and outcomes count — healthcare system/payer, societal (includes productivity losses, caregiver costs, patient out-of-pocket), or patient. The perspective determines which costs are included; societal perspective is the gold standard for economic evaluation.
- **Time horizon:** must capture all relevant costs and outcomes — lifetime horizon for chronic diseases; trial duration for acute interventions.
- **Discounting:** future costs and health effects are discounted to present value (typically 3–5% per year for costs, 1.5–3.5% for health effects). The discount rate reflects time preference; differential discounting of costs vs. health effects is debated.

## 3. Outcome measures

- **Cost-effectiveness:** cost per unit of natural health outcome — cost per life-year gained, cost per case detected, cost per hospitalization avoided.
- **Cost-utility analysis (CUA):** cost per quality-adjusted life-year (QALY) — the preferred metric for comparing across diseases. QALY = life-years × quality-of-life weight (utility, 0 = dead, 1 = perfect health). Utilities from standard instruments (EQ-5D, SF-6D) or direct methods (standard gamble, time trade-off).
- **Cost-benefit analysis (CBA):** both costs and outcomes in monetary units — requires valuing health in dollars (willingness-to-pay thresholds, human capital approach); less common in health economics.
- **Cost-consequence analysis:** costs and multiple outcomes without a single ratio.

## 4. Incremental analysis

The core calculation: **incremental cost-effectiveness ratio (ICER)** = (Cost_A − Cost_B) / (Effect_A − Effect_B) — the additional cost per additional unit of health effect when switching from B to A.

- **Dominance:** if A is both cheaper and more effective → A dominates B (no ICER needed). If A is more expensive and less effective → B dominates A.
- **Extended dominance:** a mix of two strategies may dominate a third.
- **Cost-effectiveness plane:** plots incremental costs (y-axis) vs. incremental effects (x-axis); four quadrants determine whether ICER is meaningful.

## 5. Decision-analytic modeling

When trial data are insufficient for lifetime horizon or all relevant outcomes, **decision-analytic models** synthesize evidence:

- **Decision trees:** simple branching for short-term decisions with discrete outcomes.
- **Markov models / state-transition models:** cohort transitions between health states (e.g., Well → Mild Disease → Severe Disease → Dead) over cycles (typically annual) with transition probabilities, utilities, and costs per state. The standard for chronic disease CEA.
- **Microsimulation / individual patient simulation:** simulate individuals through the model — captures heterogeneity and continuous risk factors; computationally intensive.
- **Partitioned survival models:** simpler three-state models (progression-free, progressed, dead) common in oncology.
- **Dynamic transmission models:** infectious disease interventions where individual outcomes affect population transmission.

## 6. Threshold analysis

The **cost-effectiveness threshold** (willingness-to-pay) determines whether an ICER represents good value:

- **NICE (UK):** £20,000–£30,000 per QALY threshold.
- **ICER (US):** $100,000–$150,000 per QALY commonly cited (context-dependent).
- **WHO-CHOICE:** 1–3× GDP per capita per DALY averted for low/middle-income countries.
- Thresholds are contested — they reflect societal values, opportunity costs, and budget constraints; they are not scientific constants.

## 7. Uncertainty analysis

- **Probabilistic sensitivity analysis (PSA):** assign distributions to all input parameters (beta for probabilities, gamma for costs, lognormal for relative risks), sample simultaneously (typically 1,000–10,000 iterations), and propagate through the model. Produces a distribution of ICERs and **cost-effectiveness acceptability curves (CEACs)** — probability each intervention is cost-effective at each threshold.
- **Deterministic sensitivity analysis:** vary one parameter at a time to identify influential inputs — tornado diagrams.
- **Scenario analysis:** structural uncertainty (alternative model structures, perspectives).
- **Value of information analysis:** expected value of perfect information (EVPI) and partial information (EVPPI) — quantifies the value of reducing uncertainty to guide research prioritization.

## 8. Data sources and evidence synthesis

- **Trial-based CEA:** alongside RCTs — high internal validity but limited generalizability and time horizon.
- **Model-based CEA:** synthesizes multiple evidence sources — requires careful attention to heterogeneity and transportability.
- **Systematic reviews and meta-analyses** provide input parameters (see STAT-000011).
- **Real-world evidence:** claims databases, registries for costs and outcomes in routine practice.

## 9. Reporting standards

- **CHEERS 2022** (Consolidated Health Economic Evaluation Reporting Standards): checklist for CEA reporting.
- **Drummond checklist** and **BMJ economic evaluation guidelines** for appraisal.
- ISPOR task force reports on modeling, PSA, and threshold methods.

## 10. Pitfalls

- Inappropriate perspective (omitting societal costs).
- Inconsistent discounting of costs and effects.
- Ignoring uncertainty — presenting a single ICER without PSA.
- Structural assumptions driving results more than parameter uncertainty.
- Comparing ICERs across studies with different perspectives, time horizons, or thresholds.
- Using QALYs without considering equity concerns (QALY maximization may disadvantage disabled or elderly populations).

## 11. Software

R (`hesim`, `heemod`, `dampack`, `BCEA`), Excel-based models (common but error-prone), TreeAge, Simul8, Python (`pyMTM`), specialized packages for Markov modeling.

## 12. Safety note

Cost-effectiveness analysis informs but does not determine resource allocation; ethical considerations, equity, and political context must accompany economic evidence.
