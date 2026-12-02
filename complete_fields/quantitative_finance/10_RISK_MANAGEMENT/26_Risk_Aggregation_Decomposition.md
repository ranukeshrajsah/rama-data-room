---
title: "26 — Risk Aggregation and Portfolio Risk Decomposition"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/26_Risk_Aggregation_Decomposition.md
document_type: document
last_reviewed: 2026-11-30
---
# 26 — Risk Aggregation and Portfolio Risk Decomposition

## 26.1 Risk Aggregation Methods

Portfolio risk is the aggregation of individual asset risks plus
diversification benefits. The standard approaches:

### 26.1.1 Covariance-based aggregation

For a portfolio with weights $\mathbf{w}$ and covariance matrix
$\boldsymbol{\Sigma}$, portfolio variance is
$\sigma_p^2 = \mathbf{w}^\top\boldsymbol{\Sigma}\mathbf{w}$. This
captures linear dependencies but assumes elliptical distributions
(no skewness or tail dependence).

### 26.1.2 Copula-based aggregation

Model the joint distribution of asset returns via a copula: capture
tail dependence and nonlinear dependencies that covariance misses.
Student-t copulas, Clayton copulas, and vine copulas are common
choices for risk aggregation.

### 26.1.3 Scenario-based aggregation

Aggregate risk by simulating portfolio losses under scenarios:
(i) historical scenarios, (ii) Monte Carlo scenarios, (iii) stress
scenarios. This captures nonlinear payoffs and path dependence.

## 26.2 Risk Decomposition

### 26.2.1 Euler decomposition

For homogeneous risk measures (volatility, VaR, ES), Euler's theorem
decomposes portfolio risk into contributions:

$$\text{Risk}(\mathbf{w}) = \sum_i w_i \frac{\partial \text{Risk}}
{\partial w_i}.$$

For volatility: $RC_i = w_i(\Sigma\mathbf{w})_i/\sigma_p$; for ES:
$RC_i = \mathbb{E}[L_i | L_p \ge \text{VaR}]$.

### 26.2.2 Marginal contribution to risk (MCR)

MCR measures the impact of adding a small position on portfolio risk:

$$\text{MCR}_i = \frac{\partial \sigma_p}{\partial w_i} =
\frac{(\Sigma\mathbf{w})_i}{\sigma_p}.$$

MCR is used for risk budgeting and capital allocation.

### 26.2.3 Component VaR

Component VaR decomposes VaR into contributions by asset or factor:

$$\text{Component VaR}_i = w_i \cdot \text{MCR}_i \cdot z_\alpha,$$

where $z_\alpha$ is the VaR quantile. Component VaRs sum to total
VaR.

## 26.3 References

- Tasche, "Capital allocation to business units and sub-portfolios:
  the Euler principle", 2008.
- Gourieroux, Laurent, Scaillet, "Sensitivity analysis of values at
  risk", *Journal of Empirical Finance* 7(3–4), 2000.
- Denault, "Coherent allocation of risk capital", *Journal of Risk*
  4(2), 2001.
