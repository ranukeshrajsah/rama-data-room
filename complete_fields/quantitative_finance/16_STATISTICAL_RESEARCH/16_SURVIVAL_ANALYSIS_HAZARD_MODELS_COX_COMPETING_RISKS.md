---
title: "16.16 Survival Analysis for Financial Applications: Hazard Models, Cox Proportional Hazards, Competing Risks, and Duration Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/16_STATISTICAL_RESEARCH/16_SURVIVAL_ANALYSIS_HAZARD_MODELS_COX_COMPETING_RISKS.md
document_type: document
last_reviewed: 2026-11-30
---
# 16.16 Survival Analysis for Financial Applications: Hazard Models, Cox Proportional Hazards, Competing Risks, and Duration Models

## 16.16.1 Overview

**Survival analysis** (or duration analysis) models time-to-event data — how long until an event occurs. In finance, this applies to:

- **Credit risk**: time to default.
- **Prepayment**: time to mortgage prepayment.
- **Delisting**: time to stock delisting.
- **Customer churn**: time to account closure.
- **Product lifecycle**: time to failure.

This chapter covers the main survival analysis methods and their financial applications.



## 16.16.2 Survival Analysis Fundamentals

### 16.16.2.1 Key Concepts

- **Survival function** $S(t) = P(T > t)$: probability of surviving past time $t$.
- **Hazard function** $h(t) = \lim_{\Delta t \to 0} P(t \leq T < t+\Delta t | T \geq t)/\Delta t$: instantaneous failure rate.
- **Cumulative hazard** $H(t) = \int_0^t h(s) ds$.
- **Relationship**: $S(t) = \exp(-H(t))$.

### 16.16.2.2 Censoring

Financial data are often **right-censored**: we observe event only if it occurs before study end. For example, a loan that hasn't defaulted by study end is censored — we know it survived at least that long.

**Types**:
- **Right censoring**: event not observed by study end (most common).
- **Left censoring**: event occurred before study start.
- **Interval censoring**: event occurred in interval (e.g., between inspections).

## 16.16.3 Nonparametric Methods

### 16.16.3.1 Kaplan–Meier Estimator

Nonparametric estimate of survival function:

$$
\hat{S}(t) = \prod_{t_i \leq t} \left(1 - \frac{d_i}{n_i}\right),
$$

where $d_i$ is number of events at time $t_i$, $n_i$ is number at risk.

**Use**: visualize survival curves, compare groups (log-rank test).

### 16.16.3.2 Nelson–Aalen Estimator

Nonparametric cumulative hazard:

$$
\hat{H}(t) = \sum_{t_i \leq t} \frac{d_i}{n_i}.
$$

## 16.16.4 Parametric Models

### 16.16.4.1 Exponential Model

Constant hazard: $h(t) = \lambda$, $S(t) = \exp(-\lambda t)$.

**Limitation**: assumes constant risk — rarely true in finance.

### 16.16.4.2 Weibull Model

$h(t) = \lambda \gamma t^{\gamma-1}$, $S(t) = \exp(-\lambda t^\gamma)$.

- $\gamma > 1$: increasing hazard (aging).
- $\gamma < 1$: decreasing hazard (infant mortality, early defaults).
- $\gamma = 1$: exponential.

### 16.16.4.3 Log-Normal/Log-Logistic

Flexible hazard shapes — hazard rises then falls (common for defaults).

### 16.16.4.4 Estimation

Maximum likelihood with censoring:

$$
L = \prod_{i: \text{event}} f(t_i) \prod_{i: \text{censored}} S(t_i),
$$

where $f(t) = h(t) S(t)$.

## 16.16.5 Cox Proportional Hazards Model

### 16.16.5.1 Model

Semiparametric model:

$$
h(t|X) = h_0(t) \exp(X^\top\beta),
$$

where $h_0(t)$ is baseline hazard (unspecified), $\beta$ are covariate effects.

**Key assumption**: proportional hazards — covariates multiply hazard by constant factor over time.

### 16.16.5.2 Estimation

Partial likelihood (Cox 1972):

$$
L(\beta) = \prod_{i: \text{event}} \frac{\exp(X_i^\top\beta)}{\sum_{j \in R(t_i)} \exp(X_j^\top\beta)},
$$

where $R(t_i)$ is risk set at time $t_i$.

### 16.16.5.3 Interpretation

$\exp(\beta_j)$ = hazard ratio for unit increase in $X_j$ — e.g., $\exp(\beta) = 1.5$ means 50% higher hazard.

### 16.16.5.4 Financial Applications

- **Credit risk**: time to default with covariates (leverage, profitability, macro).
- **Prepayment**: time to mortgage prepayment.
- **Delisting**: time to stock delisting.
- **Churn**: time to customer attrition.

## 16.16.6 Competing Risks

### 16.16.6.1 Problem

Multiple possible events (e.g., default vs. prepayment vs. maturity). Observing one precludes others.

### 16.16.6.2 Methods

- **Cause-specific hazards**: model each event type separately.
- **Cumulative incidence functions**: probability of each event type over time.
- **Fine-Gray model**: subdistribution hazards for competing risks.

### 16.16.6.3 Financial Applications

- **Loan outcomes**: default, prepayment, maturity.
- **Employee turnover**: quit, retire, fire.
- **Product failure**: multiple failure modes.

## 16.16.7 Frailty Models

### 16.16.7.1 Unobserved Heterogeneity

Some units may have unobserved frailty (tendency to fail early/late). **Frailty models** add random effect:

$$
h(t|X, Z) = h_0(t) \exp(X^\top\beta + Z),
$$

where $Z$ is frailty (e.g., gamma-distributed).

### 16.16.7.2 Financial Applications

- **Credit risk**: unobserved firm quality.
- **Customer churn**: unobserved loyalty.
- **Heterogeneous portfolios**: different risk profiles.

## 16.16.8 Duration Models in Econometrics

### 16.16.8.1 Discrete-Time Hazard

For discrete time periods, model hazard directly:

$$
\text{logit}(h_t) = X_t^\top\beta + \gamma_t,
$$

where $\gamma_t$ are time dummies. Flexible, handles time-varying covariates.

### 16.16.8.2 Financial Applications

- **Unemployment duration**: time to re-employment.
- **Job search**: time to job offer.
- **Contract duration**: time to renewal/termination.

## 16.16.9 Financial Applications Summary

| Application | Model |
|---|---|
| Credit default | Cox PH, Weibull, log-normal |
| Mortgage prepayment | Cox PH, competing risks |
| Stock delisting | Cox PH, discrete hazard |
| Customer churn | Cox PH, frailty |
| Loan outcomes | Competing risks, Fine-Gray |
| Unemployment | Discrete hazard, Cox |

## 16.16.10 Practical Implementation

### 16.16.10.1 Libraries

- **R**: `survival`, `survminer`, `cmprsk`.
- **Python**: `lifelines`, `scikit-survival`.
- **Stata**: `stcox`, `streg`.

### 16.16.10.2 Workflow

1. **Data**: time-to-event, censoring indicator, covariates.
2. **Explore**: Kaplan-Meier curves, check proportional hazards.
3. **Fit model**: Cox PH or parametric.
4. **Validate**: C-index, time-dependent AUC, calibration.
5. **Interpret**: hazard ratios, survival curves.

## 16.16.11 Pitfalls

- **Proportional hazards violation**: test and address (time-varying coefficients, stratification).
- **Censoring bias**: informative censoring biases estimates.
- **Left truncation**: delayed entry into study.
- **Competing risks**: naive censoring of competing events biases results.
- **Time-varying covariates**: need careful handling (counting process format).

## 16.16.12 References

- Cox, D. R. (1972), "Regression Models and Life-Tables," *Journal of the Royal Statistical Society B*.
- Kaplan, E. L. and Meier, P. (1958), "Nonparametric Estimation from Incomplete Observations," *Journal of the American Statistical Association*.
- Fine, J. P. and Gray, R. J. (1999), "A Proportional Hazards Model for the Subdistribution of a Competing Risk," *Journal of the American Statistical Association*.
- Cox, D. R. and Oakes, D. (1984), *Analysis of Survival Data*, Chapman & Hall.
- Kalbfleisch, J. D. and Prentice, R. L. (2002), *The Statistical Analysis of Failure Time Data*, 2nd ed., Wiley.
- Shumway, R. H. and Stoffer, D. S. (2017), *Time Series Analysis and Its Applications*, Springer — survival in econometrics.
