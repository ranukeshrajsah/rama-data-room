---
title: "15 — Bayesian Methods and Probabilistic Forecasting in Risk"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/15_Bayesian_Methods_Probabilistic_Forecasting.md
document_type: document
last_reviewed: 2026-11-30
---
# 15 — Bayesian Methods and Probabilistic Forecasting in Risk

## 15.1 Bayesian Portfolio and Risk Models

Bayesian methods provide a principled framework for incorporating
prior beliefs, updating with data, and quantifying uncertainty in risk
models. Unlike frequentist approaches that treat parameters as fixed
but unknown, Bayesian methods treat parameters as random variables
with distributions that update as data arrives.

### 15.1.1 Bayesian updating for expected returns

The standard Bayesian model for asset returns:

$$r_i \sim \mathcal{N}(\mu_i, \sigma_i^2), \quad
\mu_i \sim \mathcal{N}(\mu_0, \tau_0^2),$$

where $\mu_0$ is the prior mean (e.g., historical average or equilibrium
return) and $\tau_0^2$ is the prior variance (uncertainty). After
observing $n$ returns with sample mean $\bar r$, the posterior mean is

$$\hat\mu_i = \frac{n/\sigma_i^2}{n/\sigma_i^2 + 1/\tau_0^2}\bar r +
\frac{1/\tau_0^2}{n/\sigma_i^2 + 1/\tau_0^2}\mu_0,$$

a precision-weighted average of the sample mean and prior mean. This is
the same structure as Black-Litterman but more general.

### 15.1.2 Bayesian model averaging

When multiple models are plausible (e.g., different GARCH specifications,
different copula families), Bayesian model averaging combines their
predictions weighted by posterior model probabilities:

$$\hat y = \sum_m p(m|D) \hat y_m,$$

where $p(m|D)$ is the posterior probability of model $m$ given data $D$.
This reduces model risk by not committing to a single model.

## 15.2 Probabilistic Forecasting

### 15.2.1 Predictive distributions

Bayesian methods produce predictive distributions — full probability
distributions for future outcomes, not just point forecasts. For
portfolio risk, this means the entire distribution of portfolio returns
is available, enabling calculation of any risk measure (VaR, ES,
expected shortfall, probability of ruin).

### 15.2.2 Quantile regression

Quantile regression (Koenker & Bassett 1978) estimates conditional
quantiles directly, without assuming a distribution. For VaR at level
$c$, quantile regression estimates $\mathrm{VaR}_c$ as a function of
covariates (volatility, momentum, etc.) by minimizing the check function:

$$\min_\beta \sum_t \rho_c(r_t - \mathbf{x}_t^\top\beta), \quad
\rho_c(u) = u(c - \mathbf{1}_{u<0}).$$

This is more robust than parametric VaR and can capture time-varying
risk without assuming a specific distribution.

### 15.2.3 Bayesian VaR

Bayesian VaR incorporates parameter uncertainty into the VaR estimate.
Instead of a single VaR, it produces a distribution of VaR estimates;
the reported VaR is a conservative quantile of this distribution
(e.g., the 95th percentile of the VaR distribution). This accounts for
model uncertainty in addition to market risk.

## 15.3 Hierarchical Models

Hierarchical Bayesian models pool information across groups (e.g.,
asset classes, geographies, strategies) while allowing group-specific
parameters. For risk management, this is useful for:

- **Pooling covariance estimates**: shrink individual asset covariances
  toward group averages (e.g., sector covariances).
- **Pooling volatility estimates**: shrink individual asset volatilities
  toward group averages.
- **Pooling default probabilities**: shrink individual obligor PDs
  toward sector or rating averages.

The hierarchical structure provides automatic shrinkage — groups with
little data borrow strength from groups with more data.

## 15.4 References

- Black & Litterman, "Asset allocation: combining investor views with
  market equilibrium", *Journal of Fixed Income* 1(4), 1992.
- Meucci, "Risk and asset allocation", Springer, 2005.
- Koenker & Bassett, "Regression quantiles", *Econometrica* 46(1), 1978.
- Geweke & Amisano, "Comparing and evaluating Bayesian predictive
  distributions of asset returns", *International Journal of Forecasting*
  27(2), 2011.
