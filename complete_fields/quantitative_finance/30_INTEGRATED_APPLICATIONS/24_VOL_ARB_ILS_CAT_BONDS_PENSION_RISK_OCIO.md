---
title: "30.24 Advanced Case Studies: Volatility Arbitrage Desk, Insurance-Linked Securities, Catastrophe Bonds, Pension Risk Transfer, and OCIO Platform"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/24_VOL_ARB_ILS_CAT_BONDS_PENSION_RISK_OCIO.md
document_type: document
last_reviewed: 2026-11-30
---
# 30.24 Advanced Case Studies: Volatility Arbitrage Desk, Insurance-Linked Securities, Catastrophe Bonds, Pension Risk Transfer, and OCIO Platform

## 1. Introduction

This file provides deep-dive case studies on advanced integrated applications: (i) **volatility arbitrage desk** — trading volatility risk premia; (ii) **insurance-linked securities (ILS)** — catastrophe bonds and sidecars; (iii) **pension risk transfer** — annuity purchases and buy-in/buy-out; and (iv) **OCIO platform** — outsourced chief investment officer operations. Canonical references: AQR/Man Group vol arb papers; Swiss Re/Swiss Re Corporate Solutions ILS reports; OECD pension reports; Callan/NEPC OCIO surveys.

## 2. Volatility Arbitrage Desk

### 2.1 Strategy overview

Volatility arbitrage exploits the **variance risk premium** — implied volatility typically exceeds realized volatility. Strategies:

- **Short straddle/strangle**: sell OTM options, delta-hedge → collect vol premium.
- **Variance swaps**: long realized vol vs. short implied vol.
- **Gamma scalping**: long options, delta-hedge frequently → capture realized vol.
- **Volatility surface arbitrage**: trade mispriced skew/term structure.

### 2.2 Desk structure

| Role | Responsibility |
|---|---|
| Head trader | Strategy, risk limits, P&L |
| Vol quant | Models, pricing, surface construction |
| Execution trader | Order management, hedging |
| Risk manager | VaR, stress testing, limits |
| Operations | Clearing, settlement, collateral |

### 2.3 Risk management

- **Volatility risk**: implied vol changes → option value changes.
- **Gap risk**: large price moves → delta-hedging insufficient.
- **Liquidity risk**: can't hedge in stressed markets.
- **Model risk**: pricing model assumptions wrong.

**Worked example 2.1.** Short straddle on S&P 500: sell 1-month ATM straddle at 16% implied vol. Realized vol = 12%. Expected profit = (16% - 12%) × notional × sqrt(T) = 4% × $10M × 0.29 = $116k. Risk: if realized vol spikes to 25%, loss = (25% - 16%) × $10M × 0.29 = $261k. Risk/reward = 0.44:1 — need high win rate.

## 3. Insurance-Linked Securities (ILS)

### 3.1 Catastrophe bonds (cat bonds)

Cat bonds transfer insurance risk to capital markets:

- **Sponsor**: insurance company issues bond.
- **Trigger**: catastrophe event (hurricane, earthquake, pandemic).
- **Principal**: at risk if trigger occurs.
- **Coupon**: high yield compensating for risk.

**Structure**:

$$\text{Cat bond value} = \text{risk-free bond} - \text{expected loss} + \text{risk premium}$$

### 3.2 Cat bond mechanics

- **Indemnity trigger**: pays based on actual losses.
- **Parametric trigger**: pays based on measurable event (wind speed, magnitude).
- **Modeled loss trigger**: pays based on modeled loss estimates.

**Worked example 3.1.** Florida hurricane cat bond: $100M principal, 5% coupon, modeled annual loss 3%, risk premium 5% → yield 10%. If hurricane causes $150M industry loss, bond pays out principal → investors lose $100M. Expected return = 10% - 3% × 100% = 7% — attractive vs. corporate bonds.

### 3.3 Sidecars and collateralized reinsurance

- **Sidecar**: investor provides capital for specific risks, shares profits/losses.
- **Collateralized reinsurance**: fully collateralized reinsurance contracts.
- **ILS funds**: diversified portfolios of cat bonds, sidecars, collateralized reinsurance.

### 3.4 ILS market size

ILS market ~$100B+ outstanding, growing 10–15%/year. Investors: pension funds, sovereign wealth funds, hedge funds seeking uncorrelated returns.

## 4. Pension Risk Transfer

### 4.1 Pension risk types

- **Longevity risk**: retirees live longer than expected → higher payouts.
- **Interest rate risk**: discount rate changes → liability value changes.
- **Inflation risk**: CPI-linked benefits.
- **Equity risk**: asset-liability mismatch.

### 4.2 Risk transfer mechanisms

| Mechanism | Description | Counterparty |
|---|---|---|
| Buy-out | Plan terminated, annuities purchased | Insurance company |
| Buy-in | Plan continues, annuity contract purchased | Insurance company |
| Longevity swap | Exchange fixed vs. realized longevity | Bank/insurer |
| Pension risk transfer (PRT) | Transfer liability to insurer | Insurance company |

### 4.3 Buy-out vs. buy-in

- **Buy-out**: plan terminates, participants get annuity contracts → insurer assumes all risk.
- **Buy-in**: plan continues, insurer provides annuity contract as asset → plan retains some risk.

**Worked example 4.1.** Pension plan with $500M liability, 80% funded. Buy-out cost = $550M (10% premium for insurer risk). Plan sponsor pays $50M additional → transfers $500M liability → removes longevity/interest rate risk → improves balance sheet.

### 4.4 Longevity swaps

Longevity swap exchanges fixed payments (based on expected mortality) for floating payments (based on actual mortality). If retirees live longer than expected, swap pays out → hedges longevity risk.

## 5. OCIO Platform

### 5.1 OCIO model

Outsourced Chief Investment Officer: external firm manages entire investment program for institutional clients (pensions, endowments, foundations).

**Services**:

- Investment policy development.
- Manager selection and monitoring.
- Portfolio construction and rebalancing.
- Risk management and reporting.
- Governance and compliance.

### 5.2 OCIO fee structure

| Fee type | Basis | Typical range |
|---|---|---|
| OCIO fee | AUM | 10–50 bps |
| Manager fees | AUM | 20–100 bps |
| Transaction costs | Trades | 5–20 bps |
| Total cost | AUM | 40–150 bps |

**Worked example 5.1.** Pension plan with $1B AUM uses OCIO. OCIO fee = 30bps = $3M/year. Manager fees = 50bps = $5M/year. Total cost = 80bps = $8M/year = 0.8% of AUM. For a plan earning 7% gross, net return = 6.2% — material impact on funded status.

### 5.3 OCIO vs. internal management

| Factor | OCIO | Internal |
|---|---|---|
| Cost | 40–150 bps | 20–80 bps + staff |
| Expertise | External specialists | Build in-house |
| Governance | Outsourced | Internal control |
| Flexibility | Standardized | Customized |
| Scale | Economies of scale | Depends on size |

### 5.4 OCIO market

OCIO market ~$2T+ AUM, dominated by: NEPC, Callan, Meketa, Verus, Cambridge Associates. Growth driven by pension funds seeking to outsource complexity.

## 6. Canonical References

- AQR/Man Group volatility arbitrage research.
- Swiss Re/Swiss Re Corporate Solutions ILS reports.
- OECD pension risk transfer reports.
- Callan/NEPC OCIO surveys.
- Basel Committee insurance framework.
- Society of Actuaries longevity studies.

## 7. Exercises

1. Vol arb desk: short 3-month S&P straddle at 15% implied, realized 12%. Notional $20M. Expected profit? Max loss? Risk/reward?
2. Cat bond: $200M principal, 6% coupon, modeled loss 4%, risk premium 6%. Expected return? Probability of total loss for 8% expected return?
3. Pension buy-out: $1B liability, 75% funded, buy-out cost = liability × 1.15. Compute additional contribution needed.
4. OCIO analysis: $500M pension, OCIO fee 35bps, manager fees 60bps, internal cost 25bps + $2M staff. Which is cheaper? What's the break-even AUM?
