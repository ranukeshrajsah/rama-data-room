---
title: "07. SIMM and IMDA: The ISDA Standard Initial Margin Model"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/09_COUNTERPARTY_RISK_XVA/07_simm_isda_margining.md
document_type: document
last_reviewed: 2026-11-30
---
# 07. SIMM and IMDA: The ISDA Standard Initial Margin Model

## 7.1 Introduction

The uncleared margin rules (BCBS/IOSCO 2013, phased in 2016–2022) require covered entities to exchange initial margin on non-centrally cleared derivatives. The industry-standard model for computing that IM is the **ISDA Standard Initial Margin Model (SIMM)**, developed by ISDA and maintained by ISDA/IBA. SIMM replaced the earlier grid-based methodology and is now the dominant IM engine for bilateral OTC derivatives. This chapter develops SIMM's structure, its risk-factor sensitivities, the calibration, and its practical implementation alongside the regulatory alternative (the schedule/grid method).

**Canonical references.** ISDA SIMM documentation and methodology (versions 1.x–2.x); Gregory on margining; BCBS/IOSCO *Margin requirements for non-centrally cleared derivatives* (2013, 2020); Gregory & Lickert on SIMM; OpenGamma/Acadia SIMM documentation.

## 7.2 Why SIMM Exists

Before UMR, bilateral IM was negotiated bilaterally or computed by internal models. UMR mandated a *standardized* approach: either the **schedule method** (a grid of IM percentages by asset class and maturity) or an **internal/standard model** approved by regulators. SIMM emerged as the industry standard model — it is not mandated by name but is the de facto standard because it is:

- **Transparent**: published methodology, inputs, and calibration.
- **Conservative**: calibrated to cover 99% of MPOR exposure over 10 days.
- **Comparable**: two parties using SIMM agree on the IM amount (modulo inputs).
- **Efficient**: sensitivities-based, fast to compute.







## 7.3 SIMM Structure

SIMM computes IM as a function of **sensitivities** of the portfolio to risk factors, aggregated across risk classes with prescribed correlations.

### 7.3.1 Risk classes

SIMM covers four risk classes:

1. **Interest rate (IR)**: swaps, FRAs, basis swaps, IR options. Sensitivities to risk-free rates at standard tenors (0.25Y to 30Y) in each currency.
2. **Credit (non-securitized)**: CDS, credit-linked notes, bond options. Sensitivities to credit spreads by issuer/sector and tenor.
3. **Credit (securitized)**: ABS, MBS, CDO tranches. Sensitivities to tranche spreads.
4. **Equity**: single-name and index equity, dividend, repo. Sensitivities by name/index and tenor.
5. **Commodity**: energy, metals, agriculture. Sensitivities by commodity and tenor.
6. **FX**: FX forwards, NDFs, options. Sensitivities to FX rates.

(Version 2.x expanded the risk classes and refined correlations.)

### 7.3.2 The SIMM formula

For each risk class $k$, SIMM computes a **risk-class IM** $K_k$ by aggregating sensitivities with intra-class correlations, then combines risk classes with prescribed cross-class correlations:

$$
\mathrm{IM} = \sqrt{\sum_k K_k^2 + \sum_{k \ne l} \gamma_{kl} K_k K_l},
$$

where $\gamma_{kl}$ are the cross-risk-class correlations (e.g., IR-equity correlation ~0.3, IR-credit ~0.5). Within a risk class,

$$
K_k = \sqrt{\sum_i S_i^2 + \sum_{i \ne j} \rho_{ij} S_i S_j}
$$

where $S_i$ are the *weighted* sensitivities (delta, vega, curvature) and $\rho_{ij}$ the prescribed intra-class correlations.

### 7.3.3 Sensitivities

SIMM uses three types of sensitivity per risk factor:

- **Delta**: first-order sensitivity to the risk factor (e.g., DV01 for rates, CS01 for credit).
- **Vega**: sensitivity to implied volatility.
- **Curvature**: second-order (gamma) sensitivity for options — captures the nonlinear exposure.

Each sensitivity is multiplied by a **risk weight** (the SIMM calibration for that risk factor) and an **FX factor** to convert to USD.

## 7.4 Calibration

### 7.4.1 The 99% / 10-day target

SIMM is calibrated so that IM covers approximately the **99th percentile of exposure over a 10-business-day MPOR** at a confidence level consistent with the regulatory requirement. The risk weights are set from historical volatility and liquidity data, stressed where appropriate.

### 7.4.2 The product-class hierarchy

SIMM distinguishes **product classes** within each risk class — e.g., IR swaps vs. IR options vs. IR basis swaps — with different correlations and risk weights. Options get additional curvature capital. Exotic products may fall into a "product class 16" catch-all with conservative parameters.

### 7.4.3 Version management

SIMM is versioned (1.x → 2.x). New versions change correlations, risk weights, and risk-class definitions. Both parties must use the *same* version for IM to match — mismatches create disputes. ISDA publishes annual updates; firms must upgrade on a defined schedule.

## 7.5 SIMM in Practice

### 7.5.1 Data requirements

SIMM requires a full trade-level decomposition into sensitivities:

- **Delta**: per risk factor per trade (e.g., PV01 to each rate tenor).
- **Vega**: per option per underlying.
- **Curvature**: for options, the gamma exposure.

This requires a sensitivity engine — typically the same engine used for market risk (FRTB) and CVA. Trade data quality is critical: missing or misclassified sensitivities produce wrong IM.

### 7.5.2 IM exchange mechanics

Under UMR, covered entities must:

- Compute IM daily (or per the agreed frequency).
- Exchange IM in eligible collateral (cash or high-quality liquid assets).
- Segregate IM (no rehypothecation).
- Meet thresholds ($50$mm initial threshold for most entities, phased).

The IM amount from SIMM is the *required* IM; actual posted IM may differ due to thresholds, minimum transfer amounts, and rounding.

### 7.5.3 Disputes and reconciliation

Two parties computing SIMM independently may get slightly different IM due to:

- Different trade data or sensitivity engines.
- Different SIMM versions.
- Different FX rates or calibration dates.

Disputes are resolved by comparing sensitivities trade-by-trade; persistent differences trigger escalation. The ISDA SIMM governance provides a dispute-resolution framework.

## 7.6 SIMM vs. Alternatives

### 7.6.1 The schedule method

The regulatory **schedule method** (BCBS/IOSCO) uses a grid of IM percentages by asset class and remaining maturity — e.g., 15% for equity, 2% for IR swaps. It is simpler but less risk-sensitive: a 1Y swap and a 30Y swap get the same IM if in the same bucket. SIMM is preferred for sophisticated portfolios.

### 7.6.2 Internal models

Large dealers may use **internal IM models** approved by regulators — typically exposure-model-based (simulate MPOR exposure, take 99%). Internal models can be more accurate but require regulatory approval and are operationally heavy. Most firms use SIMM for bilateral and internal models for cleared/CCP margining.

### 7.6.3 CCP margin models

CCPs use their own margin models (e.g., CME's SPAN, ICE's IRM) — similar in spirit to SIMM but calibrated to the CCP's risk appetite and product set. Cleared IM is typically higher than bilateral SIMM IM because CCPs are more conservative and cover default-fund mutualization.

## 7.7 MVA Implications

SIMM IM is segregated → MVA applies. The MVA for a portfolio is approximately

$$
\mathrm{MVA} \approx s_F \times \mathbb{E}\left[\int \mathrm{IM}(t)\,dt\right],
$$

where $\mathrm{IM}(t)$ is the SIMM IM profile and $s_F$ the bank's funding spread. For a large uncleared book, MVA can be the dominant XVA — the "margin costs kill the trade" phenomenon. Collateral optimization (posting IM in the cheapest eligible asset, netting across netting sets where possible) is the primary MVA management tool.

## 7.8 Worked Example: SIMM IM for a Rates Swap

**Setup.** $100$mm 10Y payer swap, DV01 $= 80$k/bp. SIMM IR risk weight for 10Y ≈ 1.6% (of notional per unit sensitivity). Delta sensitivity ≈ $80$k/bp.

**SIMM delta capital** (simplified): the sensitivity is converted to a risk-factor exposure: $80{,}000 \times 1{,}000\text{bp} = 80$mm of rate exposure × risk weight 1.6% ≈ $1.28$mm. With correlations across tenors, the total IR IM ≈ $1.5$–$2$mm — consistent with the ~$2$–$4$mm quoted earlier.

**MVA:** if IM averages $2$mm over 5Y and funding spread is 150bp, MVA ≈ $2{,}000{,}000 \times 0.015 \times 5 \approx 150$k — the funding cost of posting segregated IM. This is added to the trade's XVA cost.

## 7.9 Summary

- **SIMM** is the ISDA standard model for uncleared IM — sensitivities-based, 99%/10-day calibrated.
- IM = aggregation of delta/vega/curvature sensitivities across risk classes with prescribed correlations.
- SIMM is versioned; both parties must use the same version.
- Alternatives: schedule method (simpler, less risk-sensitive), internal models (accurate, heavy), CCP models (more conservative).
- SIMM IM is segregated → **MVA** is the funding cost, often the dominant XVA for margined books.
