---
title: "Regulatory Documents — Master Catalog and Impact on Quant Models"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/38_REGULATORY_DOCUMENTS/00_MASTER_REGULATORY_CATALOG.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Master index of regulatory documents and their impact on quantitative finance models, methods, and infrastructure."
---
# Regulatory Documents — Master Catalog and Impact on Quant Models

**Status:** Deep
**Scope:** Master index of regulatory documents and their impact on quantitative finance models, methods, and infrastructure.

---

## 1. Regulatory Document Index

| File | Region/Sector | Documents Covered |
|------|---------------|-------------------|
| `01_BASEL_FRAMEWORK.md` | Global banking | Basel I, II, III, IV/FRTB, SR 11-7 |
| `02_US_REGULATION.md` | United States | Dodd-Frank, Volcker, Reg NMS, Reg SHO, CCAR, Reg BI |
| `03_EU_REGULATION_XVA_RULES.md` | European Union | MiFID II, EMIR, MAR, CRR/CRD, Solvency II, PSD2, IFRS 9/13, margin rules |
| `04_BASEL_EVOLUTION_FRTB.md` | Global banking | Basel I–III evolution, Basel II.5, FRTB IMA/SA, output floor, G-SIB |
| `05_SA_CCR_SIMM_COLLATERAL.md` | Global derivatives | SA-CCR, ISDA SIMM, VM/IM, haircuts, XVA/funding |
| `06_CLEARING_REPORTING_MARKET_STRUCTURE_US.md` | EU/US markets | EMIR clearing, FITRS, MAR surveillance, Reg NMS, Reg ATS |
| `07_MIFID_II_MAR_GDPR_PSD2.md` | EU conduct/data | MiFID II conduct, MAR abuse, GDPR financial data, PSD2 APIs |
| `08_STRESS_RESOLUTION_OPERATIONAL_RESILIENCE.md` | Global banking | CCAR/EBA stress tests, living wills, TLAC/MREL, DORA/UK resilience |
| `09_CRYPTO_REGULATION.md` | Global digital assets | MiCA, stablecoins, DeFi, SEC/CFTC, CBDCs |
| `10_US_REGULATION_DEEP_DIVE.md` | United States | Dodd-Frank Title VII, Volcker metrics, Reg NMS/SHO, resolution, CCAR |
| `11_IFRS_XVA_ACCOUNTING.md` | Global accounting | IFRS 9/13, CECL, hedge accounting, CVA/DVA/FVA/MVA/KVA |

---



## 2. Master Regulation Table

| Regulation | Region | Effective | Primary Scope | Quant Model Impact |
|------------|--------|-----------|---------------|-------------------|
| Basel I | Global | 1988 | Bank capital | Simple RWA calc |
| Basel II | Global | 2006 | Bank capital, IRB | PD/LGD/EAD models, VaR |
| Basel III | Global | 2010–2017 | Capital, liquidity, leverage | LCR/NSFR models, CVA, stressed VaR |
| Basel IV/FRTB | Global | 2023–2028 | Market risk overhaul | ES models, IMA eligibility, PLAT |
| Dodd-Frank | US | 2010 | Financial reform | Clearing, XVA, Volcker constraints |
| Volcker Rule | US | 2013 | Bank proprietary trading | Strategy restrictions, compliance |
| Reg NMS | US | 2005 | Market structure | Execution algos, HFT, latency |
| Reg SHO | US | 2004 | Short selling | Short interest models, locate rules |
| SR 11-7 | US | 2011 | Model risk management | Model validation, documentation |
| CCAR | US | 2009– | Stress testing | Scenario models, capital planning |
| Reg BI | US | 2019 | Best interest standard | Best execution analytics |
| MiFID II | EU | 2018 | Securities markets | Best execution, research, algo governance |
| EMIR | EU | 2012–2019 | OTC derivatives | Clearing, margin, XVA |
| MAR | EU | 2016 | Market abuse | Surveillance, short selling |
| CRR/CRD | EU | 2013 | Bank capital | Basel III implementation, SREP |
| Solvency II | EU | 2016 | Insurance capital | SCR models, internal models |
| PSD2 | EU | 2018 | Open banking | Payment data, fraud models |
| IFRS 9 | Global | 2018 | Financial instruments | ECL credit models |
| IFRS 13 | Global | 2013 | Fair value | Level 3 valuation models |
| BCBS-IOSCO margin | Global | 2016–2022 | Uncleared margin | Collateral optimization, XVA |

---

## 3. Impact on Quantitative Models by Domain

### 3.1 Pricing Models

| Regulation | Impact | Required Changes |
|------------|--------|------------------|
| IFRS 13 | Fair value hierarchy | Level 3 models need unobservable input sensitivity; model validation |
| IFRS 9 | ECL impairment | Forward-looking PD/LGD models; staging logic |
| Basel III | CVA capital | CVA models for counterparty risk; wrong-way risk |
| FRTB | Market risk capital | ES-based pricing; stressed calibration |
| EMIR/Dodd-Frank | Clearing | Clearing-adjusted valuations; margin modeling |

### 3.2 Risk Models

| Regulation | Impact | Required Changes |
|------------|--------|------------------|
| Basel III | Capital adequacy | RWA models; leverage ratio exposure |
| FRTB | Market risk | ES at 97.5%; liquidity horizons; NMRF penalties |
| SR 11-7 | Model governance | Validation, documentation, inventory, monitoring |
| CCAR | Stress testing | Scenario models; capital planning under stress |
| Solvency II | Insurance risk | SCR internal models; correlation matrices |

### 3.3 Execution and Trading Models

| Regulation | Impact | Required Changes |
|------------|--------|------------------|
| Reg NMS | Market structure | Order protection compliance; venue analysis |
| MiFID II RTS 27/28 | Best execution | TCA models; venue ranking; quarterly reports |
| MAR | Market abuse | Surveillance models; suspicious transaction detection |
| Volcker Rule | Proprietary trading | Strategy classification; customer-facing proof |
| Reg BI | Best interest | Execution quality vs. payment for order flow |

### 3.4 Data and Reporting Models

| Regulation | Impact | Required Changes |
|------------|--------|------------------|
| MiFID II | Transaction reporting | Real-time trade reporting; reference data |
| EMIR | Trade reporting | Swap data reporting; UTI/UPI management |
| Dodd-Frank | Swap reporting | SDR reporting; unique transaction IDs |
| MAR | Short selling | Net short position reporting |
| PSD2 | Open banking | Account aggregation; payment initiation APIs |

---

## 4. Model Validation Requirements

### 4.1 SR 11-7 (US)

| Requirement | Detail |
|-------------|--------|
| Model inventory | All models documented, owned, versioned |
| Independent validation | Before production use; periodic thereafter |
| Ongoing monitoring | Performance vs. benchmarks; backtesting |
| Governance | Approval process; change management |
| Documentation | Methodology, data, limitations, assumptions |
| Effective challenge | Independent challenge to development |

### 4.2 Basel Pillar 2 (EU/Global)

- **ICAAP:** Internal Capital Adequacy Assessment Process.
- **Supervisory review:** Regulators assess capital adequacy.
- **SREP:** Supervisory Review and Evaluation Process (EU).

### 4.3 FRTB IMA Validation

- **PLAT:** P&L attribution test; hypothetical P&L must correlate with risk-theoretical P&L.
- **Backtesting:** ES backtesting at 97.5%.
- **Stress period:** Must use worst 12-month period in last 7 years.

---

## 5. XVA and Collateral Rules

### 5.1 XVA Components

| Component | Definition | Regulation |
|-----------|------------|------------|
| CVA | Credit valuation adjustment | Basel III, IFRS 13 |
| DVA | Debit valuation adjustment | Basel III |
| FVA | Funding valuation adjustment | IFRS 13 (debatable) |
| MVA | Margin valuation adjustment | BCBS-IOSCO margin rules |
| KVA | Capital valuation adjustment | Basel III |

### 5.2 Margin Rules (BCBS-IOSCO)

- **Phase-in:** Based on Aggregate Average Notional Amount (AANA).
- **Initial margin:** Segregated; cannot be rehypothecated.
- **Variation margin:** Daily exchange.
- **Eligible collateral:** Cash, government bonds, high-quality corporate bonds.
- **Haircuts:** Standardized or internal models.

### 5.3 Impact on Pricing

- **CVA:** Must be included in derivative valuations.
- **DVA:** Own credit risk affects liability values.
- **FVA:** Funding costs affect valuations (IFRS 13 allows).
- **MVA:** Margin requirements affect funding and valuation.
- **KVA:** Capital costs affect profitability and pricing.

---

## 6. Accounting Standards Impact

### 6.1 IFRS 9 (Financial Instruments)

| Topic | Quant Impact |
|-------|--------------|
| Classification | Amortized cost vs. FVOCI vs. FVTPL affects hedge accounting |
| ECL | Forward-looking PD/LGD models; staging logic |
| Hedge accounting | More flexible criteria; effectiveness testing |

### 6.2 IFRS 13 (Fair Value)

| Topic | Quant Impact |
|-------|--------------|
| Level 1 | Quoted prices; minimal model risk |
| Level 2 | Observable inputs; moderate model risk |
| Level 3 | Unobservable inputs; high model risk; sensitivity required |

### 6.3 US GAAP vs. IFRS

- **ASC 820:** US GAAP fair value (similar to IFRS 13).
- **ASC 326:** CECL (Current Expected Credit Losses) — US equivalent of IFRS 9 ECL.
- **Differences:** CECL uses lifetime ECL from day 1; IFRS 9 uses staging.

---

## 7. Global Regulatory Coordination

### 7.1 Basel Committee

- **BCBS:** Sets global banking standards; implemented via national regulation.
- **FRTB:** Global market risk framework; phased implementation.
- **Crypto:** BCBS developing prudential standards for crypto exposures.

### 7.2 IOSCO

- **Principles for Markets:** 38 principles for securities regulation.
- **Market abuse:** Surveillance, enforcement.
- **Crypto:** IOSCO recommendations for crypto asset regulation.

### 7.3 FSB

- **G-SIBs:** Global systemically important banks; higher capital.
- **TLAC:** Total loss-absorbing capacity.
- **Climate risk:** TCFD recommendations; scenario analysis.

---

## 8. Emerging Regulatory Topics

| Topic | Status | Quant Impact |
|-------|--------|--------------|
| Crypto regulation | Emerging | Custody, trading, DeFi rules |
| ESG/climate | Emerging | Scenario analysis, disclosure |
| AI/ML governance | Emerging | Model risk for AI systems |
| CBDCs | Research | Payment system design |
| Stablecoins | Emerging | Reserve requirements, redemption |
| DeFi | Emerging | Smart contract risk, oracle risk |

---

## 9. Compliance Cost Estimates

| Regulation | Industry Cost (est.) | Per-Bank Cost |
|------------|---------------------|---------------|
| Dodd-Frank | $30B+ (industry) | $100M+ for large banks |
| MiFID II | €1B+ (industry) | €10M+ per firm |
| EMIR clearing | €10B+ (industry) | €5M+ per dealer |
| FRTB | €15B+ (industry) | €50M+ per bank |
| Basel III | $50B+ (industry) | $200M+ for G-SIBs |
| SR 11-7 | $5B+ (industry) | $20M+ per bank |

*Estimates are rough; actual costs vary by institution size and complexity.*

---

## 10. References

- BCBS Basel framework documents — bis.org/bcbs/.
- US: Dodd-Frank Act, Volcker Rule, Reg NMS, Reg SHO, SR 11-7, CCAR.
- EU: MiFID II, EMIR, MAR, CRR/CRD, Solvency II, PSD2.
- Accounting: IFRS 9, IFRS 13, ASC 820, ASC 326.
- IOSCO Principles for Markets; FSB G-SIB framework.
- BCBS-IOSCO Margin Requirements for Non-Centrally Cleared Derivatives.
