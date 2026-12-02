---
title: "05. Cointegration: Engle-Granger and Johansen"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/14_TIME_SERIES_ECONOMETRICS/05_Cointegration_Engle_Granger_Johansen.md
document_type: document
last_reviewed: 2026-11-30
step_1: "Regress $y_t$ on $x_t$ (both I(1)):"
step_2: "Test $z_t$ for unit root using ADF (or EG-ADF with no constant, since $z_t$ should have zero mean under cointegration). If $z_t$ is I(0), the series are cointegrated with cointegrating vector $(1, -\\beta)$."
---
# 05. Cointegration: Engle-Granger and Johansen

## 5.1 Spurious Regression and Cointegration

Regressing two independent I(1) series yields significant $t$-statistics — the **spurious regression** problem (Granger & Newbold 1974; Phillips 1986). But when two I(1) series share a common stochastic trend, some linear combination is I(0) — they are **cointegrated**. Cointegration implies a long-run equilibrium relationship: deviations from equilibrium are stationary and mean-revert.

Canonical example: stock price and dividend — both I(1), but the price-dividend ratio is stationary. Pairs trading exploits cointegration: trade the spread when it deviates from equilibrium.

## 5.2 Engle-Granger Two-Step Method

Engle & Granger (1987) propose:

**Step 1:** Regress $y_t$ on $x_t$ (both I(1)):

$$
y_t = \alpha + \beta x_t + z_t,
$$

where $z_t$ is the residual (the "spread" or equilibrium error).

**Step 2:** Test $z_t$ for unit root using ADF (or EG-ADF with no constant, since $z_t$ should have zero mean under cointegration). If $z_t$ is I(0), the series are cointegrated with cointegrating vector $(1, -\beta)$.

### 5.2.1 Worked Example: Pairs Trading

Two cointegrated stocks: $y_t$ = Stock A price, $x_t$ = Stock B price, both I(1). OLS regression: $\hat\alpha = 5.2$, $\hat\beta = 1.3$. Residuals $z_t = y_t - 5.2 - 1.3x_t$. ADF on $z_t$: $t = -4.5$ → reject unit root at 1% → cointegrated. The spread $z_t$ is stationary with mean ~0 and std ~2 — trade when $z_t > 2\sigma$ (short A, long B) or $z_t < -2\sigma$ (long A, short B).

### 5.2.2 Limitations

- Only handles **one** cointegrating relationship (one vector).
- Requires pre-testing both series are I(1) — errors propagate.
- OLS estimates of $\beta$ are **superconsistent** (converge faster than $\sqrt{T}$) but biased in finite samples.
- Doesn't model short-run dynamics — needs error-correction model (VECM, Chapter 6) for forecasting.

## 5.3 Johansen's Maximum Likelihood Method

Johansen (1988, 1991) generalizes to **multiple** cointegrating relationships using maximum likelihood on a VAR in levels. For an $n$-dimensional I(1) vector $Y_t$, the VECM representation:

$$
\Delta Y_t = \alpha \beta' Y_{t-1} + \sum_{i=1}^{p-1} \Gamma_i \Delta Y_{t-i} + \varepsilon_t,
$$

where $\alpha$ is $n \times r$ (adjustment coefficients), $\beta$ is $n \times r$ (cointegrating vectors), $r$ is the cointegration rank ($0 \le r \le n-1$). $r$ cointegrating relationships exist.

### 5.3.1 The Johansen Procedure

1. **Determine lag order** $p$ for the VAR in levels (or VECM).
2. **Compute eigenvalues** $\lambda_1 > \lambda_2 > \cdots > \lambda_n$ of a certain matrix (the canonical correlation between $\Delta Y_t$ and $Y_{t-1}$ corrected for lags).
3. **Trace test** for $H_0: r \le r_0$ vs. $H_1: r > r_0$:
$$
\text{Trace}(r_0) = -T \sum_{i=r_0+1}^{n} \ln(1 - \hat\lambda_i) \sim \text{trace distribution}.
$$
Start with $r_0 = 0$; if reject, try $r_0 = 1$, etc., until fail to reject.
4. **Max-eigenvalue test** for $H_0: r = r_0$ vs. $H_1: r = r_0 + 1$:
$$
\text{MaxEig}(r_0) = -T \ln(1 - \hat\lambda_{r_0+1}).
$$

5. **Estimate** $\alpha, \beta$ given $r$; normalize $\beta' \Omega \beta = I$ or set $\beta = [I_r; \beta_2]$.

### 5.3.2 Worked Example: Three-Asset Cointegration

Three related stocks (e.g., oil majors) — $n=3$. Johansen eigenvalues: $\hat\lambda_1 = 0.15$, $\hat\lambda_2 = 0.08$, $\hat\lambda_3 = 0.01$. Trace test: $r=0$ rejected (trace stat > critical), $r=1$ rejected, $r=2$ not rejected → $r=2$ cointegrating relationships. Two independent spreads mean-revert; the third common trend is a random walk. Useful for statistical arbitrage: trade the two stationary spreads.

## 5.4 Error Correction Mechanism

Cointegration implies an **error-correction mechanism (ECM)**: when the spread deviates from equilibrium, at least one variable adjusts to restore it. The VECM (Chapter 6) formalizes this:

$$
\Delta y_t = \alpha (y_{t-1} - \beta x_{t-1}) + \gamma \Delta x_{t-1} + \varepsilon_t,
$$

where $\alpha < 0$ for $y$ (if $y$ is above equilibrium, it falls) and $\alpha > 0$ for $x$ (if $x$ is below, it rises). The adjustment coefficients $\alpha$ measure **speed of adjustment** — how quickly disequilibrium corrects. In pairs trading, $\alpha$ determines expected holding period.

### Worked example: ECM for pairs

From Engle-Granger: $z_t = y_t - \alpha - \beta x_t$. VECM: $\Delta y_t = \lambda_y z_{t-1} + \cdots$, $\Delta x_t = \lambda_x z_{t-1} + \cdots$. If $\lambda_y = -0.3$, $\lambda_x = 0.1$: when spread is +1 (y rich), y falls 30% of the gap per period, x rises 10% — total correction 40%/period → half-life $\ln(0.5)/\ln(0.6) \approx 1.36$ periods.

## 5.5 Testing for Cointegration: Practical Notes

- **Pre-test I(1):** verify both series are I(1) via ADF/KPSS before cointegration testing.
- **Deterministic terms:** include constant, trend, or seasonal dummies as needed — affects critical values.
- **Lag length:** Johansen is sensitive to lag choice; use AIC/BIC or sequential tests.
- **Small samples:** Johansen has size distortions in small samples; use bootstrap critical values (Hansen & Juselius 1995).
- **Financial data:** cointegration is common in interest rates, FX, commodity futures, and related equities — but rare in unrelated stocks.

## 5.6 Financial Applications

- **Pairs/statistical arbitrage:** cointegrated pairs provide mean-reverting spreads to trade.
- **Term structure:** bond yields of different maturities are cointegrated (common level factor).
- **Purchasing power parity:** exchange rates and price levels cointegrated in long run.
- **Index arbitrage:** index and futures cointegrated.
- **Error correction forecasting:** VECM outperforms VAR in levels for cointegrated systems.

## 5.7 Summary

Cointegration captures long-run equilibrium among I(1) series. Engle-Granger provides a simple two-step test for one relationship; Johansen's ML method handles multiple relationships and estimates the full VECM. The error-correction mechanism implies mean-reversion of spreads — the foundation of pairs trading and stat-arb. Chapter 6 develops VECM and BEKK; Chapter 7 covers VAR.

## 5.8 Panel Cointegration

For multiple pairs or a panel of related series, panel cointegration tests have more power:

### 5.8.1 Pedroni Tests

Pedroni (1999, 2004) extends Engle-Granger to panels:

- **Panel cointegration test:** tests $H_0$: no cointegration for all pairs vs. $H_1$: cointegration for some.
- **Group-mean tests:** allow heterogeneous cointegrating vectors across pairs.
- **Panel tests:** impose common cointegrating vector.

### 5.8.2 Westerlund Tests

Westerlund (2007) tests error-correction in panels — tests whether the error-correction coefficient is nonzero for at least one pair.

### Worked example: Panel cointegration for interest rates

20 countries' 10-year yields. Pedroni test: strong evidence of cointegration — yields share common stochastic trends (global interest rate factor). Useful for global bond arbitrage.

## 5.9 Threshold Cointegration

Standard cointegration assumes linear error correction. **Threshold cointegration** allows the adjustment speed to depend on the size of disequilibrium:

$$
\Delta y_t = \begin{cases} \alpha_1 z_{t-1} + \cdots + \varepsilon_t, & |z_{t-1}| \le \gamma \\ \alpha_2 z_{t-1} + \cdots + \varepsilon_t, & |z_{t-1}| > \gamma \end{cases}
$$

where $z_t$ is the cointegrating residual. Large deviations correct faster (or slower) than small ones — **nonlinear mean reversion**. Common in pairs trading: small spreads drift, large spreads snap back.

### Worked example: Nonlinear pairs trading

Spread $z_t$ between two stocks. When $|z_t| < 1\sigma$, adjustment is slow (drift); when $|z_t| > 2\sigma$, adjustment is fast (snap-back). Threshold cointegration captures this — standard linear VECM misses the asymmetry.

## 5.10 Cointegration and Pairs Trading: A Detailed Strategy

### 5.10.1 Finding Cointegrated Pairs

1. **Screen:** compute correlations/cointegration tests for all pairs in universe.
2. **Test:** Engle-Granger or Johansen for each candidate pair.
3. **Validate:** check spread stationarity, half-life, transaction costs.
4. **Select:** choose pairs with strong cointegration, reasonable half-life (days to weeks), low transaction costs.

### 5.10.2 Trading the Spread

- **Entry:** when spread $z_t > 2\sigma$ → short the rich asset, long the cheap; when $z_t < -2\sigma$ → reverse.
- **Exit:** when $z_t$ returns to mean (~0) or after timeout.
- **Sizing:** position size ∝ $1/\sigma_z$ (inverse spread volatility).
- **Risk:** stop-loss at $z_t = \pm 3\sigma$; monitor cointegration stability.

### 5.10.3 Performance Factors

- **Half-life:** shorter is better (faster reversion) but higher turnover.
- **Transaction costs:** bid-ask spread + impact — can eat profits for tight spreads.
- **Regime changes:** cointegration can break — monitor with rolling tests.
- **Crowding:** popular pairs have lower profits — capacity constraints.

## 5.11 Cointegration in Financial Markets: Empirical Regularities

Cointegration is common in:

- **Interest rates:** yields of different maturities share common trends.
- **FX rates:** exchange rates cointegrated via PPP in long run.
- **Commodity futures:** spot and futures cointegrated (cost of carry).
- **Related equities:** stocks in same industry cointegrated.
- **Index and futures:** index level and futures price cointegrated.

Cointegration is rare in:

- **Unrelated stocks:** no common stochastic trend.
- **Stocks and bonds:** different risk factors, weak cointegration.
- **Short horizons:** cointegration is a long-run phenomenon.

## 5.12 Summary (Extended)

Cointegration captures long-run equilibrium among I(1) series. Engle-Granger provides a simple two-step test; Johansen's ML handles multiple relationships; VECM models error-correction dynamics. Panel and threshold cointegration extend to multiple pairs and nonlinear adjustment. Pairs trading exploits cointegration — the foundation of statistical arbitrage.

## References

- Engle, R. F., & Granger, C. W. J. (1987). Co-integration and error correction: representation, estimation, and testing. *Econometrica*, 55(2), 251–276.
- Johansen, S. (1988). Statistical analysis of cointegration vectors. *Journal of Economic Dynamics and Control*, 12(2–3), 231–254.
- Johansen, S. (1991). Estimation and hypothesis testing of cointegration vectors in Gaussian vector autoregressive models. *Econometrica*, 59(6), 1551–1580.
- Granger, C. W. J., & Newbold, P. (1974). Spurious regressions in econometrics. *Journal of Econometrics*, 2(2), 111–120.
- Phillips, P. C. B. (1986). Understanding spurious regressions in econometrics. *Journal of Econometrics*, 33(3), 311–340.
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Lütkepohl, H. (2005). *New Introduction to Multiple Time Series Analysis*. Springer.
