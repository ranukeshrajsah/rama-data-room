---
domain_id: 30
title: Econometrics & Statistical Concepts — Thematic Notes
status: DRAFT COMPLETE
agent: economics-specialist
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/30_ECONOMIC_DICTIONARY/econometrics_concepts.md
document_type: document
last_reviewed: 2026-11-30
---

# Econometrics & Statistical Concepts — Thematic Notes

Companion file to `dictionary.csv`. Covers the vocabulary of statistical inference, regression, causal identification, time series, and panel data — plus the methodological disputes that define the field.

## Foundations of statistical inference

- **Null and alternative hypotheses** — `H0` vs `H1`; the logic of falsification.
- **p-value** — probability of data at least as extreme under H0; **not** the probability H0 is true.
- **Type I / Type II errors** — false positive / false negative; power = 1 − P(Type II).
- **Confidence interval** — range of plausible parameter values; 95% refers to repeated-sampling coverage, not Bayesian probability.
- **Significance vs magnitude** — statistical significance ≠ economic significance; always report effect sizes.
- **Multiple testing** — family-wise and false-discovery corrections; p-hacking inflates false positives.

## Regression analysis

- **OLS** — `β̂ = (X′X)⁻¹X′y`; BLUE under Gauss–Markov (linearity, exogeneity, homoskedasticity, no autocorrelation).
- **Residuals vs error term** — residuals are estimates; diagnostics (heteroskedasticity, autocorrelation, leverage, influence).
- **R²** — fit measure; meaningless for causal claims and easily inflated.
- **Multicollinearity** — inflated SEs, unstable coefficients; VIF diagnostics.
- **Heteroskedasticity** — robust (White) and cluster-robust standard errors.
- **Functional form** — linear, log-log, semi-log; interpretation differs.

## Causal inference

- **Potential outcomes framework** — Rubin causal model; `τ = E[Y(1) − Y(0)]`.
- **Selection on observables** — conditional independence; regression as adjustment.
- **Unconfoundedness vs ignorability** — no unmeasured confounding.
- **RCT** — gold standard for internal validity; external validity and ethics limits.
- **Natural experiments** — lotteries, thresholds, weather, policy discontinuities.
- **Difference-in-differences** — parallel trends assumption; staggered adoption issues (Goodman-Bacon decomposition; Callaway–Sant'Anna estimators).
- **Regression discontinuity** — cutoff design; local randomization near threshold.
- **Instrumental variables** — relevance + exclusion; 2SLS; weak-instrument bias; overidentification tests (Sargan–Hansen).
- **Matching / propensity scores** — Rosenbaum–Rubin; balancing diagnostics.
- **Synthetic control** — weighted comparison units (Abadie); country/case studies.
- **Mediation / mechanism** — Baron–Kenny tradition; modern causal mediation (Imai et al.).

## Time series

- **Stationarity vs unit root** — ADF, KPSS, Phillips–Perron tests; spurious regression trap (Granger–Newbold).
- **Differencing, detrending** — achieving stationarity.
- **ARIMA / Box–Jenkins** — AR(p), MA(q), seasonal variants; AIC/BIC model selection.
- **ARCH/GARCH** — volatility clustering; Engle Nobel 2003; risk management and option pricing.
- **VAR / SVAR** — vector autoregressions; identification via Cholesky, sign restrictions, or structural assumptions.
- **Cointegration / ECM** — Engle–Granger, Johansen; long-run equilibrium + short-run adjustment.
- **Granger causality** — predictive precedence, not structural causation.
- **Structural breaks** — Chow, CUSUM, Bai–Perron; regime-switching models.
- **HAC standard errors** — Newey–West for serial correlation and heteroskedasticity.

## Panel data

- **Fixed effects** — within transformation; controls time-invariant heterogeneity; incidental parameters problem in nonlinear models.
- **Random effects** — GLS efficiency under stronger assumptions.
- **Hausman test** — FE vs RE specification test.
- **Dynamic panels** — Nickell bias; Arellano–Bond / Blundell–Bond GMM.
- **Attrition and unbalanced panels** — selection concerns.

## Program evaluation and policy

- **Intent-to-treat vs treatment-on-treated** — noncompliance in experiments.
- **LATE** — local average treatment effect under monotonicity (Angrist–Imbens–Rubin).
- **RDD fuzzy vs sharp** — compliance fuzziness.
- **Cost-benefit vs cost-effectiveness** — monetized vs natural units.

## Methodological controversies

- **Credibility revolution** — shift from structural modeling to design-based identification (Angrist–Pischke).
- **Structural vs reduced form** — Cowles Commission tradition vs quasi-experimental turn.
- **Replication crisis** — publication bias, low power, p-hacking; AEA data and code availability policies.
- **Bayesian vs frequentist** — priors, posterior inference vs p-values; practical convergence in reporting.
- **Machine learning in econometrics** — prediction vs causal inference; double/debiased ML (Chernozhukov et al.).
- **External validity** — lab-to-field, experimental-to-population generalization.

## Key references for methods

- Wooldridge, *Econometric Analysis of Cross Section and Panel Data*.
- Angrist & Pischke, *Mostly Harmless Econometrics* / *Mastering 'Metrics*.
- Cameron & Trivedi, *Microeconometrics* / *Time Series Analysis*.
- Hayashi, *Econometrics* (graduate text).
- Stock & Watson, *Introduction to Econometrics*.
