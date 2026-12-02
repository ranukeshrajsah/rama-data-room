---
title: "16. XVA in Practice: Worked Examples, Desk Case Studies, and Common Pitfalls"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/16_xva_practice_worked_examples.md
document_type: document
last_reviewed: 2026-11-30
---
# 16. XVA in Practice: Worked Examples, Desk Case Studies, and Common Pitfalls

## 16.1 Introduction

This chapter consolidates the XVA framework into practical, worked examples — the kind of calculations and decisions an XVA desk faces daily. It covers end-to-end XVA pricing for representative trades, the desk's response to market events, common pitfalls in XVA implementation, and the judgment calls that separate good XVA management from bad. It synthesizes Chapters 09.02–09.15 into operational practice.

**Canonical references.. Gregory, *The xVA Challenge*; *Counterparty Credit Risk*; Piterbarg on funding; industry XVA desk practice; ISDA documentation; "The xVA Desk" operational literature.

## 16.1 End-to-End XVA Pricing: A Rates Swap

### 16.1.1 The trade

A corporate client wants a 10Y pay-fixed swap, $250mm notional, fixed rate 4.0%. The bank's trading desk prices the risk-free swap at par (4.0% is the current par rate). Now the XVA desk must compute the all-in charge.

### 16.1.2 Exposure profile

The desk runs the exposure engine: 50,000 paths, Hull–White rates, quarterly grid to 10Y. For a payer swap, the bank receives fixed 4.0% and pays floating — exposure is positive when rates fall (floating leg worth less... wait: payer pays fixed, receives floating; if rates fall, floating receipts fall → swap loses value → negative exposure; if rates rise, floating receipts rise → positive exposure). The EE profile (positive exposure to client):

| Year | EE ($mm) |
|---|---|
| 1 | 2.1 |
| 3 | 5.8 |
| 5 | 8.2 |
| 7 | 9.1 |
| 10 | 7.4 |

(EEs peak mid-life then decline as maturity approaches.)

### 16.1.3 Credit inputs

- **Client CDS**: 5Y CDS 180bp, recovery 40% → LGD 60%, hazard λ ≈ 0.018/0.6 = 0.03.
- **Bank's own CDS**: 5Y CDS 60bp → λ_own ≈ 0.01.
- **CSA**: daily VM, threshold 0, SIMM IM ~$6mm.
- **Funding spread**: 140bp over OIS.
- **Capital**: SA-CCR EAD ~$18mm, RW 50% → capital ~$0.72mm... plus CVA capital.

### 16.1.4 The XVA calculation

**CVA** (uncollateralized EE is reduced by VM to MPOR exposure; use margined EE ~$1.5mm average):

$$
\mathrm{CVA} \approx 0.6 \times 0.03 \times \sum_i D(t_i)\, \mathrm{EE}^{\text{MPOR}}(t_i)\, \Delta t_i \approx 0.6 \times 0.03 \times 1.5 \times 8 \approx 0.216\text{mm} = 216\text{k}.
$$

Wait — this uses MPOR EE which is much smaller than the full EE. The margined CVA is ~$216k on $250mm notional ≈ 9bp — reasonable for a margined IG client.

**DVA**: own hazard 0.01, expected negative exposure similar → DVA ≈ 0.6 × 0.01 × 1.5 × 8 ≈ $72k. Most banks don't recognize DVA in P&L — the desk reports it but charges on net CVA.

**FVA**: unsecured residual exposure ~$5mm average × funding spread 140bp × ~7Y ≈ $490k... but with VM, the unsecured component is mostly the IM funding — MVA instead:

**MVA**: IM ~$6mm × 140bp × 7Y ≈ $588k.

**KVA**: capital ~$1mm × 10% equity cost × 7Y ≈ $700k.

**Total XVA charge** ≈ 216 − 72 + 490 + 588 + 700 ≈ $1.9mm on $250mm ≈ 76bp of notional — charged upfront or amortized. The trading desk must earn this spread over the swap's life or charge upfront.

### 16.1.5 The decision

If the client will only pay 4.0% (par), the trade loses $1.9mm in XVA — unprofitable unless the desk can charge a spread (e.g., 4.05% fixed) or the client accepts upfront payment. The XVA desk's job is to make this cost visible so the trade is priced correctly.

## 16.2 XVA Under Stress: A Market Event

### 16.2.1 The scenario

Rates fall 200bp rapidly; client CDS spreads widen 100bp; funding spreads widen 50bp.

### 16.2.2 XVA impacts

- **CVA**: EE changes (payer swap exposure rises when rates fall — wait, payer pays fixed, receives floating: rates fall → floating receipts fall → swap value falls → negative exposure → CVA *decreases* but DVA increases). For a receiver swap, the opposite. The point: XVA moves with market — the desk must revalue daily.
- **Spread widening**: counterparty CDS 180→280bp → CVA roughly doubles → +$216k.
- **Funding widening**: MVA/FVA increase ~35% → +$300k.
- **Total XVA impact**: ~$500k–$1mm in a day — a significant P&L hit.

### 16.2.3 The desk response

- Revalue all XVAs with new market data.
- Increase CDS hedges where CVA rose.
- Report the XVA P&L to management.
- Check limits — some counterparties may breach XVA limits.

## 16.3 Common XVA Pitfalls

### 16.3.1 Discounting inconsistencies

Using OIS for some trades and LIBOR for others, or mixing CSA rates — creates arbitrage and wrong XVAs. The discount curve must match the collateral agreement.

### 16.3.2 Netting set errors

Assigning trades to the wrong netting set — overstates or understates exposure. A trade under the wrong ISDA gets wrong netting benefits.

### 16.3.3 Collateral modeling errors

Ignoring rehypothecation, wrong haircuts, wrong collateral currencies — misstates FVA/MVA. A 2% haircut error on $100mm collateral = $2mm exposure error.

### 16.3.4 Wrong-way blindness

Ignoring WWR on commodity/sovereign trades — CVA understated by 2–5×. The most dangerous pitfall — hidden tail risk.

### 16.3.5 Double-counting

- **FVA + KVA**: if funding spread already includes capital costs, KVA double-counts.
- **CVA + CVA capital**: economic CVA and regulatory CVA capital are different — don't confuse them.
- **DVA + own-credit bond positions**: if the bank holds its own bonds, DVA and bond gains offset — net exposure matters.

### 16.3.6 Stale data

Using yesterday's credit curves, market data, or trade data — XVAs drift from reality. Production systems must have strict data SLAs.

## 16.4 Desk Case Study: The XVA Charge Dispute

**Scenario**: A trading desk complains that the XVA charge on a new trade is too high — they claim the client is investment grade and the charge seems excessive.

**XVA desk analysis**: The charge includes:

- CVA: $400k (client CDS 250bp — wider than the desk assumed).
- MVA: $300k (IM is high because the trade is long-dated and the netting set is small — few offsets).
- KVA: $500k (the trade consumes significant capital — long-dated, wrong-way-ish).
- Total: $1.2mm on $100mm notional = 120bp.

**Resolution**: The desk was looking only at CVA. The charge is driven by MVA+KVA — the trade is capital-intensive. Options: shorten the maturity, add offsetting trades to reduce IM, or accept the charge if the trade is strategically important.

## 16.5 The XVA Limit Framework

### 16.5.1 Limit types

- **Counterparty limits**: max CVA+exposure per counterparty.
- **XVA limits**: max total XVA charge per trade or per desk.
- **Sensitivity limits**: max XVA Greek exposures (e.g., max CVA spread sensitivity).
- **Wrong-way limits**: tighter limits for WWR names.

### 16.5.2 Limit breaches

When limits breach:

- **Warning**: desk must reduce exposure or hedge.
- **Restriction**: no new trades with the counterparty.
- **Escalation**: senior management review.
- **Mandatory hedge**: must hedge the XVA exposure.

## 16.6 The XVA Reporting Pack

A typical XVA desk daily report includes:

- **XVA by counterparty**: CVA/DVA/FVA/MVA/KVA per counterparty — top 20 and aggregate.
- **XVA P&L**: new trades, market moves, credit moves, hedge P&L.
- **Sensitivities**: XVA Greeks — spread sensitivity, vol sensitivity, funding sensitivity.
- **Hedge effectiveness**: hedge ratios, residual risk, basis P&L.
- **Limit utilization**: % of limits used per counterparty/desk.
- **Data quality**: missing trades, stale curves, reconciliation breaks.

## 16.7 Summary

- **End-to-end pricing**: exposure profile → credit curves → XVA formulas → all-in charge; the $250mm swap example showed ~$76bp total XVA.
- **Stress response**: XVA moves with markets — revalue daily, adjust hedges, monitor limits.
- **Pitfalls**: discounting inconsistencies, netting set errors, collateral modeling, WWR blindness, double-counting, stale data.
- **Allocation disputes**: charges include MVA/KVA, not just CVA — explain the full stack.
- **Limits**: counterparty, trade, sensitivity, and WWR limits govern XVA risk.
- **Reporting**: daily XVA pack — by counterparty, P&L, sensitivities, hedges, limits, data quality.
- XVA is ultimately a judgment discipline — the math provides the numbers, but managing the XVA stack requires experience, governance, and commercial awareness.
