---
title: "12. Margin Value Adjustment (MVA) and Capital Value Adjustment (KVA)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/12_margin_and_capital_value_adjustment.md
document_type: document
last_reviewed: 2026-11-30
worked_example: "$1$bn uncleared book, average SIMM IM $30$mm, funding spread 150bp, average life 5Y:"
---
# 12. Margin Value Adjustment (MVA) and Capital Value Adjustment (KVA)

## 12.1 Introduction

MVA and KVA are the two balance-sheet-driven components of the funding value adjustment: MVA is the cost of funding segregated initial margin; KVA is the cost of funding regulatory capital. Together they often dominate the XVA stack for margined, capital-intensive derivatives books — the "margin and capital kill the trade" phenomenon that reshaped the OTC derivatives market post-2008. This chapter develops both adjustments precisely, their drivers, and their management.

**Canonical references.. Gregory, *The xVA Challenge* (2015); Gregory on MVA/KVA; Piterbarg on funding; BCBS/IOSCO margin rules; Basel III capital framework; OpenGamma on collateral and capital optimization.

## 12.2 Margin Value Adjustment (MVA)

### 12.2.1 Definition

MVA is the funding cost of posting **initial margin** that is segregated and therefore cannot be rehypothecated. When the bank posts IM to a counterparty (or CCP), the cash sits in a segregated account earning only the risk-free (or specified) rate, while the bank must fund it at its own unsecured funding cost. The spread between the two is the MVA drag.

Formally, for IM balance $I(t)$ posted over $[t,T]$:

$$
\mathrm{MVA} = \mathbb{E}\left[\int_t^T D(t,u)\, s_F(u)\, I(u)\, du\right],
$$

where $s_F$ is the bank's unsecured funding spread over the rate earned on segregated collateral (typically OIS). MVA is **always positive** — a pure cost — and there is no offsetting benefit because segregated IM cannot be rehypothecated.

### 12.2.2 Why IM is segregated

Post-crisis rules (BCBS/IOSCO 2013 for uncleared, CCP rules for cleared) require IM to be held in a bankruptcy-remote manner — segregated at a custodian or in a segregated account — precisely so that it is available to the poster if the receiver defaults. This segregation is what makes IM safe but also what makes it expensive: the poster loses the funding benefit of rehypothecation.

### 12.2.3 The MVA magnitude

MVA scales with:

- **IM level**: driven by SIMM (bilateral) or CCP margin models.
- **Funding spread** $s_F$: the bank's unsecured funding cost.
- **Trade life**: longer-dated trades accumulate more MVA.
- **Netting**: IM is computed per netting set; more netting sets → more IM → more MVA (a key argument for cross-product netting).

**Worked example:** $1$bn uncleared book, average SIMM IM $30$mm, funding spread 150bp, average life 5Y:

$$
\mathrm{MVA} \approx 0.015 \times 30{,}000{,}000 \times 5 \approx 2.25\text{mm}.
$$

For a cleared book with CCP IM $50$mm (CCPs are more conservative) and 150bp spread → MVA ≈ $3.75$mm — clearing can *increase* MVA even as it eliminates bilateral CVA.

### 12.2.4 MVA management

- **Collateral optimization**: post IM in the cheapest eligible asset (cash vs. bonds), net across netting sets where possible.
- **Initial margin netting**: some jurisdictions allow netting of IM across netting sets under the same agreement.
- **Clearing vs. bilateral**: compare MVA + CVA + capital for cleared vs. uncleared — sometimes bilateral is cheaper despite higher CVA.
- **Funding the IM**: treasury manages the funding; the XVA desk quantifies the cost.

## 12.3 Capital Value Adjustment (KVA)

### 12.3.1 Definition

KVA is the cost of funding the **regulatory capital** consumed by the trade over its life. Every derivative consumes capital — for CCR exposure (EAD), for CVA risk, for market risk, for operational risk. The capital must be funded by equity (or expensive subordinated debt), which has a higher cost than the risk-free rate. KVA is the PV of this capital funding cost:

$$
\mathrm{KVA} = \mathbb{E}\left[\int_t^T D(t,u)\, s_K(u)\, K(u)\, du\right],
$$

where $K(u)$ is the required capital and $s_K$ is the bank's **cost of equity minus the risk-free rate** (the equity risk premium, typically 8–12%).

### 12.3.2 What capital does KVA include?

KVA can include capital for:

- **CCR EAD** (SA-CCR or IMM capital).
- **CVA capital** (SA-CVA or BA-CVA).
- **Market risk capital** (FRTB) for the trade's market risk.
- **Operational risk capital** (allocated).
- **Leverage ratio** impact (if binding).

The choice of which capital to include is a modeling decision — conservative approaches include all; some desks include only the incremental CCR+CVA capital.

### 12.3.3 KVA vs. FVA — the double-counting debate

A key subtlety: does FVA already include the cost of capital? The resolution (Gregory):

- **FVA** uses the bank's **debt funding spread** $s_F$ on the *unsecured exposure* — a debt cost.
- **KVA** uses the bank's **equity cost** $s_K$ on the *capital* — an equity cost.

These are different balance-sheet resources: the unsecured exposure is funded by debt; the capital is funded by equity. Including both is correct *if* the funding spread $s_F$ reflects only debt costs and $s_K$ only equity costs. Including KVA *and* a funding spread that already embeds capital costs would double-count.

### 12.3.4 KVA magnitude

KVA can be the largest XVA for capital-intensive trades. Example: a trade consuming $10$mm of capital at 10% equity cost over 5Y:

$$
\mathrm{KVA} \approx 0.10 \times 10{,}000{,}000 \times 5 \approx 5\text{mm}.
$$

For a $100$mm notional trade, that's 500bp — often exceeding CVA. This is why capital-intensive trades (e.g., long-dated, wrong-way, or capital-inefficient products) are uneconomic even with zero CVA.

### 12.3.5 KVA is not hedgeable

Unlike CVA (hedgeable with CDS) or FVA (partially hedgeable), KVA cannot be hedged with traded instruments — it is a balance-sheet cost. KVA is managed by:

- **Capital optimization**: netting, clearing, collateral, trade structuring to reduce capital.
- **Return on capital**: charging desks a hurdle rate that covers KVA.
- **Balance-sheet management**: treasury allocates capital to the most capital-efficient uses.

## 12.4 The Combined MVA+KVA Burden

### 12.4.1 The "margin and capital" problem

Post-crisis, the combination of MVA (margin funding) and KVA (capital funding) has made many OTC derivatives uneconomic. A trade that was profitable pre-2008 at risk-free + CVA may now be unprofitable at risk-free + CVA + FVA + MVA + KVA. This drove:

- **Compression**: netting down offsetting trades to reduce IM and capital.
- **Clearing**: moving to CCPs (which have their own MVA/KVA but different capital treatment).
- **Product substitution**: futures and cleared swaps replacing bilateral OTC.
- **Balance-sheet optimization**: internal netting, cross-product netting, capital relief trades.

### 12.4.2 Worked example: cleared vs. uncleared

**Setup.** $100$mm 10Y swap. 

**Uncleared:** SIMM IM $3$mm segregated → MVA ≈ $3{,}000{,}000 \times 0.015 \times 5 = 225$k. CCR capital (SA-CCR) ≈ $5$mm → KVA ≈ $5{,}000{,}000 \times 0.10 \times 5 = 2.5$mm. CVA ≈ $1$mm. Total XVA ≈ $3.7$mm.

**Cleared:** CCP IM $5$mm → MVA ≈ $5{,}000{,}000 \times 0.015 \times 5 = 375$k. CCR capital lower (CCP RW 2% vs. 50%) → KVA ≈ $0.5$mm. CVA ≈ $0$ (CCP replaces counterparty). Default fund contribution → small CVA-like charge. Total XVA ≈ $0.9$mm.

Clearing wins on total XVA despite higher MVA — the capital and CVA savings dominate. This is why clearing mandates expanded.

## 12.5 Management and Optimization

### 12.5.1 The optimization problem

The bank must choose, per netting set, the combination of:

- **Cleared vs. uncleared** (where choice exists).
- **Collateral type** (cash vs. bonds, currency).
- **Netting structure** (how trades are grouped).
- **Hedge instruments** (which affect capital and MVA).

...to minimize total XVA subject to constraints (liquidity, concentration, operational). This is a large-scale optimization solved by treasury and the XVA desk jointly.

### 12.5.2 Key metrics

- **MVA per unit IM**: funding spread × IM.
- **KVA per unit capital**: equity cost × capital.
- **Total XVA per trade**: the all-in charge.
- **Capital efficiency**: P&L per unit of capital consumed.

## 12.6 Summary

- **MVA** = funding cost of segregated IM: $s_F \times \int I(t)\,dt$; always positive, no rehypothecation offset.
- **KVA** = funding cost of regulatory capital: $s_K \times \int K(t)\,dt$; uses equity cost, not hedgeable.
- MVA+KVA often dominate the XVA stack for margined, capital-intensive books.
- FVA = MVA + KVA + unsecured residual — the decomposition separates the three funding costs.
- Management: collateral optimization, clearing decisions, capital-efficient structuring, hurdle-rate pricing.
