---
title: "Case Study — March 2020 COVID-19 Market Crash"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/04_MARCH_2020_COVID_CRASH.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
period: "Feb 19 – Mar 23, 2020 (peak to trough: 23 trading days)"
theme: "Pandemic shock, circuit breakers, liquidity crisis, Fed intervention, and quantitative risk failures."
---
# Case Study — March 2020 COVID-19 Market Crash

**Status:** Deep
**Period:** Feb 19 – Mar 23, 2020 (peak to trough: 23 trading days)
**Theme:** Pandemic shock, circuit breakers, liquidity crisis, Fed intervention, and quantitative risk failures.

---

## 1. Timeline and Scale

| Date | Event | Market Impact |
|------|-------|---------------|
| Feb 19 | S&P 500 peak (3,386) | Pre-crash high |
| Feb 24–28 | Italy lockdown fears | −12% in 4 days |
| Mar 9 | Oil price war + circuit breaker | −7.6% (2nd trigger) |
| Mar 11 | WHO pandemic declaration | −5.2% |
| Mar 12 | Circuit breaker (3rd) | −9.5% |
| Mar 16 | Fed cuts to 0–0.25% | −12% (worst day since 1987) |
| Mar 18 | Fed unlimited QE | Markets stabilize |
| Mar 23 | S&P 500 trough (2,237) | −34% from peak |
| Apr–Aug 2020 | Recovery | V-shaped in stocks |

---


## 2. Quantitative Analysis

### 2.1 Speed of Decline

- **Fastest bear market in history:** −34% in 23 trading days.
- **Compare:** 2008 took ~18 months; 1929 took ~2.5 years.
- **Volatility:** VIX peaked at 82.69 (Mar 16) — higher than 2008 (80.86).

### 2.2 VaR Failures

- **99% 1-day VaR** for diversified equity portfolio: ~2–3%.
- **Actual:** Multiple days with losses >5%, including −12% (Mar 16).
- **VaR exceptions:** ~15 days in March exceeded 99% VaR — Kupiec test would reject any model.

**Why models failed:**
- Historical windows (1–2 years) missed pandemic scenarios.
- Gaussian/Student-t assumptions underestimated tail dependence.
- Correlation between equities and bonds broke (both fell initially as investors liquidated everything).

### 2.3 Liquidity Crisis

- **Treasury market dysfunction:** Even US Treasuries saw spreads widen 10x; Fed intervened with unlimited QE.
- **Corporate bond spreads:** IG spreads widened from ~100bp to ~400bp; HY from ~400bp to ~1,100bp.
- **Money market:** Prime funds saw massive redemptions; Fed created facilities.
- **Repo market:** Haircuts increased; Fed expanded repo operations.

### 2.4 Fed Intervention Quantified

| Facility | Amount | Effect |
|----------|--------|--------|
| Rate cuts | 0–0.25% | Zero lower bound |
| QE | $700B+ Treasuries/MBS | Yield curve control |
| Corporate credit facilities | $750B | Stabilized IG/HY spreads |
| Municipal liquidity | $500B | Muni market support |
| Main Street Lending | $600B | Small business support |
| Foreign swap lines | Unlimited | Global dollar liquidity |
| Total | ~$2.3T | Prevented financial collapse |

---

## 3. Cross-Asset Correlations

### 3.1 Equity-Bond Correlation Breakdown

- **Normal:** Equities and bonds negatively correlated (flight to safety).
- **March 2020:** Both fell simultaneously as investors liquidated to raise cash.
- **Quantitative impact:** 60/40 portfolio lost ~20% (vs. typical ~10% in equity crashes).

### 3.2 Gold and Crypto

- **Gold:** Initially fell (liquidity demand) then rose; safe-haven bid returned by April.
- **Bitcoin:** Fell from ~$10k to ~$4k (−60%) in March; recovered to ~$12k by August — faster than equities.

---

## 4. Options and Volatility

- **VIX term structure:** Inverted sharply (front-month > back-month) — panic indicator.
- **SKEW index:** Rose to ~160 — extreme tail hedging demand.
- **Put-call ratio:** Record highs — maximum bearish positioning.
- **Volatility risk premium:** VIX − realized vol spread peaked at ~30 points — extreme fear.

---

## 5. Lessons

1. **Speed matters.** 23-day crash gave no time for gradual de-risking.
2. **Liquidity is king.** Even Treasuries froze; cash was the only safe asset initially.
3. **Central bank intervention works.** Fed's unlimited QE prevented depression.
4. **Correlation regimes change.** 60/40 failed; diversification must be dynamic.
5. **Pandemic risk is unhedgeable** with standard models; requires scenario analysis.

---

## 6. Quantitative Indicators

- **S&P 500 drawdown:** −34% (23 days).
- **VIX peak:** 82.69.
- **MOVE index:** ~160 (Treasury vol).
- **IG credit spread:** 100bp → 400bp.
- **HY credit spread:** 400bp → 1,100bp.
- **Fed balance sheet:** $4.2T → $7T+ (2020).
- **Dollar funding stress:** Cross-currency basis widened 50bp+.

---

## 7. References

- Baker et al. (2020), "The Unprecedented Stock Market Reaction to COVID-19," *Review of Asset Pricing Studies*.
- Akhtaruzzaman et al. (2020), "Global Financial Market Volatility During COVID-19," *Finance Research Letters*.
- IMF (2020), *Global Financial Stability Report* (April 2020).
- Fed (2020), *Monetary Policy Report* (June 2020).
