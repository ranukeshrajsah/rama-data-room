---
title: Per-Division Audit Checklist Template
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/41_QUALITY_AUDITS/03_PER_DIVISION_AUDIT_CHECKLIST.md
document_type: document
last_reviewed: 2026-11-30
division: "41_QUALITY_AUDITS · **Purpose:** standardized checklist for auditing any division · **Usage:** copy this template, customize for each division, file with audit report"
---
# Per-Division Audit Checklist Template

**Division:** 41_QUALITY_AUDITS · **Purpose:** standardized checklist for auditing any division · **Usage:** copy this template, customize for each division, file with audit report

This template provides a division-specific audit checklist. Auditors should complete every item, marking each as Pass, Fail, or N/A with line references for failures. The checklist is designed to be thorough but efficient — most checks take < 1 minute per document.

## 1. Division metadata

- **Division number:** ___
- **Division name:** ___
- **Number of documents:** ___
- **Total word count:** ___
- **Audit date:** ___
- **Auditor:** ___
- **Division owner:** ___


## 2. Structural checks (all documents)

For each document in the division:

- [ ] **File naming:** follows convention `NN_TOPIC_NAME.md` (two-digit prefix)
- [ ] **Header metadata:** contains division, difficulty, prerequisites (if applicable)
- [ ] **Section numbering:** consistent hierarchical numbering (## 1., ### 1.1, etc.)
- [ ] **Cross-references:** internal links resolve correctly (no broken links)
- [ ] **Math formatting:** LaTeX equations use `$$...$$` or `$...$` correctly
- [ ] **Code blocks:** fenced with language identifier (`python`, `r`, `matlab`, etc.)
- [ ] **References:** at least 3 canonical references cited
- [ ] **Word count:** within expected range for document type (see division README)

## 3. Content checks (all documents)

- [ ] **Accuracy:** no material errors in formulas, claims, or numerical examples
- [ ] **Completeness:** covers stated scope; no major gaps
- [ ] **Clarity:** logical flow, consistent notation, readable
- [ ] **Currency:** reflects current best practices, regulations, and research
- [ ] **Examples:** includes at least one worked example with realistic parameters
- [ ] **Limitations:** discusses limitations, assumptions, and edge cases
- [ ] **Code quality** (if applicable): code is runnable, well-commented, uses standard libraries

## 4. Division-specific checks

### 4.1 Mathematical foundations (02–03)

- [ ] All theorems stated with conditions and proofs or references
- [ ] Notation consistent with standard references (Hull, Shreve, Karatzas-Shreve)
- [ ] Measure-theoretic concepts properly defined (filtrations, adapted processes)
- [ ] No informal proofs presented as rigorous

### 4.2 Derivatives and volatility (05–07)

- [ ] Option pricing formulas verified against Hull or Haug
- [ ] Greeks formulas correct (delta, gamma, vega, theta, rho)
- [ ] Implied volatility algorithms described correctly
- [ ] Volatility models (GARCH, Heston, SABR) parameters and constraints accurate
- [ ] Calibration methods (MLE, least squares, Kalman filter) correctly described

### 4.3 Fixed income and credit (07–09)

- [ ] Yield curve bootstrap methods correct (bootstrapping vs spline)
- [ ] Bond pricing formulas account for accrued interest, day count conventions
- [ ] CDS pricing formulas (reduced-form, structural) correct
- [ ] Credit risk models (KMV, CreditMetrics) assumptions accurate
- [ ] Regulatory capital formulas (Basel III/IV) current

### 4.4 Risk management and portfolio theory (10–12)

- [ ] VaR/ES formulas correct (historical, parametric, Monte Carlo)
- [ ] Portfolio optimization formulations convex and solvable
- [ ] Risk parity and factor models correctly described
- [ ] Backtesting methodology (walk-forward, out-of-sample) proper
- [ ] Performance metrics (Sharpe, Sortino, Calmar) formulas correct

### 4.5 Trading and microstructure (12–14)

- [ ] Market microstructure models (Kyle, Glosten-Milgrom) accurate
- [ ] Execution algorithms (TWAP, VWAP, POV) correctly described
- [ ] High-frequency trading topics (latency, co-location) current
- [ ] Order book dynamics and LOB models accurate

### 4.6 Econometrics and time series (14–15)

- [ ] Stationarity tests (ADF, KPSS, PP) correctly described
- [ ] Cointegration tests (Engle-Granger, Johansen) accurate
- [ ] GARCH family models (GARCH, EGARCH, GJR-GARCH) correctly specified
- [ ] State-space models (Kalman filter) properly formulated
- [ ] Regime-switching models (Hamilton filter, HMM) accurate

### 4.7 Machine learning (15–16)

- [ ] ML algorithms correctly described (not just listed)
- [ ] Feature engineering for financial data appropriate
- [ ] Overfitting prevention (cross-validation, regularization) discussed
- [ ] Interpretability methods (SHAP, LIME) accurately described
- [ ] No lookahead bias in examples or methodology

### 4.8 Data and software engineering (18–20)

- [ ] Data quality issues (missing data, outliers, corporate actions) addressed
- [ ] API design patterns appropriate for financial data
- [ ] Database schemas normalized and efficient
- [ ] Code examples use current libraries and best practices
- [ ] Testing methodology (unit, integration, property-based) appropriate

### 4.9 Regulation and governance (25–27)

- [ ] Regulatory frameworks current (Dodd-Frank, MiFID II, Basel III/IV)
- [ ] Compliance requirements accurately stated
- [ ] Risk governance structures (three lines of defense) correct
- [ ] Stress testing methodologies (CCAR, EBA) current

### 4.10 Implementation code (39)

- [ ] All code examples runnable (tested or verified)
- [ ] Code uses standard libraries (numpy, pandas, scipy, sklearn)
- [ ] Numerical methods appropriate for problem (no naive O(n²) when O(n log n) exists)
- [ ] Error handling and edge cases addressed
- [ ] Performance considerations discussed (vectorization, memory)

### 4.11 Quality audits (41)

- [ ] Audit methodology documented and reproducible
- [ ] Checklists complete and specific
- [ ] Scoring rubrics objective and calibrated
- [ ] Known issues register up-to-date
- [ ] Quality metrics dashboard functional

### 4.12 Version history (43)

- [ ] Changelogs complete and accurate
- [ ] Migration notes clear and tested
- [ ] Deprecation policies enforced
- [ ] Compatibility guarantees documented

## 5. Summary

- **Total documents audited:** ___
- **Pass:** ___
- **Fail:** ___
- **N/A:** ___
- **Overall assessment:** ___

## 6. Findings

List all failures with document name, line reference, and recommended fix:

| Document | Line | Issue | Severity | Recommended Fix |
|---|---|---|---|---|
| | | | | |

## 7. Sign-off

- **Auditor signature:** ___
- **Date:** ___
- **Division owner acknowledgment:** ___
- **Date:** ___
