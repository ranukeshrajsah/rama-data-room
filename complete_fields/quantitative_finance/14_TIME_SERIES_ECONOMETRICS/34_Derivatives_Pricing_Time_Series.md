---
title: 34. Derivatives Pricing with Time-Series Models
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/34_Derivatives_Pricing_Time_Series.md
document_type: document
last_reviewed: 2026-11-30
---
# 34. Derivatives Pricing with Time-Series Models

## 34.1 Options Pricing Overview

Option pricing requires modeling the underlying's stochastic dynamics. Time-series models provide the statistical foundation; no-arbitrage theory provides the pricing framework.

### 34.1.1 Black-Scholes Baseline

$$
C = S_0 N(d_1) - Ke^{-rT}N(d_2), \quad d_{1,2} = \frac{\ln(S_0/K) + (r \pm \sigma^2/2)T}{\sigma\sqrt{T}}.
$$

Assumes constant volatility, lognormal returns — empirically violated (volatility clustering, fat tails, skewness).

## 34.2 Stochastic Volatility Models

### 34.2.1 Heston Model

$$
\begin{aligned}
dS_t &= rS_t dt + \sqrt{v_t} S_t dW_t^S \\
dv_t &= \kappa(\theta - v_t)dt + \sigma_v \sqrt{v_t} dW_t^v, \quad \text{Corr}(dW^S, dW^v) = \rho
\end{aligned}
$$

Square-root volatility process — captures volatility clustering, leverage effect ($\rho < 0$). Semi-analytical solution via characteristic function.

### 34.2.2 GARCH Option Models

Heston-Nandi (2000): discrete-time GARCH with risk-neutral dynamics — option prices under GARCH. Captures volatility clustering and fat tails.

### 34.2.3 Rough Volatility

Gatheral et al. (2018): volatility follows fractional Brownian motion with $H \approx 0.1$ — rough paths. Fits implied volatility surface better than classical models.

## 34.3 Time-Series for Derivatives

### 34.3.1 Implied Volatility Surface

Implied vol varies by strike and expiry — the **volatility surface**. Models:

- **SVI (Stochastic Volatility Inspired):** parametric fit to surface.
- **Local volatility:** $\sigma(S,t)$ — Dupire's formula from option prices.
- **Stochastic-local volatility:** combine local and stochastic.

### 34.3.2 Realized Volatility for Hedging

Use realized volatility (Chapter 17) for dynamic hedging — more accurate than historical volatility.

## 34.4 Exotic Options

- **Barrier options:** knock-in/out — path-dependent, need simulation or PDE.
- **Asian options:** average price — simulation or approximation.
- **Bermudan options:** early exercise — least-squares Monte Carlo.
- **Lookback options:** max/min price — path-dependent.

## 34.5 Financial Applications

- **Options trading:** volatility arbitrage, surface trading.
- **Risk management:** VaR for options portfolios, stress testing.
- **Structured products:** pricing complex payoffs.
- **Hedging:** delta, gamma, vega hedging strategies.

## 34.6 Summary

Derivatives pricing combines stochastic models (Heston, GARCH, rough volatility) with no-arbitrage theory. Implied volatility surface captures market expectations; realized volatility for hedging. Applications: options trading, risk management, structured products. Connects time-series econometrics (volatility modeling) to derivatives pricing theory.

## References

- Black, F., & Scholes, M. (1973). The pricing of options and corporate liabilities. *Journal of Political Economy*, 81(3).
- Heston, S. L. (1993). A closed-form solution for options with stochastic volatility. *Review of Financial Studies*, 6(2).
- Heston, S. L., & Nandi, S. (2000). A closed-form GARCH option valuation model. *Review of Financial Studies*, 13(3).
- Gatheral, J., Jaisson, T., & Rosenbaum, M. (2018). Volatility is rough. *Quantitative Finance*, 18(6).
- Duffie, D. (1992). *Dynamic Asset Pricing Theory*. Princeton University Press.
