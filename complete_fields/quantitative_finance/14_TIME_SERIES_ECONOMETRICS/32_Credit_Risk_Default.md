---
title: 32. Credit Risk and Default Modeling in Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/32_Credit_Risk_Default.md
document_type: document
last_reviewed: 2026-11-30
---
# 32. Credit Risk and Default Modeling in Time Series

## 32.1 The Default Prediction Problem

Credit risk modeling predicts probability of default (PD), loss given default (LGD), and exposure at default (EAD). Time-series methods model default rates and credit spreads over time.

### 32.1.1 Key Quantities

- **PD:** probability of default over horizon (1Y, 5Y).
- **LGD:** fraction of exposure lost given default.
- **EAD:** exposure at default — usually current exposure + undrawn commitments.
- **Expected loss:** $EL = PD \times LGD \times EAD$.
- **Unexpected loss:** tail risk beyond expected — drives capital requirements.

## 32.2 Structural vs. Reduced-Form Models

### 32.2.1 Structural Models (Merton)

Firm defaults when asset value falls below debt threshold:

$$
V_T = V_0 e^{(\mu - \sigma^2/2)T + \sigma W_T}, \quad \text{default if } V_T < D.
$$

PD = $\Phi(-d_2)$ where $d_2 = [\ln(V_0/D) + (\mu - \sigma^2/2)T]/(\sigma\sqrt{T})$. Links equity to credit via option pricing — Merton model, KMV EDF.

### 32.2.2 Reduced-Form Models

Intensity-based: default arrives as Poisson process with intensity $\lambda_t$:

$$
PD(t,T) = 1 - e^{-\int_t^T \lambda_s ds}.
$$

$\lambda_t$ depends on covariates (macro, firm characteristics). Cox proportional hazards, logistic regression, or machine learning.

## 32.3 Time-Series Credit Models

### 32.3.1 Default Rate Dynamics

Aggregate default rates follow time-series patterns:

- **Procyclical:** defaults rise in recessions, fall in booms.
- **Persistence:** high default rates predict continued high rates.
- **Mean reversion:** default rates revert to long-run average.

Model: AR(1) or ARIMA on default rates; GARCH for volatility.

### 32.3.2 Credit Spread Dynamics

Credit spreads (yield over risk-free) time-series:

- **Countercyclical:** spreads widen in recessions.
- **Predictive:** spreads predict default rates and recessions.
- **Mean-reverting:** spreads revert to long-run average.

Model: AR(1) or VECM for spread dynamics.

## 32.4 Portfolio Credit Risk

### 32.4.1 Copula Models

Default correlation via copulas — Gaussian copula famously failed in 2008 (Chapter 18). Student-t or Clayton copulas capture tail dependence.

### 32.4.2 Factor Models

Systematic factor drives defaults:

$$
\lambda_i = \lambda_0 \exp(\beta_i' F_t + \varepsilon_i),
$$

where $F_t$ is systematic factor (GDP, market return). Calibrated to historical defaults.

## 32.5 Regulatory Framework

- **Basel II/III:** IRB approach — banks estimate PD, LGD, EAD; capital = $EL + UL$.
- **Expected shortfall:** replaces VaR for market risk.
- **Stress testing:** CCAR, EBA stress tests — adverse scenarios.

## 32.6 Financial Applications

- **Loan pricing:** PD/LGD/EAD → risk premium.
- **Portfolio risk:** expected/ unexpected loss for capital.
- **CDS pricing:** credit default swaps — reduced-form models.
- **Early warning:** predict defaults before they occur.
- **Stress testing:** recession scenarios for credit portfolios.

## 32.7 Summary

Credit risk modeling combines structural (Merton) and reduced-form (intensity) approaches with time-series dynamics. Default rates and credit spreads are procyclical, persistent, mean-reverting — modeled via ARIMA/GARCH. Copulas and factor models capture default correlation. Regulatory frameworks (Basel) require PD/LGD/EAD estimation for capital. Essential for banks, insurers, and credit investors.

## References

- Merton, R. C. (1974). On the pricing of corporate debt. *Journal of Finance*, 29(2).
- Jarrow, R. A., Lando, D., & Turnbull, S. M. (1997). A Markov model for the term structure of credit risk spreads. *Review of Financial Studies*, 10(2).
- Basel Committee on Banking Supervision (2006). *International Convergence of Capital Measurement*.
- Duffie, D., Saita, L., & Wang, K. (2007). Multi-period corporate default prediction with stochastic covariates. *Journal of Econometrics*, 140(2).
