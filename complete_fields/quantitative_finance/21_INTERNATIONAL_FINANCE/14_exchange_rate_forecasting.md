---
title: "21.14 — Exchange Rate Forecasting: Models, Signals, and Empirical Evidence"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/21_INTERNATIONAL_FINANCE/14_exchange_rate_forecasting.md
document_type: document
last_reviewed: 2026-11-30
---
# 21.14 — Exchange Rate Forecasting: Models, Signals, and Empirical Evidence

## 1. The Forecasting Problem

Exchange rates are among the hardest financial variables to forecast —
more so than equity returns or interest rates. The random-walk benchmark
(a martingale model where today's rate is the best forecast of tomorrow's)
is remarkably hard to beat at short horizons, and even long-horizon
forecasts have low $R^2$ (typically <10%). Yet forecasting matters for:
multinational earnings translation, reserve management, currency overlay
strategies, and global macro positioning. This chapter surveys forecasting
models, the information sets that matter, and what actually works.

## 2. The Random Walk Benchmark

Meese and Rogoff (1983) showed that for horizons up to ~1 year, standard
models (PPP, UIP, monetary models) cannot beat the random walk. The
implication: **exchange rate changes are largely unpredictable at short
horizons**, and forecast value comes from (a) long horizons, (b) extreme
deviations, or (c) conditioning on regimes.

### 2.1 Why random walk is hard to beat

- **Efficient markets:** Arbitrage eliminates predictable excess returns
  (UIP fails for risk premia reasons, not predictability).
- **Noise trading:** Order flow and sentiment dominate fundamentals at
  short horizons.
- **Model uncertainty:** Many plausible models give conflicting forecasts.

## 3. Model-Based Forecasts

### 3.1 PPP-based forecasts

Real exchange rate mean-reversion provides long-horizon forecasts:

- **Half-life of PPP deviations:** 3–5 years (Rogoff 1996).
- **Forecast:** If currency is 30% overvalued vs PPP, expect ~10% real
  depreciation over 3–5 years — weak but nonzero signal.
- **Best for:** Identifying extreme over/undervaluation; poor timing.

### 3.2 Interest differential forecasts

UIP predicts depreciation = interest differential:

- **Empirical:** Forward premium puzzle — high-yield currencies tend to
  *appreciate*, so UIP forecasts are systematically wrong in direction
  but the error is the carry trade's return.
- **Carry signal:** Long high-yield, short low-yield — positive expected
  return with crash risk.

### 3.3 Monetary model forecasts

Money supply growth, inflation differentials, output gaps → exchange rate:

- **Works for:** High-inflation countries, regime changes, hyperinflation.
- **Fails for:** Low-inflation developed markets at short horizons.

### 3.4 Portfolio balance forecasts

Current account imbalances, external debt → exchange rate:

- **Weak evidence:** Current account predicts depreciation over 3–5 years
  for some countries; unreliable timing.

## 4. Signal-Based Forecasts

### 4.1 Momentum

Currency momentum (3–12 month lookback) is one of the most robust signals:

- **Mechanism:** Gradual information diffusion, central bank reaction
  functions, investor herding.
- **Performance:** Positive historically; crashes during reversals.
- **Best for:** Trend-following overlays, CTA strategies.

### 4.2 Value composites

- **PPP deviation:** Long undervalued, short overvalued.
- **Real rate differentials:** High real rates attract capital →
  appreciation pressure.
- **Terms of trade:** Commodity exporters benefit from commodity booms.
- **External balance:** Current account surplus → appreciation pressure.

Composite value signals have weak standalone performance but add value
in combination with momentum and carry.

### 4.3 Risk sentiment indicators

- **VIX-equivalent (currency vol):** Risk-off → safe haven appreciation.
- **Credit spreads:** EM stress → EM currency depreciation.
- **Equity-bond correlation:** Regime indicator for currency behavior.

## 5. Machine Learning Approaches

### 5.1 Feature-based models

Gradient boosting, random forests on macro features (rate differentials,
PPP deviation, momentum, volatility, positioning):

- **Advantage:** Captures non-linear interactions.
- **Risk:** Overfitting; financial time series have low signal-to-noise.
- **Evidence:** Marginal improvement over simple models; must control
  for multiple testing.

### 5.2 Deep learning

LSTMs, transformers on high-frequency data:

- **Advantage:** Captures complex temporal patterns.
- **Risk:** Severe overfitting; non-stationarity breaks trained models.
- **Evidence:** Mixed; some success in high-frequency microstructure
  prediction, limited success in daily/monthly forecasting.

### 5.3 The overfitting problem

Exchange rate forecasting is a **multiple testing minefield**: thousands
of papers try thousands of models; few survive out-of-sample. Deflated
Sharpe ratios and SPA tests are essential before believing any forecast
edge.

## 6. What Actually Works

### 6.1 The empirical hierarchy

1. **Carry trade:** Highest Sharpe historically; crash risk managed via
   vol targeting and diversification.
2. **Momentum:** Robust across time periods and currency pairs.
3. **Value (PPP):** Works at long horizons; poor timing.
4. **Risk sentiment:** Conditional signals (safe haven in crises).
5. **UIP/monetary models:** Poor standalone; useful as features.

### 6.2 Ensemble approaches

Combining signals (carry + momentum + value) with vol targeting and
drawdown controls produces more robust returns than any single signal.
The currency overlay industry (State Street, MSCI, Bloomberg indices)
uses multi-signal models.

## 7. Worked Example: G10 Currency Forecast

**Setup:** Forecast EUR/USD 3 months ahead.

**Signals:**

- Carry: USD rate > EUR rate → short EUR (carry favors USD).
- Momentum: EUR/USD 12-month return +5% → long EUR.
- Value: EUR 15% overvalued vs PPP → short EUR.
- Vol: FX vol at 8% (low) → risk-on environment.

**Composite:** Carry -1, Momentum +1, Value -1 → net -1 (mildly bearish
EUR). Low vol suggests carry/momentum dominate → mild short EUR/USD
position, sized by inverse vol.

**Forecast:** EUR/USD -2% over 3 months (to ~1.06 from 1.08). Confidence:
low — forecast is a tilt, not a trade.

## 8. Key References

- Meese, R. A. and Rogoff, K., "Empirical Exchange Rate Models of the
  Seventies: Do They Fit Out of Sample?" *Journal of International
  Economics* 14(1–2), 1983.
- Rogoff, K., "The Purchasing Power Parity Puzzle," *Journal of Economic
  Literature* 34(2), 1996.
- Lustig, H. and Verdelhan, A., "The Cross-Section of Foreign Currency
  Risk Premia," *American Economic Review* 97(1), 2007.
- Menkhoff, L. et al., "Currency Momentum Strategies," *Journal of
  Financial Economics* 106(3), 2012.
- Burnside, E. et al., "Carry Trade and Momentum in Currency Markets,"
  *Annual Review of Financial Economics* 3, 2011.
- Rossi, B., "Exchange Rate Predictability," *Journal of Economic
  Literature* 51(4), 2013 — comprehensive survey.
