---
title: "23 — Scenario Generation, Severity Calibration, and Reverse Stress Methods"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/23_Scenario_Generation_Severity_Calibration.md
document_type: document
last_reviewed: 2026-11-30
---
# 23 — Scenario Generation, Severity Calibration, and Reverse Stress Methods

## 23.1 Scenario Generation Frameworks

Stress scenario libraries are typically built through a combination
of methods, each capturing different aspects of tail risk.

### 23.1.1 Historical replay

Take actual historical market data (daily or intraday returns) and
revalue today's portfolio. Advantages: realized joint moves including
correlation spikes; disadvantages: limited to what happened, window
selection matters.

### 23.1.2 Hypothetical scenarios

Design scenarios for states history does not contain: simultaneous
currency crisis and recession, disorderly sovereign default, cyber
outage, geopolitical fragmentation. Advantages: covers unprecedented
risks; disadvantages: designer bias, underestimation of joint severity.

### 23.1.3 Statistical scenario generation

Use Monte Carlo or EVT to sample extreme joint moves consistent with
the fitted dependence model:

1. Fit marginal distributions to each risk factor (GPD tails for
   extremes).
2. Fit a dependence model (Student-t copula, vine copula) capturing
   tail dependence.
3. Sample from the joint distribution conditioned on being in the
   tail (importance sampling or conditional sampling).
4. Revalue the portfolio under each sampled scenario.

This approach is systematic and reproducible but depends on the
correctness of the dependence model — the same Gaussian-copula failure
that undermined CDO pricing applies here if tail dependence is
misspecified.


## 23.2 Severity Calibration

How severe should a scenario be? Three approaches:

### 23.2.1 Historical percentile

Rank scenarios by a severity metric (e.g., weighted index move) and
take the worst decile — a "1-in-10-year" or "1-in-25-year" stress.
Transparent but mechanically limited to observed history.

### 23.2.2 Model-consistent severity

Require the scenario loss to exceed the model's 99.9% ES — stress
testing fills the region VaR/ES cannot see. If the severe scenario
loses less than ES, either the scenario library is too tame or the
ES model is too fat-tailed; the discrepancy is a finding.

### 23.2.3 Reverse-engineered plausibility

For reverse stress testing, severity is determined endogenously by
the break-even condition, then plausibility is assessed by translating
implied factor moves into probability language.

## 23.3 Reverse Stress Testing Methods

### 23.3.1 Optimization-based search

Find the factor configuration minimizing a plausibility metric
(Mahalanobis distance under the fitted distribution) subject to the
failure condition $\Delta V = V_{\text{failure}}$. Solved via
constrained optimization, Monte Carlo search, or adjoint methods on
the pricing function.

### 23.3.2 Importance sampling

Sample scenarios concentrated near the estimated failure boundary;
more efficient than naive Monte Carlo for rare failure events.

### 23.3.3 Adjoint methods

For large portfolios, adjoint (reverse-mode) differentiation computes
the sensitivity of portfolio value to all risk factors in one pass,
enabling efficient search for failure scenarios.

## 23.4 Horizon and Correlation Adjustments

### 23.4.1 Horizon scaling

Scenario severity must be horizon-consistent: a 1-day scenario and a
3-month scenario are different objects. Volatility scales roughly as
$\sqrt{T}$ for iid factors, but correlations converge toward 1 in
crises — scenarios that use crisis magnitudes with calm correlations
understate joint losses.

### 23.4.2 Crisis covariance

Estimate the covariance matrix within the stressed window or on a
crisis subsample, not the full sample. Calm-period correlations in a
crisis scenario is the most common and most dangerous error.

## 23.5 References

- Grundke, "A universal approach to computing portfolio loss
distributions in stress scenarios", *Journal of Risk* 5(3), 2003.
- Breuer & Csiszár, "Reverse stress testing", *Journal of Risk* 15(4),
  2013.
- Glasserman, Kang, Kang, "Stress scenario selection by empirical
  loss maximization", *Journal of Banking & Finance* 70, 2016.
- BCBS, "Principles for Sound Stress Testing Practices and
  Supervision", 2009.
