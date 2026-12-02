---
title: "15 — Real-Time Analytics"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/15_REAL_TIME_ANALYTICS.md
document_type: document
last_reviewed: 2026-11-30
---
# 15 — Real-Time Analytics

## 15.1 Real-time vs. batch analytics

**Batch analytics** processes data in discrete batches — hourly, daily, or on-demand. **Real-time analytics** processes data continuously as it arrives — sub-second to seconds latency.

**In finance, real-time analytics enables:**
- Real-time risk monitoring (VaR, exposure limits).
- Real-time P&L calculation.
- Real-time trading signals.
- Real-time fraud detection.
- Real-time dashboards.


## 15.2 Real-time analytics architecture

```
Data sources → Stream processing → Real-time store → Dashboards/APIs
     │              (Flink/Kafka)      (Redis/kdb+)      (WebSocket)
     │
     └──→ Batch pipeline → Data warehouse → Historical analytics
```

**Key components:**
- **Stream ingestion:** Kafka, Kinesis, Pub/Sub.
- **Stream processing:** Flink, Spark Streaming, kdb+ tick.
- **Real-time store:** Redis, kdb+, TimescaleDB, ClickHouse.
- **Visualization:** Grafana, custom dashboards, WebSocket APIs.

## 15.3 Stream processing patterns

### 15.3.1 Windowed aggregations

Compute aggregates over sliding or tumbling windows:

- **Tumbling windows:** fixed-size, non-overlapping — 1-minute bars.
- **Sliding windows:** fixed-size, overlapping — moving averages.
- **Session windows:** gap-based — trading sessions.

**Example (Flink SQL):**
```sql
SELECT symbol,
       TUMBLE_START(rowtime, INTERVAL '1' MINUTE) AS window_start,
       SUM(price * quantity) AS total_value,
       COUNT(*) AS trade_count
FROM trades
GROUP BY symbol, TUMBLE(rowtime, INTERVAL '1' MINUTE)
```

### 15.3.2 Joins

Join streams with other streams or static tables:

- **Stream-stream join:** join two streams on a key within a time window.
- **Stream-table join:** enrich stream with reference data.
- **Stream-dimension join:** join stream with slowly changing dimension.

### 15.3.3 Complex event processing (CEP)

Detect patterns in streams:

- **Pattern matching:** detect sequences (buy → sell → buy).
- **Anomaly detection:** detect unusual patterns (volume spikes, price jumps).
- **Correlation:** detect correlated events across streams.

## 15.4 Real-time stores

### 15.4.1 Redis

- **Sub-millisecond latency:** fastest database.
- **Data structures:** strings, hashes, lists, sets, sorted sets, streams.
- **Use cases:** real-time features, caching, session stores, pub/sub.

**In finance:** Redis for real-time pricing caches, feature stores, session stores.

### 15.4.2 kdb+

- **In-memory:** ultra-low latency.
- **Time-series optimized:** columnar storage, fast aggregations.
- **Use cases:** real-time market data, tick data, real-time risk.

### 15.4.3 TimescaleDB / ClickHouse

- **Time-series optimized:** hypertables, compression.
- **SQL interface:** familiar to analysts.
- **Use cases:** real-time analytics, historical + real-time queries.

## 15.5 Real-time dashboards

- **Grafana:** open-source dashboards — connect to any data source.
- **Custom dashboards:** React/Angular + WebSocket APIs.
- **BI tools:** Tableau, Power BI — limited real-time support.

**In finance:** real-time P&L dashboards, risk monitoring dashboards, trading blotters.

## 15.6 Latency considerations

- **End-to-end latency:** time from event to dashboard — target < 1 second for most use cases.
- **Processing latency:** time in stream processor — typically 100ms-1s.
- **Storage latency:** time to persist — typically < 100ms.
- **Visualization latency:** time to render — typically < 100ms.

## 15.7 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. — streaming chapters.
- Apache Flink documentation: https://flink.apache.org
- Apache Kafka documentation: https://kafka.apache.org
- Grafana documentation: https://grafana.com/docs
- Akidau, T. et al. (2015). "The Dataflow Model." *PVLDB*.
