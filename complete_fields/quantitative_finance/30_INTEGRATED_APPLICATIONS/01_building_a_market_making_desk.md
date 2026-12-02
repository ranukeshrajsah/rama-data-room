---
title: "01 — Building a Market-Making Desk: End-to-End Case Study"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/30_INTEGRATED_APPLICATIONS/01_building_a_market_making_desk.md
document_type: document
last_reviewed: 2026-11-30
business_model: "earn the bid–ask spread minus adverse-selection costs, inventory costs, and technology costs. Target gross margin: 2–4 bp of notional traded; net margin after costs: 0.5–1.5 bp."
---
# 01 — Building a Market-Making Desk: End-to-End Case Study

## 1.1 Situation and Mandate

You are hired to build a market-making desk at a mid-size electronic broker-dealer. The firm wants to provide liquidity in US large-cap equities and ETFs, targeting $500M notional daily volume within 18 months. The desk will quote continuously in ~300 symbols across NYSE and Nasdaq, using low-latency infrastructure co-located at the exchange data centers.

**Business model:** earn the bid–ask spread minus adverse-selection costs, inventory costs, and technology costs. Target gross margin: 2–4 bp of notional traded; net margin after costs: 0.5–1.5 bp.

## 1.2 Market Microstructure Analysis

### 1.2.1 Choosing the universe

Not all symbols are equally profitable to make markets in. Selection criteria:

- **Spread capture:** quoted spread must exceed estimated adverse-selection cost + required return on capital. For large-cap US equities, quoted spreads are 1–5 cents; for ETFs, 1–3 cents.
- **Volume:** need sufficient order flow to fill quotes; target symbols with >$50M daily dollar volume.
- **Volatility:** higher volatility → wider spreads but more adverse selection; sweet spot is moderate volatility.
- **Correlation:** prefer uncorrelated symbols to diversify inventory risk.
- **Regulatory:** ensure compliance with Reg NMS, exchange rules, and best-execution obligations.

**Worked selection:** screen 2,000 US-listed symbols; filter by ADV > $50M, quoted spread > 2 cents, and exclude hard-to-borrow names. Result: ~350 symbols qualify; select the top 300 by expected profitability.

### 1.2.2 Adverse selection estimation

The central problem in market making is **adverse selection**: informed traders pick off stale quotes. Estimate the cost empirically:

$$\text{adverse selection cost} = \mathbb{E}[\text{mid}_{t+\Delta} - \text{trade price} | \text{trade at bid}]$$

Using tick data, compute the average mid-price movement after trades at the bid/ask over horizons of 1ms to 1s. For liquid large-caps, adverse selection is typically 0.3–1.0 cents per share per side. This is the **minimum spread** needed to break even.

## 1.3 Quoting Strategy

### 1.3.1 Inventory-based skewing

The desk's position $q_t$ (in shares, normalized by ADV) drives quote skew. Following Avellaneda–Stoikov, the optimal reservation price is:

$$r_t = s_t - q_t \gamma \sigma^2 (T - t),$$

where $s_t$ is the mid-price, $\gamma$ is risk aversion, $\sigma$ is volatility, and $T-t$ is time to inventory flattening. When long, the reservation price is below mid → skew quotes down to encourage selling.

**Practical calibration:** $\gamma$ is set so that inventory stays within ±2% of ADV on average; $\sigma$ is estimated from 5-minute realized volatility.

### 1.3.2 Spread setting

The quoted half-spread $\delta$ combines three components:

$$\delta = \delta_{\text{base}} + \delta_{\text{vol}} + \delta_{\text{inv}},$$

- $\delta_{\text{base}}$: minimum profitable spread = adverse selection + capital charge + tech cost.
- $\delta_{\text{vol}}$: volatility adjustment — widen when volatility spikes (e.g., during macro releases).
- $\delta_{\text{inv}}$: inventory adjustment — widen on the side that increases inventory.

**Worked example:** for AAPL trading at $200 with 5-min vol of $0.15:
- Base spread: 1.0 cent (adverse selection 0.4 + capital 0.3 + tech 0.3).
- Vol adjustment: +0.5 cent (vol is 1.5× normal).
- Inventory: long 20k shares → widen ask by 0.3 cent, tighten bid by 0.3 cent.
- Quoted: bid $199.97 \times 500$, ask $200.03 \times 500$.

### 1.3.3 Order size and queue position

Quote size balances fill probability vs. inventory risk. In lit markets, queue position matters — orders at the front of the queue fill first but carry more adverse selection. Strategy:

- **Lit quotes:** 300–1,000 shares per side, sized to ~1–5% of typical displayed depth.
- **Hidden/iceberg:** additional size displayed in small lots to reduce signaling.
- **Dark pools:** route a fraction (~20%) of flow to dark venues to reduce market impact and adverse selection.

## 1.4 Technology Stack

### 1.4.1 Latency budget

Total round-trip latency target: **< 100 microseconds** for quoting decisions.

- **Market data:** direct feeds from CTA/UTP; parse and normalize in FPGA or optimized C++.
- **Decision engine:** pre-computed quoting tables updated on each market event; avoid branching in hot path.
- **Order gateway:** FIX protocol over microwave or fiber; co-located at NY4/NY5.
- **Risk checks:** pre-trade risk in hardware (FPGA) or inline C++; position limits, notional limits, kill switches.

### 1.4.2 Risk infrastructure

- **Pre-trade risk:** max position per symbol, max gross exposure, max daily loss, kill switch on latency breach.
- **Real-time P&L:** mark-to-market every 100ms; alert on drawdown > $50k.
- **Post-trade:** end-of-day reconciliation, transaction cost analysis (TCA), compliance reporting.

## 1.5 Risk Management

### 1.5.1 Inventory risk

Inventory $q_t$ accumulates when one side of the market is more active (e.g., after a news event). Controls:

- **Hard limits:** ±5% of ADV per symbol, ±$20M gross notional.
- **Time-based flattening:** reduce inventory by end of day; overnight risk charged at 2× intraday.
- **Hedging:** hedge residual inventory with index futures or ETFs (SPY, QQQ) in the closing auction.

### 1.5.2 Tail risk

Flash crashes and circuit breakers can strand inventory. Mitigations:

- **Volatility breakers:** widen quotes or pull quotes when 1-min realized vol > 3× median.
- **Event calendar:** reduce size or pull quotes around FOMC, CPI, earnings.
- **Stress testing:** simulate 2010 Flash Crash scenario; verify kill switches work.

## 1.6 Economics: Worked P&L Example

Assume the desk trades $500M notional/day across 300 symbols:

- **Gross spread capture:** 3.0 bp × $500M = $150k/day.
- **Adverse selection:** 1.0 bp × $500M = −$50k/day.
- **Inventory cost:** 0.5 bp × $500M = −$25k/day.
- **Technology/fees:** 1.0 bp × $500M = −$50k/day.
- **Net P&L:** $25k/day ≈ $6.5M/year on $500M daily volume.

Return on capital: if the desk risks $50M of capital, that's ~13% annualized — competitive but not spectacular. Scaling to $2B daily volume → ~$26M/year → ~50% ROE on $50M capital, which is the real target.

## 1.7 Launch Plan

| Phase | Timeline | Milestones |
|---|---|---|
| Build | Months 1–6 | Infra, risk, quoting engine live in simulation |
| Pilot | Months 7–9 | 50 symbols, $50M/day, tight risk limits |
| Scale | Months 10–15 | 300 symbols, $500M/day, full risk framework |
| Optimize | Months 16–18 | ML-based spread adjustment, dark pool routing |

**Key metrics:** fill rate, realized spread vs. quoted spread, adverse selection ratio, inventory turnover, P&L per symbol.

## 1.8 Lessons Learned

1. **Adverse selection is the whole game** — the desk lives or dies by its estimate of informed flow. Invest in the best tick-data infrastructure and the most sophisticated microstructure models.
2. **Technology is table stakes** — at this scale, 50μs of latency difference is the difference between profit and loss. Budget $5–10M for infrastructure.
3. **Risk management is not optional** — one flash crash can wipe out a year of profits. Kill switches and position limits are non-negotiable.
4. **Start small, scale fast** — pilot on 50 symbols before committing capital to 300.

## 1.9 References

- Avellaneda, M. and Stoikov, S. (2008), "High-Frequency Trading in a Limit Order Book," *Quantitative Finance*.
- Cartea, Á., Jaimungal, S., and Penalva, J. (2015), *Algorithmic and High-Frequency Trading*, Cambridge UP.
- Hasbrouck, J. (2007), *Empirical Market Microstructure*, Oxford UP.
- O'Hara, M. (1995), *Market Microstructure Theory*, Blackwell.
