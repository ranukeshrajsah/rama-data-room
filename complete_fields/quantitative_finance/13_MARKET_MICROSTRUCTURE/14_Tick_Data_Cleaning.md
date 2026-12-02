---
title: "14. Tick Data, LOB Reconstruction, and Data Cleaning"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/13_MARKET_MICROSTRUCTURE/14_Tick_Data_Cleaning.md
document_type: document
last_reviewed: 2026-11-30
---
# 14. Tick Data, LOB Reconstruction, and Data Cleaning

## 14.1 The Tick-Data Problem

Microstructure research and HFT backtesting require **tick-by-tick data**: every order submission, cancellation, modification, and execution at nanosecond-to-millisecond resolution. Sources:

- **Direct feeds:** proprietary exchange feeds (ITCH for Nasdaq, OUCH/Pillar for NYSE, FIX for others) — full order-level detail, highest cost and complexity.
- **Consolidated feeds:** CTA/UTP (U.S. equities), OPRA (options) — trades and NBBO quotes, slower and less granular.
- **Commercial vendors:** TAQ (WRDS/CRSP), Bloomberg, Refinitiv, Polygon.io, Databento — cleaned and standardized but lossy.

### 14.1.1 Data Granularity Levels

| Level | Content | Use |
|---|---|---|
| Level 1 | Best bid/ask + trades | Spread, short-horizon alpha |
| Level 2 | Aggregated depth per price | Book shape, imbalance |
| Level 3 | Order-level (order IDs) | Queue position, cancel analysis |
| Tick-by-tick | Every event with timestamps | Full LOB reconstruction |

## 14.2 LOB Reconstruction from Message Feeds

Reconstructing the LOB from a message stream requires processing events in sequence:

1. **Order Add:** insert order at price/side with queue position.
2. **Order Cancel:** remove by order ID; adjust queue.
3. **Order Execute:** reduce quantity; if full, remove; record trade.
4. **Order Replace:** cancel + add at new price (some feeds report natively).
5. **Trade Print:** record execution (may or may not map to book orders depending on feed).

The reconstructed state must be validated: total bid volume = total ask volume (for continuous markets), spread ≥ 0, no negative quantities.

### Worked example: reconstructing a book snapshot

Messages (simplified):

```
t=1  ADD BUY  100.00 × 500  order_id=A1
     ADD BUY  100.00 × 300  order_id=A2   → bid queue: [A1(500), A2(300)]
t=2  ADD SELL 100.01 × 800  order_id=B1   → ask: [B1(800)]
t=3  EXEC BUY 100.01 × 400  order_id=B1   → B1 residual 400; trade @100.01
t=4  CANCEL A1                           → bid queue: [A2(300)]
t=5  ADD SELL 100.01 × 200  order_id=B2   → ask: [B1(400), B2(200)]
```

Book at t=5: bid 100.00×300, ask 100.01×600. Spread = $0.01.

## 14.3 Data Cleaning: Common Problems and Fixes

### 14.3.1 Timestamp Issues

- **Clock drift:** exchange timestamps vs. receipt timestamps differ; use exchange timestamps for sequencing, receipt for latency measurement.
- **Timestamp granularity:** some feeds give microseconds, others nanoseconds; normalize.
- **Out-of-order messages:** multicast feeds can deliver out of order; use sequence numbers to reorder.
- **Duplicate messages:** retransmissions create duplicates; deduplicate by sequence number.

### 14.3.2 Price and Quantity Anomalies

- **Bad ticks:** prices at 0, negative, or absurdly far from market; filter by deviation threshold (e.g., >10× median spread).
- **Zero-quantity orders:** some feeds report qty=0 as cancels; interpret correctly.
- **Crossed/locked markets:** bid > ask (crossed) or bid = ask (locked) occur transiently; handle per venue rules.
- **Clearly erroneous executions:** exchanges break trades; remove or flag them.

### 14.3.3 Missing Data

- **Feed gaps:** connection drops lose messages; detect via sequence-number gaps and resynchronize.
- **Symbol changes:** ticker changes, mergers; maintain symbol master.
- **Halt/resume:** trading halts create gaps; mark and handle separately.

## 14.4 Trade Signing

Consolidated feeds report trades without aggressor side. The **Lee–Ready (1991)** algorithm signs trades:

1. If trade price > midpoint → buy; < midpoint → sell.
2. If = midpoint → **tick test:** compare to previous trade price; uptick = buy, downtick = sell.

Modern alternatives: exchange-provided aggressor flags (Nasdaq TotalView), quote-rule refinements, and ML classifiers (Ellul et al.). Signing accuracy ~85–90% for equities.

## 14.5 Storage and Processing at Scale

Tick data volumes are enormous: a liquid stock generates ~1–10 GB/day of messages; 5,000 U.S. stocks → terabytes/day. Strategies:

- **Columnar formats:** Parquet, Arrow for analytics; compressed binary for raw feeds.
- **Partitioning:** by date/symbol for parallel processing.
- **Sampling:** for research, sample to 1-second or 1-minute bars; for backtesting, use full tick.
- **Cloud/HPC:** distributed processing (Spark, Dask) for large-scale studies.

## 14.6 Quality Assurance

Validate data before research:

- **Reconciliation:** reconstructed book volume vs. reported aggregate depth.
- **Spread distribution:** should concentrate at tick multiples.
- **Trade-sign balance:** buy/sell ratio should be plausible (~50/50 over long windows).
- **Known events:** verify halts, auctions, and corporate actions appear correctly.

## 14.7 Worked Example: Cleaning a Message Stream

Raw feed for a stock on a volatile day shows:

- Sequence gap at t=14:32:17 (missed 200 messages) → resync by requesting snapshot.
- Price 0.01 trade at t=14:33:01 → bad tick (stock trading at $50), remove.
- Crossed market at t=14:33:45 (bid 50.05 > ask 50.03) for 12ms → transient, keep but flag.
- Duplicate message at t=14:34:02 (same seq_num as t=14:34:01) → drop duplicate.

After cleaning, book reconstruction is consistent and spread distribution is normal.

## 14.8 Summary

Tick data is the raw material of microstructure research. Reconstruction requires careful event sequencing, cleaning handles timestamps/anomalies/missing data, and trade signing enables order-flow analysis. Data quality is prerequisite to all empirical work in Chapters 4–13 and to realistic backtesting in Chapter 16.

## 14.9 Data Sources: A Detailed Comparison

### 14.9.1 Direct Exchange Feeds

- **Nasdaq ITCH/OUCH:** full order-level detail for Nasdaq-listed stocks; multicast UDP; ~$10k/month per feed.
- **NYSE Pillar/OUCH:** NYSE, NYSE American, NYSE Arca, NYSE National; similar granularity.
- **Cboe:** BZX, BYX, EDGX, EDGA feeds.
- **MIAX:** equities and options.

Direct feeds provide **order-level** data (order IDs, queue positions) — essential for queue-position modeling and HFT backtesting. Cost and complexity are high: proprietary formats, multicast handling, sequence-number management.

### 14.9.2 Consolidated Feeds

- **CTA/UTP:** consolidated tape for NYSE/Nasdaq-listed stocks — trades and NBBO quotes; slower than direct feeds; cheaper.
- **OPRA:** consolidated options feed — trades and quotes for all U.S. options.
- **FINRA TRF: off-exchange trades (internalized, dark pool) reported to consolidated tape.

Consolidated feeds are the regulatory benchmark but lack depth and order-level detail.

### 14.9.3 Commercial Vendors

- **TAQ (WRDS/CRSP):** cleaned TAQ data for research; daily files; ~$5k–$20k/year academic.
- **Bloomberg/Refinitiv:** real-time + historical; expensive; good for manual analysis.
- **Polygon.io, Databento, DxFeed:** modern APIs; pay-per-use or subscription; good for quant research.
- **Kibot, FirstRate:** historical tick data vendors.

### 14.9.4 Choosing a Source

| Need | Recommended source |
|---|---|
| HFT backtesting | Direct feeds (ITCH/OUCH) |
| Academic research | TAQ, WRDS |
| Real-time trading | Direct feeds + consolidated |
| Options | OPRA + direct |
| Cost-sensitive | Polygon, Databento |

## 14.10 Data Cleaning: Detailed Procedures

### 14.10.1 Timestamp Harmonization

- **Exchange timestamps:** when the event occurred at the exchange — use for sequencing.
- **Receipt timestamps:** when your system received it — use for latency measurement.
- **Clock drift:** exchange and local clocks differ; use PTP (Precision Time Protocol) for sub-microsecond sync.
- **Granularity:** normalize to common units (nanoseconds recommended).

### 14.10.2 Sequence Number Management

Multicast feeds deliver messages with sequence numbers. Handle:

- **Gaps:** missed messages — detect via sequence discontinuity; resync via snapshot.
- **Duplicates:** retransmissions — deduplicate by sequence number.
- **Out-of-order:** network reordering — buffer and reorder by sequence number.

### 14.10.3 Price/Quantity Validation

- **Bad ticks:** prices at 0, negative, or >10× median spread from market — filter.
- **Zero quantity:** some feeds report qty=0 as cancels — interpret correctly.
- **Crossed markets:** bid > ask — transient; flag but keep for analysis.
- **Clearly erroneous:** exchanges break trades — remove or flag.

### 14.10.4 Missing Data Handling

- **Feed gaps:** connection drops — detect via sequence gaps; resync.
- **Symbol changes:** ticker changes, mergers — maintain symbol master.
- **Halts:** trading halts — mark and handle separately.
- **Corporate actions:** splits, dividends — adjust prices.

## 14.11 Storage and Processing at Scale

Tick data volumes are enormous:

- **Per stock:** ~1–10 GB/day of messages.
- **5,000 U.S. stocks:** terabytes/day.
- **Options:** OPRA generates ~1 TB/day.

Strategies:

- **Columnar formats:** Parquet, Arrow for analytics; compressed binary for raw.
- **Partitioning:** by date/symbol for parallel processing.
- **Sampling:** for research, sample to 1-second or 1-minute bars; for backtesting, full tick.
- **Distributed processing:** Spark, Dask for large-scale studies.
- **Cloud storage:** S3/GCS for archival; hot storage for recent data.

## 14.12 Quality Assurance Checklist

Before research, validate:

- [ ] Sequence numbers contiguous (or gaps explained).
- [ ] No duplicate messages.
- [ ] Prices within plausible range.
- [ ] Quantities non-negative.
- [ ] Spread distribution concentrated at tick multiples.
- [ ] Trade-sign balance plausible (~50/50).
- [ ] Known events (halts, auctions) appear correctly.
- [ ] Reconstructed book consistent (bid < ask, volumes match).

## 14.13 Summary (Extended)

Tick data is the raw material of microstructure research. Sources range from direct exchange feeds (order-level, expensive) to consolidated feeds (trades+quotes, cheaper) to commercial vendors (cleaned, standardized). Cleaning handles timestamps, sequence numbers, anomalies, and missing data. Storage at scale requires columnar formats and distributed processing. Data quality is prerequisite to all empirical work.

## References

- Hasbrouck, J. (2007). *Empirical Market Microstructure*. Oxford University Press.
- Lee, C. M. C., & Ready, M. J. (1991). Inferring trade direction from intraday data. *Journal of Finance*.
- Gould, M. D., & Bonart, J. (2016). Queue imbalance as a one-tick-ahead price predictor. *JEDC*.
- Cont, R., Stoikov, S., & Talreja, R. (2010). A stochastic model for order book dynamics. *Operations Research*.
- Databento, TAQ, and exchange direct-feed documentation (ITCH, OUCH, Pillar, FIX).
