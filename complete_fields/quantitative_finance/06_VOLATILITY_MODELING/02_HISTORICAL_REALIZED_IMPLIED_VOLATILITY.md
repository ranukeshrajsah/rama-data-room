---
title: "Historical, Realized, and Implied Volatility Estimation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/06_VOLATILITY_MODELING/02_HISTORICAL_REALIZED_IMPLIED_VOLATILITY.md
document_type: document
last_reviewed: 2026-11-30
---
# Historical, Realized, and Implied Volatility Estimation

## 1. Introduction

Volatility — the standard deviation of (log-)returns per unit of time — is the central risk parameter of derivatives pricing, portfolio construction, and risk management. Three families of estimators are used in practice: **historical volatility** (HV), computed from past returns; **realized volatility** (RV), computed from high-frequency returns; and **implied volatility** (IV), backed out of option prices. Each answers a different question, uses a different data set, and has a different failure mode. This chapter develops all three, with emphasis on the estimators' bias-variance trade-offs and the connections to time-series models (ARCH/GARCH) and option pricing.

Throughout, let $S_t$ denote an asset price, $r_t = \log(S_t/S_{t-1})$ the log-return over interval $\Delta$, and $\sigma$ the per-unit-time volatility. Time is measured in years unless stated otherwise.

## 2. Historical Volatility

### 2.1 Basic estimators

Given $n$ consecutive returns $r_1,\dots,r_n$ over interval $\Delta t = T/n$ with $T$ the total span in years, the **sample variance** is

$$
\hat{\sigma}_{\mathrm{HV}}^2 = \frac{1}{(n-1)\Delta t}\sum_{i=1}^n (r_i - \bar r)^2,
\qquad \bar r = \frac1n\sum_{i=1}^n r_i .
$$

Demeaning is negligible for daily data ($\bar r \approx 10^{-3}$) but matters at ultra-high frequency where the drift $\mu\Delta t$ can dominate the noise; a common shortcut is to set $\bar r = 0$ and divide by $n$ rather than $n-1$, introducing an $O(1/n)$ bias that is typically immaterial.

**Annualization.** If returns are computed on a sampling grid of $m$ periods per year (252 trading days, 52 weeks, or $252\times 6.5 = 1638$ half-hours), then $\Delta t = 1/m$ and $\hat\sigma_{\mathrm{HV}}$ is already annualized. For irregular grids, the time-weighted version is

$$
\hat{\sigma}_{\mathrm{HV}}^2 = \frac{1}{T - t_1 + t_n}\sum_{i=1}^n \frac{(r_i - \bar r)^2}{\Delta_i},
\qquad \Delta_i = t_i - t_{i-1}.
$$

### 2.2 Window length and the bias–variance trade-off

The estimator $\hat\sigma^2$ has, under i.i.d. Gaussian returns with true variance $\sigma^2$ per period,

$$
\operatorname{Var}(\hat\sigma^2) = \frac{2\sigma^4}{n-1},
\qquad
\operatorname{Var}(\hat\sigma) \approx \frac{\sigma^2}{2n}.
$$

The relative standard error of $\hat\sigma$ is therefore $1/\sqrt{2n}$. For $n = 60$ daily returns this is $9.1\%$; for $n = 250$ it is $4.5\%$; for $n = 22{,}560$ one-minute returns it is $0.5\%$. Shorter windows track vol-of-vol but are noisy; longer windows are stable but lag regime shifts. In equity markets a 20–60 day window is standard for risk models; option desks use windows matched to option maturities.

### 2.3 EWMA and exponentially weighted estimators

Robert Engle's RiskMetrics (1994) estimator replaces the uniform window by an exponential kernel:

$$
\hat{\sigma}_{t+1}^2 = \lambda\,\hat{\sigma}_t^2 + (1-\lambda)\,r_t^2,
\qquad \lambda \approx 0.94 \text{ (daily)}.
$$

Unrolling the recursion gives $\hat\sigma_t^2 = (1-\lambda)\sum_{k\ge0}\lambda^k r_{t-1-k}^2$, an exponentially weighted moving average of squared returns with effective window $1/(1-\lambda) \approx 16.7$ days for $\lambda=0.94$. EWMA is the simplest member of the ARCH family (Chapter: GARCH models) and remains the industry standard for one-day-ahead risk forecasts because it is robust, trivially updatable, and has no optimization step.

### 2.4 Parkinson, Garman–Klass, and range-based estimators

When intraday high and low prices $H_i, L_i$ are available, range-based estimators are far more efficient than close-to-close estimators. The **Parkinson** (1980) estimator uses the high–low range:

$$
\hat\sigma_{\mathrm{P}}^2 = \frac{1}{4n\ln 2\,\Delta t}\sum_{i=1}^n \bigl(\log(H_i/L_i)\bigr)^2 .
$$

Under GBM the range $\log(H/L)$ has expected squared value $4\ln 2\,\sigma^2\Delta t$, which motivates the normalizing constant. The **Garman–Klass** (1980) estimator adds open and close prices:

$$
\hat\sigma_{\mathrm{GK}}^2 = \frac{1}{n\Delta t}\sum_{i=1}^n
\Bigl[\tfrac12\bigl(\log(H_i/L_i)\bigr)^2
- (2\ln 2 - 1)\bigl(\log(C_i/O_i)\bigr)^2\Bigr],
$$

achieving an asymptotic efficiency of roughly $7.4$ times that of the close-to-close estimator under GBM. Yang–Zhang (2000) extends this to include overnight gaps via a three-component decomposition (open-to-close, close-to-open, and overnight). These estimators are the ancestors of realized-volatility methodology and remain useful for daily data.

### 2.5 Robustness: jumps, microstructure, and outliers

Raw squared returns are dominated by outliers. Two practical fixes:

- **Truncation / winsorization:** discard or clip returns above a threshold $c\,\hat\sigma\sqrt{\Delta t}$, with $c \approx 4$–$5$.
- **Median absolute deviation:** replace the sample standard deviation by $1.4826\,\mathrm{MAD}$ of returns, which is robust to heavy tails at the cost of efficiency under Gaussianity.
- **Jump-robust estimators:** bipower variation and related quantities (Section 6) remove the contribution of jumps entirely.

### 2.6 Worked example: 60-day HV of an equity index

Suppose daily log-returns over 60 trading days have sample standard deviation $s = 0.0113$ (1.13% per day) and mean $\bar r = 0.0004$. Then

$$
\hat\sigma_{\mathrm{HV}} = 0.0113\sqrt{252} \approx 0.1793,
$$

i.e. an annualized volatility of about 17.9%. The 95% confidence interval for the annualized variance (using the chi-square distribution with 59 degrees of freedom) is

$$
\frac{59\cdot 0.0113^2}{\chi^2_{0.975,59}} \le \sigma_d^2 \le \frac{59\cdot 0.0113^2}{\chi^2_{0.025,59}},
$$

which in annualized volatility terms spans roughly $[15.2\%, 21.7\%]$ — a reminder that even a two-month HV estimate carries wide uncertainty.

## 3. Realized Volatility from High-Frequency Data

### 3.1 Definition and consistency

Partition the trading day into $m$ intraday intervals of length $\delta = T/m$ (e.g. $\delta = 5$ minutes, $m = 78$). The **realized variance** over day $t$ is

$$
RV_t = \sum_{j=1}^{m} r_{t,j}^2, \qquad r_{t,j} = \log(S_{t,j}/S_{t,j-1}).
$$

For a continuous semimartingale price process, the quadratic variation $[\log S]_t$ exists and equals the integrated variance $\int_t^{t+1}\sigma_s^2\,ds$ (plus jump contributions). Since $\sum_j r_{t,j}^2 \to [\log S]_t$ in probability as $m\to\infty$, $RV_t$ is a **consistent** estimator of the day's integrated variance — unlike HV, which is consistent only if volatility is constant. Realized volatility is $\widehat{RV}_t = \sqrt{RV_t}$.

### 3.2 Multi-day realized measures

Aggregating over $D$ days gives realized variance over the window, $RV_{t}^{(D)} = \sum_{d=1}^D RV_{t-d}$, with annualization $\times 252/D$. For forecasting, the HAR (heterogeneous autoregressive) model of Corsi (2009) regresses daily realized variance on daily, weekly, and monthly components:

$$
RV_{t+1} = \beta_0 + \beta_d RV_t + \beta_w \tfrac15\sum_{i=1}^5 RV_{t-i}
+ \beta_m \tfrac{22}{5}\cdot\tfrac{1}{22}\sum_{i=1}^{22} RV_{t-i} + \varepsilon_{t+1},
$$

where coefficients typically satisfy $\beta_d > \beta_w > \beta_m > 0$ and $\beta_d+\beta_w+\beta_m < 1$ for stationarity. HAR captures the long memory of volatility parsimoniously and remains a benchmark for RV forecasting.

### 3.3 Microstructure noise and subsampling

At very fine grids (tick or sub-second data), observed prices contain microstructure noise $u_{t,j}$:

$$
Y_{t,j} = \log S_{t,j} + u_{t,j}, \qquad u_{t,j} \sim (0,\eta^2)\ \text{i.i.d.}
$$

Then $E[RV_t^{\mathrm{obs}}] = IV_t + 2m\eta^2$: the estimator is biased upward linearly in $m$. Two remedies dominate:

1. **Subsampling (Zhang–Mykland–Aït-Sahalia 2005):** compute RV on $K$ sparse subgrids of $m/K$ points each and average; the noise bias becomes $2(m/K)\eta^2$ per subgrid while the signal is preserved, and the average over subgrids converges at rate $m^{1/4}$.
2. **Pre-averaging (Jacod et al. 2009):** smooth returns over windows of length $k_n \asymp m^{1/2}$ before squaring, which kills noise at the cost of a small bias corrected analytically.

Optimal sampling frequency for equities is typically 1–5 minutes; going finer without noise correction inflates RV.

### 3.4 Realized kernels and bipower variation

The **realized kernel** (Barndorff-Nielsen et al. 2008) is a weighted sum of autocovariances of high-frequency returns that is robust to noise and consistent at the $m^{1/2}$ rate. **Bipower variation**

$$
BV_t = \frac{\pi}{2}\sum_{j=2}^{m} |r_{t,j}|\,|r_{t,j-1}|
$$

estimates the integrated variance of the *continuous* part only: since $|r_j||r_{j-1}|$ is insensitive to isolated jumps (a jump contaminates only its own absolute return), $BV_t \to \int\sigma_s^2 ds$ while $RV_t \to \int\sigma_s^2 ds + \sum (\Delta\log S)^2$. The jump component is estimated by $RJ_t = RV_t - BV_t$, the basis of jump tests (see Chapter on jumps and semimartingales).

### 3.5 Overnight and close-to-open returns

Equity markets close overnight, and a large fraction of variance accrues while the market is shut. Standard practice computes RV over the trading session only and adds a separate overnight component, or uses 24-hour futures prices where available. For index options, the relevant variance includes the overnight gap, which is why implied variance of short-dated options systematically exceeds session RV.

### 3.6 Worked example: five-minute RV vs daily close-to-close

For one day with $m = 78$ five-minute returns, suppose $\sum_j r_j^2 = 8.4\times10^{-4}$ while the day's close-to-close squared return is $(0.021)^2 = 4.4\times10^{-4}$. The realized variance is about twice the squared daily move — typical, since the path wandered and returned. Annualizing session RV: $\hat\sigma = \sqrt{8.4\times10^{-4}\times 252} \approx 0.46$ — a very high-vol day (e.g., an FOMC or earnings day), consistent with the large intraday range.

## 4. Implied Volatility

### 4.1 Definition and inversion

The Black–Scholes price of a European call is $C_{BS}(S,K,T,\sigma)$. Given a market price $C^{mkt}$, the **implied volatility** $\sigma_{IV}$ solves

$$
C_{BS}(S,K,T,\sigma_{IV}) = C^{mkt}.
$$

The mapping $\sigma \mapsto C_{BS}$ is strictly increasing for $T>0$ and $0 < K < \infty$, so the inversion is unique whenever the price lies within no-arbitrage bounds. Numerically one uses Brent's method or a Newton iteration seeded by the Brenner–Subrahmanyam approximation

$$
\sigma_{IV} \approx \frac{\sqrt{2\pi}}{S}\frac{C - \max(S - Ke^{-rT},0)}{\sqrt{T}} \quad \text{(near ATM)}.
$$

For puts, put-call parity gives the same implied vol when parity holds exactly; in practice tiny parity violations are arbitraged or averaged.

### 4.2 The volatility smile and skew

Plotting $\sigma_{IV}$ against log-moneyness $k = \log(K/F)$ for fixed maturity produces the **smile**: U-shaped for equity indices (high IV at both low and high strikes), downward-sloping (**skew**) for single stocks (high IV at low strikes — the leverage effect), and more symmetric for FX. The **term structure** plots ATM IV against maturity: typically upward sloping in calm markets, inverted before events, and collapsing toward realized vol as $T\to0$ if jumps are priced.

### 4.3 Implied vs realized: the variance risk premium

A fundamental identity (under mild conditions) links expected realized variance to implied variance:

$$
E^{\mathbb{Q}}\!\left[\frac{1}{T}\int_0^T \sigma_t^2\,dt\right] \approx \sigma_{IV,ATM}^2,
$$

up to a convexity correction of order $O(1/T)$ in stochastic volatility models. Empirically $\sigma_{IV}^2 > E[RV]$ systematically — the **variance risk premium** — because variance is negatively correlated with returns and bears insurance-like risk. This premium is the economic content of short volatility strategies and is discussed in the chapter on the volatility risk premium.

### 4.4 Market conventions

For FX and equity index options, traders quote **delta-based** volatilities and use quoting conventions (e.g., 25-delta risk reversals $RR = \sigma_{IV}(25\Delta C) - \sigma_{IV}(25\Delta P)$ and butterflies $BF = \tfrac12[\sigma_{IV}(25\Delta C)+\sigma_{IV}(25\Delta P)] - \sigma_{IV}(ATM)$) rather than raw strike vols. Converting between strike and delta quotes requires an assumed model (usually Black–Scholes or a smile-adjusted delta), which is itself model-dependent — a subtle source of quote ambiguity.

## 5. Estimator Comparison and Selection

| Estimator | Data | Consistency | Main bias | Best use |
|---|---|---|---|---|
| Close-to-close HV | Daily closes | Only under const. vol | Window selection | Quick risk, long windows |
| EWMA | Daily returns | No (approx.) | Decay choice | 1-day risk forecasts |
| Parkinson/GK | Daily OHLC | Under GBM | Overnight gap | Daily vol, low cost |
| Realized variance | Intraday returns | Under semimartingale | Microstructure noise | Daily/intraday RV |
| RV + subsampling | Tick data | Robust to noise | Subgrid choice | Research-grade RV |
| Implied vol | Option prices | Model-free (via replication) | Liquidity, interpolation | Pricing, hedging, VRP |

A practical workflow: use RV (5-minute grid, subsampled) for *ex-post* measurement of what volatility was; use GARCH/EWMA or HAR-on-RV for *forecasting*; use implied variance for *pricing and hedging*; and reconcile the gap between them as the variance risk premium.

## 6. From Returns to Volatility Processes: the Bridge to Models

All estimators above are *unconditional* or *daily* summaries. The models of later chapters — ARCH/GARCH for discrete time, stochastic volatility for continuous time — posit that returns are driven by a latent volatility process $\sigma_t$ with its own dynamics (mean reversion, vol-of-vol, correlation with returns). Estimation of those models proceeds by maximum likelihood (GARCH), filtering (Heston via characteristic function or particle filters), or calibration to option prices (implied-vol surface fitting). The choice among HV/RV/IV estimators is therefore the first decision in any volatility pipeline; the choice of model is the second.

## 7. References

- Andersen, T. G., Bollerslev, T., Diebold, F. X., & Labys, P. (2003). "Modeling and Forecasting Realized Volatility." *Econometrica* 71(2), 579–625.
- Barndorff-Nielsen, O. E., Hansen, P. R., Lunde, A., & Shephard, N. (2008). "Designing Realized Kernels to Measure the Ex Post Variation of Equity Prices in the Presence of Noise." *Econometrica* 76(6), 1481–1536.
- Corsi, F. (2009). "A Simple Approximate Long-Memory Model of Realized Volatility." *Journal of Financial Econometrics* 7(2), 174–196.
- Engle, R. F. (1982). "Autoregressive Conditional Heteroskedasticity with Estimates of the Variance of United Kingdom Inflation." *Econometrica* 50(4), 987–1007.
- Gatheral, J. (2006). *The Volatility Surface: A Practitioner's Guide*. Wiley.
- Garman, M. B., & Klass, M. H. (1980). "On the Estimation of Security Price Volatilities from Historical Data." *Journal of Business* 53(1), 67–78.
- Jacod, J., Li, Y., Mykland, P. A., Podolskij, M., & Vetter, M. (2009). "Microstructure Noise in the Continuous Case: The Pre-Averaging Approach." *Stochastic Processes and their Applications* 119(7), 2249–2276.
- Parkinson, M. (1980). "The Extreme Value Method for Estimating the Variance of the Rate of Return." *Journal of Business* 53(1), 61–65.
- RiskMetrics Group (1996). *RiskMetrics — Technical Document* (4th ed.).
- Yang, D.-P., & Zhang, Q. (2000). "Drift-Independent Volatility Estimation Based on High, Low, Open, and Close Prices." *Journal of Business* 73(3), 477–492.
- Zhang, L., Mykland, P. A., & Aït-Sahalia, Y. (2005). "A Tale of Two Time Scales: Determining Integrated Volatility with Noisy High-Frequency Data." *Journal of the American Statistical Association* 100(472), 1394–1411.
