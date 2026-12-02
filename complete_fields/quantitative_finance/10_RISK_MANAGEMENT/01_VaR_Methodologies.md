---
title: "01 — Value at Risk: Methodologies, Practice, and Failure Modes"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/01_VaR_Methodologies.md
document_type: document
last_reviewed: 2026-11-30
---
# 01 — Value at Risk: Methodologies, Practice, and Failure Modes

## 1.1 Introduction

Value at Risk (VaR) is a single-number summary of the loss that a portfolio may
suffer over a horizon with a specified probability. Formally, for a portfolio
value process $V_t$ and horizon $h$, the VaR at confidence level $c$ is the
quantile of the loss distribution:

$$\mathrm{VaR}_c(L_h) = \inf\left\{\ell : \Pr(L_h \le \ell) \ge c\right\},
\qquad L_h = V_t - V_{t+h}.$$

A $5\%$, one-day VaR of $\$2$ million asserts that losses will not exceed
$\$2$ million on more than one day in twenty under the model's assumptions.
VaR's appeal is parsimony: it compresses a high-dimensional distribution into
a number that boards, risk committees, and regulators can compare across
businesses and across institutions. Its weakness is equally structural — a
quantile says nothing about the magnitude of losses *beyond* the quantile,
nothing about the shape of the distribution elsewhere, and (as 2008
demonstrated) it can be systematically wrong precisely in the states that
matter.

This chapter develops the four canonical VaR engines — parametric (variance–covariance
and delta-normal), historical simulation, filtered historical simulation, and
Monte Carlo — and then examines the econometric properties that determine which
engine is appropriate in a given setting: heavy tails, volatility clustering,
asymmetry, nonlinearity, and time-varying dependence. We close with a worked
implementation and a discussion of backtesting and Basel framework usage.

## 1.2 The Delta-Normal Parametric Method

The simplest VaR assumes portfolio P&L is Gaussian and linear in the risk
factors. Let $\mathbf{r}_t \in \mathbb{R}^n$ denote factor returns over horizon
$h$, with mean $\boldsymbol{\mu}$ and covariance $\boldsymbol{\Sigma}$. For a
portfolio with sensitivities $\mathbf{\delta}$ (dollar P&L per unit factor move),
the approximate P&L is

$$\Pi_h \approx \mathbf{\delta}^\top \mathbf{r}_h, \qquad
\Pi_h \sim \mathcal{N}\left(\mathbf{\delta}^\top \boldsymbol{\mu},\;
\mathbf{\delta}^\top \boldsymbol{\Sigma}\,\mathbf{\delta}\right).$$

The one-sided $c$-level VaR is then

$$\mathrm{VaR}_c = -\mathbf{\delta}^\top \boldsymbol{\mu} +
\Phi^{-1}(c)\sqrt{\mathbf{\delta}^\top \boldsymbol{\Sigma}\mathbf{\delta}},$$

where $\Phi^{-1}$ is the standard normal quantile (e.g. $1.645$ at $c=95\%$,
$2.326$ at $99\%$). The mean term is frequently dropped at short horizons,
giving the "delta-normal" approximation
$\mathrm{VaR}_c \approx \Phi^{-1}(c)\,\sigma_\Pi$.

### 1.2.1 Worked example

Consider a portfolio short $100$ futures contracts on an index with
price $S=4{,}000$, notional $\$40$ million, daily volatility $1.1\%$, plus a
diversified equity sleeve whose standalone daily standard deviation is $\$0.9$
million with correlation $\rho=0.55$ to the index. Index sigma in dollars:
$\sigma_I = 40{,}000{,}000 \times 0.011 = \$440{,}000$. Portfolio variance:

$$\sigma_\Pi^2 = 440{,}000^2 + 900{,}000^2 + 2(0.55)(440{,}000)(900{,}000)
= 1.144{,}\dots \times 10^{12}, \quad \sigma_\Pi \approx \$1{,}070{,}000.$$

At $c=99\%$, $\mathrm{VaR} = 2.326 \times 1.07 \approx \$2.49$ million.

### 1.2.2 Strengths and defects

Parametric VaR is transparent, computationally trivial, and the only approach
that decomposes cleanly into marginal contributions
$\mathrm{MC}_i = \delta_i (\Sigma\delta)_i / \sigma_\Pi \cdot z_c$,
which is why it dominated bank risk systems in the 1990s (J.P. Morgan's RiskMetrics,
1994, was its canonical industrial implementation — a diagonal-plus-structure
covariance model with exponentially weighted volatilities,
$\sigma_t^2 = \lambda\sigma_{t-1}^2 + (1-\lambda)r_{t-1}^2$, $\lambda \approx 0.94$
for daily data).

Its defects are well documented: (i) real returns are leptokurtic — the
Student-$t$ with $\nu\approx 4$–$6$ degrees of freedom fits equity daily
returns far better than Gaussian, so Gaussian VaR at 99% understates tail loss
by 20–40%; (ii) the linearity assumption fails for options, convexity,
barriers, and anything with gamma; (iii) the covariance is usually estimated
on quiet periods and underestimates dependence in crises — correlations
converge toward one when markets fall, a phenomenon documented by
Longin & Solnik (2001) and central to every post-2008 risk discussion.

## 1.3 The Student-$t$ and Cornish–Fisher Extensions

The natural first fix is to keep the parametric machinery but replace the
Gaussian assumption. Under a multivariate Student-$t$ with $\nu$ degrees of
freedom, the portfolio return $r_\Pi$ has variance
$\sigma_\Pi^2 = \nu/(\nu-2)\,\tilde{\sigma}^2$ for scale parameter
$\tilde\sigma$, and the appropriate quantile is
$t^{-1}_\nu(c)\tilde\sigma_\Pi$ — for $\nu=5$, $t^{-1}_{0.99} = 3.365$ versus
$z_{0.99} = 2.326$, roughly 45% higher VaR. Estimating $\nu$ is itself
fragile; typical practice fixes $\nu\in[4,8]$ or estimates it by maximum
likelihood on a rolling window.

Cornish–Fisher expansion adjusts the quantile for skewness $\gamma_1$ and
excess kurtosis $\gamma_2$:

$$w_c = z_c + \frac{\gamma_2}{6}(z_c^2-1) + \frac{\gamma_1}{6}(z_c^2-1)
+ \frac{\gamma_1^2}{36}(2z_c^3-5z_c) - \frac{\gamma_2^2}{24}(3z_c^3-9z_c).$$

It is computationally cheap and still widely used, but it is an asymptotic
approximation that degrades at extreme quantiles and high kurtosis — the
exact regime where VaR matters. For $\gamma_1=0$, $\gamma_2=3$ (typical for
daily equity), $w_{0.99} \approx 2.33 + \frac{3}{6}(2.33^2-1) \approx 2.33+2.04
\approx 4.37$, which overshoots even the $t_5$ correction — a warning that the
expansion is unreliable outside moderate tail regimes.

## 1.4 Historical Simulation

Historical simulation (HS) abandons distributional assumptions entirely. Given
$T$ historical factor-return vectors $\{\mathbf{r}_t\}_{t=1}^T$ (typically
1–5 years of daily data), the portfolio P&L under each historical scenario is

$$\Pi_t = \mathbf{\delta}^\top \mathbf{r}_t, \qquad t=1,\dots,T,$$

and VaR is the empirical quantile of the sorted $\Pi_t$:

$$\widehat{\mathrm{VaR}}_c = -\mathrm{Quantile}_{1-c}\{\Pi_t\}.$$

This automatically captures skewness, kurtosis, nonlinearity (if scenarios
are revalued through the full pricing function rather than linearized), and
the empirical dependence structure including crisis correlations — provided
the sample window contains a crisis.

### 1.4.1 Practical issues

- **Window length.** A 250-day window yields at most 2–3 observations beyond
  the 99% quantile; VaR estimates are quantized into order statistics and
  noisy. Banks typically use 1–3 years; longer windows include stale
  dependence regimes, shorter windows miss tail events entirely.
- **Stale volatilities.** If volatility has risen since the window, HS
  underestimates current risk. The standard remedy is volatility scaling:
  weight scenario $t$ by $s = \hat\sigma_{\text{current}}/\hat\sigma_t$.
- **Nonlinear instruments.** Applying current sensitivities to historical
  factor moves ignores gamma and vega; full revaluation is expensive but
  necessary for options books.
- **Look-ahead.** Scenario construction must use only information available
  at the valuation date; corporate actions, index reconstitutions, and
  survivorship must be handled in the data build.

### 1.4.2 Worked example

With $T=1{,}000$ daily scenarios and losses sorted ascending, the 99% VaR is
$-\Pi_{(10)}$, the 10th worst P&L. If $\Pi_{(10)} = -\$1.9$M and
$\Pi_{(11)} = -\$1.7$M, the VaR estimate jumps discretely — a feature, not a
bug, that motivates smoothing (kernel or Cornish–Fisher-on-empirical
moments) or simply reporting Expected Shortfall alongside.

## 1.5 Filtered Historical Simulation

Filtered historical simulation (FHS, Barone-Adesi, Giannopoulos & Vosser
2002) combines HS's distributional freedom with GARCH-style volatility
filtering. The procedure:

1. Estimate a GARCH(1,1) (or EWMA) model on factor returns:
   $r_t = \mu_t + \sigma_t z_t$, with
   $\sigma_t^2 = \omega + \alpha(r_{t-1}-\mu_{t-1})^2 + \beta\sigma_{t-1}^2$.
2. Extract standardized residuals $\hat z_t = (r_t - \hat\mu_t)/\hat\sigma_t$.
3. Simulate the next $h$ steps: draw $z^*$ from the empirical distribution of
   $\{\hat z_t\}$ (or its tail), propagate
   $\hat\sigma_{t+h}^2 = \hat\omega + \hat\alpha\hat\sigma_{t+h-1}^2
   (z^*)^2 + \hat\beta\hat\sigma_{t+h-1}^2$, set $r^* = \hat\mu + \hat\sigma z^*$.
4. Aggregate portfolio scenarios $\Pi^*_j = \sum_k \delta_k r^*_{k,j}$ and
   take the empirical quantile.

FHS preserves the empirical shape of shocks while letting current volatility
drive the level of risk — a direct response to the failure of plain HS in
volatility regimes. It is the workhorse VaR engine in many bank market-risk
systems and the conceptual ancestor of filtered bootstrap methods used in
stress testing (Section on EVT in 09).

## 1.6 Monte Carlo VaR

Monte Carlo (MC) simulates factor paths from an assumed joint process —
multivariate normal, Student-$t$, copula-based, or full stochastic
volatility — then revalues the portfolio under each path. The generic
algorithm:

$$\text{for } j=1..N: \quad \mathbf{r}^{(j)} \sim F(\mathbf{r}); \quad
\Pi^{(j)} = \mathrm{PV}\big(\text{portfolio}; \mathbf{r}^{(j)}\big); \quad
\widehat{\mathrm{VaR}}_c = -\mathrm{Quantile}_{1-c}\{\Pi^{(j)}\}.$$

MC is the only approach that handles arbitrary payoffs: barrier options,
American features, path-dependent structures, collateral optionality. The
costs are (i) model risk — the simulated distribution is only as good as the
assumed dynamics; (ii) computational burden — variance reduction (antithetic
variates, control variates, importance sampling, low-discrepancy Sobol
sequences) is essential; (iii) convergence error — the MC standard error of a
quantile estimate at level $c$ is approximately
$\sqrt{c(1-c)/N}/f(\mathrm{VaR})$, so tail quantiles need $N\gg 10^4$–$10^5$;
for a 99.9% ES-type estimate, $N\sim10^6$ paths is not unusual.

A crucial design choice is the dependence model. Simulating each factor
independently is indefensible; the standard is a Gaussian copula on
marginal models (the same architecture as CDO pricing, and subject to the
same criticism — see 09 for copula tail dependence). Student-$t$ copulas,
$\nu\approx 3$–$8$, or vine copulas are used where tail dependence matters.

## 1.7 Comparing the Engines

| Criterion | Delta-normal | Student-$t$ | Historical | FHS | Monte Carlo |
|---|---|---|---|---|---|
| Distributional assumptions | Strong | Moderate | None | Residual only | Model-chosen |
| Fat tails | No | Yes | Yes | Yes | Yes (if modeled) |
| Volatility clustering | Partial (EWMA cov) | No | Stale | Yes | Yes (if modeled) |
| Nonlinear payoffs | No (delta only) | No | Yes (revalue) | Yes | Yes |
| Computational cost | Trivial | Low | Low–medium | Medium | High |
| Regulatory acceptance | Legacy | Accepted | Accepted | Accepted | Accepted |

In practice banks run all engines in parallel: parametric for speed and
attribution, historical/FHS for tails, MC for the exotic book — and the
*maximum* or a weighted combination is often the internal VaR. Regulators
(Basel market-risk framework) accept expected shortfall as the primary
measure precisely because VaR's quantile blindness hides tail severity.

## 1.8 Horizon Scaling and Aggregation

Daily VaR scaled to 10 days is conventionally $\sqrt{10}\,\mathrm{VaR}_1$.
This is exact for iid Gaussian returns and approximately right for daily
horizons, but it fails when (i) volatility mean-reverts (EWMA half-life
~30 days makes the true 10-day vol *lower* than $\sqrt{10}$ scaling implies
for short horizons and higher for very long ones), (ii) returns are
autocorrelated (momentum/mean-reversion change effective variance), and
(iii) the portfolio has path dependence.

For aggregating VaR across desks, the naive sum overstates risk when
diversification exists and understates it when correlations rise in crises.
Proper aggregation uses the covariance of desk P&Ls:

$$\mathrm{VaR}_{\text{firm}} = z_c\sqrt{\boldsymbol{\sigma}_{\text{desk}}^\top
\mathbf{C}\,\boldsymbol{\sigma}_{\text{desk}}},$$

where $\mathbf{C}$ is the correlation matrix of desk losses estimated —
critically — on stressed windows, not full-sample averages.

## 1.9 Backtesting VaR

A VaR model is a probabilistic forecast and must be validated as one. The
standard tools:

- **Kupiec POF test.** Under correct calibration, exceptions (losses
  exceeding VaR) occur with probability $p = 1-c$; count $x$ in $n$ days and
  test $H_0: \text{exceptions} \sim \mathrm{Binomial}(n, p)$ via likelihood
  ratio $LR_{uc} = -2\ln[(1-p)^{n-x}p^x / (\hat p^{\,x}(1-\hat p)^{n-x})]$.
  At $p=1\%$, $n=250$, the 95% critical value is $\approx 6.6$.
- **Christoffersen independence test.** Extends to test whether exceptions
  cluster — crucial because clustered exceptions indicate missed volatility
  regimes even when the unconditional rate is right.
- **Basel traffic-light.** Regulators color-code exception counts: green
  (0–4 exceptions at 99% over 250 days), yellow (5–9), red (10+), with
  capital multipliers up to 4×.

Backtesting tells you the quantile is right on average; it says nothing
about the tail beyond it — the exact weakness ES addresses.

## 1.10 References and Further Reading

- J.P. Morgan/Reuters, *RiskMetrics — Technical Document*, 4th ed., 1996.
- Barone-Adesi, Giannopoulos, Vosser, "VaR without volatility estimation",
  *Journal of Futures Markets* 19(5), 1999.
- Longin & Solnik, "Extreme correlation of international equity markets",
  *Journal of Finance* 56(2), 2001.
- McNeil, Frey, Embrechts, *Quantitative Risk Management*, Princeton UP, 2005
  (canonical treatment of EVT + GARCH for tails; see also 09 of this
  division).
- Basel Committee, *Minimum Capital Requirements for Market Risk* (FRTB),
  2016–2019.
