---
title: "09. CCR Capital: SA-CCR, IMM, and the Basel III Framework"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/09_ccr_capital_sa_ccr_imm.md
document_type: document
last_reviewed: 2026-11-30
---
# 09. CCR Capital: SA-CCR, IMM, and the Basel III Framework

## 9.1 Introduction

Counterparty credit risk consumes regulatory capital through two channels: the **exposure at default (EAD)** capital charge (credit risk RWA) and the **CVA capital charge** (the volatility of CVA). Basel III reformed both: the standardized approach (SA-CCR) replaced the old Current Exposure Method for EAD, the Internal Models Method (IMM) allows bank-approved exposure models, and a dedicated CVA framework (FRTB-CVA) charges for CVA risk. This chapter develops the capital mechanics, the SA-CCR formula, the IMM requirements, and the CVA capital framework.

**Canonical references.** BCBS *The standardised approach for measuring counterparty credit risk exposures* (SA-CCR, 2014); BCBS *Minimum capital requirements for market risk* (FRTB, 2016/2019); BCBS *Targeted revisions to the credit valuation adjustment risk framework* (2020); Gregory on CCR capital; Basel III framework (bis.org).

## 9.2 The Two Capital Charges

### 9.2.1 EAD capital (credit RWA)

The bank must hold capital against the *replacement cost* exposure — the EAD. Under Basel III:

$$
\text{RWA}_{\text{CCR}} = \text{EAD} \times \text{RW} \times 12.5,
$$

where RW is the counterparty risk weight (based on credit rating, 20%–150%) and 12.5 converts RWA to capital at 8%. The EAD is computed by SA-CCR or IMM.

### 9.2.2 CVA capital

The bank must also hold capital against the *volatility* of CVA — the risk that CVA itself moves against the bank. This is the FRTB-CVA charge, computed from sensitivities of CVA to credit spreads, or via the standardized CVA approach (SA-CVA) / basic approach (BA-CVA).

### 9.2.3 Leverage ratio

Both exposures also feed the **leverage ratio** (Tier 1 capital / total exposure) — a non-risk-weighted backstop that captures CCR exposure without the RW benefit.

## 9.3 SA-CCR: The Standardized Approach

### 9.3.1 Overview

SA-CCR (BCBS 2014) replaced the Current Exposure Method (CEM) for non-IMM banks. It computes EAD as

$$
\text{EAD} = 1.4 \times (\text{RC} + \text{PFE}),
$$

where RC = replacement cost (current exposure net of collateral) and PFE = potential future exposure (a maturity-factor-scaled add-on for trade-level risk).

### 9.3.2 Replacement cost (RC)

RC is the current exposure net of collateral:

$$
\text{RC} = \max(V - C,\ 0) \quad \text{(for a netting set)}
$$

where $V$ is the net MTM and $C$ the collateral held (VM + eligible IM), with haircuts. For unmargined trades, RC = max(V,0); for margined, RC ≈ max(V − C, 0) which is small after VM.

### 9.3.3 Potential future exposure (PFE)

PFE aggregates trade-level add-ons:

$$
\text{PFE} = \text{MF} \times \text{AddOn}^{\text{aggregate}},
$$

where MF is the maturity factor ($\sqrt{\min(M,1\text{yr})/1\text{yr}}$ for margined, $\min(M,1\text{yr})$ for unmargined) and AddOn is the aggregated risk add-on.

### 9.3.4 The add-on structure

SA-CCR computes add-ons for three risk types per asset class:

1. **Delta add-on**: sensitivity to the underlying risk factor (e.g., DV01 for rates, delta for options).
2. **Vega add-on**: sensitivity to implied volatility.
3. **Curvature add-on**: for options, the nonlinear (gamma) exposure.

Add-ons are aggregated within asset classes with prescribed correlations, then across asset classes with lower correlations — similar in spirit to SIMM but with different parameters (SA-CCR is for capital, SIMM for margin).

### 9.3.5 SA-CCR example: 10Y swap

For a $100$mm 10Y payer swap unmargined:

- RC = max(V,0) ≈ $0$ (at inception, ATM).
- Delta add-on: DV01 $80$k/bp × supervisory factor 0.5% × notional... the SA-CCR supervisory factor for IR is 0.5% → add-on ≈ $80{,}000 \times 0.005 \times 10{,}000 = 4$mm (roughly).
- Maturity factor for 10Y unmargined = 1 (capped at 1Y... actually MF = min(M,1yr)/1yr for margined; for unmargined MF = min(M, 1yr) — wait, unmargined MF = min(M,1yr) which for 10Y = 1yr → MF=1). 
- PFE ≈ $4$mm.
- EAD = 1.4 × (0 + 4) = $5.6$mm.
- With 20% RW (investment grade): RWA = $1.12$mm, capital = $90$k.

## 9.4 IMM: The Internal Models Method

### 9.4.1 Requirements

IMM banks use their own exposure models (the Monte Carlo EE/PE engine of Chapter 09.04) for EAD. Requirements:

- **Model approval**: regulator must approve the exposure model (EE, PFE, MPOR).
- **Backtesting**: quarterly comparison of predicted vs. actual exposure.
- **Data quality**: trade data, market data, collateral data must be complete and accurate.
- **Stress testing**: exposure under stressed scenarios.
- **Operational requirements**: independent validation, model governance.

### 9.4.2 IMM capital formula

IMM EAD is based on **effective expected positive exposure (EEPE)**:

$$
\text{EAD} = \alpha \times \text{EEPE},
$$

where $\alpha = 1.4$ (the same scaling as SA-CCR, reflecting wrong-way and model risk) and EEPE is the non-decreasing envelope of EPE (Chapter 09.04). IMM captures netting, collateral, and margining benefits more accurately than SA-CCR.

### 9.4.3 IMM vs. SA-CCR

IMM is more capital-efficient for well-diversified, margined books (it recognizes netting and collateral benefits precisely); SA-CCR is simpler and required for non-approved banks. Most large dealers use IMM for CCR capital.

## 9.5 The CVA Capital Framework (FRTB-CVA)

### 9.5.1 Overview

Basel III introduced a dedicated CVA capital charge — capital against the *volatility* of CVA. The 2020 targeted revisions (FRTB-CVA) recalibrated it. Two approaches:

- **SA-CVA** (standardized): sensitivity-based, like FRTB market risk — for banks with material CVA risk.
- **BA-CVA** (basic): a simplified formula based on gross CVA and risk weights — for smaller banks.

### 9.5.2 SA-CVA mechanics

SA-CVA computes capital from CVA sensitivities to:

- Counterparty credit spreads (by name/sector).
- Market risk factors (rates, FX, equity) that drive exposure.
- Volatility and correlation.

It aggregates sensitivities with prescribed correlations — analogous to the market-risk framework. The result is a capital charge that scales with both the level and the volatility of CVA.

### 9.5.3 CVA hedges

CDS hedges of CVA receive capital relief: the SA-CVA recognizes hedges via the sensitivity framework. Indirect hedges (index CDS, tranched index) get partial recognition. This creates the incentive to hedge CVA with CDS — Chapter 09.13 develops the hedging strategies.

### 9.5.4 CVA capital example

For the $100$mm swap with CVA ≈ $1.1$mm (uncollateralized) and counterparty CDS 200bp: the SA-CVA capital is roughly proportional to the CVA sensitivity to the counterparty's credit spread — a 100bp widening of CDS increases CVA by ~50% → capital charge reflects this volatility. For a $1$bn net CVA book, SA-CVA capital can be $50$–$150$mm — a major cost.

## 9.6 Leverage Ratio and Other Requirements

### 9.6.1 Leverage ratio

The leverage ratio (Tier 1 / total exposure) captures CCR exposure without risk-weight benefit. Derivatives exposure for leverage purposes is computed similarly to SA-CCR but without the RW multiplier — it can be binding for banks with large derivatives books.

### 9.6.2 Large exposures

Large Exposure rules limit exposure to a single counterparty (typically 25% of Tier 1 capital for non-bank counterparties). CCR exposure counts toward this limit.

### 9.6.3 G-SIB surcharge

Global systemically important banks face an additional capital surcharge that scales with their systemic importance — including their derivatives/CCR activity.

## 9.7 Worked Example: Total CCR Capital

**Setup.** Bank has $500$mm netting set with BBB counterparty (CDS 150bp, RW 50%... actually BBB ~50-100%). Uncollateralized CVA ≈ $5$mm.

**EAD capital (SA-CCR):** EAD ≈ $30$mm (PFE-driven), RW 50% → RWA $15$mm → capital $1.2$mm.

**CVA capital (SA-CVA):** CVA $5$mm, sensitivity to credit spread ~$2.5$mm per 100bp → SA-CVA capital ~$3$mm.

**Total CCR capital** ≈ $4.2$mm on $500$mm notional ≈ 84bp — a substantial charge. With daily VM, EAD drops to MPOR-scaled ~$5$mm → EAD capital ~$0.2$mm, but CVA capital remains (CVA on margined book is smaller but nonzero). The CVA charge is the harder one to reduce — it's why CVA hedging matters.

## 9.8 Summary

- **Two capital charges**: EAD capital (credit RWA) and CVA capital (volatility of CVA), plus leverage ratio.
- **SA-CCR** = standardized EAD: 1.4 × (RC + PFE), with delta/vega/curvature add-ons.
- **IMM** = internal models for EAD: α × EEPE, requires regulatory approval and backtesting.
- **FRTB-CVA** = CVA capital via SA-CVA (sensitivities) or BA-CVA (simplified); recognizes CDS hedges.
- CCR capital is a major cost — CVA capital especially — driving the XVA hedging and collateral optimization agenda.
