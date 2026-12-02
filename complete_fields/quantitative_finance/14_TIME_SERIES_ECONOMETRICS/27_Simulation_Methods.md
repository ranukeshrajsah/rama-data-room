---
title: 27. Simulation Methods for Financial Time Series
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/27_Simulation_Methods.md
document_type: document
last_reviewed: 2026-11-30
---
# 27. Simulation Methods for Financial Time Series

## 27.1 Why Simulate?

Simulation generates synthetic time series for:

- **Model validation:** test estimators on known data-generating processes.
- **Forecast intervals:** bootstrap/simulation forecast distributions.
- **Stress testing:** generate extreme scenarios.
- **Method comparison:** compare estimators under controlled conditions.
- ** pedagogy:** illustrate model properties.

## 27.2 Monte Carlo Simulation

Basic approach: specify model, generate innovations, recursively compute series.

### 27.2.1 AR(1) Simulation

$$
y_t = c + \phi y_{t-1} + \varepsilon_t, \quad \varepsilon_t \sim N(0,\sigma^2).
$$

Generate $\varepsilon_t$ i.i.d., iterate forward from initial condition. For $|\phi| < 1$, series converges to stationary distribution.

### 27.2.2 GARCH Simulation

$$
\begin{aligned}
r_t &= \sigma_t z_t, \quad z_t \sim N(0,1) \text{ or } t_\nu \\
\sigma_t^2 &= \omega + \alpha r_{t-1}^2 + \beta \sigma_{t-1}^2
\end{aligned}
$$

Generate $z_t$, iterate $\sigma_t^2$ and $r_t$ jointly — captures volatility clustering.

### Worked example: GARCH(1,1) simulation

$\omega = 0.01$, $\alpha = 0.05$, $\beta = 0.90$, $\nu = 6$. Simulate 10,000 daily returns — volatility clusters, fat tails, leverage-like asymmetry if using skewed innovations.

## 27.3 Bootstrap Simulation

Resample residuals to preserve empirical distribution — covered in Chapter 14. For GARCH, resample standardized residuals and recursively generate.

## 27.4 Regime-Switching Simulation

Simulate latent regime $s_t$ via Markov chain, then generate regime-dependent observations:

$$
\Pr(s_t = j \mid s_{t-1} = i) = p_{ij}, \quad y_t \mid s_t = j \sim f_j(\cdot).
$$

Used to test Markov-switching estimators and generate realistic regime dynamics.

## 27.5 Copula Simulation

For multivariate series, simulate via copula:

1. Simulate uniform marginals from copula.
2. Transform to target marginals via inverse CDF.

Captures tail dependence — important for portfolio risk simulation.

## 27.6 Point Process Simulation

For high-frequency data, simulate order arrivals via Hawkes processes or Poisson — used for LOB simulation and market microstructure research.

## 27.7 Applications

- **Model validation:** test estimators on known DGP.
- **Forecast intervals:** simulate future paths.
- **Stress testing:** generate extreme scenarios.
- **Method comparison:** compare estimators under controlled conditions.
- **Power analysis:** determine sample size for tests.

## 27.8 Summary

Simulation generates synthetic time series for validation, forecasting, stress testing, and method comparison. Monte Carlo for parametric models; bootstrap for empirical distributions; regime-switching for latent states; copulas for multivariate dependence. Essential for rigorous financial econometrics — enables controlled experiments impossible with real data.

## References

- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Tsay, R. S. (2010). *Analysis of Financial Time Series*. Wiley.
- McNeil, A. J., Frey, R., & Embrechts, P. (2015). *Quantitative Risk Management*. Princeton University Press.
