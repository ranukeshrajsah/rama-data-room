---
title: "05 — Streaming Data Architectures"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/18_DATA_ENGINEERING/05_STREAMING_DATA_ARCHITECTURES.md
document_type: document
last_reviewed: 2026-11-30
in_finance: "Kafka for market data distribution, order events, audit logs, microservice communication."
---
# 05 — Streaming Data Architectures

## 5.1 Streaming fundamentals

Streaming processes data continuously as it arrives — records, events, or messages — rather than in batches. In finance, streaming handles: market data feeds (ticks, quotes, trades), order events, risk alerts, and real-time analytics.

**Key concepts:**
- **Event time vs. processing time:** when the event occurred vs. when it was processed — critical for out-of-order data.
- **Watermarks:** indicate how far event-time processing has progressed — allow handling of late-arriving data.
- **State:** streaming applications maintain state (aggregates, windows, joins) — requires state management and fault tolerance.
- **Delivery semantics:** at-most-once, at-least-once, exactly-once — trade-offs between latency and reliability.

## 5.2 Apache Kafka

Kafka is the dominant event streaming platform:

- **Topics:** named streams of records — partitioned for parallelism.
- **Producers:** write records to topics — with acks for durability.
- **Consumers:** read records — consumer groups for parallel consumption.
- **Brokers:** store and serve records — replicated for fault tolerance.
- **Connect:** source/sink connectors for integration.
- **Streams:** stream processing library — Kafka Streams API.

**In finance:** Kafka for market data distribution, order events, audit logs, microservice communication.

### 5.2.1 Kafka architecture

```
Producer → Topic (partitioned) → Broker (replicated) → Consumer Group
```

- **Partitions:** each topic is split into partitions — consumers in a group each read from a subset of partitions.
- **Replication factor:** number of copies per partition — typically 3 for production.
- **Retention:** time-based or size-based — typically hours to days for real-time, longer for archival.

### 5.2.2 Kafka for market data

A typical market data architecture:

```
Exchange feeds → Kafka (raw ticks) → Normalization service → Kafka (normalized) → Consumers (trading, analytics, storage)
```

- **Topics:** `ticks.raw`, `ticks.normalized`, `bars.1m`, `bars.1s`, `trades`, `quotes`.
- **Partitioning:** by symbol or exchange — enables parallel processing.
- **Retention:** raw ticks for days, normalized for weeks, bars for months.

## 5.3 Apache Flink

Flink is a stream processing engine with true streaming semantics:

- **Event time processing:** processes events in event-time order — handles out-of-order data correctly.
- **State management:** keyed state, windows, timers — checkpointed for fault tolerance.
- **Exactly-once semantics:** guaranteed via checkpointing and two-phase commit.
- **SQL API:** Flink SQL for stream processing — familiar to SQL users.
- **Table API:** programmatic stream/table processing.

**In finance:** Flink for real-time analytics (windowed aggregations, joins), complex event processing (CEP), real-time feature computation.

### 5.3.1 Flink windows

- **Tumbling windows:** fixed-size, non-overlapping — 1-minute bars.
- **Sliding windows:** fixed-size, overlapping — moving averages.
- **Session windows:** gap-based — user sessions, trading sessions.
- **Global windows:** entire stream — rare, requires careful state management.

### 5.3.2 Flink CEP

Complex Event Processing detects patterns in streams:

```java
Pattern<TradeEvent, ?> pattern = Pattern.<TradeEvent>begin("buy")
    .where(new SimpleCondition<TradeEvent>() {
        public boolean filter(TradeEvent event) {
            return event.getSide() == Side.BUY;
        }
    })
    .followedBy("sell")
    .within(Time.seconds(10));
```

**In finance:** detect spoofing patterns, iceberg orders, momentum ignition, wash trading.

## 5.4 Spark Streaming

Spark Streaming processes streams in **micro-batches** — small batches (e.g., 100ms) treated as streams:

- **Micro-batch:** data is collected into small batches, processed with Spark's batch engine.
- **Structured Streaming:** DataFrame/Dataset API with event-time processing.
- **Stateful processing:** mapGroupsWithState, flatMapGroupsWithState.

**In finance:** Spark Streaming for real-time analytics where micro-batch latency (~100ms-1s) is acceptable.

## 5.5 kdb+ tick

kdb+ tick is the finance-specific streaming platform:

- **Tick architecture:** optimized for tick data ingestion and querying.
- **Real-time + historical:** same engine for live and historical data.
- **In-memory:** ultra-low latency for real-time queries.
- **q language:** array-oriented, extremely fast.

**In finance:** kdb+ tick is the gold standard for high-frequency trading and market data distribution.

## 5.6 Streaming sinks

- **Databases:** TimescaleDB, ClickHouse, kdb+ — for persistence.
- **Data lakes:** Parquet files on S3/GCS — for archival and analytics.
- **Caches:** Redis — for real-time features.
- **Message queues:** Kafka — for downstream consumers.

## 5.7 Delivery semantics and exactly-once

- **At-most-once:** process each record at most once — may lose data.
- **At-least-once:** process each record at least once — may duplicate; requires idempotency.
- **Exactly-once:** process each record exactly once — requires coordination (two-phase commit, idempotent sinks).

**In finance:** exactly-once is critical for trade processing, risk calculations, and regulatory reporting. Kafka + Flink provide exactly-once via checkpointing and transactional writes.

## 5.8 References

- Kleppmann, M. (2017). *Designing Data-Intensive Applications*. O'Reilly. — streaming chapters.
- Apache Kafka documentation: https://kafka.apache.org/documentation
- Apache Flink documentation: https://flink.apache.org/docs
- Spark Structured Streaming guide: https://spark.apache.org/docs/latest/structured-streaming-programming-guide.html
- kdb+ tick documentation: https://code.kx.com/q/tick-by-tick/
- Akidau, T. et al. (2015). "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing." *PVLDB*.
