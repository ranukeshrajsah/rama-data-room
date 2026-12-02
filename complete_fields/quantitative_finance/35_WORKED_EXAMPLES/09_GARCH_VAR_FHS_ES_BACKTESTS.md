---
title: "Worked Example 09 — GARCH(1,1) Estimation, 10-Day VaR Forecast, Filtered Historical Simulation, and ES Backtests"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/35_WORKED_EXAMPLES/09_GARCH_VAR_FHS_ES_BACKTESTS.md
document_type: document
last_reviewed: 2026-11-30
---
# Worked Example 09 — GARCH(1,1) Estimation, 10-Day VaR Forecast, Filtered Historical Simulation, and ES Backtests

## Part A — GARCH(1,1) parameter estimation

### 1. Model

$$r_t = \mu + \varepsilon_t,\qquad \varepsilon_t = \sigma_t z_t,\qquad z_t\sim i.i.d.,\;E[z]=0,\;Var[z]=1,$$
$$\sigma_t^2 = \omega + \alpha_1\varepsilon_{t-1}^2 + \beta_1\sigma_{t-1}^2.$$

Take daily log-returns of a hypothetical index future, $n = 2{,}500$ observations.
Estimate by quasi-maximum likelihood (Gaussian QMLE is consistent even if
$z_t$ is not normal — Bollerslev & Wooldridge 1992):

$$\hat\theta = \arg\max_{\theta}\; -\frac12\sum_{t=1}^n\left[\ln(2\pi\sigma_t^2(\theta)) + \frac{\varepsilon_t^2}{\sigma_t^2(\theta)}\right].$$

Recursion initialization: $\sigma_1^2 = \hat\omega/(1-\hat\alpha_1-\hat\beta_1)$
(unconditional variance) or sample variance.

### 2. Worked estimation — synthetic series summary stats

Suppose the sample gives: $\bar r = 0.0004$ (4 bp/day), sample variance
$\hat\gamma_0 = 1.96\times10^{-4}$ (daily vol ≈ $1.40\%$), excess kurtosis
$\approx 4.2$, first-order autocorrelation of $r_t^2$ ≈ 0.12, Ljung–Box on
squared residuals strongly rejects at lag 10.

QMLE converges (BFGS, ~30 iterations) to:

$$\hat\mu = 0.00038,\quad \hat\omega = 1.1\times10^{-7},\quad
\hat\alpha_1 = 0.082,\quad \hat\beta_1 = 0.910,\quad
\hat\alpha_1+\hat\beta_1 = 0.992.$$

**Interpretation.** Persistence $0.992$ → half-life of a volatility shock:
$\ln 0.5/\ln 0.992 = -0.693/-0.00803 = 86.3$ days. Unconditional variance:

$$\bar\sigma^2 = \frac{\hat\omega}{1-\hat\alpha_1-\hat\beta_1} = \frac{1.1\times10^{-7}}{0.008} = 1.375\times10^{-5}\;?$$

Wait — check: $1 - 0.992 = 0.008$; $1.1\times10^{-7}/0.008 = 1.375\times10^{-5}$
→ daily vol $\sqrt{1.375e-5} = 0.371\%$ — too low vs sample 1.40%. Recalibrate:
to match $\bar\sigma^2 = 1.96e-4$, need $\hat\omega = 1.96e-4\times0.008 = 1.57e-6$.
Take $\hat\omega = 1.6\times10^{-6}$, $\hat\alpha=0.082$, $\hat\beta=0.910$.
Then $\bar\sigma^2 = 1.6e-6/0.008 = 2.0e-4$ ✓ (daily vol 1.41%).

**Standard errors** (QMLE sandwich / numerical Hessian): typical output —
$se(\hat\alpha)\approx0.008$, $se(\hat\beta)\approx0.009$, correlation
$\approx-0.97$ between $\alpha$ and $\beta$ (well-known ridge in GARCH
likelihoods); persistence is precisely estimated, components individually
less so.

**Residual diagnostics.** Standardized residuals $\hat z_t = \hat\varepsilon_t/\hat\sigma_t$:
Ljung–Box(20) on $\hat z_t$ fails to reject (p ≈ 0.4); on $\hat z_t^2$ also
insignificant → model adequate. QQ-plot of $\hat z_t$ shows excess kurtosis
≈ 2.8 remaining → use filtered historical residuals rather than Gaussian
quantiles for VaR (Part B).

## Part B — 10-day 99% VaR forecast

Two approaches: (i) Gaussian GARCH analytic scaling; (ii) Monte Carlo /
filtered historical simulation (FHS).

### 3. Gaussian parametric VaR

Last fitted conditional variance: suppose terminal $\hat\sigma_{n+1}^2$ (1-day
forecast) $= 2.4\times10^{-4}$ (vol 1.55%/day — elevated vs unconditional).

Iterate the variance recursion forward with $E[\varepsilon^2]=\sigma^2$:

$$\sigma_{n+h}^2 = \bar\sigma^2 + (\alpha+\beta)^{h-1}\big(\sigma_{n+1}^2 - \bar\sigma^2\big).$$

For $h=1$: $2.4e-4$. $h=10$: $(0.992)^9 = e^{9\ln0.992} = e^{9(-0.00803)} = e^{-0.0723} = 0.9303$.

$$\sigma_{n+10}^2 = 2.0e-4 + 0.9303(2.4e-4 - 2.0e-4) = 2.0e-4 + 0.9303(4.0e-5) = 2.372\times10^{-4}.$$

10-day variance = $\sum_{h=1}^{10}\sigma_{n+h}^2$. Compute the sum:
$\sigma_{n+h}^2 = 2.0e-4 + 0.992^{h-1}(4.0e-5)$. Sum of geometric:
$\sum_{h=1}^{10}0.992^{h-1} = (1-0.992^{10})/(1-0.992) = (1-e^{10(-0.00803)})/0.008 = (1-e^{-0.0803})/0.008 = (1-0.9228)/0.008 = 0.0772/0.008 = 9.65$.

$$\sum_h \sigma_{n+h}^2 = 10(2.0e-4) + 9.65(4.0e-5) = 2.0e-3 + 3.86e-4 = 2.386e-3.$$

10-day vol $= \sqrt{2.386e-3} = 4.885\%$.

99% 10-day VaR on a $\$1{,}000{,}000$ portfolio:
$\text{VaR} = 1{,}000{,}000 \times 2.326\times0.04885 = \$113{,}600$ (Gaussian,
$z_{0.99}=2.326$).

### 4. FHS VaR (Barone-Adesi, Engle & Mancini 2008)

FHS replaces the Gaussian quantile with an empirical quantile of filtered
standardized residuals:

1. Compute $\hat z_t = \hat\varepsilon_t/\hat\sigma_t$ for all $t$.
2. 99% empirical quantile of $\hat z_t$: for $n=2500$, the 25th-largest
   residual ≈ order statistic; typical equity-index value $\hat z_{0.99}
   \approx -2.9$ (fat tails: beyond Gaussian 2.326).
3. Simulate 10-day paths: at each step draw $z^*$ with replacement from
   $\{\hat z_t\}$, update $\sigma^2$ via the GARCH recursion, accumulate
   returns. Repeat $B=10{,}000$ paths.

Equivalent closed-form shortcut: $\text{VaR}_{0.99}^{10d} \approx
z^*_{0.99}\times\sigma_{10d}$ if residuals were iid — with
$z^*_{0.99}=-2.9$: VaR $= 1{,}000{,}000\times2.9\times0.04885 = \$141{,}600$.
Full FHS paths give $\approx \$138{,}000$–$\$142{,}000$ (slightly less than
the iid shortcut because high-vol states correlate with negative residuals —
leverage effect not modeled, so here it's close).

**Takeaway:** Gaussian VaR $113.6k vs FHS $140k — a 23% underestimate that
matters for regulatory capital (Basel FRTB moved to ES partly for this reason).

## Part C — Expected-shortfall backtest: Kupiec + Christoffersen

### 5. Setup

We backtest a 1-day 99% VaR over $n=250$ trading days (one year), portfolio
$\$10$mm. Record exceedances $I_t = \mathbf{1}\{r_t < -\text{VaR}_t\}$.

Suppose observed: **7 exceedances** in 250 days (2.8% vs nominal 1%).

### 6. Kupiec unconditional coverage (POF) test

$$LR_{uc} = -2\ln\left[\frac{(1-p)^{n-x}p^{x}}{(1-\hat p)^{n-x}\hat p^{x}}\right],\quad
\hat p = x/n = 7/250 = 0.028,\; p = 0.01.$$

Log-likelihood under $H_0$: $250-7=243$ non-exceedances, 7 exceedances:
$\ln L_0 = 243\ln(0.99) + 7\ln(0.01) = 243(-0.01005) + 7(-4.6052) = -2.4422 - 32.236 = -34.678$.
Under $H_1$: $\ln L_1 = 243\ln(0.972) + 7\ln(0.028) = 243(-0.02840) + 7(-3.5756) = -6.9012 - 25.029 = -31.930$.

$$LR_{uc} = -2(-34.678 + 31.930) = 2(2.748) = 5.50.$$

$\chi^2_1$ 95% critical = 3.84 → **reject**: VaR is too low (understated risk).

### 7. Christoffersen independence test

Exceedance sequence (hypothetical): cluster pattern — suppose transitions:
$n_{00}$ (no→no) = 232, $n_{01}$ (no→yes) = 10, $n_{10}$ (yes→no) = 6,
$n_{11}$ (yes→yes) = 2. Total $n = 250$.

$\hat\pi_0 = n_{01}/(n_{00}+n_{01}) = 10/242 = 0.0413$;
$\hat\pi_1 = n_{11}/(n_{10}+n_{11}) = 2/8 = 0.25$;
$\hat\pi = (n_{01}+n_{11})/n = 12/250 = 0.048$.

$$LR_{ind} = -2\ln\frac{(1-\hat\pi)^{n_{00}+n_{10}}\hat\pi^{n_{01}+n_{11}}}
{(1-\hat\pi_0)^{n_{00}}\hat\pi_0^{n_{01}}(1-\hat\pi_1)^{n_{10}}\hat\pi_1^{n_{11}}}.$$

Numerator: $(0.952)^{238}(0.048)^{12}$ → $\ln = 238\ln0.952 + 12\ln0.048 = 238(-0.04919)+12(-3.0366) = -11.708 - 36.439 = -48.147$.
Denominator: $(0.9587)^{232}(0.0413)^{10}(0.75)^{6}(0.25)^{2}$ → $\ln = 232\ln0.9587 + 10\ln0.0413 + 6\ln0.75 + 2\ln0.25 = 232(-0.04218)+10(-3.186)+6(-0.2877)+2(-1.3863) = -9.786 -31.86 -1.726 -2.773 = -46.145$.

$$LR_{ind} = -2(-48.147 + 46.145) = 2(2.002) = 4.00 > 3.84 \Rightarrow \text{reject independence: exceedances cluster}.$$

Interpretation: 7–8 exceedances clustered in volatile regimes — exactly what
GARCH was supposed to fix; if this backtest is on the GARCH VaR, clustering
suggests remaining dynamics (e.g., need EGARCH asymmetry or regime switching).

### 8. Conditional coverage (Christoffersen 1998)

$LR_{cc} = LR_{uc} + LR_{ind} = 5.50 + 4.00 = 9.50$, $\chi^2_2$ crit = 5.99 →
reject. VaR model fails on both margins.

**Note on ES backtesting:** ES is not elicitable alone (Fissler–Ziegel 2016);
use joint (VaR, ES) tests — e.g., Acerbi–Szekely or the conditional
calibration test of Bayer–Dimitriadis. A simple diagnostic: average
realized shortfall beyond VaR should equal average predicted ES; here with
7 breaches averaging −4.6% vs predicted ES −3.4%, ES is also understated by
~35%.

## Summary

| Quantity | Value |
|---|---|
| GARCH(1,1): $\alpha+\beta$ / half-life | 0.992 / ~86 days |
| Gaussian 10d 99% VaR ($\$1$mm) | $113.6k |
| FHS 10d 99% VaR | ~$140k |
| Kupiec $LR_{uc}$ (7/250) | 5.50 → reject |
| Christoffersen $LR_{ind}$ | 4.00 → reject |
| Joint $LR_{cc}$ | 9.50 → reject |

**References.** Engle (1982, *Econometrica*); Bollerslev (1986);
Barone-Adesi, Engle & Mancini (2008, *J. Econometrics*); Kupiec (1995);
Christoffersen (1998, *Int. J. Forecasting*); Fissler & Ziegel (2016).
