---
title: 15.5 Linear Models with Financial Twists
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/05_LINEAR_MODELS_FINANCIAL_TWISTS_GLM_QUANTILE_COUNT.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.5 Linear Models with Financial Twists

## 15.5.1 Overview

Linear models remain the workhorse of quantitative finance despite the deep-learning hype cycle — for good reasons: interpretability, stability under regime change, closed-form or convex optimization, natural uncertainty quantification, and robustness to the low signal-to-noise ratio of returns. This chapter covers the classical linear toolkit and the modifications that make it work in finance:

1. Ordinary least squares and its failure modes in finance.
2. Weighted least squares for heteroskedasticity.
3. Generalized linear models for non-Gaussian financial outcomes.
4. Quantile regression for asymmetric return distributions.
5. Count models for event prediction (defaults, downgrades).
6. Time-series linear models: ARDL, error-correction, and state-space representations.
7. Factor models as structured linear models.
8. Worked examples throughout.

## 15.5.2 OLS and Its Financial Failure Modes

The linear model $y_t = \alpha + x_t^\top\beta + \varepsilon_t$ estimated by OLS is the baseline. In finance it fails in characteristic ways:

- **Heteroskedasticity**: return volatility is strongly time-varying (GARCH effects). OLS is still unbiased but inefficient, and — critically — the *standard errors* are wrong, so t-stats and confidence intervals are invalid.
- **Autocorrelation**: overlapping labels and serial correlation in residuals produce biased OLS standard errors downward (overstating significance) — the Newey–West correction is mandatory.
- **Non-Gaussian errors**: returns have excess kurtosis 3–10 and skewness; OLS point estimates remain fine (Gauss–Markov needs only uncorrelated errors), but inference and interval estimates suffer.
- **Near-collinearity**: financial features are highly correlated; OLS coefficients become unstable with huge standard errors even when predictions are okay — ridge (Ch. 15.4) fixes this.
- **Structural breaks**: coefficients drift over time; a single $\beta$ is a compromise across regimes.

**The finance-appropriate baseline** is therefore not raw OLS but regularized, heteroskedasticity- and autocorrelation-consistent (HAC) inference, or a Bayesian hierarchical model with time-varying coefficients.

## 15.5.3 Weighted Least Squares and GARCH-Style Weighting

When error variance $\sigma_t^2$ varies, WLS uses weights $w_t = 1/\hat\sigma_t^2$:

$$
\hat\beta_{\text{WLS}} = (X^\top W X)^{-1} X^\top W y, \qquad W = \mathrm{diag}(w_t).
$$

Estimate $\hat\sigma_t^2$ iteratively: (1) fit OLS, (2) fit a GARCH(1,1) or EWMA to residuals $\hat\varepsilon_t$, (3) refit WLS with $w_t = 1/\hat\sigma_t^2$, (4) iterate 2–3 times. This is exactly **feasible GLS** and is the standard approach for return-regression models (e.g., factor model estimation, event studies).

**EWMA variance** (RiskMetrics): $\hat\sigma_t^2 = \lambda \hat\sigma_{t-1}^2 + (1-\lambda) r_{t-1}^2$ with $\lambda = 0.94$ daily — the industry default before GARCH.

## 15.5.4 Generalized Linear Models

GLMs extend linear models to non-Gaussian outcomes via a link function $g$:

$$
\mathbb{E}[y_t | x_t] = g^{-1}(x_t^\top\beta), \qquad y_t \sim \text{Exponential family}.

$$

Financial applications:

- **Logistic regression** (binomial, logit link): $P(y_t = 1|x_t) = \sigma(x_t^\top\beta) = 1/(1+e^{-x_t^\top\beta})$ — the workhorse for binary outcomes: default vs. survive, upgrade vs. downgrade, beat-vs-miss earnings, positive-vs-negative next-period return.
- **Poisson/NB regression** (log link): count outcomes — number of analyst downgrades, fraud alerts, trade breaks.
- **Gamma regression**: positive continuous outcomes — recovery rates, trading volumes, bid-ask spreads.
- **Tweedie**: compound Poisson–gamma, useful for insurance/zero-inflated loss data.

**Key finance points**:

- Logistic regression outputs are *probabilities* — directly usable for position sizing and expected-value calculations: $\mathbb{E}[\text{PnL}] = p \cdot \text{win} - (1-p)\cdot\text{loss}$.
- **Class imbalance**: defaults and frauds are rare (1–5%); use class weights, oversampling (carefully — only on train folds), or threshold tuning on the validation set. Never oversample before CV splitting.
- **Separation**: with rare events and many features, MLE may not exist (perfect separation); Firth's penalized likelihood or Bayesian logistic with weakly informative priors fixes this.
- **Calibration**: predicted probabilities must be calibrated (reliability diagram, Platt scaling, isotonic regression) before use in EV calculations — a model with good AUC can still be miscalibrated.

## 15.5.5 Quantile Regression

OLS models the conditional mean $\mathbb{E}[y|x]$. For asymmetric, heavy-tailed returns, the *conditional quantiles* matter more: expected shortfall, VaR, and tail-risk management all live in the tails.

**Quantile regression** (Koenker–Bassett 1978) estimates the $\tau$-th conditional quantile by minimizing the check loss:

$$
\hat\beta_\tau = \arg\min_{\beta} \sum_t \rho_\tau\!\left(y_t - x_t^\top\beta\right), \qquad
\rho_\tau(u) = u\,(\tau - \mathbf{1}_{u<0}),
$$

which is a linear program solvable efficiently. Fit separate models for $\tau \in \{0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99\}$ to trace the conditional distribution. In finance:

- **VaR modeling**: $\hat q_{0.01}(x_t)$ is a conditional VaR estimate; compare to historical simulation and filtered historical simulation (FHS).
- **Expected shortfall**: ES $= \mathbb{E}[y | y < q_\tau]$ — average the quantile regression predictions across the tail or fit "expectile" regression as a smooth alternative.
- **Median regression** ($\tau=0.5$): robust to outliers — better than OLS when returns have extreme observations.
- **Crossing problem**: separately fitted quantile curves can cross ($\hat q_{0.05} > \hat q_{0.10}$ for some $x$); fix by rearrangement (sort fitted values) or joint estimation.

**Pinball loss** is the proper scoring rule for quantile forecasts; use it (not MSE) to evaluate quantile models.

## 15.5.6 Count Models

For count outcomes $y_t \in \{0,1,2,...\}$:

- **Poisson**: $\log \mathbb{E}[y] = x^\top\beta$ — assumes variance = mean (rarely true in finance: overdispersion is typical).
- **Negative binomial**: adds overdispersion parameter $\alpha$; variance $= \mu + \alpha\mu^2$. The default for financial counts.
- **Zero-inflated models** (ZIP/ZINB): two-part model — a binary "any event?" process plus a count process. Useful for rare events like defaults where many firms have *structurally zero* risk.
- **Hurdle models**: similar two-part structure.

Applications: credit default prediction (count of missed payments), operational-risk event frequencies (for AMA capital), analyst-revision counts, trade-break frequencies.

## 15.5.7 Time-Series Linear Models

### 15.5.7.1 ARDL and error correction

The autoregressive distributed lag model:

$$
y_t = c + \sum_{i=1}^{p} \phi_i y_{t-i} + \sum_{j=0}^{q} \beta_j x_{t-j} + \varepsilon_t.
$$

For cointegrated pairs (e.g., two ETFs tracking the same index, or a stock and its sector ETF), the **error-correction model (ECM)** is the appropriate linear specification:

$$
\Delta y_t = \alpha (y_{t-1} - \beta x_{t-1} - \mu) + \sum_i \gamma_i \Delta y_{t-i} + \sum_j \delta_j \Delta x_{t-j} + \varepsilon_t,
$$

where $(y_{t-1} - \beta x_{t-1} - \mu)$ is the disequilibrium error — the spread from long-run equilibrium. $\alpha < 0$ is the speed of adjustment. Pairs-trading and statistical-arbitrage strategies are ECMs in disguise; estimating them by OLS on levels (spurious regression risk, Granger–Newbold) vs. ECM (valid inference) is a classic exam topic.

### 15.5.7.2 State-space and Kalman filter

The linear Gaussian state-space model:

$$
\text{state: } \alpha_{t+1} = T\alpha_t + R\eta_t, \quad \eta_t \sim N(0,Q),
$$
$$
\text{obs: } y_t = Z\alpha_t + \varepsilon_t, \quad \varepsilon_t \sim N(0,H),
$$

with Kalman filter recursions giving $\mathbb{E}[\alpha_t | y_{1:t}]$ and $\mathrm{Var}[\alpha_t|y_{1:t}]$ in closed form. Financial uses:

- **Local-level / local-linear-trend models** for smoothing prices and extracting trend/cycle.
- **Time-varying parameter regression**: $\beta_t$ follows a random walk; the Kalman filter gives $\hat\beta_t$ with uncertainty bands — a principled alternative to rolling-window regression.
- **Dynamic factor models**: $y_t = \Lambda f_t + e_t$ with latent factors $f_t$ evolving as VAR — the workhorse for nowcasting and for extracting the "market factor" from a large panel.

## 15.5.8 Factor Models as Structured Linear Models

The linear factor model is the most important linear model in asset pricing:

$$
r_{i,t} = \alpha_i + \beta_i^\top f_t + \varepsilon_{i,t},
$$

estimated by time-series OLS per asset (Fama–MacBeth two-pass for risk premia). Extensions used in ML pipelines:

- **Sparse PCA / factor-augmented regression**: reduce 150 features to 10 latent factors before the predictive regression — a form of supervised dimension reduction.
- **Instrumented PCA** (Kelly–Pruitt–Su 2019): PCA on factors *and* target-predictive instruments — directly targets return prediction.
- **Characteristic-managed portfolios**: sort stocks into portfolios by characteristics, regress portfolio returns on factors — the modern empirical-asset-pricing workhorse (Kelly–Pruitt–Su 2021).

## 15.5.9 Worked Example: Logistic Model for Default Prediction

Dataset: 5,000 firms, quarterly panel 2010–2023, target = default within 4 quarters (~3% base rate).

Features: leverage ratios, profitability, volatility, distance-to-default (Merton), macro state variables.

1. **Model**: logistic regression with elastic-net penalty ($\alpha = 0.5$), standardized features.
2. **Validation**: purged CPCV (quarterly labels overlap across adjacent quarters → purge 4 quarters + feature lookback).
3. **Metrics**: AUC-ROC, AUC-PR (preferred for imbalanced data), Brier score, calibration curve.
4. **Results**: AUC ≈ 0.81, PR-AUC ≈ 0.35 (vs. 0.03 base rate), well-calibrated after Platt scaling.
5. **Use**: probability feeds expected-loss = PD × LGD × EAD; the model's *ranking* matters more than calibration for provisioning, but calibration matters for capital adequacy.

## 15.5.10 When to Prefer What

| Problem | Recommended model |
|---|---|
| Continuous return prediction, many collinear features | Regularized linear (elastic net / ridge) |
| Binary event (default, upgrade, beat) | Penalized logistic + calibration |
| Rare count events | Negative binomial / ZIP |
| Tail risk / VaR / ES | Quantile regression (several $\tau$) |
| Pairs / cointegrated spreads | ECM or state-space |
| Time-varying coefficients | Kalman / TVP regression |
| Large panel, latent factors | Dynamic factor model |

Linear models are not the ceiling — they are the floor. Every nonlinear model should be benchmarked against a well-regularized linear model; if the nonlinear model can't beat it out-of-sample, it is overfitting.

## 15.5.11 References

- Koenker, R. and Bassett, G. (1978), "Regression Quantiles," *Econometrica*.
- Engle, R. F. and Granger, C. W. J. (1987), "Co-Integration and Error Correction," *Econometrica*.
- Durbin, J. and Koopman, S. J. (2012), *Time Series Analysis by State Space Methods*, Oxford.
- Fama, E. F. and MacBeth, J. D. (1973), "Risk, Return, and Equilibrium," *Journal of Political Economy*.
- Kelly, B., Pruitt, S., and Su, Y. (2019), "Instrumented Principal Component Analysis," *Journal of Econometrics*; (2021) "Characteristics are Covariances," *Journal of Financial Economics*.
- Hastie, T., Tibshirani, R., and Friedman, J. (2009), *ESL* — GLM and quantile regression chapters.
- McCullagh, P. and Nelder, J. A. (1989), *Generalized Linear Models*, 2nd ed., Chapman & Hall.
