---
title: "07.10 Structured Notes, CMS Spreads, Callable Exotics, and Curve Trading"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/07_FIXED_INCOME/10_STRUCTURED_NOTES_CMS_SPREADS_CURVE_TRADING.md
document_type: document
last_reviewed: 2026-11-30
---
# 07.10 Structured Notes, CMS Spreads, Callable Exotics, and Curve Trading

## 1. Introduction

This file extends exotic rates coverage to **structured notes** (principal-protected and yield-enhancement notes embedding options), **constant-maturity swap (CMS) spreads** (yield-curve trades), **callable exotics** ( Bermudan swaptions, callable FRNs), and **curve trading** (steepeners, butterflies, RV01-neutral positioning). Canonical references: Wystup (Structured Products); Hull (Options, Futures); Tuckman & Serrat (Fixed Income Securities).

## 2. Structured Notes

### 2.1 Principal-protected notes (PPN)

A PPN combines a zero-coupon bond (principal guarantee) with an option position:

$$V_{\text{PPN}} = B(0,T) + \alpha \cdot C(0,T)$$

where $B(0,T) = e^{-rT}$ is the discount bond and $C$ is a call option on the underlying. The option allocation $\alpha$ is chosen so total cost = par:

$$\alpha = \frac{1 - B(0,T)}{C(0,T)}$$

**Worked example 2.1.** 3-year note, risk-free 4%, underlying vol 20%, strike = spot. $B = e^{-0.12} = 0.887$. ATM call = $S_0(2N(\sigma\sqrt{T}/2) - 1) \approx 0.113 S_0$ for $\sigma\sqrt{T} = 0.346$. $\alpha = 0.113/0.113 = 1.0$ — full participation. If vol is 30%, call = 0.169, $\alpha = 0.67$ — 67% upside participation.

### 2.2 Yield-enhancement notes

Sell options to boost yield:

$$V = B(0,T) + \text{coupon} + \text{short option position}$$

Risk: option liability can exceed coupon income → note can lose principal. Popular structures: autocallables, reverse convertibles, barrier notes — all embed short optionality sold to the investor.

### 2.3 Quantitative risks

- **Issuer credit risk**: structured notes are unsecured debt of issuer.
- **Liquidity risk**: secondary market thin, bid-ask wide.
- **Optionality complexity**: path-dependent payoffs hard to value.
- **Regulatory**: suitability rules, disclosure requirements.

## 3. CMS Spreads and Yield Curve Trades

### 3.1 CMS swaps and spreads

A **CMS swap** exchanges fixed rate for a constant-maturity swap rate (e.g., 10-year swap rate). A **CMS spread** is the difference between two CMS rates (e.g., 2s10s, 5s30s) — the yield curve slope.

CMS products embed **convexity adjustment**: the fair strike of a CMS caplet/floorlet differs from the forward swap rate due to the optionality of the payoff:

$$K_{\text{CMS}} = F_{\text{swap}} + \text{convexity adjustment}$$

The convexity adjustment for a swap rate $S$ with vol $\sigma_S$ and payment delay $\tau$ is approximately

$$\text{CA} \approx \frac{1}{2} \sigma_S^2 \tau S^2 \cdot (\text{duration-weighted})$$

### 3.2 CMS spread trades

**Worked example 3.1.** Trade 2s10s CMS steepener: receive 10y CMS rate, pay 2y CMS rate + spread. If curve steepens (10y rises more than 2y), profit. Notional $100M, DV01 of spread position ≈ $50k/bp. A 10bp steepening → $500k gain. Risk: curve can flatten/invert → losses.

### 3.3 Curve trading mechanics

| Trade | Structure | P&L driver |
|---|---|---|
| Steepener | Long short-end, short long-end | Curve steepens |
| Flattener | Long long-end, short short-end | Curve flattens |
| Butterfly | Long wings, short belly | Belly cheapens vs. wings |
| Condor | Long wings, short two belly points | Curve shape change |

**RV01-neutral**: equal dollar duration on each leg → P&L from curve shape, not rate level.

## 4. Callable Exotics

### 4.1 Callable FRNs and bonds

FRNs with issuer call options: issuer can redeem at par on call dates. Investor receives higher coupon to compensate for call risk.

### 4.2 Bermudan swaptions

Options to enter into a swap on multiple exercise dates — the building block for callable bonds, prepayment models (MBS), and callable FRNs.

Valuation via LSM or lattice on the swap-rate model. Callable bond value = straight bond - Bermudan swaption (issuer is short the swaption).

### 4.3 Quantitative metrics for callable structures

| Metric | Definition | Use |
|---|---|---|
| OAS | Spread over spot curve with option adjustment | Relative value |
| Effective duration | Rate sensitivity incl. option | Risk management |
| Effective convexity | Second-order rate sensitivity | Nonlinear risk |
| Yield-to-worst | Min yield across call scenarios | Scenario analysis |
| Call probability | Model-implied exercise probability | Option value |

## 5. Canonical References

- Wystup, U. (2006). *FX Options and Structured Products*, 2nd ed.
- Hull, J. (2022). *Options, Futures, and Other Derivatives*, 10th ed.
- Tuckman, B., Serrat, A. (2012). *Fixed Income Securities*, 3rd ed.
- Rebonato, R. (2004). *Interest-Rate Option Models*, 2nd ed.
- Smith, D. (2013). *Fixed Income Algorithms and Analytics*.

## 6. Exercises

1. Compute the option allocation $\alpha$ for a 5-year PPN on S&P 500 with vol 25%, strike = spot, risk-free 3%.
2. A CMS 10y caplet struck at forward swap rate + 20bp. Estimate convexity adjustment and fair strike.
3. Callable bond: 7-year, 4% coupon, callable at par years 2–7. Yield 3%. Estimate callable value vs. straight value.
4. Design an RV01-neutral 2s10s steepener: specify notionals for each leg given DV01s.
