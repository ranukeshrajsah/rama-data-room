---
title: "15.1 Financial Feature Engineering I: Technical Indicators and Price–Volume Features"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/01_FINANCIAL_FEATURE_ENGINEERING_TECHNICAL_INDICATORS.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.1 Financial Feature Engineering I: Technical Indicators and Price–Volume Features

## 1.1.1 Overview and Scope

Feature engineering is the dominant determinant of predictive performance in financial machine learning. Unlike domains where raw tabular fields carry most of the signal, financial data arrives as high-frequency tick streams, OHLCV bars, order-book snapshots, and event logs that are almost useless without transformation. The raw price $P_t$ of an asset is approximately a martingale plus drift: its level encodes little about future returns, but *functions* of prices and volumes — returns, volatility, momentum, microstructure statistics — carry exploitable signal.

This chapter covers the first family of engineered features: price- and volume-derived indicators. We organize the material into four blocks:

1. **Return and volatility features** — the foundational transformations on which everything else builds.
2. **Technical indicators** — momentum, trend, and mean-reversion measures from classical technical analysis, expressed in rigorous mathematical form.
3. **Cross-sectional and relative features** — features that compare an asset to peers, sectors, or its own history, which are essential for cross-sectional models.
4. **Worked example** — a complete pipeline from raw bars to a validated feature matrix.

Throughout, we use the convention that $t$ indexes bars in *increasing* time order, $r_t = \log(P_t/P_{t-1})$ denotes log returns, and all features at time $t$ use only information available at the close of bar $t$ (or earlier). The leakage constraint — features computed at $t$ must not use data from $t+1$ onward — is the single most violated rule in practice and is treated in depth in Chapter 15.16.


## 1.1.2 Return and Volatility Features

### 1.1.2.1 Multi-horizon returns

Let $P_t$ be the close of bar $t$ and $h \in \{1, 5, 21, 63, 252\}$ a lookback in bars (one bar ≈ one trading day). The $h$-period log return and simple return are

$$
r^{(h)}_t = \log\frac{P_t}{P_{t-h}}, \qquad R^{(h)}_t = \frac{P_t - P_{t-h}}{P_{t-h}}.
$$

Log returns are preferred for aggregation and statistical modeling (additivity: $r^{(h+k)}_t$ relates to sums of overlapping windows), while simple returns are correct for P&L arithmetic. A useful derived feature is the **volatility-scaled return** or $z$-score of returns:

$$
z_t = \frac{r_t - \bar r_{t-W}}{s_{t-W}}, \qquad \bar r_{t-W} = \frac{1}{W}\sum_{j=1}^{W} r_{t-j+1}, \quad s_{t-W}^2 = \frac{1}{W-1}\sum_{j=1}^{W}(r_{t-j+1}-\bar r_{t-W})^2,
$$

which normalizes for regime-dependent volatility. For equities, $W = 20$–$60$ is typical.

### 1.1.2.2 Realized volatility estimators

Under the assumption that log prices follow a diffusion $d\log P_t = \mu_t\,dt + \sigma_t\,dW_t$, the quadratic variation over a day is consistently estimated by the sum of squared intraday returns (realized variance):

$$
RV_t = \sum_{i=1}^{M} r_{t,i}^2,
$$

where $r_{t,i}$ are $M$ intraday log returns within day $t$. With only daily bars, common estimators are:

- **Close-to-close**: $\hat\sigma_t^2 = \frac{1}{W}\sum_{j=0}^{W-1} r_{t-j}^2$ (or with demeaning).
- **Parkinson (high–low)**: uses the range, which is more efficient under continuous monitoring:
  $$\hat\sigma_{t,\mathrm{Park}}^2 = \frac{1}{4\ln 2\, W}\sum_{j=0}^{W-1}\left(\log\frac{H_{t-j}}{L_{t-j}}\right)^2.$$
- **Garman–Klass**: incorporates open and close as well:
  $$\hat\sigma_{t,\mathrm{GK}}^2 = \frac{1}{W}\sum_{j}\left[\frac{1}{2}\left(\log\tfrac{H_j}{L_j}\right)^2 - (2\ln 2 - 1)\left(\log\tfrac{C_j}{O_j}\right)^2\right].$$
- **Yang–Zhang**: handles overnight jumps by separating open-to-close and close-to-open variance — the recommended default for equities with overnight gaps.

For ML purposes the *level* of volatility is less informative than its *change*: features like $\log \hat\sigma_t - \log \hat\sigma_{t-5}$ (volatility momentum) and volatility-of-volatility $\mathrm{std}(\hat\sigma_{t-20:t})$ are routinely predictive.

### 1.1.2.3 Higher moments and tail features

Daily-return moments over a rolling window of $W$ days:

$$
\text{skew}_t = \frac{\frac{1}{W}\sum_j (r_{t-j} - \bar r)^3}{s^3}, \qquad
\text{kurt}_t = \frac{\frac{1}{W}\sum_j (r_{t-j} - \bar r)^4}{s^4} - 3.
\]

Excess kurtosis in equity returns is typically 3–10; spikes in realized kurtosis precede stress episodes. Additional tail features: the maximum absolute return in the window, the count of $|r_t| > 3\hat\sigma$ days, and tail ratios $\frac{\mathrm{Q}_{99}(r) - \mathrm{Q}_{95}(r)}{\mathrm{Q}_{95}(r)-\mathrm{Q}_{50}(r)}$.

### 1.1.2.4 Drawdown and path features

The running maximum $M_t = \max_{s\le t} P_s$ defines drawdown $D_t = P_t/M_t - 1 \le 0$ and time-under-water. Features: current drawdown, maximum drawdown over the window, drawdown duration, and recovery slope $\frac{d}{dt}\log(P_t / \min_{s \in [t-k,t]} P_s)$.

## 1.1.3 Technical Indicators in Mathematical Form

Classical technical analysis produces hundreds of named indicators; what matters for ML is that each reduces to a deterministic function of the price/volume path, and that highly correlated indicators are redundant (they inflate feature count without information). We group the useful ones.

### 1.1.3.1 Moving averages and trend

The simple moving average over $n$ bars is $\mathrm{SMA}_n(t) = \frac{1}{n}\sum_{j=0}^{n-1} P_{t-j}$. The exponential moving average follows the recursion

$$
\mathrm{EMA}_n(t) = \alpha P_t + (1-\alpha)\,\mathrm{EMA}_n(t-1), \qquad \alpha = \frac{2}{n+1},
$$

initialized at $\mathrm{EMA}_n(0) = P_0$ (or via the standard bias-correction). Useful features:

- **Price-to-MA ratio**: $P_t / \mathrm{EMA}_n(t) - 1$ (mean-reversion gauge).
- **MA crossovers**: $\mathrm{EMA}_{12}/\mathrm{EMA}_{26} - 1$ (MACD numerator).
- **MACD**: $\mathrm{MACD}_t = \mathrm{EMA}_{12}(t) - \mathrm{EMA}_{26}(t)$ with signal line $\mathrm{EMA}_9(\mathrm{MACD})$; feature is the histogram $\mathrm{MACD} - \mathrm{signal}$, normalized by price or volatility.
- **Bollinger %B**: $\%B_t = \frac{P_t - (\mathrm{SMA}_n - k\,s_n)}{2k\,s_n}$ where $s_n$ is the rolling standard deviation; values outside $[0,1]$ mark band excursions.
- **Average directional index (ADX)**: smoothed trend strength; computed from $+DM/-DM$ and $TR$ via Wilder's smoothing $S_t = S_{t-1} + \frac{n-1}{n}(x_t - S_{t-1})$-style recursions.

### 1.1.3.2 Momentum and oscillators

- **Rate of change**: $\mathrm{ROC}_n(t) = P_t/P_{t-n} - 1$.
- **RSI (Wilder)**: with average gains/losses $\overline{G}, \overline{L}$ updated by Wilder smoothing,
  $$\mathrm{RSI}_t = 100 - \frac{100}{1 + \overline{G}_t/\overline{L}_t}.$$
  RSI is bounded in $[0,100]$ and mean-reverting; raw RSI is often more useful than thresholded buy/sell signals.
- **Stochastic oscillator**: $\%K_t = 100\,\frac{P_t - \min_{j<n} L_{t-j}}{\max_{j<n}H_{t-j} - \min_{j<n}L_{t-j}}$, $\%D = \mathrm{SMA}_3(\%K)$.
- **Commodity channel index**: $\mathrm{CCI}_t = \frac{\mathrm{TP}_t - \mathrm{SMA}(\mathrm{TP})_n}{0.015\,\mathrm{MD}}$, with typical price $\mathrm{TP} = (H+L+C)/3$ and $\mathrm{MD}$ the mean absolute deviation.
- **Williams %R**, **TRIX** (triple-smoothed ROC), **Ultimate oscillator** (weighted multi-period RSI).

A subtlety: oscillators are nonlinear functions of recent path geometry and are highly autocorrelated; include them alongside returns, not instead of them.

### 1.1.3.3 Volume and microstructure-informed daily features

- **Volume ratio**: $V_t / \mathrm{SMA}_n(V)_t$ and its log.
- **Dollar volume**: $V_t P_t$ — liquidity proxy; cross-sectionally, log dollar volume is a dominant feature for expected-return models (the "liquidity factor").
- **Amihud illiquidity**: $\mathrm{ILLIQ}_t = \frac{1}{n}\sum_j \frac{|r_{t-j}|}{V_{t-j}P_{t-j}}$ — price impact per dollar, a standard factor.
- **Volume–price divergence**: correlation $\mathrm{corr}(r_j, \Delta\log V_j)$ over the window; negative correlation accompanies informed selling.
- **On-balance volume** slope and **volume-weighted average price deviation** $(P_t - \mathrm{VWAP}_t)/P_t$ when intraday data exist.

### 1.1.3.4 Seasonality and calendar features

Day-of-week, month-of-year, turn-of-month, and holiday proximity are weak but real effects in equity indices. Encode as one-hot or cyclical transforms $\sin(2\pi d/7), \cos(2\pi d/7)$. For intraday models: minute-of-day cyclical features, opening/closing auction indicators.

## 1.1.4 Cross-Sectional and Relative Features

Time-series models benefit from comparing an asset to its own history; **cross-sectional** models (predicting relative returns across $N$ assets at time $t$) require features normalized *across assets at the same timestamp*:

- **Cross-sectional rank/z-score**: for feature $x_{i,t}$ across assets $i=1..N$,
  $$z_{i,t} = \frac{x_{i,t} - \mathrm{mean}_j(x_{j,t})}{\mathrm{std}_j(x_{j,t})}, \qquad \mathrm{rank}_{i,t} = \frac{\mathrm{rank}(x_{i,t})}{N}.$$
  Ranks are robust to outliers and monotone-invariant; prefer them for tree models' split stability and for neutralizing sector composition.
- **Sector/industry neutralization**: subtract the sector mean return or z-score within GICS industry — removes common factor exposure so the model learns idiosyncratic signal.
- **Beta and residual momentum**: regress $r_{i,t}$ on market return $r_{m,t}$ over a window; features $\hat\beta_i$, residual return $\hat\varepsilon_{i,t}$, and idiosyncratic volatility $\sigma(\hat\varepsilon_i)$ outperform raw momentum in cross-sectional tests.
- **Distance-to-high/low**: $P_t/\max_{j\le n} H_{t-j} - 1$, capturing proximity to 52-week extremes (George–Hwang effect).
- **Correlation features**: rolling correlation of asset returns with the market, sector ETF, or a volatility index (VIX); correlation *breakdowns* predict stress.

## 1.1.5 The Feature Pipeline: A Worked Example

Consider building a daily equity return-prediction dataset for $N=500$ US stocks, 2010–2023.

**Step 1 — Base panel.** Align OHLCV to a common trading calendar; forward-fill missing bars only when the gap is a halted-but-listed day (flag it); never interpolate prices across suspensions silently.

**Step 2 — Per-asset features.** For each asset compute, at each date $t$:

| Block | Features |
|---|---|
| Returns | $r^{(1)}, r^{(5)}, r^{(21)}, r^{(63)}, r^{(126)}$ log returns; $z$-scored 21d return |
| Volatility | Parkinson 20d, Yang–Zhang 60d, vol-of-vol 20d, realized kurtosis 60d |
| Momentum | ROC 21/63/126, distance to 252d high, 12-1 momentum (skip last month) |
| Trend | $P/\mathrm{EMA}_{20}-1$, $P/\mathrm{EMA}_{50}-1$, MACD histogram / price |
| Oscillators | RSI 14, %B 20, CCI 20 |
| Volume | log volume ratio 20d, Amihud 60d, volume–return corr 20d |
| Calendar | dow one-hot, turn-of-month flag |

**Step 3 — Cross-sectional transforms.** For every feature, compute the cross-sectional rank and sector-neutral z-score. This roughly doubles the feature count but is where most of the out-of-sample robustness comes from.

**Step 4 — Target construction.** The target is forward 5-day return $y_{i,t} = \log(P_{i,t+5}/P_{i,t})$. Critical: $y_{i,t}$ overlaps with $y_{i,t+1},...,y_{i,t+4}$ — see Chapter 15.2 for the purged/embargoed validation this forces.

**Step 5 — Storage format.** Store as a long-format parquet/Arrow table keyed by `(asset_id, date)`, with feature names carrying unit suffixes (`_ret21`, `_vol20_pky`, `_rank`) to prevent unit errors downstream.

**Step 6 — Diagnostics before modeling.** For each feature compute (a) cross-sectional IC: $\mathrm{corr}_t(x_{i,t}, y_{i,t})$ averaged over time, with Newey–West $t$-stat; (b) turnover/stability: rank autocorrelation of the feature; (c) missingness and outlier rates. Features with $|\mathrm{IC}| < 0.005$ and low stability are usually dropped or kept only for nonlinear models.

## 1.1.6 Practical Pitfalls

1. **Look-ahead in indicators.** "Centered" moving averages or full-sample normalization (z-scoring using the entire history) leak future information. Always use trailing windows or cross-sectional transforms at time $t$.
2. **Survivorship bias.** Feature universes built from today's index constituents backtest on a rosier sample. Use point-in-time constituent lists.
3. **Redundancy.** EMA crossovers, MACD, and ROC are near-collinear; run a correlation/clustering screen (e.g., hierarchical clustering at $|\rho|>0.9$) and keep one representative per cluster for linear models.
4. **Unit and sign conventions.** A single sign flip in a return feature can invert a strategy's apparent edge; version-control feature definitions and unit-test them on synthetic series with known properties.
5. **Intraday vs. daily mixing.** Realized-volatility features computed from 5-minute bars are not comparable to Parkinson estimates from daily bars; keep separate feature families and let the model combine them.

## 1.1.7 References

- López de Prado, M. *Advances in Financial Machine Learning*, Wiley, 2018 — Ch. 3 (financial data structures), Ch. 5 (fractionally differentiated features).
- Chan, E. P. *Algorithmic Trading*, Wiley, 2013 — technical indicator catalog.
- Garman, M. B. and Klass, M. J. (1980), "On the Estimation of Security Price Volatilities from Historical Data," *Journal of Business*.
- Yang, D. and Zhang, Q. (2000), "Drift-Independent Volatility Estimation Based on High, Low, Open, and Close Prices," *Journal of Business*.
- Amihud, Y. (2002), "Illiquidity and Stock Returns," *Journal of Financial Markets*.
- Harvey, C. R., Liu, Y., and Zhu, H. (2016), "…and the Cross-Section of Expected Returns," *Review of Financial Studies* — multiple-testing context for factor/feature mining.
