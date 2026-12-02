---
title: "28 — Operational Risk Capital Under FRTB-CVA and SA-CCR"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/10_RISK_MANAGEMENT/28_CCR_SA_CCR_CVA_Capital.md
document_type: document
last_reviewed: 2026-11-30
---
# 28 — Operational Risk Capital Under FRTB-CVA and SA-CCR

## 28.1 The Counterparty Credit Risk Capital Framework

Counterparty credit risk (CCR) capital covers the risk that a
counterparty defaults on derivative obligations. Post-crisis reforms
replaced the old Current Exposure Method (CEM) with two frameworks:
the Standardized Approach for Counterparty Credit Risk (SA-CCR) and
the Internal Models Method (IMM).

### 28.1.1 SA-CCR

SA-CCR computes exposure at default (EAD) as

$$\text{EAD} = \alpha \times (\text{RC} + \text{PFE}),$$

where RC is the replacement cost (current exposure) and PFE is the
potential future exposure (add-on for future trades). The multiplier
$\alpha = 1.4$ reflects wrong-way risk and basis risk.

### 28.1.2 PFE calculation

PFE is computed from the supervisory factor (SF) for each asset class,
the maturity factor (MF), and the adjusted notional. The add-on is

$$\text{AddOn}^{(a)} = \text{SF}^{(a)} \times \text{EffectiveNotional}^{(a)},$$

where EffectiveNotional is the product of notional, supervisory
duration, and supervisory delta.

### 28.1.3 IMM

Banks with approved internal models can use IMM to compute EAD from
simulated exposure profiles. IMM is more accurate but requires
extensive model validation and regulatory approval.

## 28.2 CVA Capital Charge

The Credit Valuation Adjustment (CVA) capital charge covers the risk
of losses from counterparty credit spread widening, separate from
default risk. Under FRTB-CVA, banks compute CVA capital using either
the standardized approach (BA-CVA) or the basic approach (SA-CVA).

### 28.2.1 BA-CVA

BA-CVA is a simplified approach for banks with limited derivatives
business. It computes CVA capital as a function of: (i) counterparty
spread risk, (ii) wrong-way risk, and (iii) CVA hedges.

### 28.2.2 SA-CVA

SA-CVA is the full approach for banks with significant derivatives
business. It computes CVA capital using: (i) sensitivities to credit
spreads, (ii) CVA hedges, and (iii) wrong-way risk adjustments.

## 28.3 Margin and Collateral

### 28.3.1 Initial margin (IM)

Initial margin is collateral posted at trade inception to cover
potential future exposure. Under uncleared margin rules (UMR), banks
must post IM for OTC derivatives above a threshold.

### 28.3.2 Variation margin (VM)

Variation margin is collateral posted daily to cover current exposure.
VM is typically cash or securities and is exchanged daily.

### 28.3.3 Margin period of risk

The margin period of risk (MPOR) is the time between the last margin
call and the close-out of the position. Longer MPOR → higher PFE →
higher capital.

## 28.4 References

- Basel Committee, "The standardised approach for measuring counterparty
  credit risk exposures", 2014.
- Basel Committee, "Minimum capital requirements for market risk"
  (FRTB), 2016.
- Gregory, *The xVA Challenge*, Wiley, 2015.
