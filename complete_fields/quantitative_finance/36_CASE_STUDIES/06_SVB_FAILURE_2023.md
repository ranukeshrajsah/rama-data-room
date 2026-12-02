---
title: "Case Study — Silicon Valley Bank Failure (2023)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/06_SVB_FAILURE_2023.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
date: "March 8–12, 2023"
theme: "Duration mismatch, uninsured deposits, social media bank run, and regulatory capture."
---
# Case Study — Silicon Valley Bank Failure (2023)

**Status:** Deep
**Date:** March 8–12, 2023
**Theme:** Duration mismatch, uninsured deposits, social media bank run, and regulatory capture.

---

## 1. Background

Silicon Valley Bank (SVB), founded 1983, was the 16th largest US bank ($209B assets) specializing in venture capital and tech startups. By 2022, it held ~$175B in deposits, ~90% uninsured (above FDIC $250k limit).

---








## 2. The Fatal Trade

### 2.1 Deposit Surge and Duration Mismatch

- **2020–2021:** Tech boom → deposit inflows doubled to $198B.
- **SVB's response:** Invested excess deposits in long-duration Treasuries and MBS.
- **Portfolio:** ~$91B in securities, average duration ~6 years.
- **Problem:** When rates rose, bond values fell; deposits remained sticky (startups had no alternative).

### 2.2 Interest Rate Shock

| Date | Event | 10y Treasury |
|------|-------|--------------|
| Dec 2021 | Fed begins tightening | ~1.5% |
| Mar 2023 | SVB collapse | ~3.9% |

**Bond losses:** SVB's securities portfolio lost ~$15B in unrealized losses by Q4 2022 (~10% of assets).

### 2.3 The Trigger

- **Mar 8, 2023:** SVB announced $1.8B capital raise + $21B securities sale at $1.8B loss.
- **Stock:** Fell 60%+ in one day.
- **Depositors:** Panic; ~$40B withdrawal requests by Mar 9.

---

## 3. Quantitative Analysis

### 3.1 Duration Risk

- **Duration exposure:** $91B securities × 6yr duration × ~2% rate rise = ~$10.9B loss.
- **Hedge ratio:** SVB had minimal interest rate hedges (unlike peers).
- **Liquidity coverage ratio (LCR):** Would have been <100% if measured properly; SVB was exempt from some rules as "Category IV" bank.

### 3.2 Uninsured Deposit Risk

- **90% uninsured deposits** vs. ~50% industry average.
- **FDIC insurance:** Only $250k per depositor per bank; startups had millions.
- **Bank run dynamics:** Social media + venture capital networks → fastest run in history ($40B in one day).

### 3.3 Regulatory Exemptions

- SVB was exempt from **Volcker Rule** (small trading book).
- **LCR exemption:** Category IV banks (<$250B assets) had reduced liquidity requirements.
- **Stress test exemption:** SVB below $100B threshold for annual stress tests.
- **Result:** Risks accumulated without regulatory check.

### 3.4 Contagion

| Bank | Assets | Failure Date | Cause |
|------|--------|--------------|-------|
| SVB | $209B | Mar 10 | Duration mismatch + bank run |
| Signature Bank | $110B | Mar 12 | Crypto exposure + run |
| First Republic | $229B | May 1 | Similar duration + run |
| Total | ~$550B | | Largest bank failures since 2008 |

---

## 4. Lessons

1. **Duration mismatch is fatal.** Long bonds + short deposits = negative convexity to rates.
2. **Uninsured deposits are hot money.** 90% uninsured = run risk.
3. **Regulatory exemptions have costs.** Category IV status enabled risk accumulation.
4. **Social media accelerates runs.** $40B in one day vs. weeks in 2008.
5. **Hedge interest rate risk.** SVB had no swaps/hedges; peers did.

---

## 5. Policy Response

- **FDIC systemic risk exception:** Backed all SVB deposits (not just $250k).
- **BTFP (Bank Term Funding Program):** Allowed banks to borrow at par value against underwater bonds — prevented fire sales.
- **Regulatory review:** Fed review criticized SVB supervision; proposed higher capital for Category IV banks.

---

## 6. Quantitative Indicators

- **SVB unrealized losses:** ~$15B (Q4 2022).
- **Deposit outflow:** $40B in one day (Mar 9).
- **Stock decline:** −60% on capital raise announcement.
- **BTFP usage:** ~$167B borrowed by banks.
- **Bank failures 2023:** 5 total (SVB, Signature, First Republic, Silvergate, Heartland Tri-State).

---

## 7. References

- Fed (2023), *Review of Federal Reserve Supervision and Regulation of Silicon Valley Bank*.
- FDIC (2023), *Options for Deposit Insurance Reform*.
- Congressional Research Service (2023), *The Failure of Silicon Valley Bank*.
- Barnea, He, Meyer (2023), "Silicon Valley Bank Failure: A Risk Management Failure," *Journal of Financial Stability*.
