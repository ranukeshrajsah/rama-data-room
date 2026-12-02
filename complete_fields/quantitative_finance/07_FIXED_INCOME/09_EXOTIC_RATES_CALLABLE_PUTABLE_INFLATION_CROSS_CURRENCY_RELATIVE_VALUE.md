---
title: "07.9 Exotic Interest-Rate Products: Callable, Putable, Inflation-Linked, Cross-Currency Basis, and Bond Relative Value"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/09_EXOTIC_RATES_CALLABLE_PUTABLE_INFLATION_CROSS_CURRENCY_RELATIVE_VALUE.md
document_type: document
last_reviewed: 2026-11-30
---
# 07.9 Exotic Interest-Rate Products: Callable, Putable, Inflation-Linked, Cross-Currency Basis, and Bond Relative Value

## 1. Introduction and Notation

This file covers the quantitative machinery for exotic rates products: **callable/putable bonds** (embedded Bermudan options), **inflation-linked securities** (TIPS, linkers, breakevens), **cross-currency basis swaps** (the funding market's price of dollar liquidity), and **bond relative value** (spread-duration, curve trades, RV metrics). Canonical references: Fabozzi (Bond Markets); Hull (Options, Futures, and Other Derivatives); BIS papers on cross-currency basis.

## 2. Callable and Putable Bonds

### 2.1 Structure

A **callable bond** gives the issuer the right to redeem early at par (or call price) on specified dates — economically a Bermudan swaption sold by the investor to the issuer. A **putable bond** gives the investor the right to sell back to the issuer — a Bermudan receiver swaption.

For a callable bond with coupon $c$, face $F$, call dates $\{T_1, \dots, T_n\}$, call price $K$:

$$V_{\text{callable}} = V_{\text{straight}} - \text{Bermudan swaption value}$$

The bondholder is **short** the Bermudan option — receives higher coupon to compensate.

### 2.2 Bermudan swaption valuation

The Bermudan swaption can be valued by **least-squares Monte Carlo (LSM)** or tree methods on the short-rate or swap-rate model. For a callable bond, the call decision at each date compares continuation value vs. call price.

**Worked example 2.1.** A 10-year bond, coupon 5%, callable at par on years 3–10 annually. Straight bond value at yield 4% = $1,088$ (premium). The issuer will call when rates fall (bond value > par) — the callable bond's value is capped near par plus coupon. The yield-to-call (YTC) is the relevant metric: solve for $y$ such that discounted cash flows to call date equal price.

### 2.3 Option-adjusted spread (OAS)

OAS is the constant spread added to the spot curve that makes the model price equal market price:

$$P_{\text{market}} = \sum_i \frac{C_i}{(1 + z(t_i) + \text{OAS})^{t_i}} + \text{option adjustment}$$

For callable bonds, OAS < Z-spread (callable bonds have lower OAS due to embedded option cost). Forputable bonds, OAS > Z-spread.

### 2.4 Quantitative metrics

| Metric | Definition | Use |
|---|---|---|
| Yield-to-call (YTC) | Yield if called at next date | Callable bond analysis |
| Yield-to-worst (YTW) | Min yield across call scenarios | Risk metric |
| Effective duration | $-\frac{1}{P}\frac{dP}{dy}$ with option adjustments | Rate sensitivity |
| Effective convexity | $\frac{1}{P}\frac{d^2P}{dy^2}$ | Nonlinear rate risk |

## 3. Inflation-Linked Products

### 3.1 TIPS and linkers

TIPS principal adjusts with CPI:

$$P_t = P_0 \times \frac{\text{CPI}_t}{\text{CPI}_0}$$

Coupon = real coupon × adjusted principal. At maturity, principal = $P_0 \times \text{CPI ratio}$ (no cap for TIPS; some linkers have deflation floors).

### 3.2 Breakeven inflation

The **breakeven inflation rate** is the inflation rate implied by TIPS vs. nominal yields:

$$\text{breakeven} = y_{\text{nominal}} - y_{\text{real}}$$

For 10-year: nominal yield 4%, TIPS yield 2% → breakeven 2%. This is the market's inflation expectation + inflation risk premium.

**Worked example 3.1.** 10-year TIPS yield 1.5%, nominal 10-year 3.5% → breakeven 2.0%. If realized CPI averages 3%, TIPS underperform by 1%/yr. Breakevens embed both expectation and risk premium — typically 0.2–0.5% above pure expectation.

### 3.3 Inflation derivatives

- **Zero-coupon inflation swaps**: exchange fixed vs. realized CPI.
- **YoY inflation swaps**: annual inflation rate exchange.
- **Inflation caps/floors**: options on inflation rates.

### 3.4 Linker-specific risks

- **Deflation floor**: some linkers guarantee principal ≥ par at maturity.
- **Indexation lag**: CPI published with 2–3 month lag → known/unknown inflation split.
- **Seasonality**: CPI has seasonal patterns → linker cash flows are seasonal.

## 4. Cross-Currency Basis Swaps

### 4.1 The basis

Cross-currency basis swap exchanges floating rates in two currencies plus notional exchange. The **basis** is the spread over the foreign rate paid by the USD borrower:

$$\text{USD Libor} + b = \text{Foreign rate} \times \text{FX hedge}$$

Historically, the EUR/USD basis was ~0; post-2008 it went negative (European banks pay premium to borrow USD). Post-LIBOR, SOFR-based basis remains a key funding market indicator.

### 4.2 Quantitative significance

The basis measures **dollar funding stress**:

- Negative basis → high demand for USD funding → stress indicator.
- Widening basis → bank funding pressure → systemic risk signal.

**Worked example 4.1.** EUR/USD 3-month basis = -30 bps. A European bank borrowing $100M for 3 months pays SOFR + 30bps extra vs. domestic EUR funding. Annualized cost = $300k — significant for bank ALM.

### 4.3 Basis trade strategies

- **Basis convergence**: long basis when extremely negative, expect normalization.
- **Cross-currency relative value**: compare basis across currency pairs.
- **Hedged bond investing**: currency-hedged foreign bonds embed basis cost.

## 5. Bond Relative Value

### 5.1 Spread-duration framework

For credit spreads, use **spread duration** = effective duration to spread changes:

$$\text{spread duration} = \sum_i t_i \cdot \frac{CF_i}{(1+y_i+s)^t_i}$$

where $s$ is the credit spread. A 5-year bond with 4% coupon, 6% yield (2% spread) has spread duration ~4.5 years — a 10bp spread tightening gains ~0.45%.

### 5.2 Curve trades

- **Steepener/flattener**: long/short different curve points.
- **Butterfly**: long wings, short belly (or vice versa).
- **Curve-relative value**: identify mispriced points vs. spline model.

**Worked example 5.1.** 2s10s curve steepener: long 2-year, short 10-year. If curve steepens 20bp (2s rally 10bp, 10s selloff 10bp), P&L = $1M \times (0.10\% \times 1.9 - 0.10\% \times 8.5) = $1M \times (-0.66\%) = -$6,600. Position sizing must account for duration mismatch.

### 5.3 RV metrics

| Metric | Definition | Use |
|---|---|---|
| Z-spread | Spread to Treasury curve | Relative cheapness |
| OAS | Spread with option adjustment | Callable bonds |
| I-spread | Spread to swap curve | Funding-relative value |
| Asset swap spread | Spread vs. floating benchmark | Derivatives-relative value |
| RV01 | PV01 of position | Risk sizing |

## 6. Canonical References

- Fabozzi, F. (2016). *Bond Markets, Analysis, and Strategies*, 9th ed.
- Hull, J. (2022). *Options, Futures, and Other Derivatives*, 10th ed.
- BIS (2023). *The global financial cycle and cross-currency basis*.
- Tuckman & Serrat (2012). *Fixed Income Securities*, 3rd ed.
- Smith (2013). *Fixed Income Algorithms and Analytics*.

## 7. Exercises

1. A 10-year callable bond, coupon 5%, call at par years 3–10. Yield 4%, straight value $1,088. Estimate callable value and OAS if market price is $1,020.
2. 10-year TIPS yield 1.2%, nominal 3.2%. Breakeven? If realized CPI is 2.5%, which outperforms?
3. EUR/USD basis -40bps. A bank needs $500M for 6 months. Compute excess cost vs. EUR funding at 3%.
4. 5-year credit bond, coupon 4%, spread 150bps, treasury 2%. Spread duration? P&L if spread tightens 25bps?
