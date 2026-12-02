---
title: "13. XVA Hedging, Sensitivities, Basel III Treatment, and Cleared vs. Uncleared"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/13_xva_hedging_basel_cleared.md
document_type: document
last_reviewed: 2026-11-30
---
# 13. XVA Hedging, Sensitivities, Basel III Treatment, and Cleared vs. Uncleared

## 13.1 Introduction

This chapter brings together the remaining XVA topics: the hedging strategies used to manage XVA risk, the sensitivity framework that drives hedge ratios, the Basel III regulatory treatment of XVA (including the CVA capital framework), and the systematic comparison of cleared versus uncleared derivatives from an XVA perspective. It synthesizes the concepts of Chapters 09.02–09.12 into a practical management framework.

**Canonical references.. Gregory, *The xVA Challenge* and *Counterparty Credit Risk*; Burgard & Kjaer; Piterbarg; BCBS *Targeted revisions to the CVA risk framework* (2020); BCBS/IOSCO margin rules; Gregory & Lickert on XVA hedging; Brigo & Morini on XVA arbitrage.

## 13.2 XVA Sensitivities and Greeks

### 13.2.1 The XVA sensitivity framework

XVA is not a static charge — it carries sensitivities to market and credit factors. The key sensitivities:

**CVA sensitivities:**
- $\partial \mathrm{CVA}/\partial s_C$: sensitivity to counterparty credit spread — the primary hedge ratio.
- $\partial \mathrm{CVA}/\partial \sigma$: sensitivity to exposure volatility (more vol → fatter EE tails → higher CVA).
- $\partial \mathrm{CVA}/\partial \rho_{WWR}$: wrong-way correlation sensitivity.
- $\partial \mathrm{CVA}/\partial r$: interest rate sensitivity (via discounting and exposure).
- $\partial \mathrm{CVA}/\partial \text{LGD}$: recovery rate sensitivity.

**FVA/MVA sensitivities:**
- $\partial \mathrm{FVA}/\partial s_F$: funding spread sensitivity.
- $\partial \mathrm{MVA}/\partial s_F$: MVA funding sensitivity.
- $\partial \mathrm{MVA}/\partial \text{IM}$: IM level sensitivity.

**KVA sensitivities:**
- $\partial \mathrm{KVA}/\partial \text{capital}$: capital requirement sensitivity.
- $\partial \mathrm{KVA}/\partial s_K$: cost of equity sensitivity.

### 13.2.2 Computing sensitivities

Sensitivities are computed by:

- **Bump-and-revalue**: bump each input by a small amount, revalue the XVA. Simple but slow — requires full XVA recomputation per bump.
- **Algorithmic differentiation (AAD)**: compute exact derivatives alongside the XVA calculation — fast and accurate, the modern standard.
- **Regression/LSM**: use the exposure regression to get analytic sensitivities.

AAD is the production standard for large books: it computes all sensitivities in roughly the cost of one XVA calculation.

### 13.2.3 Sensitivity-based hedging

The hedge ratios are derived from sensitivities. For CVA:

$$
\text{CDS hedge notional} = \frac{\partial \mathrm{CVA}/\partial s_C}{\text{CDS PV01}} \times \text{notional},
$$

where CDS PV01 is the present value of a 1bp change in the CDS spread. The hedge is rebalanced as sensitivities change (the "XVA Greeks" must be managed like market Greeks).

## 13.3 XVA Hedging Strategies

### 13.3.1 CVA hedging

**Primary hedge**: CDS on the counterparty. Buy protection for the CVA exposure amount. Effective for investment-grade names with liquid CDS.

**For illiquid/unrated names**: index CDS (CDX, iTraxx) as a proxy, or bond shorting (short the counterparty's bonds) — less precise but available.

**For wrong-way names**: CDS hedge is harder because the CDS spread widens exactly when exposure is highest — the hedge is *most* effective precisely when needed, but the hedge cost also rises. Wrong-way names may require larger hedge ratios or structural fixes.

### 13.3.2 DVA hedging

DVA is hedged by *selling* own CDS protection (or equivalently, the bank profits when its credit worsens — to hedge, it wants to lose when credit worsens → buy own CDS protection). In practice, most banks do **not** hedge DVA because:

- Buying own CDS protection signals distress.
- DVA is often not recognized in P&L (IFRS 9 OCI treatment).
- The hedge may be more expensive than the DVA benefit.

### 13.3.3 FVA hedging

FVA is partially hedgeable:

- **Funding spread risk**: hedge with FRA/OIS on the funding spread, or by issuing/subordinating own debt.
- **Exposure risk**: the market risk of the underlying is hedged by the trading desk; FVA inherits this.

### 13.3.4 MVA hedging

MVA is managed, not hedged:

- **Collateral optimization**: minimize IM posted by choosing cheapest collateral and netting.
- **Funding**: treasury manages the funding cost of IM.
- No traded instrument hedges MVA directly.

### 13.3.5 KVA hedging

KVA is **not hedgeable** with traded instruments. It is managed by:

- Capital optimization (netting, clearing, structuring).
- Hurdle-rate pricing (charging desks a return on capital).
- Balance-sheet allocation (treasury decides which trades get capital).

### 13.3.6 Portfolio-level hedging

The XVA desk hedges at the *portfolio* level, not trade-by-trade: net CVA exposures across counterparties, use index CDS for systematic risk, and maintain a hedge book that offsets the aggregate XVA sensitivities. This is more efficient than trade-level hedging.

## 13.4 Hedge Effectiveness and Residual Risk

### 13.4.1 Sources of hedge ineffectiveness

- **Basis risk**: CDS spread ≠ counterparty's actual default risk (CDS-bond basis, CDS-CDS basis, wrong-way).
- **Liquidity risk**: CDS may be illiquid in stress; hedges can't be adjusted.
- **Jump-to-default**: CDS hedges lose on gap moves (the "jump-to-default" risk).
- **Wrong-way risk**: the hedge doesn't capture exposure-credit correlation.
- **Model risk**: the XVA model may misestimate the hedge ratio.

### 13.4.2 Hedge reserves

The XVA desk maintains a **hedge reserve** — a capital charge for expected hedge ineffectiveness — typically 10–30% of gross CVA for investment-grade books, higher for wrong-way or illiquid names.

## 13.5 Basel III Treatment of XVA

### 13.5.1 The regulatory XVA stack

Basel III recognizes:

- **CVA capital** (FRTB-CVA / SA-CVA / BA-CVA): capital against CVA volatility.
- **EAD capital** (SA-CCR / IMM): capital against replacement cost exposure.
- **Prudent valuation** (CRR Art. 105): additional valuation adjustments for model risk.

DVA is **not** recognized for regulatory capital — only CVA (the counterparty side) counts. This creates the economic-vs-regulatory asymmetry: the desk may show net XVA ≈ 0 (CVA ≈ DVA) while the capital charge is on gross CVA.

### 13.5.2 FRTB-CVA mechanics

SA-CVA computes capital from CVA sensitivities to:

- Counterparty credit spreads (by name).
- Market risk factors driving exposure.
- Volatility.

Aggregated with prescribed correlations. Recognizes CDS hedges via the sensitivity framework — the incentive to hedge CVA.

### 13.5.3 CVA hedges and capital relief

Eligible hedges (single-name CDS, certain index CDS) reduce SA-CVA capital. Indirect hedges (tranched index, nth-to-default) get partial recognition. The capital relief is a major driver of CVA hedging activity.

## 13.6 Cleared vs. Uncleared: The XVA Comparison

### 13.6.1 The trade-off

| Aspect | Uncleared (bilateral) | Cleared (CCP) |
|---|---|---|
| Counterparty | Bilateral | CCP (low risk) |
| CVA | Full bilateral CVA | Minimal (CCP CVA) |
| IM | SIMM (segregated) | CCP margin (segregated, higher) |
| MVA | SIMM-based | CCP-margin-based (often higher) |
| Capital | SA-CCR/IMM + CVA | Lower (CCP RW 2%) |
| KVA | Full | Lower |
| Legal | ISDA/CSA | CCP rules |
| Flexibility | High | Standardized |

### 13.6.2 When clearing wins

Clearing typically wins when:

- Counterparty credit is weak (high CVA).
- Capital is expensive (KVA dominates).
- The trade is standard (eligible for clearing).
- The bank wants to reduce bilateral counterparty concentration.

### 13.6.3 When uncleared wins

Uncleared wins when:

- The trade is bespoke/non-clearable.
- The counterparty is very strong (low CVA anyway).
- MVA on CCP margin is prohibitive.
- The bank values the flexibility of bespoke terms.

### 13.6.4 The systemic shift

Post-crisis clearing mandates (Dodd-Frank, EMIR) pushed standardizable products to CCPs. The result: bilateral OTC shrank, cleared volumes grew, and the XVA profile shifted from CVA-dominated to MVA-dominated — the "margin costs" era.

## 13.7 XVA in Practice: A Synthesis

### 13.7.1 The all-in XVA stack

For a typical margined, cleared or uncleared trade:

$$
\text{All-in XVA} = \mathrm{CVA} - \mathrm{DVA} + \mathrm{FVA} + \mathrm{MVA} + \mathrm{KVA},
$$

with magnitudes roughly:

- **CVA**: 10–100bp of notional for IG names, 100–500bp for HY/wrong-way.
- **DVA**: 5–50bp (often not recognized).
- **FVA**: 5–30bp (unsecured residual).
- **MVA**: 10–100bp for margined books (growing with IM rules).
- **KVA**: 20–200bp for capital-intensive trades (often the largest).

### 13.7.2 The management framework

The XVA desk manages the stack by:

1. **Computing** all components accurately (exposure engine + credit curves + balance-sheet inputs).
2. **Pricing** trades with the full all-in XVA.
3. **Hedging** the hedgeable components (CVA via CDS, FVA partially).
4. **Optimizing** the balance-sheet components (MVA via collateral, KVA via capital efficiency).
5. **Reporting** sensitivities, P&L, and limits to management.

### 13.7.3 The strategic role of XVA

XVA has become a strategic discipline: it determines which trades are profitable, how the balance sheet is allocated, and how the bank competes in the derivatives market. Banks with superior XVA management (accurate models, efficient hedging, optimal collateral/capital allocation) have a structural advantage.

## 13.8 Summary

- **XVA sensitivities** (AAD-computed) drive hedge ratios; the XVA Greeks must be managed like market Greeks.
- **Hedging**: CVA via CDS (with basis/wrong-way risk), DVA rarely hedged, FVA partially, MVA/KVA managed not hedged.
- **Basel III**: CVA capital (FRTB-CVA) + EAD capital (SA-CCR/IMM) + prudent valuation; DVA not recognized → economic-regulatory gap.
- **Cleared vs. uncleared**: clearing trades CVA for MVA+capital; wins for weak counterparties and capital-intensive trades.
- XVA is now a core strategic discipline determining trade profitability and balance-sheet allocation.
