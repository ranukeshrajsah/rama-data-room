---
title: "01. Counterparty Credit Risk: Exposure, Netting, and the CCR Framework"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/01_counterparty_credit_risk_and_exposure_basics.md
document_type: document
last_reviewed: 2026-11-30
---
# 01. Counterparty Credit Risk: Exposure, Netting, and the CCR Framework

## 1.1 Introduction

Counterparty credit risk (CCR) is the risk that a derivatives counterparty defaults before the contract matures, leaving the surviving party with an uncollateralized claim on the replacement cost of the trade. Unlike bond or loan credit risk, CCR exposure is stochastic, can be positive or negative, and is mitigated by netting and collateral. This chapter establishes the CCR framework: the definition of exposure (current, potential future, expected), the role of ISDA netting and close-out, collateral mechanics at a high level (detailed in Chapter 09.05), and the regulatory context. Chapters 09.02–09.07 develop exposure modeling, XVA pricing, collateral optimization, margining rules, and wrong-way risk.

**Canonical references.** Gregory, *The xVA Challenge* (2015); Gregory, *Counterparty Credit Risk* (2nd ed.); Pykhtin (2010) on CCR modeling; BCBS *The application of Basel II to trading activities and the treatment of double default effects*; ISDA documentation.

## 1.2 The Nature of CCR Exposure

### 1.2.1 Replacement cost

At any time $t$, the value of a derivatives portfolio with counterparty $C$ is $V(t)$ (positive = asset to us, negative = liability). If $C$ defaults at $t$, we lose the positive part $\max(V(t),0)$ — the **replacement cost**, the cost of entering an equivalent trade with a new counterparty. If $V(t)<0$, we still owe the full amount (subject to netting and our own default risk — DVA, Chapter 09.03). CCR exposure is therefore asymmetric: we lose when $V>0$ and $C$ defaults; we don't gain when $V<0$ and $C$ defaults (we still pay).

### 1.2.2 Exposure vs. credit risk on loans

| Feature | Loan/bond credit risk | CCR |
|---|---|---|
| Exposure | Fixed notional (amortizing) | Stochastic, can be ± |
| Direction | Always positive | Symmetric around zero |
| Netting | Per-instrument | Portfolio-level via ISDA |
| Collateral | Rare | Standard (CSA) |
| Default payoff | LGD × notional | LGD × max(V,0) |
| Horizon | Contract maturity | Continuous MTM |

### 1.2.3 The exposure distribution

At future time $t$, exposure $E(t) = \max(V(t), 0)$ is a random variable driven by market factors (rates, FX, equity, commodity). Its distribution — characterized by EE (mean), PE (percentiles), and the full profile — is the input to CVA, capital, and limit systems. Chapter 09.02 develops the Monte Carlo machinery.






## 1.3 Netting and Close-Out

### 1.3.1 Master netting agreements

The ISDA Master Agreement governs OTC derivatives: all transactions under one ISDA are a single contract for default purposes. Upon default, **close-out netting** computes a single net amount owed: all positive and negative MTMs are summed, and only the net is payable. This reduces exposure dramatically — a portfolio of 100 swaps with one counterparty has exposure of the net value, not the sum of positive values.

**Worked example**: 50 trades, 30 with positive MTM totaling $+\$50$mm, 20 negative totaling $-\$30$mm. Without netting, exposure $= \$50$mm; with netting, exposure $= \$20$mm — a 60% reduction.

### 1.3.2 Netting sets

A **netting set** is the group of trades covered by one ISDA + CSA. Exposure is computed per netting set, then aggregated across netting sets (no netting across different ISDAs or asset classes unless a cross-product netting agreement exists). Margining typically operates at netting-set level.

### 1.3.3 Legal enforceability

Netting enforceability depends on jurisdiction: close-out netting is enforceable in most developed markets post-1990s legislation (US netting certification, EU Settlement Finality Directive, UK Insolvency Rules). Emerging-market netting risk remains — exposure systems haircut for jurisdictions with questionable enforceability.

## 1.4 Collateral: Variation and Initial Margin

### 1.4.1 Variation margin (VM)

VM is the daily exchange of collateral covering current MTM: if $V(t)>0$ (they owe us), they post collateral equal to $V(t)$; if $V(t)<0$, we post. VM reduces current exposure to approximately zero but leaves **gap risk**: between margin calls, market moves create exposure (the "margin period of risk," typically 10 business days for OTC, longer for illiquid collateral). VM also creates funding implications (we earn/pay interest on posted collateral) — Chapter 09.05 develops collateral economics.

### 1.4.2 Initial margin (IM)

IM is collateral posted at inception to cover potential future exposure over the margin period of risk plus a buffer — it is *not* tied to current MTM. IM is calculated by models (SA-CCR for standardized, SIMM for non-cleared, CCP margin models for cleared) and is designed to cover the 99th percentile of exposure over ~10 days. IM is **segregated** (cannot be rehypothecated) under post-crisis rules for non-cleared derivatives — Chapter 09.05–09.06 develop the full margining framework.

### 1.4.3 Collateral types

Cash (dominant), government bonds (liquid, low haircut), investment-grade corporates, equities (higher haircut). Haircuts reflect liquidation risk: cash 0%, govt bonds 0.5–4%, corporates 4–8%, equities 8–15%. Collateral currency and CSA terms affect discounting (Chapter 07.02 multi-curve).

## 1.5 The CCR Loss Formula

Combining exposure and default, the CCR loss to us at counterparty default time $\tau_C$ is

$$L = \mathbf{1}_{\tau_C \le T}\times LGD_C\times\left[E(\tau_C) - C(\tau_C)\right]^+,$$

where $E(\tau_C) = \max(V(\tau_C),0)$ is exposure, $C(\tau_C)$ is collateral held (VM + IM + excess), and $LGD_C$ the counterparty's loss-given-default. The expected loss is CVA (Chapter 09.03); the unexpected loss drives capital (SA-CCR/IMM, Chapter 09.06).

### 1.5.1 CVA as expected CCR loss

$$CVA = LGD_C\int_0^T \mathbb{E}\bigl[D(t)\times EE(t)\times dPD_C(t)\bigr] \approx LGD_C\sum_i EE(t_i)\times PD_C(t_i,t_{i+1})\times D(t_i),$$

the discounted expected exposure weighted by marginal default probability — the CVA formula developed fully in Chapter 09.03. Note EE here is **net of collateral** (collateral reduces exposure); for VM-covered trades, EE reflects the gap-risk exposure over the margin period, not the full MTM.

## 1.6 Regulatory Context

### 1.6.1 Basel CCR framework

CCR capital is calculated via three approaches (Chapter 09.06 details):

- **SA-CCR** (Standardized Approach for CCR): supervisory factor × adjusted notional, with maturity factor for margined/unmargined trades.
- **IMM** (Internal Models Method): banks' own EE models + capital formula (EAD = alpha × effective EPE).
- **CCE** (Current Exposure Method, legacy): replacement cost + PFE add-on.

All approaches feed RWA for counterparty risk; CVA capital is separate (Chapter 08.09). The leverage ratio also captures derivatives exposure.

### 1.6.2 Clearing mandate

Post-crisis rules (Dodd-Frank, EMIR) require standardized OTC derivatives to clear through CCPs. Cleared trades have different CCR: the CCP becomes the counterparty (lower PD but not zero — CCPs can fail, e.g., margin spirals), IM is posted to the CCP (segregated), and there's no CVA on the cleared portion (the CCP's own credit risk is handled via default fund/skin-in-the-game). Client clearing adds a layer: the clearing member is the CCP counterparty, the client faces the member.

## 1.7 Worked Examples

**Example 1 (netting benefit).** Portfolio with 3 counterparties, 10 trades each. Netting reduces gross exposure by 50–70% typically. Counterparty A: gross positive MTM $100mm across 10 trades, net $30mm → exposure $30mm. CVA on net vs. gross differs by factor ~3.

**Example 2 (VM gap risk).** 10Y IRS, daily VM. Worst-case 10-day rate move ±150bp → MTM change ~$1.5mm per $100mm notional... For $500mm notional, gap exposure ~$7.5mm over margin period. EE for CVA uses this gap-risk exposure, not current MTM.

**Example 3 (CVA magnitude).** $1bn derivatives book, average EE $20mm, counterparty PD 50bp/yr, LGD 60%, 5Y horizon: CVA ≈ $0.6\times20{,}000{,}000\times0.005\times5 = \$300{,}000$ (rough; proper integration in Ch. 09.03).

## 1.8 Summary

CCR is the risk of losing the replacement cost of a derivatives portfolio when the counterparty defaults. Exposure is stochastic and symmetric; netting and collateral (VM daily, IM for gap risk) mitigate it. The loss formula $LGD\times[E-C]^+$ underlies CVA (expected loss, Chapter 09.03), capital (SA-CCR/IMM, Chapter 09.06), and limit systems. Regulatory frameworks (Basel CCR, clearing mandates) shape the economics. Chapters 09.02–09.07 develop exposure modeling, the full XVA suite, collateral optimization, margining rules, and wrong-way risk.
