---
title: Reading Paths by Role
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/00_MASTER_INDEX/READING_PATHS_BY_ROLE.md
document_type: document
last_reviewed: 2026-11-30
status: "Standing document; paths are cumulative and assume canonical (`NN`-numbered) directories."
---
# Reading Paths by Role

**RQFI Corpus — Master Index Supplement**
**Status:** Standing document; paths are cumulative and assume canonical (`NN`-numbered) directories.

---

## 1. Purpose

The corpus contains ~500 files across 29 knowledge divisions and 12 infrastructure divisions. No reader — human or model — consumes it linearly. This document defines three curated reading paths, one per persona, each specifying: entry points, ordered sequences, optional depth branches, time budget, and the exit criteria that indicate the path has been completed.

All paths share a common trunk (Sections 2) and diverge in the applied half.

---








## 2. Shared Trunk (All Roles)

Before any role-specific path, every reader should complete the orientation block:

1. `README.md` (corpus root) — scope, taxonomy, conventions.
2. `00_MASTER_INDEX/MASTER_INDEX.md` — division map and reading order.
3. `01_CORPUS_ARCHITECTURE/MASTER_BLUEPRINT.md` — design principles, evidence model, knowledge stores.
4. `01_CORPUS_ARCHITECTURE/DIVISION_COVERAGE_MATRIX.md` — this pass's per-division inventory.
5. `02_MATHEMATICAL_FOUNDATIONS/00_DIVISION_OVERVIEW.md` — the division-1 map; skim the 24 topic files, read deeply only calculus, linear algebra, probability, optimization, PDEs.

**Exit criterion:** the reader can state the corpus's 30-division taxonomy, the six knowledge stores, and the evidence-grade vocabulary (sourced / derived / computed / hypothesis).

---

## 3. Path A — Student / Self-Taught Learner

**Profile:** building foundational competence; needs derivations and intuition over production detail; ~120–180 hours of reading.

### Stage A1 — Mathematical machinery (Divisions 1–2)

Order: `01_CALCULUS` → `02_LINEAR_ALGEBRA` → `03_PROBABILITY_THEORY` → `19_PROBABILITY_DISTRIBUTIONS` → `04_OPTIMIZATION` → `05_PARTIAL_DIFFERENTIAL_EQUATIONS` (skim) → `20_STOCHASTIC_PROCESSES` → `03_STOCHASTIC_FINANCE/00_DIVISION_OVERVIEW` → `01_BROWNIAN_MOTION` → `02_ITO_CALCULUS` → `08_GEOMETRIC_BROWNIAN_MOTION` → `05_GIRSANOV_THEOREM`.

Skip for the first pass: measure theory (06), Fourier (07), complex analysis (08), game theory (11), Laplace transforms (15), graph theory (16), combinatorics (17), functional analysis (18, 21), special functions (12) — return when needed by a downstream file.

### Stage A2 — Pricing spine (Divisions 3–6)

`04_FINANCIAL_ECONOMICS/00` → `01_NO_ARBITRAGE` → `02_CAPM` → `05_DERIVATIVES_PRICING/00` → `01_BLACK_SCHOLES` → `02_BLACK_SCHOLES_DEEP` → `03_BINOMIAL_TRINOMIAL_TREES` → `04_FINITE_DIFFERENCE_PDE` → `07_FIXED_INCOME/00` → `01_bond_mathematics_and_valuation` → `02_yield_curve_construction_and_bootstrapping` → `06_VOLATILITY_MODELING/00` → `02_HISTORICAL_REALIZED_IMPLIED_VOLATILITY` → `04_IMPLIED_VOLATILITY_SURFACES`.

### Stage A3 — Risk and portfolio (Divisions 7–11)

`08_CREDIT_RISK/00` → `01_pd_lgd_ead_and_expected_loss_framework` → `09_COUNTERPARTY_RISK_XVA/00` → `01_counterparty_credit_risk_and_exposure_basics` → `10_RISK_MANAGEMENT/00` → `01_VaR_Methodologies` → `02_Expected_Shortfall_and_Spectral_Risk` → `11_PORTFOLIO_THEORY/00` → `01_Mean_Variance_Optimization` → `03_Factor_Investing` → `05_Shrinkage_Minimum_Variance_Robust`.

### Stage A4 — Empirical and computational (Divisions 14–17)

`14_TIME_SERIES_ECONOMETRICS/00` → `01_Univariate_Models_AR_MA_ARMA_ARIMA` → `03_Stationarity_Unit_Root_Tests` → `05_Cointegration_Engle_Granger_Johansen` → `08_State_Space_Kalman_Filter` → `11_Nonlinear_GARCH_VariANTS` → `17_NUMERICAL_METHODS/00` → `11_MONTE_CARLO_VARIANCE_REDUCTION` → `15_MACHINE_LEARNING_FINANCE/16_LEAKAGE_OVERFITTING_PITFALLS_FINANCIAL_ML` (read early — it inoculates against the most common student error).

### Stage A5 — Applied survey (Divisions 21–30, overviews only)

Read only the `00_DIVISION_OVERVIEW` of each applied division, plus `29_PROFESSIONAL_PRACTICE/05_reading_lists_by_level` for the canonical textbook ordering.

**Deliverable:** ability to derive Black–Scholes from no-arbitrage, price a bond from a bootstrapped curve, compute VaR/ES for a simple portfolio, and explain why backtests lie.

---

## 4. Path B — Quantitative Researcher

**Profile:** PhD-level or experienced researcher; needs the frontier, the literature hooks, and the places where the corpus is thin; ~200–300 hours.

### Stage B1 — Foundations at research depth

Complete the student trunk but skip pedagogical scaffolding: read `02_MATHEMATICAL_FOUNDATIONS` topical files at file level (not overview), especially `06_MEASURE_THEORY`, `18_FUNCTIONAL_ANALYSIS`, `20_STOCHASTIC_PROCESSES`, `24_CALCULUS_OF_VARIATIONS`.

### Stage B2 — Stochastic machinery to frontier

`03_STOCHASTIC_FINANCE` in full, then `28_ADVANCED_RESEARCH/01_rough_volatility_rough_paths` → `02_signature_methods` → `03_deep_hedging` → `04_neural_sde_generative_models` → `05_quantum_finance` → `06_topological_data_analysis_markets` → `15_conformal_prediction_financial_risk`.

Cross-reference `37_ACADEMIC_LITERATURE/02_DERIVATIVES_VOLATILITY_LITERATURE` for the primary-source list (Gatheral, Bayer–Friz–Gatheral, El Euch–Rosenbaum, Horvath–Jacquier, Deep Hedging et al.).

### Stage B3 — Asset pricing research agenda

`04_FINANCIAL_ECONOMICS` in full → `27_MACRO_FINANCE/02_dsge_models` and `07_yield_curve_term_premium_forecasting` → `16_STATISTICAL_RESEARCH/12_CAUSAL_INFERENCE_POTENTIAL_OUTCOMES_IV_RDD_SYNTHETIC_CONTROL_DID_MATCHING` → `28_ADVANCED_RESEARCH/07_causal_ml_finance` and `27_causal_discovery_finance`.

### Stage B4 — Empirical rigor

`14_TIME_SERIES_ECONOMETRICS` files `05`–`13`, `16`, `18`, `20`–`24` → `16_STATISTICAL_RESEARCH/01`–`11`, `13`–`21` → `15_MACHINE_LEARNING_FINANCE` files `03`, `16`, `17`, `18` → `28_ADVANCED_RESEARCH/08_agent_based_market_simulation`, `14_systemic_risk_contagion_networks`, `19_optimal_transport_finance`, `20_transfer_federated_learning_finance`, `25_multi_agent_rl_trading`, `26_bayesian_deep_learning_finance`.

### Stage B5 — Research infrastructure

`20_RESEARCH_INFRASTRUCTURE/00` → `01_experiment_tracking` → `06_reproducibility` → `10_archival_citation` → `14_reproducible_environments`; `18_DATA_ENGINEERING/06_data_quality_validation` and `10_reproducible_pipelines`; `41_QUALITY_AUDITS/00_AUDIT_FRAMEWORK`.

**Deliverable:** a defensible research design — data provenance, multiple-testing control, purged CV, out-of-sample discipline, and a citation trail through `37_ACADEMIC_LITERATURE` and `34_KNOWLEDGE_GRAPH`.

---

## 5. Path C — Quantitative Practitioner

**Profile:** desk quant, risk manager, or engineer; needs instrument mechanics, model implementation, regulation, and production constraints; ~150–220 hours.

### Stage C1 — Market plumbing

`04_FINANCIAL_INSTRUMENTS` in full → `05_DERIVATIVES_PRICING/00` → `01_BLACK_SCHOLES` → `09_IR_DERIVATIVES_SWAPS_CAPS_FLOORS_SWAPTIONS` → `11_CREDIT_DERIVATIVES_CDS` → `13_FX_DERIVATIVES` → `14_COMMODITY_DERIVATIVES` → `07_FIXED_INCOME` files `01`–`07` → `08_CREDIT_RISK` files `01`–`07`.

### Stage C2 — Risk and XVA (the practitioner core)

`10_RISK_MANAGEMENT/00` → `01`–`08`, `16`, `21`, `23`, `24`, `28` → `09_COUNTERPARTY_RISK_XVA` files `01`–`09`, `11`–`16` → `25_REGULATION_GOVERNANCE/02_basel_iii_iv`, `05_emir_dodd_frank_clearing`, `12_crisis_stress_model_risk_operational_resilience` → `38_REGULATORY_DOCUMENTS/01_BASEL_FRAMEWORK`.

### Stage C3 — Trading and execution

`12_QUANTITATIVE_TRADING` canonical files `01`–`08`, `20`, `25`, `33` (skip the `50`–`74` duplicate block pending deduplication) → `13_MARKET_MICROSTRUCTURE` files `01`–`09`, `13`, `17`–`19`, `25`, `26` → `19_SOFTWARE_ENGINEERING` files `01`–`07`, `11`, `14`.

### Stage C4 — Portfolio and asset management

`11_PORTFOLIO_THEORY` files `01`–`08`, `13`, `26` → `30_INTEGRATED_APPLICATIONS` files `01`–`08`, `13`, `16`, `18`, `20` → `26_FINANCIAL_INSTITUTIONS/06_asset_management`, `07_insurance`, `08_pension_systems`.

### Stage C5 — Domain overlays (pick per mandate)

- **FI/credit desk:** Divisions 7, 8, 9 + `12_QUANTITATIVE_TRADING/21`, `27`, `38`, `40`, `44`, `45`.
- **Macro/strategies:** Division 27 + `12_QUANTITATIVE_TRADING/18`, `32`, `35`–`37`, `40`, `55`, `57`, `65` + `21_INTERNATIONAL_FINANCE`.
- **Crypto/digital:** Division 23 + `12_QUANTITATIVE_TRADING/09`, `66` + `33_FINANCIAL_DATASETS/03`.
- **Data/platform engineering:** Divisions 18, 19, 20 + `39_IMPLEMENTATION_CODE`.

**Deliverable:** ability to spec a model to validation standard, run exposure simulation for XVA, defend a strategy's capacity and crowding analysis, and cite the governing regulation.

---

## 6. Path Selection Guide

| Signal | Recommended path |
|---|---|
| No finance background; building fundamentals | A (Student) |
| PhD / publication track / novel method | B (Researcher) |
| Industry role within 12 months | C (Practitioner) |
| Model-risk / validation function | C, Stages C1–C2 + `24_model_risk_quantification_validation` |
| Data/platform engineer supporting quants | C, Stage C5 data/platform + A1–A2 |

## 7. Cross-Path Resources

Regardless of path: `32_EQUATIONS_MODELS_REGISTRY` for formula lookup, `35_WORKED_EXAMPLES` for numerical sanity checks, `36_CASE_STUDIES` for failure-mode grounding, `40_COMPARATIVE_ANALYSIS` for model selection, `41_QUALITY_AUDITS` for corpus-health awareness.
