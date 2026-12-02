---
title: 17. Realized Volatility and High-Frequency Econometrics
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/17_Realized_Volatility_High_Frequency.md
document_type: document
last_reviewed: 2026-11-30
---
# 17. Realized Volatility and High-Frequency Econometrics

## 17.1 From Daily to Intraday Volatility

Daily volatility estimation uses close-to-close returns — misses intraday variation. **Realized volatility (RV)** uses high-frequency returns to capture the full variation:

$$
RV_t = \sum_{j=1}^{M} r_{t,j}^2,
$$

where $r_{t,j}$ are intraday returns (e.g., 5-minute) and $M$ is the number of intraday intervals. RV is a consistent estimator of integrated variance as $M \to \infty$ — under ideal conditions.

### 17.1.1 The Microstructure Noise Problem

At very high frequency (tick-by-tick), observed prices contain **microstructure noise** (bid-ask bounce, discrete prices) that biases RV upward. The noise-variance trade-off:

- **Too sparse:** few intervals → RV misses intraday variation.
- **Too dense:** many intervals → noise dominates → RV overestimates.

Optimal sampling: 1–5 minutes for equities — balances bias and variance.

### 17.1.2 Realized Volatility Estimators

- **Two-scales RV (Zhang, Mykland & Aït-Sahalia 2005):** average RV over sparse and all grids — cancels noise bias.
- **Realized kernels (Barndorff-Nielsen et al.):** kernel-weighted autocovariances — robust to noise.
- **Pre-averaging:** smooth returns before computing RV.
- **Median RV:** robust to outliers.

## 17.2 HAR-RV: Modeling Realized Volatility

The HAR (Heterogeneous Autoregressive) model (Corsi 2009) captures volatility persistence across horizons:

$$
RV_{t+1} = \beta_0 + \beta_d RV_t^{(d)} + \beta_w RV_t^{(w)} + \beta_m RV_t^{(m)} + \varepsilon_{t+1},
$$

where $RV^{(d)}, RV^{(w)}, RV^{(m)}$ are daily, weekly (5-day avg), monthly (22-day avg) realized volatilities. The multi-scale structure mimics long memory — daily RV depends on recent daily, weekly, monthly averages.

### Worked example: HAR for S&P 500

Daily RV for SPY. HAR(1): $RV_{t+1} = 0.1 + 0.3 RV_t + 0.4 RV_t^{(5)} + 0.2 RV_t^{(22)} + \varepsilon$. Outperforms GARCH for daily volatility forecasting — the weekly/monthly components capture long memory parsimoniously.

## 17.3 Realized Measures Beyond Volatility

### 17.3.1 Realized Variance

$$
RV_t = \sum_j r_{t,j}^2.
$$

### 17.3.2 Realized Skewness/Kurtosis

Higher moments from intraday returns:

$$
RS_t = \frac{\sum_j r_{t,j}^3}{RV_t^{3/2}}, \quad RK_t = \frac{\sum_j r_{t,j}^4}{RV_t^2}.
$$

Capture intraday asymmetry and tail behavior — useful for risk and options.

### 17.3.3 Realized Quarticity

$$
RQ_t = N \sum_j r_{t,j}^4,
$$

estimates integrated quarticity — used for robust standard errors in realized volatility inference.

### 17.3.4 Bipower Variation

$$
BV_t = \frac{\pi}{2} \sum_j |r_{t,j}| |r_{t,j-1}|,
$$

estimates integrated variance robust to jumps — separates continuous variation from jumps.

## 17.4 Jump Detection

Realized volatility includes both continuous variation and jumps. **Jump tests** detect discontinuities:

- **Barndorff-Nielsen & Shephard (2006):** ratio of RV to bipower variation — large ratio indicates jumps.
- **Aït-Sahalia & Jacod:** test for jumps using high-frequency data.
- **Lee-Mykland:** test for jumps in individual returns.

Jumps matter for: risk management (tail risk), options pricing (jump-diffusion), and market microstructure (news events).

## 17.5 High-Frequency Econometrics: Key Results

- **Mixed-frequency sampling:** combine daily and intraday data — MIDAS for volatility.
- **Realized GARCH:** use RV as observable in GARCH — better volatility forecasts.
- **HEAVY models:** realized measures in GARCH framework.
- **Rough volatility:** volatility has rough paths — fractional Brownian motion with $H \approx 0.1$ (Gatheral et al. 2018).

## 17.6 Financial Applications

- **Risk management:** RV-based VaR more accurate than daily GARCH.
- **Options pricing:** realized volatility for hedging; implied vs. realized vol spread.
- **Pairs trading:** intraday RV for position sizing.
- **Execution:** intraday volatility patterns for optimal scheduling.
- **Market making:** real-time volatility for quote adjustment.

## 17.7 Summary

Realized volatility uses high-frequency returns to capture intraday variation; microstructure noise requires careful estimator choice (two-scales, kernels, pre-averaging). HAR-RV models volatility persistence across horizons; realized measures extend to skewness, kurtosis, quarticity, bipower variation. Jump detection separates continuous from discontinuous moves. Essential for modern volatility forecasting and risk management — bridges daily econometrics and high-frequency microstructure.

## References

- Andersen, T. G., Bollerslev, T., Diebold, F. X., & Labys, P. (2003). Modeling and forecasting realized volatility. *Econometrica*, 71(2).
- Zhang, L., Mykland, P. A., & Aït-Sahalia, Y. (2005). A tale of two time scales. *Journal of the American Statistical Association*, 100(472).
- Corsi, F. (2009). A simple approximate long-memory model of realized volatility. *Journal of Financial Econometrics*, 7(2).
- Barndorff-Nielsen, O. E., & Shephard, N. (2004). Econometric analysis of realized volatility and its use in estimating stochastic volatility models. *Journal of the Royal Statistical Society B*, 66(2).
- Gatheral, J., Jaisson, T., & Rosenbaum, M. (2018). Volatility is rough. *Quantitative Finance*, 18(6).
