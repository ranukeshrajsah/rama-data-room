---
title: "Regulatory Documents — US Regulation"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/38_REGULATORY_DOCUMENTS/02_US_REGULATION.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
scope: "Dodd-Frank, Volcker Rule, Reg NMS, Reg SHO, SR 11-7, CCAR, and related US securities/derivatives regulation."
---
# Regulatory Documents — US Regulation

**Status:** Deep
**Scope:** Dodd-Frank, Volcker Rule, Reg NMS, Reg SHO, SR 11-7, CCAR, and related US securities/derivatives regulation.

---

## 1. Dodd-Frank Wall Street Reform and Consumer Protection Act (2010)

### 1.1 Overview

Enacted July 2010 in response to 2008 crisis. ~848 pages; most comprehensive financial reform since Glass-Steagall repeal.

### 1.2 Key Provisions for Quant Finance

| Title | Topic | Quant Impact |
|-------|-------|--------------|
| Title VII | OTC derivatives | Swap reporting, clearing, execution |
| Title VIII | Payment/clearing/settlement | Systemically important FMUs |
| Title X | Consumer Financial Protection Bureau | CFPB for consumer products |
| Volcker Rule | Proprietary trading | Bank trading restrictions |

### 1.3 OTC Derivatives (Title VII)

- **Swap data repositories (SDRs):** All swaps must be reported.
- **Central clearing:** Standardized swaps must be cleared through CCPs.
- **Execution requirements:** Swaps subject to clearing must trade on SEF or DCM.
- **Margin requirements:** Uncleared swaps require variation + initial margin.
- **Position limits:** CFTC can impose limits on speculative positions.

### 1.4 Volcker Rule (Section 619)

Banks prohibited from:
- **Proprietary trading** in securities, derivatives, commodities.
- **Owning/controlling** hedge funds or private equity funds.
- **Sponsor** such funds (limited exceptions).

**Permitted activities:** Market making, underwriting, hedging, arbitrage (if customer-facing), treasury management.

**Quant impact:** Banks' prop desks shut; quant strategies must fit permitted activities; compliance burden high.

### 1.5 End-User Exception

Non-financial entities hedging commercial risk exempt from clearing; must notify CFTC.

---

## 2. Volcker Rule (Final Rule 2013)

### 2.1 Key Definitions

- **Proprietary trading:** Trading for bank's own account, not customer.
- **Market making:** Buying/selling as intermediary; must hold inventory briefly.
- **Underwriting:** Assisting issuer in securities distribution.
- **Hedging:** Risk-reducing trades; must be documented and monitored.

### 2.2 Compliance

- **CEO attestation:** Annual certification of compliance program.
- **Trading desk identification:** Each desk must be classified.
- **Volcker metrics:** P&L attribution, inventory turnover, customer-facing metrics.
- **Banned instruments:** Correlation trading (index arbitrage) restricted.

### 2.3 Quant Impact

- Statistical arbitrage desks at banks constrained.
- Correlation trading (index vs. single-name) effectively banned.
- Market making must be "customer-facing"; prop-style MM limited.
- Many quant strategies moved to hedge funds (lighter regulation).

---

## 3. Regulation NMS (2005)

### 3.1 Key Provisions

- **Order protection rule (Rule 611):** Prohibits trade-throughs of protected quotations.
- **Access rule (Rule 610):** Fair access to quotations.
- **Sub-penny rule:** Minimum tick size $0.01 for stocks ≥ $1.00.
- **Market data rules:** Consolidated tape, market data revenue allocation.

### 3.2 Quant Impact

- **HFT implications:** Order protection creates arbitrage opportunities; drives HFT.
- **Latency arbitrage:** Speed advantages exploit quote updates.
- **Fragmentation:** Multiple exchanges create complexity; Reg NMS tries to consolidate.

### 3.3 Proposed Updates

- **Tick size pilot:** 2016 pilot to test wider spreads on less-liquid stocks.
- **Consolidated audit trail (CAT):** Real-time trade reporting (implemented 2023).
- **Best execution:** SEC proposed best execution rules (2022).

---

## 4. Regulation SHO (2004)

### 4.1 Key Provisions

- **Locate requirement:** Must borrow/locate shares before short selling.
- **Close-out requirement:** Must close out fails-to-deliver within T+4.
- **Threshold securities:** Stocks with persistent fails subject to restrictions.
- **Disclosure:** Twice-monthly short interest reporting.

### 4.2 GameStop Context (2021)

- Short interest >100% highlighted Reg SHO gaps.
- Calls for reform: real-time short interest, locate reform.
- **Proposed:** Consolidated audit trail for short sales (CAT).

### 4.3 Quant Impact

- **Short selling constraints:** Borrow availability, cost, recall risk.
- **Short squeeze risk:** High short interest = squeeze potential.
- **Reg SHO data:** Short interest reports useful for quant models.

---

## 5. SR 11-7 — Model Risk Management (2011)

### 5.1 Overview

Federal Reserve/OCC supervisory guidance on model risk management. Applies to all banks using models for capital, pricing, or risk.

### 5.2 Key Requirements

| Component | Requirement |
|-----------|-------------|
| Model inventory | All models documented and catalogued |
| Validation | Independent validation before use |
| Ongoing monitoring | Performance monitoring, benchmarking |
| Governance | Model ownership, approval, change control |
| Documentation | Methodology, limitations, assumptions |
| Effective challenge | Independent challenge to development |

### 5.3 Quant Impact

- **All quant models must be validated** before production use.
- **Documentation burden:** Significant; must describe methodology, data, limitations.
- **Model changes:** Material changes require re-validation.
- **Validation frequency:** Annual for high-risk models; more frequent for critical.
- **Backtesting:** Required; must demonstrate model performance.

### 5.4 SR 11-7 vs. Basel Model Risk

- **SR 11-7:** US-specific; applies to all Fed-regulated banks.
- **Basel:** Pillar 2 requires model risk management; less prescriptive.
- **FRTB:** Adds PLAT (P&L attribution test) for market risk models.

---

## 6. Comprehensive Capital Analysis and Review (CCAR)

### 6.1 Overview

Annual stress test for large banks (> $100B assets). Fed administers; determines capital adequacy under stress.

### 6.2 Process

1. **Scenario selection:** Fed provides macro scenarios (baseline, adverse, severely adverse).
2. **Bank projections:** Banks project losses, revenues, capital under scenarios.
3. **Fed review:** Fed reviews and adjusts projections.
4. **Capital decision:** Banks must maintain minimum ratios under stress.
5. **Capital distribution:** Limits on dividends/buybacks if capital insufficient.

### 6.3 Quant Impact

- **Stress testing models:** Must project losses under adverse scenarios.
- **Scenario analysis:** Required for all material risk types.
- **Capital planning:** Must maintain capital through stress.
- **Model validation:** Stress models subject to SR 11-7.

### 6.4 CCAR vs. Basel Stress Testing

- **CCAR:** US-specific; annual; Fed-administered.
- **Basel:** Pillar 2 requires stress testing; less prescriptive.
- **EBA stress test:** EU equivalent; biennial.

---

## 7. Other US Regulations

### 7.1 Investment Advisers Act (1940)

- **Registration:** Investment advisers must register with SEC/SEC.
- **Fiduciary duty:** Must act in clients' best interest.
- **Quant impact:** Algorithmic trading strategies must be disclosed; performance reporting.

### 7.2 Investment Company Act (1940)

- **Mutual funds/ETFs:** Registration, disclosure, custody.
- **Quant impact:** ETF creation/redemption mechanics; index tracking.

### 7.3 Securities Act (1933) / Exchange Act (1934)

- **Disclosure:** Registration statements, periodic reports.
- **Anti-fraud:** Rule 10b-5; insider trading.
- **Quant impact:** Alternative data legality; insider trading compliance.

### 7.4 Commodity Exchange Act (CEA)

- **CFTC jurisdiction:** Derivatives, swaps, futures.
- **Position limits:** Speculative position limits.
- **Quant impact:** Commodity trading strategies; position limits compliance.

### 7.5 Dodd-Frank Title IX — Investor Protection

- **Fiduciary standard:** Brokers must act in clients' best interest (Reg BI).
- **Quant impact:** Best execution requirements; conflict of interest disclosures.

---

## 8. US vs. EU Regulatory Comparison

| Feature | US (Dodd-Frank) | EU (MiFID II/EMIR) |
|---------|-----------------|-------------------|
| OTC derivatives | Clearing, reporting | Clearing, reporting |
| Proprietary trading | Volcker Rule | No equivalent |
| Best execution | Reg NMS, Reg BI | MiFID II RTS 27/28 |
| Research | No unbundling mandate | Research unbundling |
| Market abuse | Rule 10b-5, Reg SHO | MAR |
| Capital | Basel III + CCAR | CRR/CRD + SREP |
| Stress testing | CCAR | EBA stress test |

---

## 9. Implementation Timeline

| Regulation | Effective | Key Dates |
|------------|-----------|-----------|
| Reg NMS | 2005 | Order protection, access rules |
| Reg SHO | 2004 | Locate, close-out |
| Dodd-Frank | 2010 | Enacted; rules phased 2011–2020 |
| Volcker Rule | 2013 | Final rule; compliance 2015 |
| SR 11-7 | 2011 | Effective immediately |
| CCAR | 2009– | Annual cycle |
| Reg BI | 2019 | Best interest standard |
| CAT | 2023 | Consolidated audit trail |

---

## 10. Quantitative Impact Summary

| Regulation | Affected Models | Compliance Cost | Business Impact |
|------------|-----------------|-----------------|-----------------|
| Volcker Rule | Prop trading, stat arb | High | Banks exit prop; hedge funds grow |
| SR 11-7 | All risk/pricing models | High | Validation overhead; model inventory |
| Dodd-Frank clearing | Counterparty risk, XVA | Medium | Clearing mandates; CVA changes |
| Reg NMS | HFT, execution algos | Medium | Latency arms race; Reg NMS compliance |
| Reg SHO | Short selling strategies | Medium | Borrow constraints; squeeze risk |
| CCAR | Stress models, capital planning | High | Scenario analysis; capital buffers |
| Reg BI | Best execution | Medium | Execution quality reporting |

---

## 11. References

- Dodd-Frank Act (2010), Public Law 111-203.
- Volcker Rule Final Rule (2013), 12 CFR Part 44.
- Reg NMS (2005), 17 CFR Part 242.
- Reg SHO (2004), 17 CFR Part 242.
- SR 11-7 (2011), Federal Reserve/OCC.
- CCAR (annual), Federal Reserve.
- SEC Reg BI (2019), 17 CFR Part 240.
