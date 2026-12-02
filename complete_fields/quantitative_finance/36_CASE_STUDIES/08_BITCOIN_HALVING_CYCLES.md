---
title: "Case Study — Bitcoin Halving Cycles"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/36_CASE_STUDIES/08_BITCOIN_HALVING_CYCLES.md
document_type: document
last_reviewed: 2026-11-30
status: Deep
period: "2009–present (four halvings)"
theme: "Supply shock, stock-to-flow, market cycles, and quantitative modeling of crypto."
---
# Case Study — Bitcoin Halving Cycles

**Status:** Deep
**Period:** 2009–present (four halvings)
**Theme:** Supply shock, stock-to-flow, market cycles, and quantitative modeling of crypto.

---

## 1. Halving Mechanics

Bitcoin's protocol halves the block reward every 210,000 blocks (~4 years):

| Halving | Date | Block | Reward Before | Reward After | Supply Inflation |
|---------|------|-------|---------------|--------------|------------------|
| #1 | Nov 28, 2012 | 210,000 | 50 BTC | 25 BTC | ~10% → ~5% |
| #2 | Jul 9, 2016 | 420,000 | 25 BTC | 12.5 BTC | ~5% → ~2.5% |
| #3 | May 11, 2020 | 630,000 | 12.5 BTC | 6.25 BTC | ~2.5% → ~1.25% |
| #4 | Apr 19, 2024 | 840,000 | 6.25 BTC | 3.125 BTC | ~1.25% → ~0.625% |

**Next halving:** ~2028 (reward → 1.5625 BTC).

---


## 2. Price Performance by Cycle

| Cycle | Halving | Pre-Halving Low | Post-Halving Peak | Peak Gain | Time to Peak |
|-------|---------|-----------------|-------------------|-----------|--------------|
| 1 | Nov 2012 | ~$12 | $1,163 (Nov 2013) | +9,600% | ~12 months |
| 2 | Jul 2016 | ~$650 | $19,783 (Dec 2017) | +2,900% | ~17 months |
| 3 | May 2020 | ~$8,600 | $69,000 (Nov 2021) | +700% | ~18 months |
| 4 | Apr 2024 | ~$60,000 | TBD | TBD | TBD |

**Pattern:** Each cycle shows diminishing returns (9,600% → 2,900% → 700%) as market cap grows.

---

## 3. Quantitative Models

### 3.1 Stock-to-Flow (S2F) Model

$$\text{S2F} = \frac{\text{Stock (circulating supply)}}{\text{Flow (annual issuance)}}$$

- Pre-halving S2F: ~25 (2016), ~50 (2020), ~100 (2024).
- Model predicts price $\propto$ S2F^3 (power law).

**Critique:** S2F is a valuation heuristic, not a pricing model; ignores demand, adoption, and monetary policy.

### 3.2 Metcalfe's Law

$$V \propto n^2$$

Network value proportional to square of users. Applied to BTC: price ∝ active addresses². Explains long-term growth but not short-term volatility.

### 3.3 Digital Gold / Inflation Hedge

- **Correlation with gold:** BTC–gold correlation ~0.3–0.5 in bull markets.
- **Correlation with equities:** Low (~0.1) pre-2020; rising (~0.4) in institutional era.
- **Correlation with DXY:** Negative in risk-off periods.

### 3.4 On-Chain Metrics

- **NVT ratio:** Network Value to Transactions; high = overvalued, low = undervalued.
- **MVRV:** Market Value to Realized Value; >3.5 = overheated, <1 = capitulation.
- **SOPR:** Spent Output Profit Ratio; >1 = profit-taking, <1 = capitulation.
- **Exchange flows:** Net inflows predict selling pressure; outflows = accumulation.

---

## 4. Institutional Adoption (2020–2024)

| Event | Impact |
|-------|--------|
| Tesla buys $1.5B BTC (Feb 2021) | Mainstream validation; price +20% |
| El Salvador legal tender (Sep 2021) | First country adoption |
| MicroStrategy $4B+ BTC | Corporate treasury adoption |
| BlackRock ETF approval (Jan 2024) | Institutional access; price surge |
| Spot BTC ETFs (Mar 2024) | $10B+ inflows in first month |

---

## 5. Quantitative Risks

1. **Halving is priced in?** Post-2020, halvings had muted price impact (efficient market hypothesis for crypto).
2. **Correlation rising:** BTC increasingly correlated with Nasdaq in risk-off events.
3. **Regulatory risk:** ETF approvals vs. potential bans; taxation; AML rules.
4. **Energy concerns:** Proof-of-work energy use → ESG pressure; Ethereum's PoS transition reduced energy ~99%.
5. **Volatility:** BTC 30-day realized vol ~60–80% vs. S&P 500 ~15–20%.

---

## 6. Lessons

1. **Supply shocks create cycles.** Halving = predictable supply reduction.
2. **Diminishing returns.** Each cycle's peak gain smaller as market cap grows.
3. **Institutional adoption changes dynamics.** ETFs, corporate treasuries reduce retail dominance.
4. **On-chain data is unique.** Transparency enables novel metrics (NVT, MVRV, SOPR).
5. **Not a safe haven (yet).** Correlation with risk assets rising; still too volatile for institutions.

---

## 7. References

- Nakamoto (2008), *Bitcoin: A Peer-to-Peer Electronic Cash System*.
- Hayes (2019), "Cryptoasset Valuations," *Blockchain Research Lab Working Paper*.
- CoinMetrics (2020–2024), *State of the Network* reports.
- Glassnode (2021), *Bitcoin: Digital Gold or Risk Asset?*
