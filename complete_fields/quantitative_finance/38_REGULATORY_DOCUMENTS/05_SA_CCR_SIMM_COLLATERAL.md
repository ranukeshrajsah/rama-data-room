---
title: "Regulatory Analysis — SA-CCR, ISDA SIMM, and Collateral/Margin Rules"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/38_REGULATORY_DOCUMENTS/05_SA_CCR_SIMM_COLLATERAL.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "The quantitative mechanics of the Standardised Approach for Counterparty Credit Risk (SA-CCR), ISDA Standard Initial Margin Model (SIMM), variation and initial margin rules, eligible collateral, haircuts, and the impact on XVA and funding."
---
# Regulatory Analysis — SA-CCR, ISDA SIMM, and Collateral/Margin Rules

**Status:** Deep  
**Scope:** The quantitative mechanics of the Standardised Approach for Counterparty Credit Risk (SA-CCR), ISDA Standard Initial Margin Model (SIMM), variation and initial margin rules, eligible collateral, haircuts, and the impact on XVA and funding.

---

## 1. SA-CCR — Standardised Approach for Counterparty Credit Risk

### 1.1 Motivation

SA-CCR replaced the Current Exposure Method (CEM) for OTC derivatives under Basel III. It provides a standardized, regulator-prescribed method for calculating exposure at default (EAD) for counterparty credit risk.

### 1.2 Core formula

The SA-CCR exposure at default is

$$
EAD=\alpha\times(RC+PFE),
$$

where:

- $\alpha=1.4$ is the supervisory scaling factor.
- $RC$ is the replacement cost.
- $PFE$ is the potential future exposure.

### 1.3 Replacement cost (RC)

For a margined transaction, replacement cost is

$$
RC=\max\{V-C,0\},
$$

where $V$ is the market value of the derivative and $C$ is the haircut-adjusted collateral value. For unmargined transactions, $RC=\max\{V,0\}$.

### 1.4 Potential future exposure (PFE)

PFE is calculated as

$$
PFE=Multiplier\times AddOn_{aggregate},
$$

where the multiplier adjusts for excess collateral and the aggregate add-on is the sum of asset-class add-ons.

The multiplier is

$$
Multiplier=\min\left\{1,\frac{V-C}{2(1-\alpha)RC}\right\}.
$$

### 1.5 Add-on calculation

The add-on is calculated for each asset class. For interest-rate derivatives, the add-on depends on the supervisory duration and notional:

$$
AddOn_{IR}=\sum_i \frac{SD_i}{1.4}\times EffectiveNotional_i\times SupervisoryFactor_i,
$$

where $SD_i$ is the supervisory duration and $EffectiveNotional_i$ is the adjusted notional.

For other asset classes—equity, commodity, FX, credit—similar formulas apply with different supervisory factors.

### 1.6 Netting and collateral

SA-CCR allows netting within a netting set and recognizes collateral under certain conditions. It also recognizes margin agreements and collateral haircuts.

### 1.7 Quantitative implications

SA-CCR is more conservative than internal models but simpler to implement. For quants, the key challenges are:

- Calculating effective notional for complex derivatives.
- Managing netting sets and margin agreements.
- Applying supervisory factors and durations.
- Integrating SA-CCR with XVA and CVA models.

---

## 2. ISDA SIMM — Standard Initial Margin Model

### 2.1 Motivation

ISDA SIMM is a portfolio-based model for calculating initial margin for non-centrally cleared derivatives. It was developed by ISDA in response to the BCBS-IOSCO margin rules for uncleared derivatives.

### 2.2 Core structure

SIMM calculates initial margin as a function of portfolio sensitivities. It uses a Value-at-Risk-like approach with a 99% confidence level and a 10-day holding period.

The model is calibrated to historical stress periods and uses a correlation matrix to aggregate sensitivities across risk factors.

### 2.3 Sensitivities

SIMM uses sensitivities to risk factors such as interest rates, equity prices, FX rates, commodity prices, and credit spreads. It also uses vega sensitivities for volatility risk.

### 2.4 Margin calculation

The initial margin is calculated as

$$
IM=\sqrt{\sum_i \sum_j \rho_{ij} S_i S_j},
$$

where $S_i$ are sensitivities and $\rho_{ij}$ are correlations.

### 2.5 Calibration

SIMM is calibrated to historical stress periods, including the 2008 crisis and the 2020 COVID-19 shock. It is designed to be conservative and to capture tail risk.

### 2.6 Quantitative implications

SIMM significantly increases margin requirements for uncleared derivatives. For quants, the key challenges are:

- Calculating sensitivities for complex portfolios.
- Managing correlation risk.
- Integrating SIMM with XVA and CVA models.
- Optimizing collateral usage.

---

## 3. Variation and Initial Margin Rules

### 3.1 BCBS-IOSCO margin framework

The BCBS-IOSCO margin requirements for uncleared derivatives were phased in from 2016 to 2022. They apply to covered entities based on Aggregate Average Notional Amount (AANA).

### 3.2 Variation margin (VM)

Variation margin is exchanged daily to cover mark-to-market losses. It is not segregated and can be rehypothecated.

### 3.3 Initial margin (IM)

Initial margin is segregated and cannot be rehypothecated. It is calculated using either SIMM or an internal model.

### 3.4 Eligible collateral

Eligible collateral includes cash, government bonds, and high-quality corporate bonds. Haircuts are applied based on asset class and maturity.

### 3.5 Quantitative implications

Margin rules significantly affect funding and collateral management. For quants, the key challenges are:

- Optimizing collateral usage.
- Managing haircuts and concentration risk.
- Integrating margin requirements with XVA models.
- Calculating funding costs.

---

## 4. Haircuts and collateral optimization

### 4.1 Standardized haircuts

The BCBS-IOSCO framework provides standardized haircuts for eligible collateral. Haircuts depend on asset class, maturity, and rating.

### 4.2 Internal models for haircuts

Banks can use internal models to calculate haircuts, subject to regulatory approval. Internal models can be more risk-sensitive but require validation.

### 4.3 Collateral optimization

Collateral optimization involves selecting the most efficient collateral to post. It considers haircuts, funding costs, and liquidity.

### 4.4 Quantitative implications

Collateral optimization is a key part of treasury and risk management. For quants, the key challenges are:

- Calculating optimal collateral portfolios.
- Managing haircuts and concentration risk.
- Integrating collateral optimization with XVA models.
- Optimizing funding costs.

---

## 5. Impact on XVA and funding

### 5.1 XVA components

XVA includes CVA, DVA, FVA, MVA, and KVA. Margin rules affect MVA and FVA by changing collateral requirements and funding costs.

### 5.2 MVA

Margin valuation adjustment (MVA) captures the funding cost of posting initial margin. It is calculated as the present value of funding costs over the life of the derivative.

### 5.3 FVA

Funding valuation adjustment (FVA) captures the funding cost of the derivative itself. It is more controversial and depends on the institution’s funding curve.

### 5.4 Quantitative implications

XVA models must integrate SA-CCR, SIMM, and margin rules. For quants, the key challenges are:

- Calculating XVA for complex portfolios.
- Managing funding costs.
- Integrating XVA with pricing and risk models.
- Optimizing collateral usage.

---

## 6. Cross-cutting themes

SA-CCR, SIMM, and margin rules create a complex web of regulatory requirements. Key themes include:

| Theme | Description | Models |
|---|---|---|
| Counterparty credit risk | Exposure at default | SA-CCR, internal models |
| Initial margin | Segregated collateral | SIMM, internal models |
| Variation margin | Daily cash flows | VM rules |
| Collateral | Eligible assets and haircuts | BCBS-IOSCO |
| XVA | Valuation adjustments | CVA, DVA, FVA, MVA, KVA |
| Funding | Cost of capital | FVA, MVA |

The corpus should treat margin rules as both a risk-management and a funding constraint. Modern XVA research increasingly uses machine learning and optimization methods.

---

## 7. SA-CCR worked example

### 7.1 Interest-rate swap

Consider a 10-year interest-rate swap with notional $100 million. The supervisory duration is approximately 7.5 years. The supervisory factor for interest-rate derivatives is 0.5%.

The add-on for the swap is

$$
AddOn=SD\times EffectiveNotional\times SupervisoryFactor=7.5\times100\times0.0005=0.375\text{ million}.
$$

If the swap is in a netting set with other derivatives, the add-ons are aggregated using a correlation matrix.

### 7.2 FX forward

For an FX forward with notional $50 million and a 6-month maturity, the supervisory duration is approximately 0.5 years. The supervisory factor for FX derivatives is 4%.

The add-on is

$$
AddOn=0.5\times50\times0.04=1.0\text{ million}.
$$

### 7.3 Reading implications

SA-CCR is intentionally conservative. It does not recognize diversification across asset classes and uses supervisory factors that may be higher than market-implied risk. For quants, the key challenge is to understand how SA-CCR affects capital requirements and to optimize portfolio composition accordingly.

---

## 8. SIMM worked example

### 8.1 Interest-rate sensitivity

Consider a portfolio with interest-rate sensitivity of $1 million per basis point. SIMM uses a 99% confidence level and a 10-day holding period.

The margin requirement is approximately

$$
IM=Sensitivity\times Volatility\times HoldingPeriod=1,000,000\times0.005\times\sqrt{10}=15,800,000.
$$

This is a simplified illustration; actual SIMM uses a more complex correlation structure.

### 8.2 Equity sensitivity

For an equity portfolio with sensitivity of $10 million per 1% move, the margin requirement is approximately

$$
IM=10,000,000\times0.15\times\sqrt{10}=4,743,000.
$$

### 8.3 Reading implications

SIMM is designed to be conservative and to capture tail risk. It uses a correlation matrix to aggregate sensitivities across risk factors. For quants, the key challenge is to understand how SIMM affects margin requirements and to optimize collateral usage.

---

## 9. Variation margin and initial margin mechanics

### 9.1 Variation margin

Variation margin is exchanged daily to cover mark-to-market losses. It is not segregated and can be rehypothecated. The margin amount is calculated as the change in portfolio value since the last margin call.

### 9.2 Initial margin

Initial margin is segregated and cannot be rehypothecated. It is calculated using SIMM or an internal model. The margin amount is designed to cover potential future exposure over a 10-day holding period.

### 9.3 Collateral management

Collateral management involves selecting eligible collateral, calculating haircuts, and optimizing collateral usage. Banks must maintain sufficient collateral to meet margin requirements.

### 9.4 Quantitative implications

Margin rules create a complex environment for collateral management. For quants, the key challenges are:

- Calculating margin requirements.
- Selecting eligible collateral.
- Managing haircuts and concentration risk.
- Optimizing collateral usage.
- Integrating margin rules with XVA models.

---

## 10. Haircuts and collateral optimization

### 10.1 Standardized haircuts

The BCBS-IOSCO framework provides standardized haircuts for eligible collateral. Haircuts depend on asset class, maturity, and rating. For example, cash has a 0% haircut; government bonds have a 0.5%–2% haircut; corporate bonds have a 2%–6% haircut.

### 10.2 Internal models for haircuts

Banks can use internal models to calculate haircuts, subject to regulatory approval. Internal models can be more risk-sensitive but require validation.

### 10.3 Collateral optimization

Collateral optimization involves selecting the most efficient collateral to post. It considers haircuts, funding costs, and liquidity. Banks should maintain a diversified collateral pool to manage concentration risk.

### 10.4 Quantitative implications

Collateral optimization is a key part of treasury and risk management. For quants, the key challenges are:

- Calculating optimal collateral portfolios.
- Managing haircuts and concentration risk.
- Integrating collateral optimization with XVA models.
- Optimizing funding costs.

---

## 11. XVA and funding

### 11.1 XVA components

XVA includes CVA, DVA, FVA, MVA, and KVA. Margin rules affect MVA and FVA by changing collateral requirements and funding costs.

### 11.2 MVA calculation

MVA is calculated as the present value of funding costs over the life of the derivative. It depends on the initial margin amount, funding spread, and derivative maturity.

### 11.3 FVA calculation

FVA is calculated as the present value of funding costs for the derivative itself. It depends on the funding curve and the derivative’s funding profile.

### 11.4 Quantitative implications

XVA models must integrate SA-CCR, SIMM, and margin rules. For quants, the key challenges are:

- Calculating XVA for complex portfolios.
- Managing funding costs.
- Integrating XVA with pricing and risk models.
- Optimizing collateral usage.

---

## 12. Reading implications

SA-CCR, SIMM, and margin rules create a complex web of regulatory requirements. For quants, the key lesson is that margin rules are not just compliance requirements but economic constraints. They affect funding costs, capital requirements, and portfolio optimization. A robust quantitative strategy should therefore consider margin requirements, collateral costs, and XVA alongside expected returns.
