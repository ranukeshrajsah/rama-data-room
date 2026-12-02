---
title: "Case Study — GameStop Short Squeeze (2021)"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/07_GAMESTOP_SHORT_SQUEEZE.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
period: "Jan 13–28, 2021"
theme: "Retail coordination via Reddit, short interest >100%, gamma squeeze, and market structure abuse."
---
# Case Study — GameStop Short Squeeze (2021)

**Status:** Deep
**Period:** Jan 13–28, 2021
**Theme:** Retail coordination via Reddit, short interest >100%, gamma squeeze, and market structure abuse.

---

## 1. Background

GameStop (GME), a brick-and-mortar video game retailer, was a heavily shorted "meme stock" with ~140% short interest (more shares shorted than float). In January 2021, retail investors on Reddit's r/wallstreetbets coordinated buying, triggering a historic short squeeze.

---

## 2. The Squeeze Mechanics

### 2.1 Short Interest Setup

| Metric | Value (Jan 2021) |
|--------|------------------|
| Shares outstanding | ~70M |
| Shares traded (float) | ~50M |
| Short interest | ~140% of float |
| Short volume | ~50%+ of daily volume |

Short sellers had borrowed shares and sold them, betting on decline. With 140% short interest, shorts needed to buy back shares to cover — creating forced buying pressure.

### 2.2 Reddit Coordination

- r/wallstreetbets users identified GME as a short squeeze candidate.
- Posts gained millions of views; "diamond hands" vs. "paper hands" memes.
- Buying pressure from retail + options buying (calls) created gamma squeeze.

### 2.3 Gamma Squeeze Mechanics

- Retail bought deep OTM calls → dealers short calls → dealers hedged by buying shares.
- As stock rose, dealers bought more shares to maintain delta → accelerating buying.
- **Feedback loop:** Stock ↑ → dealers buy more → stock ↑ → more calls exercised → more buying.

---

## 3. Price Action

| Date | GME Close | Change | Volume |
|------|-----------|--------|--------|
| Jan 13 | $19.95 | — | 10M |
| Jan 25 | $76.79 | +134% | 50M+ |
| Jan 26 | $147.98 | +93% | 100M+ |
| Jan 27 | $347.51 | +135% | 200M+ |
| Jan 28 | $193.60 | −44% | 150M+ |
| Feb 10 | ~$53 | Peak reversal | — |

**Peak:** $483 intraday (Jan 28) — a ~2,400% gain from 2020 lows.

---

## 4. Quantitative Analysis

### 4.1 Short Squeeze Mathematics

- **Short interest:** 140% of float = 70M shares shorted on 50M float.
- **Forced covering:** Shorts must buy 70M shares; float is only 50M → structural shortage.
- **Borrow cost:** Skyrocketed to >100% annualized; many shorts couldn't borrow more.
- **Margin calls:** Brokers (Robinhood, etc.) raised margin requirements; retail couldn't buy more.

### 4.2 Options Gamma Exposure (GEX)

- Dealers were short calls → negative gamma → forced to buy as price rose.
- Estimated dealer gamma exposure: ~$500M+ buying pressure per 1% move.
- **Feedback loop:** Gamma squeeze amplified price moves beyond fundamentals.

### 4.3 Robinhood Controversy

- **Jan 28:** Robinhood restricted buying of GME, AMC, and other meme stocks.
- **Reason:** Clearinghouse (NSCC) required $3B+ collateral for settlement; Robinhood lacked capital.
- **Impact:** Retail couldn't buy; price crashed 44% that day.
- **Lawsuits:** Multiple class actions; congressional hearings.

---

## 5. Broader Meme Stock Phenomenon

| Stock | Peak Gain | Short Interest | Outcome |
|-------|-----------|----------------|---------|
| GME | +2,400% | 140% | Squeeze, then crash |
| AMC | +800% | 50% | Similar pattern |
| BBBY | +400% | 30% | Bankruptcy 2023 |
| KOSS | +1,000% | 40% | Dilution, crash |

---

## 6. Lessons

1. **Short interest is a risk factor.** >100% short interest = squeeze potential.
2. **Retail can coordinate.** Social media enables collective action.
3. **Options amplify moves.** Gamma squeezes create nonlinear price dynamics.
4. **Broker risk is real.** Clearinghouse collateral requirements can halt trading.
5. **Fundamentals don't matter in squeezes.** GME was dying; price was pure positioning.

---

## 7. References

- SEC (2021), *Staff Report on Equity and Options Market Structure Conditions in Early 2021*.
- Congressional testimony (Feb 2021), Robinhood CEO Vlad Tenev.
- Eaton, Green, Roseman, Wu (2021), "Retail Trader Sophistication and Stock Market Quality," *Journal of Financial Economics*.
- Welch (2022), "The Wisdom of the Robinhood Crowd," *Journal of Financial Economics*.
