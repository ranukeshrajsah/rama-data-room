---
title: "Case Study — Flash Crash of May 6, 2010"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/03_FLASH_CRASH_2010.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
date: "May 6, 2010, 14:32–14:45 ET (~13 minutes)"
theme: "High-frequency trading, liquidity withdrawal, stub quotes, and market structure fragility."
---
# Case Study — Flash Crash of May 6, 2010

**Status:** Deep
**Date:** May 6, 2010, 14:32–14:45 ET (~13 minutes)
**Theme:** High-frequency trading, liquidity withdrawal, stub quotes, and market structure fragility.

---

## 1. Event Summary

- **Dow Jones:** Dropped ~998 points (~9%) intraday, then recovered most within minutes.
- **S&P 500 E-mini futures:** Fell ~5% in minutes.
- **Volume:** ~20x normal in affected names.
- **Affected:** ~20,000 trades later canceled; dozens of securities traded at $0.01 or $100,000.

---

## 2. Timeline

| Time (ET) | Event |
|-----------|-------|
| 14:32 | Sell-side algo from Waddell & Reed executes large E-mini sell order (~75,000 contracts) |
| 14:32:47 | E-mini drops ~5% in ~4 minutes |
| 14:33–14:40 | HFT firms pull quotes; liquidity evaporates |
| 14:41 | Stub quotes ($0.01, $100,000) executed |
| 14:42 | NYSE pauses some stocks; circuit breakers trigger |
| 14:45 | Prices recover; regulators begin investigation |

---

## 3. Quantitative Analysis

### 3.1 The Trigger

Waddell & Reed's sell algorithm executed a large E-mini S&P futures order (~4% of daily volume) using a volume-participation strategy. As the algo sold into a thinning market:

- HFT market makers widened spreads or withdrew entirely.
- Liquidity providers' inventory limits were hit.
- Stop-loss orders triggered cascading sells.

### 3.2 Stub Quotes and Broken Price Discovery

- NYSE designated market makers' quotes were replaced by "stub quotes" at $0.01 (bid) or $100,000 (ask).
- These were meant as placeholders, not executable prices.
- But with liquidity gone, stub quotes became the only quotes → executed.
- **Result:** Accenture traded at $0.01; Apple at $100,000 (later canceled).

### 3.3 HFT Withdrawal Dynamics

High-frequency firms:
- Held inventory for milliseconds.
- Used order book imbalance signals to predict direction.
- When the market moved against them, they pulled quotes simultaneously.

**Quantitative model:** Avellaneda–Stoikov reservation price $r = s - q\gamma\sigma^2(T-t)$ — as inventory $q$ exploded, reservation prices moved far from mid, effectively withdrawing liquidity.

### 3.4 Circuit Breakers

- **Single-stock circuit breakers:** Triggered at 10%, 20%, 30% moves (LULD bands).
- **Market-wide circuit breakers:** S&P 500 dropped 5% → Level 1 halt (not triggered because futures led, cash lagged).
- **Post-flash-crash:** SEC implemented LULD (Limit Up-Limit Down) bands in 2013.

---

## 4. Regulatory Response

| Action | Date | Effect |
|--------|------|--------|
| Stub quote ban | 2010 | Prohibited clearly erroneous stub quotes |
| Single-stock circuit breakers | 2010 | 10-min halts at ±10% |
| LULD bands | 2013 | Continuous limit bands around reference price |
| Market access rule | 2010 | Broker-dealers must have risk controls |
| Clearly erroneous rules | 2010 | Easier trade cancellations |

---

## 5. Lessons for Quantitative Finance

1. **Liquidity is endogenous.** Models assuming constant liquidity fail in stress.
2. **HFT can amplify moves.** Quote withdrawal creates feedback loops.
3. **Circuit breakers are imperfect.** They slow but don't prevent crashes.
4. **Order book signals matter.** Imbalance and depth predict short-term moves.
5. **Execution algorithms need circuit breakers.** Volume-participation algos can be dangerous in thin markets.

---

## 6. Quantitative Indicators

- **E-mini futures volume:** ~3M contracts in 5 minutes (vs. ~500k normal).
- **Bid-ask spreads:** Widened from ~0.01% to ~1%+ in affected names.
- **Depth:** Top-of-book depth fell ~90% in seconds.
- **Canceled trades:** ~20,000 trades totaling ~$1T notional canceled.

---

## 7. References

- CFTC-SEC (2010), *Findings Regarding the Market Events of May 6, 2010*.
- Kirilenko et al. (2017), "The Flash Crash: High-Frequency Trading in an Electronic Market," *Journal of Finance* 72(3).
- Menkveld (2013), "High Frequency Trading and the New Market Makers," *Journal of Financial Markets*.
- Easley, López de Prado, O'Hara (2011), "The Microstructure of the Flash Crash," *Journal of Portfolio Management*.
