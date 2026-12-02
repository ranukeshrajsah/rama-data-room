---
title: "Case Study — Archegos Capital Collapse (2021)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/05_ARCHERGOS_COLLAPSE.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
date: March 2021
theme: "Total return swaps, hidden leverage, family office opacity, and prime brokerage risk."
---
# Case Study — Archegos Capital Collapse (2021)

**Status:** Deep
**Date:** March 2021
**Theme:** Total return swaps, hidden leverage, family office opacity, and prime brokerage risk.

---

## 1. Background

Archegos Capital Management, founded by Bill Hwang (ex-Tiger Asia), was a ~$20B family office using total return swaps (TRS) to take concentrated positions in Chinese ADRs and US tech stocks. Unlike hedge funds, family offices face lighter regulation (no 13F, no leverage limits).

---






## 2. The Trade Structure

### 2.1 Total Return Swaps

- Archegos entered TRS with prime brokers (Credit Suisse, Nomura, Goldman Sachs, UBS, Morgan Stanley).
- TRS payoff: broker owns the shares; Archegos receives total return (dividends + price appreciation) minus financing cost.
- **Key feature:** Archegos did not own shares → no disclosure, no 13F filing, hidden leverage.

### 2.2 Concentrated Positions

| Stock | Archegos Exposure (est.) | % of Float |
|-------|-------------------------|------------|
| ViacomCBS (VIAC) | ~$10B+ | ~10%+ |
| Tencent (TCEHY) | ~$10B+ | Significant |
| Discovery (DISCA) | ~$3B | ~5% |
| Baidu (BIDU) | ~$3B | ~5% |
| GSX Techedu | ~$1B | >20% |
| Faraday Future | ~$1B | ~40% |

### 2.3 Leverage

- Reported AUM: ~$20B.
- Estimated derivative notional: **>$100B** (5x+ leverage).
- Concentration: Top 10 positions = ~80% of book.

---

## 3. Collapse Sequence

| Date | Event | Impact |
|------|-------|--------|
| Mar 22 | VIAC secondary offering announced | Stock drops 9% after hours |
| Mar 23 | VIAC falls 20%+ | Margin calls begin |
| Mar 24 | ViacomCBS plunges 30%+ | Archegos forced to sell |
| Mar 25–26 | Forced liquidation | ~$20B positions unwound at losses |
| Mar 26 | Banks announce losses | CS $5.5B, Nomura $2.9B, MS $911M |

---

## 4. Quantitative Analysis

### 4.1 Hidden Leverage and Margin Spirals

- Prime brokers' margin models assumed diversification; Archegos's concentrated book violated this.
- As positions fell, margin calls increased; Archegos could not post collateral → forced sales.
- Forced sales depressed prices further → margin calls increased → death spiral.

### 4.2 VaR Failure

- Archegos likely used historical VaR with 1–2 year windows.
- Concentrated positions in volatile Chinese ADRs → actual losses far exceeded VaR.
- **No diversification benefit** in reality despite apparent diversification across names.

### 4.3 Cross-Broker Information Asymmetry

- Each prime broker saw only its own TRS exposure.
- Archegos spread positions across 5+ brokers → no single broker saw total exposure.
- **Result:** Each broker's margin model was correct *given its information* but wrong *in aggregate*.

### 4.4 Prime Broker Losses

| Bank | Loss | Cause |
|------|------|-------|
| Credit Suisse | $5.5B | Largest TRS exposure; forced liquidation |
| Nomura | $2.9B | Similar; market-making losses |
| Morgan Stanley | $911M | Sold positions to CS/Nomura at discount |
| UBS | ~$774M | Unwound positions |
| Goldman Sachs | ~$400M | Quick exit; smaller loss |

**Total bank losses: ~$10B.**

---

## 5. Regulatory Response

| Action | Response |
|--------|----------|
| Family office rules | SEC proposed stricter oversight; no 13F exemption changes yet |
| TRS reporting | CFTC/SEC reviewing swap reporting gaps |
| Prime broker rules | Enhanced margin, concentration limits, cross-broker visibility |
| Archegos indictment | SEC charged Hwang with fraud (2022); criminal charges |

---

## 6. Lessons

1. **Hidden leverage is dangerous.** TRS and other derivatives can hide exposure.
2. **Family offices are not immune.** Lighter regulation ≠ lighter risk.
3. **Concentration kills.** 80% in 10 names = single bet on Chinese ADRs.
4. **Prime brokers need cross-counterparty view.** Siloed risk models fail.
5. **Margin spirals are real.** Forced selling creates self-reinforcing losses.

---

## 7. References

- SEC (2022), *In the Matter of Hwang and Archegos Capital Management*.
- KPMG (2021), *Archegos Capital Management Post-Mortem*.
- Senate PSI (2021), *Hearing on Archegos Collapse*.
- Zingales (2021), "Archegos and the Dangers of Hidden Leverage," *ProMarket*.
