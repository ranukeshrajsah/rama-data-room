---
title: "07 — The Term Structure of Interest Rates: Term Premiums, Expectations, and Yield-Curve Forecasting"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/27_MACRO_FINANCE/07_yield_curve_term_premium_forecasting.md
document_type: document
last_reviewed: 2026-11-30
---
# 07 — The Term Structure of Interest Rates: Term Premiums, Expectations, and Yield-Curve Forecasting

## 7.1 Decomposing the Yield Curve

The yield on a zero-coupon bond of maturity $n$ decomposes into:

$$y_t^{(n)} = \frac{1}{n}\sum_{k=0}^{n-1} \mathbb{E}_t r_{t+k} + \frac{1}{n}\sum_{k=0}^{n-1} tp_t^{(k)} + \text{convexity},$$

where $r_{t+k}$ is the expected short rate and $tp_t^{(k)}$ is the term premium — the extra compensation investors demand for holding long-term bonds instead of rolling over short-term bills.

The **expectations component** dominates at short maturities and is strongly influenced by monetary policy; the **term premium** is the market's price for duration risk, inflation risk, and liquidity.

## 7.2 The Expectations Hypothesis and Its Failures

The **pure expectations hypothesis** says $y_t^{(n)} = \frac{1}{n}\sum \mathbb{E}_t r_{t+k}$ — long rates equal average expected short rates. This fails empirically:

- **Yield curve as predictor:** an inverted yield curve (10y < 2y) predicts recessions 12–18 months ahead (Estrella–Mishkin 1998; Wright 2006). The mechanism: the Fed tightens, the market expects future cuts, long rates fall below short rates.
- **Term premium is large and variable:** for the 10-year Treasury, the term premium ranges from ~0% (2012–14, QE era) to ~3% (2007, pre-crisis). Ignoring it makes expected-rate estimates wrong by hundreds of bp.

## 7.3 Models of the Term Structure

### 7.3.1 No-arbitrage affine models

The **affine term structure model** (Duffie–Kan 1996; Piazzesi 2010) writes bond yields as affine functions of state variables:

$$y_t^{(n)} = A_n + B_n' X_t,$$

where $X_t$ follows a Gaussian VAR. The three-factor model (level, slope, curvature — Litterman–Scheinkman 1991) captures most yield-curve variation:

$$X_t = \begin{pmatrix} \text{level} \\ \text{slope} \\ \text{curvature} \end{pmatrix}, \quad y_t^{(n)} = \alpha_n + \beta_n' X_t.$$

**Diebold–Li (2006)** dynamic Nelson–Siegel model: yields are a function of level, slope, and curvature factors that evolve as a VAR. Simple, robust, and widely used for forecasting.

### 7.3.2 Essentially affine / preferred-habitat models

The **preferred-habitat model** (Vayanos–Vila 2021) explains why different investors hold different maturities: pension funds prefer long bonds, banks prefer short. When arbitrageurs' risk-bearing capacity is limited, demand imbalances create maturity-specific term premia. This explains why the 10-year term premium spiked during the 2008 crisis even as expected short rates fell.

### 7.3.3 Macro-finance models

**Dai–Singleton (2000)** and **Ang–Piazzesi (2003)** link the term structure to macro fundamentals: inflation, output gap, and monetary policy. The **external habit** model (Campbell–Cochrane 1999) generates time-varying risk premia from consumption habit.

## 7.4 Estimating Term Premia

### 7.4.1 ACM model (Adrian–Crump–Moench 2013)

The ACM model estimates expected rates and term premia from the yield curve using a no-arbitrage framework with five principal components. It is the **Fed's preferred term-premium measure** and is widely used:

$$\hat{tp}_t^{(n)} = y_t^{(n)} - \frac{1}{n}\sum_{k=0}^{n-1} \mathbb{E}_t r_{t+k}.$$

**Properties:**
- 10-year term premium fell from ~2.5% (2007) to ~0% (2012–14) during QE.
- Spiked to ~1.5% in 2018 (QT + fiscal deficits) and ~1% in 2023 (inflation uncertainty).
- Strongly predicts bond returns: high term premium → higher expected returns.

### 7.4.2 Kim–Wright model (Federal Reserve Board)

The Kim–Wright model uses a three-factor arbitrage-free model with macro variables. It is more responsive to macro news than ACM but can be less stable.

### 7.4.3 Survey-based expectations

The **Survey of Professional Forecasters (SPF)** provides expected short rates and inflation; combine with yields to back out term premia. Surveys are less model-dependent but have look-ahead bias.

## 7.5 Yield-Curve Forecasting

### 7.5.1 Recession prediction

The yield curve is one of the best recession predictors:

- **10y–2y spread:** inverted for 10 of 12 months before the 2008 recession; predicted ~15% of the time since 1950.
- **10y–3m spread:** the Fed's preferred measure; inverted before every post-1960 recession except 1960 (false positive).
- **2y10y forward:** the market's expectation of future rate cuts; most informative for policy expectations.

**Probit/logit models:** regress recession indicator on spread; slope coefficient negative (inversion → recession). The **NY Fed recession probability model** (Estrella–Mishkin 1998) uses the 10y–3m spread and is updated monthly.

### 7.5.2 Rate forecasting

Forecasting interest rates is notoriously hard — the **random walk** often beats sophisticated models at short horizons (Meese–Rogoff 1983). At longer horizons, term premia and expectations matter:

- **Short end (2y):** driven by policy expectations; Fed funds futures are a good predictor.
- **Long end (10y):** driven by term premium + expected rates; term-premium models outperform.
- **Curve shape:** the spread between 2y and 10y predicts both recession and future rate changes.

### 7.5.3 Duration and convexity

For a quant, the key is **duration exposure**: a 1% rise in yields reduces a 10-year bond's price by ~8%. The **convexity** effect (price rises more than duration when yields fall) is second-order but matters for large moves.

## 7.6 Term Premium Drivers

1. **Inflation uncertainty:** higher inflation risk → higher term premium.
2. **Growth risk:** higher growth uncertainty → higher term premium (safe-haven demand for long bonds falls).
3. **Supply/demand:** large Treasury issuance (deficits) → higher term premium; QE → lower.
4. **Foreign demand:** foreign central banks' reserve accumulation → lower term premium; diversification away → higher.
5. **Regulatory:** bank capital requirements for duration risk → lower demand for long bonds → higher term premium.

**Post-2008 term-premium puzzle:** term premia fell despite large deficits and QE because: (a) QE directly reduced duration supply; (b) foreign demand for safe assets remained high; (c) regulatory demand for safe collateral increased; (d) low inflation and growth uncertainty reduced risk premia.

## 7.7 The Yield Curve and Equity Markets

The yield curve affects equities through:

1. **Discount rate:** higher long rates → lower equity valuations (duration of equities ~20 years).
2. **Earnings:** lower long rates → higher investment → higher earnings (with a lag).
3. **Risk premium:** higher term premium → higher equity risk premium (both are risk premia).

**Empirical:** the **Fed model** (earnings yield vs. bond yield) suggests equities are cheap when earnings yield > bond yield; this relationship broke down post-2000 as term premia fell.

## 7.8 Practical Quant Applications

1. **Recession signal:** monitor the 10y–3m spread; inversion → reduce equity exposure, favor quality and duration.
2. **Term-premium trades:** when ACM term premium is low, long-duration bonds are expensive; when high, they offer value.
3. **Curve trades:** steepeners/flattener based on expected policy path and term premium.
4. **Event risk:** FOMC meetings, CPI releases, Treasury auctions — yield-curve volatility is the largest rates risk.
5. **Relative value:** TIPS vs. nominals (breakeven inflation), corporates vs. Treasuries (credit spreads), agencies vs. Treasuries.

## 7.9 References

- Litterman, R. and Scheinkman, J. (1991), "Common Factors Affecting Bond Returns," *J. Fixed Income* 1(1).
- Diebold, F. X. and Li, C. (2006), "Forecasting the Term Structure of Government Bond Yields," *J. Econometrics* 130(2).
- Adrian, T., Crump, R. K., and Moench, E. (2013), "Pricing the Term Structure with Linear Regressions," *J. Finance* 68(1).
- Vayanos, D. and Vila, J.-L. (2021), "A Preferred-Habitat Model of the Term Structure of Interest Rates," *Econometrica* 89(1).
- Estrella, A. and Mishkin, F. S. (1998), "Predicting U.S. Recessions," *RFS* 11(4).
- Wright, J. H. (2006), "The Yield Curve and Predicting Recessions," *FRB Richmond WP*.
- Meese, R. A. and Rogoff, K. (1983), "Empirical Exchange Rate Models of the Seventies," *J. Int. Econ.* 14(1–2).
