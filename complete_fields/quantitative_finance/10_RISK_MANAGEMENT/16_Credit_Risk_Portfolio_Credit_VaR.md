---
title: "16 — Credit Risk Modeling: Merton, Reduced-Form, and Portfolio Credit VaR"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/16_Credit_Risk_Portfolio_Credit_VaR.md
document_type: document
last_reviewed: 2026-11-30
---
# 16 — Credit Risk Modeling: Merton, Reduced-Form, and Portfolio Credit VaR

## 16.1 The Credit Risk Framework

Credit risk is the risk of loss from a counterparty's failure to meet
its obligations. For banks and fixed-income investors, it is a major
source of risk — the 2008 crisis was fundamentally a credit crisis.
Credit risk models estimate the probability of default (PD), loss given
default (LGD), and exposure at default (EAD), then aggregate to portfolio
level.

### 16.1.1 The three components

- **PD (Probability of Default)**: the likelihood that the obligor
  defaults within a given horizon (typically 1 year).
- **LGD (Loss Given Default)**: the fraction of exposure lost in default;
  typically 40–60% for senior unsecured, higher for subordinated.
- **EAD (Exposure at Default)**: the amount owed at default; for loans,
  the outstanding balance plus accrued interest; for derivatives, the
  potential future exposure.

Expected loss = PD × LGD × EAD; unexpected loss (credit VaR) is the
volatility of loss around the expected.


## 16.2 Structural Models: Merton

The Merton (1974) model treats equity as a call option on the firm's
assets. The firm's asset value $V_A$ follows geometric Brownian motion;
the firm's debt $D$ is a zero-coupon bond maturing at $T$. Default
occurs if $V_A(T) < D$. The risk-neutral default probability is

$$\text{PD} = N\left(-\frac{\log(V_A/D) + (r - \sigma_A^2/2)T}
{\sigma_A\sqrt{T}}\right),$$

where $N$ is the standard normal CDF, $r$ is the risk-free rate, and
$\sigma_A$ is asset volatility.

### 16.2.1 KMV/Moody's EDF

The KMV model (now Moody's Expected Default Frequency) estimates
$V_A$ and $\sigma_A$ from equity value and volatility, then computes
EDF (a PD estimate). It is widely used for public companies; for
private companies, it uses book values and industry averages.

### 16.2.2 Extensions

- **First-passage models**: default can occur any time before maturity,
  not just at maturity; more realistic but more complex.
- **Stochastic recovery**: LGD is random, not fixed; models the
  uncertainty in recovery.
- **Jump diffusion**: asset value can jump (e.g., due to news);
  captures sudden defaults.

## 16.3 Reduced-Form Models

Reduced-form models model default as an exogenous event with intensity
$\lambda(t)$, rather than as a function of asset value. The hazard rate
$\lambda(t)$ is typically modeled as a function of observable covariates
(rating, sector, macro variables).

### 16.3.1 Cox proportional hazards

The Cox model specifies the hazard rate as

$$\lambda(t|\mathbf{x}) = \lambda_0(t)\exp(\boldsymbol{\beta}^\top
\mathbf{x}),$$

where $\lambda_0(t)$ is the baseline hazard and $\mathbf{x}$ are
covariates. It is flexible and widely used for PD estimation.

### 16.3.2 CreditMetrics and CreditRisk+

CreditMetrics (J.P. Morgan 1997) models rating transitions and default
as a Markov chain; it estimates the distribution of portfolio value
changes due to credit events. CreditRisk+ (Credit Suisse 1997) models
default as a Poisson process with gamma-distributed intensity; it is
analytic and fast but less flexible than simulation-based models.

## 16.4 Portfolio Credit VaR

Portfolio credit VaR aggregates individual obligor risks to the
portfolio level. The key challenge: default correlation — defaults are
not independent; they cluster in recessions.

### 16.4.1 The Gaussian copula

The standard approach (used in Basel II IRB) models default correlation
via a Gaussian copula: each obligor's asset return is driven by a
systematic factor and an idiosyncratic factor; defaults occur when
asset returns fall below a threshold. The asset correlation $\rho$
determines default correlation.

### 16.4.2 The one-factor model

The one-factor model assumes all obligors share a single systematic
factor (e.g., GDP growth or market return). Conditional on the factor,
defaults are independent. The unconditional default correlation is
a function of $\rho$ and the PDs.

### 16.4.3 Monte Carlo simulation

For complex portfolios, Monte Carlo simulation is used: simulate
systematic factors, compute conditional default probabilities,
simulate defaults, compute portfolio loss, repeat. This captures
nonlinearities and tail dependence that analytic models miss.

## 16.5 References

- Merton, "On the pricing of corporate debt: the risk structure of
  interest rates", *Journal of Finance* 29(2), 1974.
- Vasicek, "Probability of loss on loan portfolio", *KMV Working Paper*,
  1987.
- Jarrow, Lando, Turnbull, "A Markov model for the term structure of
  credit risk spreads", *Review of Financial Studies* 10(2), 1997.
- Basel Committee, "International Convergence of Capital Measurement
  and Capital Standards", 2004.
- Hull & White, "Valuation of a CDO and an nth to default CDS without
  Monte Carlo simulation", *Journal of Derivatives* 12(2), 2004.
