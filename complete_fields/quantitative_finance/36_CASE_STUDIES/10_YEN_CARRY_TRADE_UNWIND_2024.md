---
title: "Case Study — Yen Carry Trade Unwind (August 2024)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/10_YEN_CARRY_TRADE_UNWIND_2024.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
date: "July–August 2024"
theme: "Carry trade crash, BoJ rate hike, risk-off cascade, and global deleveraging."
---
# Case Study — Yen Carry Trade Unwind (August 2024)

**Status:** Deep
**Date:** July–August 2024
**Theme:** Carry trade crash, BoJ rate hike, risk-off cascade, and global deleveraging.

---

## 1. Background

The yen carry trade — borrowing cheap JPY to invest in higher-yielding assets — had been a cornerstone of global macro for decades. By 2024, estimated carry trade positions exceeded $1 trillion. The trade worked as long as Japan's rates stayed near zero and the yen remained weak.

---

## 2. Setup

### 2.1 Interest Rate Differentials (July 2024)

| Currency | Policy Rate | 10y Yield |
|----------|-------------|-----------|
| JPY | 0.10% | ~1.0% |
| USD | 5.25–5.50% | ~4.2% |
| EUR | 4.25% | ~2.5% |
| AUD | 4.35% | ~4.5% |

**Carry:** Borrow JPY at ~0.1%, invest in USD/EUR/AUD at 4–5% → ~400–500bp annual carry.

### 2.2 Yen Weakness

- USD/JPY reached ~161 in July 2024 (multi-decade high).
- Japanese exporters benefited; importers hurt.
- BoJ under pressure to tighten; intervention risk rising.

---

## 3. The Unwind

### 3.1 Trigger Events

| Date | Event | Impact |
|------|-------|--------|
| Jul 11 | US CPI cooler than expected | Fed cut expectations rise |
| Jul 31 | BoJ hikes to 0.25% (first hike in 17 years) | JPY strengthens |
| Aug 2 | US jobs report weak | Recession fears; risk-off |
| Aug 5 | **Carry trade unwind accelerates** | Nikkei −12.4% (worst since 1987) |
| Aug 5 | USD/JPY 161 → 142 | −12% in days |

### 3.2 The Crash

- **Aug 5, 2024:** Nikkei 225 fell 4,451 points (−12.4%) — largest single-day drop since Oct 1987.
- **Global selloff:** S&P 500 −3%, Nasdaq −3.4%, VIX spiked to 65.
- **Yen surge:** USD/JPY fell 161 → 142 in ~2 weeks (−12%).
- **Deleveraging:** Carry trades unwound across FX, equities, credit.

---

## 4. Quantitative Analysis

### 4.1 Carry Trade Mechanics

**Typical trade:**
1. Borrow JPY at 0.1%.
2. Convert to USD at 161.
3. Invest in US Treasuries at 4.5%.
4. Annual carry: ~4.4% (440bp).
5. **Risk:** If USD/JPY falls 10% (yen strengthens), carry gains erased → forced liquidation.

**Leverage:** Many trades used 10–20x leverage via FX margin.

### 4.2 Unwind Dynamics

- **BoJ hike:** Signaled end of ultra-loose policy; yen expected to strengthen.
- **Positioning:** Extreme yen short positions (CFTC data showed record shorts).
- **Feedback loop:** Yen ↑ → carry trades lose → forced selling of risk assets → global risk-off → yen ↑ further.

### 4.3 VaR Failure

- **Historical VaR:** Carry trade returns had low volatility (~5%) for years.
- **Actual:** August 2024 saw ~15% drawdown in weeks — 3 sigma event.
- **Correlation breakdown:** JPY correlation with risk assets flipped from negative to positive in crisis.

### 4.4 Central Bank Response

| Action | Date | Effect |
|--------|------|--------|
| BoJ emergency meeting | Aug 7 | No immediate change; signaled caution |
| Fed comments | Aug | "One weak jobs report ≠ recession" |
| Markets stabilize | Aug 8+ | Carry trades partially rebuilt |

---

## 5. Broader Implications

### 5.1 Global Macro Regime Change

- **End of ZIRP era:** Japan's negative/zero rates (2016–2024) ended.
- **Carry trade diminished:** Lower rate differentials reduce carry attractiveness.
- **Yen as funding currency:** Less attractive → less yen carry → different global liquidity.

### 5.2 Quantitative Lessons

1. **Carry trades have crash risk.** Low vol for years, then sudden unwind.
2. **Positioning matters.** Record yen shorts = crowded trade = squeeze risk.
3. **Central bank divergence is dangerous.** Fed cutting while BoJ hiking = volatility.
4. **Leverage amplifies unwinds.** 10–20x leverage turned 12% FX move into global crisis.
5. **VaR misses regime changes.** Historical models failed; scenario analysis needed.

---

## 6. Quantitative Indicators

- **USD/JPY move:** 161 → 142 (−12%) in 2 weeks.
- **Nikkei drop:** −12.4% (Aug 5) — worst since 1987.
- **VIX spike:** 20 → 65 (3x in days).
- **Carry trade AUM:** Estimated $1T+ unwound partially.
- **JPY funding cost:** Rose from 0.1% to 0.25%+.

---

## 7. References

- BoJ (2024), *Monetary Policy Statement* (July 31).
- BIS (2024), *Annual Economic Report* (carry trade chapter).
- Menkhoff, Sarno, Schmeling, Schrimpf (2012), "Currency Momentum Strategies," *Journal of Financial Economics*.
- Brunnermeier, Nagel, Pedersen (2008), "Carry Trades and Currency Crashes," *NBER Macroeconomics Annual*.
