---
title: "Regulatory Documents — EU Regulation, Market Abuse, and XVA Rules"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/38_REGULATORY_DOCUMENTS/03_EU_REGULATION_XVA_RULES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "MiFID II, EMIR, MAR, CRR/CRD, Solvency II, PSD2, IFRS 9/13, and margin/collateral rules affecting quantitative models."
---
# Regulatory Documents — EU Regulation, Market Abuse, and XVA Rules

**Status:** Deep
**Scope:** MiFID II, EMIR, MAR, CRR/CRD, Solvency II, PSD2, IFRS 9/13, and margin/collateral rules affecting quantitative models.

---

## 1. MiFID II (Markets in Financial Instruments Directive II)

### 1.1 Overview

Enacted 2014; effective January 3, 2018. Replaced MiFID I; most comprehensive EU securities regulation.

### 1.2 Key Provisions for Quant Finance

| Area | Provision | Quant Impact |
|------|-----------|--------------|
| Best execution | RTS 27/28 reporting | Execution quality analytics |
| Research unbundling | Separate research payments | Research budget allocation |
| Transaction reporting | All trades to regulators | Data infrastructure |
| Algorithmic trading | Algo testing, controls | Algo governance |
| Product governance | Manufacturer/distributor duties | Product suitability |
| Transparency | Pre/post-trade transparency | Market data |

### 1.3 Best Execution (RTS 27/28)

- **RTS 27:** Quarterly reports on execution quality for retail clients.
- **RTS 28:** Annual reports on top-5 execution venues.
- **Quant impact:** Requires execution analytics, TCA (transaction cost analysis), venue ranking models.

### 1.4 Research Unbundling

- **Requirement:** Research payments must be separate from execution payments.
- **Impact:** Research budgets become explicit; "free" research embedded in commissions banned.
- **Quant impact:** Quant teams must justify research spend; alpha attribution to research.

### 1.5 Algorithmic Trading

- **Requirements:** Algo testing, kill switches, risk controls, annual review.
- **Quant impact:** Algo deployment governance; model risk for trading algos.

---







## 2. EMIR (European Market Infrastructure Regulation)

### 2.1 Overview

Enacted 2012; phased implementation 2013–2019. Regulates OTC derivatives, CCPs, trade repositories.

### 2.2 Key Provisions

| Provision | Requirement | Quant Impact |
|-----------|-------------|--------------|
| Clearing mandate | Standardized OTC derivatives cleared | Clearing costs; CVA changes |
| Trade reporting | All OTC derivatives reported | Data infrastructure |
| Risk mitigation | Margin, portfolio compression | Collateral optimization |
| CCP regulation | CCP capital, recovery | Counterparty risk |
| Non-financial counterparties | Threshold-based clearing | End-user impact |

### 2.3 Margin Requirements ( uncleared swaps )

- **Variation margin:** Daily exchange of P&L.
- **Initial margin:** Collateral for potential future exposure.
- **Quant impact:** XVA models must account for margin; CVA/DVA/FVA changes.

### 2.4 Implementation Phases

| Phase | Date | Entities |
|-------|------|----------|
| Phase 1 | Aug 2016 | Largest financial counterparties |
| Phase 2 | Feb 2017 | Second-largest |
| Phase 3 | Sep 2018 | Third-largest |
| Phase 4 | Sep 2019 | Non-financial above threshold |

---

## 3. MAR (Market Abuse Regulation)

### 3.1 Overview

Enacted 2016; effective July 2016. Replaces Market Abuse Directive (MAD).

### 3.2 Prohibited Practices

- **Insider dealing:** Trading on inside information.
- **Market manipulation:** Artificial price/volume.
- **Unlawful disclosure:** Tipping inside information.

### 3.3 Key Requirements

| Requirement | Detail | Quant Impact |
|-------------|--------|--------------|
| Ad hoc disclosures | Material info immediately | Event detection |
| PDMR dealings | Senior managers' trades | Insider trading monitoring |
| Short selling | Net short position reporting | Short interest data |
| Suspicious transactions | Report to regulator | Surveillance |

### 3.4 Quant Impact

- **Surveillance systems:** Must detect insider trading, manipulation.
- **Short selling:** Reporting requirements; locate rules.
- **Alternative data:** News sentiment must comply with MAR; no insider info.
- **Algorithmic trading:** MAR applies to algos; manipulation detection.

---

## 4. CRR/CRD (Capital Requirements Regulation/Directive)

### 4.1 Overview

EU implementation of Basel III. CRR = regulation (directly applicable); CRD = directive (requires national implementation).

### 4.2 Key Provisions

- **Capital requirements:** CET1, Tier 1, Total capital ratios.
- **Leverage ratio:** 3% minimum.
- **Liquidity:** LCR, NSFR.
- **Large exposures:** Single counterparty limits.
- **Pillar 2:** Supervisory review and evaluation (SREP).

### 4.3 CRR2 (2019)

- **Output floor:** 72.5% of standardized approach capital (by 2028).
- **NSFR revisions:** More granular stable funding.
- **Market risk:** FRTB-aligned standardized approach.
- **TLAC/MREL:** Total loss-absorbing capacity for G-SIBs.

### 4.4 Quant Impact

- Similar to Basel III/FRTB but EU-specific implementation.
- **SREP:** Pillar 2 capital add-ons possible.
- **MREL/TLAC:** G-SIBs must hold additional capital for resolution.

---

## 5. Solvency II (Insurance)

### 5.1 Overview

EU insurance regulation; effective January 2016. Risk-based capital framework for insurers.

### 5.2 Key Features

- **Solvency Capital Requirement (SCR):** 99.5% VaR over 1 year.
- **Standard formula:** Prescribed risk modules.
- **Internal models:** Insurer-specific models (subject to approval).
- **ORSA:** Own Risk and Solvency Assessment.

### 5.3 Quant Impact

- **SCR models:** Market, credit, life, health, non-life risk modules.
- **Correlation matrices:** Prescribed correlations between risk modules.
- **Internal models:** Must be validated; subject to supervisory review.

---

## 6. PSD2 (Payment Services Directive 2)

### 6.1 Overview

Enacted 2015; effective January 2018. Open banking; third-party access to account data.

### 6.2 Key Provisions

- **Account Information Services (AIS):** Third parties can access account data.
- **Payment Initiation Services (PIS):** Third parties can initiate payments.
- **Strong Customer Authentication (SCA):** Multi-factor authentication.
- **Quant impact:** New data sources; payment initiation APIs; fraud detection.

---

## 7. IFRS 9 and IFRS 13

### 7.1 IFRS 9 — Financial Instruments

| Topic | Provision | Quant Impact |
|-------|-----------|--------------|
| Classification | Amortized cost vs. FVOCI vs. FVTPL | Accounting impact on strategies |
| Impairment | Expected credit loss (ECL) | Forward-looking credit models |
| Hedge accounting | More flexible hedge criteria | Hedging strategy design |

**ECL model:** Three-stage approach; lifetime ECL for stage 2/3 assets. Quant models must project forward-looking PD/LGD.

### 7.2 IFRS 13 — Fair Value Measurement

- **Fair value hierarchy:** Level 1 (quoted prices), Level 2 (observable inputs), Level 3 (unobservable).
- **Valuation techniques:** Must maximize observable inputs.
- **Quant impact:** Model validation for Level 3 assets; unobservable input sensitivity.

---

## 8. Margin and Collateral Rules

### 8.1 Uncleared Margin Rules (BCBS-IOSCO)

- **Phase-in:** 2016–2022 based on AANA (aggregate average notional amount).
- **Initial margin:** Must be segregated; cannot be rehypothecated.
- **Variation margin:** Daily exchange.
- **Quant impact:** XVA models must account for margin; funding costs change.

### 8.2 Collateral Optimization

- **Eligible collateral:** Cash, government bonds, high-quality corporate bonds.
- **Haircuts:** Standardized or internal models.
- **Quant impact:** Collateral valuation models; optimization algorithms.

### 8.3 EMIR vs. Dodd-Frank Margin

- **Similarities:** Both require variation + initial margin for uncleared swaps.
- **Differences:** Thresholds, eligible collateral, implementation timelines differ.

---

## 9. EU vs. US Regulatory Comparison

| Feature | EU (MiFID II/EMIR) | US (Dodd-Frank/Reg NMS) |
|---------|-------------------|------------------------|
| Proprietary trading | No equivalent | Volcker Rule |
| Research | Unbundling required | No mandate |
| Best execution | RTS 27/28 | Reg NMS, Reg BI |
| Clearing | EMIR mandate | Dodd-Frank mandate |
| Market abuse | MAR | Rule 10b-5, Reg SHO |
| Capital | CRR/CRD | Basel III + CCAR |
| Insurance | Solvency II | State-based regulation |
| Payments | PSD2 open banking | CFPB, state laws |

---

## 10. Implementation Challenges

1. **Multi-jurisdictional compliance:** Global banks must comply with both EU and US rules.
2. **Data infrastructure:** Transaction reporting requires significant data infrastructure.
3. **Model validation:** SR 11-7 (US) vs. Pillar 2 (EU) vs. FRTB IMA — overlapping but different.
4. **Research unbundling:** EU-only; affects research business models.
5. **Margin optimization:** Complex collateral management across jurisdictions.
6. **IFRS 9 ECL:** Forward-looking credit models required; challenging for illiquid assets.

---

## 11. References

- MiFID II (2014/65/EU), RTS 27/28.
- EMIR (648/2012), RTS on clearing and margin.
- MAR (596/2014).
- CRR (575/2013), CRD (2013/36/EU), CRR2 (2019/876).
- Solvency II (2009/138/EC).
- PSD2 (2015/2366).
- IFRS 9, IFRS 13 (IASB).
- BCBS-IOSCO Margin Requirements for Non-Centrally Cleared Derivatives (2013).
