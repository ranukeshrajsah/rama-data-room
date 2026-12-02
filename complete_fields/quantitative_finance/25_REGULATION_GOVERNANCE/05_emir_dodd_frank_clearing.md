---
title: "05. EMIR and Dodd-Frank: The Clearing Mandate for OTC Derivatives"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/25_REGULATION_GOVERNANCE/05_emir_dodd_frank_clearing.md
document_type: document
last_reviewed: 2026-11-30
---
# 05. EMIR and Dodd-Frank: The Clearing Mandate for OTC Derivatives

## 5.1 Introduction

The 2008 crisis exposed the systemic risk of uncleared OTC derivatives — the web of bilateral exposures that amplified the Lehman collapse. EMIR (European Market Infrastructure Regulation, EU) and Dodd-Frank (US) mandated central clearing for standardized OTC derivatives, margin requirements for uncleared trades, and trade reporting for all derivatives. This chapter develops the clearing mandate, the margin rules (VM/IM), the trade reporting requirements, and the impact on the derivatives market.

**Canonical references.. EMIR (Regulation 648/2012); Dodd-Frank Title VII; BCBS/IOSCO margin rules (2013, 2020); "The Credit Default Swap Market"; Duffie on clearing; Gregory on margining; CPMI-IOSCO PFMI.

## 5.2 The Clearing Mandate

### 5.2.1 Why clearing?

Central clearing replaces bilateral counterparty risk with a central counterparty (CCP):

- **Multilateral netting**: all trades cleared through one CCP — netting across counterparties reduces total exposure.
- **Default management**: CCPs have default funds, variation margin, and auction mechanisms — a structured default waterfall.
- **Transparency**: all trades are reported and visible — regulators see the market.
- **Standardization**: only standardized products are cleared — bespoke trades stay bilateral.

### 5.2.2 Which products are mandated?

The clearing mandate applies to **standardized** OTC derivatives:

- **Interest rate swaps**: vanilla IRS in major currencies — cleared since 2013 (US) / 2014 (EU).
- **Credit default swaps**: index CDS — cleared.
- **FX**: some NDFs — cleared in some jurisdictions.
- **Equity**: some index swaps.

Bespoke/exotic derivatives remain bilateral — they can't be cleared because they lack standardization.

### 5.2.3 The phase-in

The mandate phased in by asset class and entity size:

- **Phase 1**: largest dealers (2013–2014).
- **Phase 2**: smaller dealers, asset managers (2015–2016).
- **Phase 3**: smaller entities (2016–2017).
- **Phase 4**: non-financial corporates, remaining entities (2022–2025, still phasing).

## 5.3 Margin Requirements for Uncleared Trades

### 5.3.1 Variation margin (VM)

All covered entities must exchange **variation margin** daily on uncleared derivatives — the current MTM collateralized. VM is rehypothecable and follows CSA terms.

### 5.3.2 Initial margin (IM)

Covered entities above the threshold must exchange **initial margin** — segregated, non-rehypothecable collateral covering potential future exposure. IM is computed by SIMM (Chapter 09.07) or the schedule method.

### 5.3.3 The thresholds

- **Initial margin threshold**: $50mm (aggregated across all counterparties) — entities below this are exempt.
- **Variation margin**: no threshold — all covered entities must post VM.

### 5.3.4 The phase-in for IM

IM requirements phased in by entity size (2016–2022): largest entities first, smallest last. The $50mm threshold exempts smaller entities.

## 5.4 Trade Reporting

### 5.4.1 The reporting obligation

All OTC derivatives trades — cleared and uncleared — must be reported to a **trade repository** (DTCC, Regis-TR, etc.) within one business day. Regulators access the repository data to monitor systemic risk.

### 5.4.2 The data requirements

Reports include: counterparty IDs, trade details, notional, maturity, underlying, valuation, collateral. The data is used for systemic risk monitoring and market surveillance.

### 5.4.3 The impact

Trade reporting created a massive data infrastructure — trade repositories, reporting systems, data quality management. It also gave regulators unprecedented visibility into the derivatives market.

## 5.5 CCP Regulation

### 5.5.1 The CCP as a regulated entity

CCPs are regulated entities — they must meet capital, governance, and risk management standards (CPMI-IOSCO PFMI). Major CCPs: LCH (UK/EU), CME (US), ICE (US/EU), Eurex (EU), ASX (Australia), etc.

### 5.5.2 The CCP default waterfall

If a clearing member defaults, the CCP's default waterfall applies:

1. **Defaulter's margin**: the defaulting member's IM and VM are used first.
2. **Defaulter's default fund contribution**: the member's contribution to the mutualized default fund.
3. **CCP skin-in-the-game**: the CCP's own capital.
4. **Mutualized default fund**: contributions from all clearing members.
5. **Assessment powers**: the CCP can call additional contributions.
6. **Recovery/tearing up**: in extreme cases, the CCP can tear up positions.

### 5.5.3 The CCP risk

CCPs concentrate risk — a CCP failure would be systemic. Regulators require CCPs to be robust: high-quality collateral, conservative margin models, and recovery plans.

## 5.6 Impact on the Derivatives Market

### 5.6.1 Cleared vs. uncleared volumes

Cleared volumes grew dramatically — standardized IRS and CDS are now predominantly cleared. Uncleared volumes remain for bespoke products and exempt entities.

### 5.6.2 The margin cost

IM requirements increased the cost of derivatives — the "margin costs kill the trade" phenomenon. This drove compression, clearing, and product substitution.

### 5.6.3 The liquidity impact

Clearing improved liquidity for standardized products (netting, anonymity) but reduced flexibility (standardized terms only). The market bifurcated: liquid cleared products vs. bespoke bilateral.

### 5.6.4 The systemic benefit

Clearing reduced bilateral counterparty risk — the web of exposures that amplified 2008. Regulators believe the clearing mandate made the system safer, though CCP concentration risk is a new concern.

## 5.7 EMIR vs. Dodd-Frank

| Feature | EMIR (EU) | Dodd-Frank (US) |
|---|---|---|
| Clearing mandate | Yes | Yes |
| Margin rules | VM + IM | VM + IM |
| Trade reporting | Yes | Yes |
| CCP regulation | ESMA supervision | CFTC/SEC/Fed |
| Implementation | 2013–2025 | 2013–2025 |
| Extraterritoriality | Less | More (US rules apply globally) |

## 5.8 Summary

- **Clearing mandate**: standardized OTC derivatives must be cleared through CCPs — reduces bilateral counterparty risk.
- **Margin rules**: VM daily on all covered trades; IM (SIMM/schedule) for entities above $50mm threshold.
- **Trade reporting**: all derivatives reported to trade repositories within one business day.
- **CCP regulation**: CCPs are regulated; default waterfall protects the system.
- **Impact**: cleared volumes grew, margin costs rose, market bifurcated into cleared and bespoke.
