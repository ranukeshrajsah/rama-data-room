---
title: "Regulatory Analysis — Stress Testing, Resolution Planning, TLAC/MREL, and Operational Resilience"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/38_REGULATORY_DOCUMENTS/08_STRESS_RESOLUTION_OPERATIONAL_RESILIENCE.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Supervisory stress-testing regimes (CCAR, EBA), bank resolution and living wills, total loss-absorbing capacity (TLAC) and minimum requirement for own funds and eligible liabilities (MREL), and operational-resilience regulations in the UK and EU."
---
# Regulatory Analysis — Stress Testing, Resolution Planning, TLAC/MREL, and Operational Resilience

**Status:** Deep  
**Scope:** Supervisory stress-testing regimes (CCAR, EBA), bank resolution and living wills, total loss-absorbing capacity (TLAC) and minimum requirement for own funds and eligible liabilities (MREL), and operational-resilience regulations in the UK and EU.

---

## 1. CCAR — Comprehensive Capital Analysis and Review

### 1.1 Overview

CCAR is the Federal Reserve’s annual stress-test exercise for large US bank holding companies. It assesses whether banks have adequate capital to withstand adverse economic scenarios and continue lending.

### 1.2 Scenarios

CCAR uses three scenarios:

| Scenario | Description | Severity |
|---|---|---|
| Baseline | Expected economic conditions | Moderate |
| Adverse | Worse-than-expected conditions | Significant |
| Severely adverse | Severe recession and market stress | Extreme |

### 1.3 Quantitative methodology

Banks must project their balance sheets, income statements, and capital ratios under each scenario. The Fed uses its own models to estimate losses, revenues, and capital depletion.

### 1.4 Capital requirements

Banks must maintain minimum capital ratios under each scenario. The Fed can require additional capital or restrict dividends and buybacks if capital falls below requirements.

### 1.5 Quantitative implications

CCAR creates a direct link between macroeconomic scenarios and bank capital. For quants, the key challenges are:

- Building scenario models.
- Projecting losses and revenues.
- Managing capital planning.
- Integrating CCAR with risk models.

---

## 2. EBA Stress Test

### 2.1 Overview

The European Banking Authority (EBA) conducts EU-wide stress tests to assess the resilience of banks to adverse economic scenarios. The tests are complementary to CCAR and use different scenarios and methodologies.

### 2.2 Methodology

Banks submit projections for credit risk, market risk, and operational risk under prescribed scenarios. The EBA uses a common methodology and publishes results.

### 2.3 Scenarios

EBA scenarios include:

- **Baseline:** Expected economic conditions.
- **Adverse:** Worse-than-expected conditions.
- **Severe adverse:** Extreme recession and market stress.

### 2.4 Quantitative implications

EBA stress tests create similar challenges to CCAR. For quants, the key challenges are:

- Building scenario models.
- Projecting losses and revenues.
- Managing capital planning.
- Integrating EBA with risk models.

---

## 3. Living Wills — Resolution Planning

### 3.1 Overview

Living wills (resolution plans) are documents that outline how a bank would be resolved in an orderly manner if it fails. They are required under Dodd-Frank (US) and BRRD (EU).

### 3.2 Resolution strategies

Resolution strategies include:

- **Sale of business:** Sell the bank to another institution.
- **Bridge bank:** Transfer critical functions to a temporary institution.
- **Bail-in:** Convert debt to equity to recapitalize the bank.
- **Wind-down:** Liquidate the bank in an orderly manner.

### 3.3 Quantitative implications

Living wills require detailed analysis of capital structure, liquidity, and operational dependencies. For quants, the key challenges are:

- Modeling resolution scenarios.
- Analyzing capital structure.
- Managing liquidity.
- Integrating resolution planning with risk management.

---

## 4. TLAC and MREL

### 4.1 TLAC — Total Loss-Absorbing Capacity

TLAC is a global standard for G-SIBs to ensure they have sufficient loss-absorbing capacity. It includes Tier 1 and Tier 2 capital plus certain liabilities.

### 4.2 MREL — Minimum Requirement for Own Funds and Eligible Liabilities

MREL is the EU equivalent of TLAC. It requires banks to maintain sufficient own funds and eligible liabilities to support resolution.

### 4.3 Quantitative implications

TLAC and MREL affect capital structure and funding costs. For quants, the key challenges are:

- Optimizing capital structure.
- Managing funding costs.
- Integrating TLAC/MREL with risk models.
- Analyzing resolution scenarios.

---

## 5. Operational Resilience Regulations

### 5.1 UK — Operational Resilience Framework

The UK Prudential Regulation Authority (PRA) and Financial Conduct Authority (FCA) have introduced operational-resilience requirements. Banks must identify important business services, set impact tolerances, and test resilience.

### 5.2 EU — DORA — Digital Operational Resilience Act

DORA (Regulation (EU) 2022/2554) establishes rules for ICT risk management, incident reporting, and third-party risk management for financial entities in the EU.

### 5.3 Quantitative implications

Operational resilience creates new requirements for IT systems, data management, and third-party risk. For quants, the key challenges are:

- Ensuring system resilience.
- Managing data quality.
- Monitoring third-party risk.
- Integrating operational resilience with risk management.

---

## 6. Cross-cutting themes

Stress testing, resolution planning, and operational resilience create a complex regulatory environment. Key themes include:

| Theme | Description | Regulations |
|---|---|---|
| Stress testing | Scenario analysis for capital adequacy | CCAR, EBA |
| Resolution | Orderly failure management | Living wills, TLAC, MREL |
| Capital structure | Loss-absorbing capacity | TLAC, MREL |
| Operational resilience | IT and data risk | UK framework, DORA |
| Third-party risk | Outsourcing and dependencies | DORA |
| Incident reporting | Cyber and operational incidents | DORA, UK framework |

The corpus should treat these regulations as both risk-management and strategic challenges. Modern bank management increasingly integrates stress testing, resolution planning, and operational resilience.

---

## 7. CCAR scenario methodology

### 7.1 Baseline scenario

The baseline scenario represents expected economic conditions. It is used to assess whether banks can maintain capital under normal conditions.

### 7.2 Adverse scenario

The adverse scenario represents worse-than-expected conditions. It includes a recession, higher unemployment, and lower asset prices.

### 7.3 Severely adverse scenario

The severely adverse scenario represents a severe recession and market stress. It includes a sharp decline in asset prices, higher unemployment, and increased volatility.

### 7.4 Quantitative implications

CCAR scenarios require banks to project their balance sheets, income statements, and capital ratios under each scenario. For quants, the key challenges are:

- Building scenario models.
- Projecting losses and revenues.
- Managing capital planning.
- Integrating CCAR with risk models.

---

## 8. EBA stress test methodology

### 8.1 Common methodology

EBA stress tests use a common methodology for all banks. Banks submit projections for credit risk, market risk, and operational risk.

### 8.2 Credit risk

Credit risk projections include loan losses, provisions, and risk-weighted assets.

### 8.3 Market risk

Market risk projections include trading losses, valuation adjustments, and capital requirements.

### 8.4 Quantitative implications

EBA stress tests create similar challenges to CCAR. For quants, the key challenges are:

- Building scenario models.
- Projecting losses and revenues.
- Managing capital planning.
- Integrating EBA with risk models.

---

## 9. Living wills and resolution strategies

### 9.1 Resolution planning

Living wills outline how a bank would be resolved in an orderly manner if it fails. They are required under Dodd-Frank (US) and BRRD (EU).

### 9.2 Resolution strategies

Resolution strategies include sale of business, bridge bank, bail-in, and wind-down. Each strategy has different implications for capital structure, liquidity, and operational continuity.

### 9.3 Quantitative implications

Living wills require detailed analysis of capital structure, liquidity, and operational dependencies. For quants, the key challenges are:

- Modeling resolution scenarios.
- Analyzing capital structure.
- Managing liquidity.
- Integrating resolution planning with risk management.

---

## 10. TLAC and MREL

### 10.1 TLAC

TLAC is a global standard for G-SIBs to ensure they have sufficient loss-absorbing capacity. It includes Tier 1 and Tier 2 capital plus certain liabilities.

### 10.2 MREL

MREL is the EU equivalent of TLAC. It requires banks to maintain sufficient own funds and eligible liabilities to support resolution.

### 10.3 Quantitative implications

TLAC and MREL affect capital structure and funding costs. For quants, the key challenges are:

- Optimizing capital structure.
- Managing funding costs.
- Integrating TLAC/MREL with risk models.
- Analyzing resolution scenarios.

---

## 11. Operational resilience

### 11.1 UK operational resilience

The UK PRA and FCA require banks to identify important business services, set impact tolerances, and test resilience.

### 11.2 EU DORA

DORA establishes rules for ICT risk management, incident reporting, and third-party risk management for financial entities in the EU.

### 11.3 Quantitative implications

Operational resilience creates new requirements for IT systems, data management, and third-party risk. For quants, the key challenges are:

- Ensuring system resilience.
- Managing data quality.
- Monitoring third-party risk.
- Integrating operational resilience with risk management.

---

## 12. CCAR capital planning

### 12.1 Capital ratios

Banks must maintain minimum capital ratios under each scenario. The Fed can require additional capital or restrict dividends and buybacks if capital falls below requirements.

### 12.2 Dividend restrictions

CCAR can result in dividend restrictions if banks do not maintain adequate capital. This affects capital planning and shareholder returns.

### 12.3 Quantitative implications

CCAR capital planning requires banks to balance capital adequacy with shareholder returns. For quants, the key challenges are:

- Modeling capital ratios under stress.
- Managing dividend restrictions.
- Integrating CCAR with risk models.
- Optimizing capital planning.

---

## 13. Resolution planning details

### 13.1 Bail-in

Bail-in converts debt to equity to recapitalize the bank. It is a key resolution tool under Dodd-Frank and BRRD.

### 13.2 Bridge institution

A bridge institution is a temporary entity that takes over critical functions. It allows the bank to continue operating while resolution is completed.

### 13.3 Quantitative implications

Resolution planning requires detailed analysis of capital structure and liquidity. For quants, the key challenges are:

- Modeling bail-in scenarios.
- Analyzing bridge-institution requirements.
- Managing liquidity.
- Integrating resolution planning with risk management.

---

## 14. TLAC/MREL eligibility

### 14.1 Eligible liabilities

TLAC/MREL include Tier 1 and Tier 2 capital plus certain liabilities. Eligible liabilities must meet specific criteria.

### 14.2 Quantitative implications

TLAC/MREL affect capital structure and funding costs. For quants, the key challenges are:

- Optimizing capital structure.
- Managing funding costs.
- Integrating TLAC/MREL with risk models.
- Analyzing resolution scenarios.

---

## 15. Operational resilience testing

### 15.1 Impact tolerances

Banks must set impact tolerances for important business services. They must test whether they can remain within tolerances during disruptions.

### 15.2 Third-party risk

Banks must manage third-party risk, including outsourcing and dependencies. DORA requires specific controls for ICT third-party risk.

### 15.3 Quantitative implications

Operational resilience requires robust IT systems and data management. For quants, the key challenges are:

- Ensuring system resilience.
- Managing data quality.
- Monitoring third-party risk.
- Integrating operational resilience with risk management.

---

## 16. Reading implications

Stress testing, resolution planning, and operational resilience create a complex regulatory environment. For quants, the key lesson is that resilience is not just a compliance requirement but a source of competitive advantage. Banks that manage stress testing, resolution planning, and operational resilience effectively can reduce risk, improve capital efficiency, and gain regulatory trust. A robust bank strategy should therefore consider these requirements alongside expected returns.
