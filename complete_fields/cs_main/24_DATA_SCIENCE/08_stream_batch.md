---
id: dsci-08-stream-batch
title: "Batch and Stream Processing"
domain: data-science
subdomain: data-engineering
description: "Processing paradigms for data: batch processing (scheduled, high-volume, complete datasets) vs stream processing (real-time, event-by-event, low latency). Covers frameworks (Spark, Hadoop MapReduce, Flink, Kafka Streams, Spark Streaming), windowing, watermarks, state management, exactly-once semantics, and lambda/kappa architectures."
abstract: "This treatise compares batch and stream processing paradigms. Batch processing handles large volumes of complete datasets in scheduled jobs (Hadoop MapReduce, Apache Spark, cloud batch). Stream processing handles events in real-time with low latency (Apache Flink, Kafka Streams, Spark Structured Streaming, Kinesis). It covers stream concepts: event time vs processing time, windowing (tumbling, sliding, session), watermarks for late data, state management (keyed state, checkpoints), and delivery semantics (at-most-once, at-least-once, exactly-once). It discusses unbounded vs bounded data, the lambda and kappa architectures, and guidance for choosing between batch and stream processing."
keywords: [batch processing, stream processing, Apache Spark, Flink, Kafka Streams, windowing, watermarks, exactly-once]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kleppmann — Designing Data-Intensive Applications, Ch. 11"
  - "Apache Spark, Flink, Kafka Streams documentation"
  - "Akidau et al. — 'The Dataflow Model', VLDB 2015"
evidence_class: widely_accepted_practice
related: [dsci-07-pipelines, dsci-09-big-data, dsci-02-collection]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/24_DATA_SCIENCE/08_stream_batch.md
document_type: document
last_reviewed: 2026-11-25
---

# Batch and Stream Processing

## 1. Two Paradigms

**Batch processing**: collect data over time, process in bulk on schedule. Complete datasets, high throughput, high latency (minutes to hours).

**Stream processing**: process events as they arrive. Unbounded data, lower throughput per event, low latency (milliseconds to seconds).

Most modern systems need both: batch for comprehensive analytics, stream for real-time responsiveness.

## 2. Batch Processing

### 2.1 Characteristics

- **Complete data**: process all data accumulated since last run.
- **High throughput**: optimized for volume (TBs–PBs).
- **High latency**: results available after job completes.
- **Fault tolerance**: retry entire job on failure.

### 2.2 Frameworks

- **Hadoop MapReduce**: original; disk-based; declining.
- **Apache Spark**: in-memory; 10–100× faster than MapReduce; dominant for batch.
- **Apache Flink**: unified batch/stream; powerful for both.
- **Cloud**: AWS Glue, Azure Synapse, GCP Dataflow/Dataproc.
- **dbt**: SQL-based transforms in warehouse (batch ELT).

### 2.3 Spark Example

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("batch").getOrCreate()
df = spark.read.parquet("s3://bucket/events/")
result = (df.filter(df.status == "completed")
            .groupBy("customer_id")
            .agg({"amount": "sum"}))
result.write.mode("overwrite").parquet("s3://bucket/output/")
```

## 3. Stream Processing

### 3.1 Characteristics

- **Event-by-event**: process each event as it arrives.
- **Low latency**: results in near-real-time.
- **Unbounded data**: stream never ends; must handle windows/state.
- **Stateful**: maintain state across events (counts, aggregates, joins).

### 3.2 Frameworks

- **Apache Kafka + Kafka Streams**: stream processing on Kafka; exactly-once; state stores.
- **Apache Flink**: true streaming; advanced state, windows, exactly-once.
- **Spark Structured Streaming**: micro-batch on Spark; unified batch/stream API.
- **AWS Kinesis + Lambda/Flink**: managed streaming.
- **Google Dataflow/Apache Beam**: unified batch/stream programming model.

### 3.3 Kafka Streams Example

```java
StreamsBuilder builder = new StreamsBuilder();
KStream<String, Order> orders = builder.stream("orders");

orders.groupByKey()
      .aggregate(() -> 0.0,
                 (key, order, sum) -> sum + order.amount(),
                 Materialized.as("order-totals"))
      .toStream()
      .to("order-totals-topic");
```

## 4. Stream Concepts

### 4.1 Event Time vs Processing Time

- **Event time**: when event occurred (embedded in event).
- **Processing time**: when system processes event.
- **Watermark**: timestamp indicating "no more events before this time expected"; allows closing windows.

### 4.2 Windowing

- **Tumbling**: fixed-size, non-overlapping windows.
- **Sliding**: fixed-size, overlapping windows.
- **Session**: dynamic windows based on inactivity gaps.
- **Global**: all events (till end of time).

```java
// Flink tumbling window
orders.keyBy(Order::getCustomerId)
      .window(TumblingEventTimeWindows.of(Time.minutes(5)))
      .aggregate(new SumAggregate())
      .addSink(...);
```

### 4.3 State Management

- **Keyed state**: state per key (counts, aggregates).
- **Operator state**: state per operator instance.
- **Checkpointing**: periodic snapshots for fault tolerance.
- **State backends**: RocksDB, heap; trade-off memory vs disk.

### 4.4 Delivery Semantics

- **At-most-once**: may lose events; fastest.
- **At-least-once**: may duplicate; requires idempotent processing.
- **Exactly-once**: effectively once via transactions + idempotency (Kafka transactions, Flink two-phase commit).

## 5. Lambda and Kappa Architectures

### 5.1 Lambda Architecture

Three layers:
- **Batch layer**: comprehensive, accurate, slow (Spark, Hadoop).
- **Speed layer**: approximate, fast (stream processing).
- **Serving layer**: merges batch + speed results.

Complex; requires maintaining two codebases.

### 5.2 Kappa Architecture

Treat all data as streams; replay from log for batch. Simpler; requires stream-native tools throughout. Proposed by Kreps (2014).

## 6. Choosing Batch vs Stream

| Factor | Batch | Stream |
|---|---|---|
| Latency | Minutes–hours | Milliseconds–seconds |
| Throughput | Very high | Moderate |
| Complexity | Lower | Higher |
| State | Minimal | Significant |
| Use cases | Analytics, ML training, reports | Real-time alerts, fraud, IoT, live dashboards |

**Rule**: use stream when latency matters; use batch when completeness/accuracy matters; use both when needed (lambda/kappa or dual-write).

## 7. Summary

Batch processing handles large volumes of complete data with high throughput and latency; stream processing handles events in real-time with low latency but higher complexity. Frameworks: Spark for batch, Flink/Kafka Streams for stream, Spark Structured Streaming for unified. Stream concepts—event time, windowing, watermarks, state, exactly-once—are essential for correct stream processing. Most modern data systems use both paradigms; the lambda/kappa architectures attempt to unify them.

## Part II — Processing in Depth

### 8. Formal Definitions

**Bounded vs unbounded data.** A bounded dataset is finite — it has a beginning and an end (a CSV file, a day's worth of logs). An unbounded stream is potentially infinite — it has a beginning but no end (clickstream, sensor feed). This distinction drives everything else: bounded data can be processed in any order and re-processed freely; unbounded data must be processed incrementally with explicit handling of lateness and state.

**Latency vs throughput.** Batch optimizes throughput (records/second) at the cost of latency (time-to-result). Stream optimizes latency at the cost of throughput per event. The trade-off is fundamental: you cannot have both maximum throughput and minimum latency — physics and architecture force a choice.

**Correctness in streams.** Batch correctness is straightforward: the output is a deterministic function of the complete input. Stream correctness is harder: the same input can produce different outputs depending on arrival order, timing, and late events. Stream systems must define semantics explicitly — what does "correct" mean when events arrive out of order?

### 9. Windowing: Formal Treatment

Windows partition the unbounded stream into bounded chunks for aggregation. The three main types:

**Tumbling windows** — fixed-size, non-overlapping:

$$[t_0 + kT,\ t_0 + (k+1)T) \quad \text{for } k = 0, 1, 2, \ldots$$

Each event belongs to exactly one window. Simple, but boundary effects: an event at 10:59:59 and one at 11:00:01 are in different windows despite being 2 seconds apart.

**Sliding windows** — fixed-size, overlapping:

$$[t - L,\ t) \quad \text{for every event time } t$$

Every event contributes to multiple windows. Captures trends but multiplies computation by the overlap factor.

**Session windows** — dynamic, gap-based:

A session starts with an event and extends while events arrive within $g$ (gap) of each other; it closes after $g$ of inactivity. Adapts to activity patterns — useful for user sessions, where "30 minutes of inactivity" defines a new session.

**Global window** — all events from beginning of time to now; rarely used directly because state grows unboundedly, but serves as the conceptual foundation for other windows.

### 10. Watermarks and Late Data

The fundamental problem: how do you know a window is "complete"? Events can arrive late — a click recorded at 10:00:05 might reach the processor at 10:00:10 due to network delays or retries.

**Watermark**: a timestamp $W(t)$ indicating "no more events with timestamp $\leq W$ are expected." When a window's end time passes the watermark, the window is assumed complete and its result is emitted ("fired").

```java
// Flink: watermark strategy — events are on time if within 5 seconds of watermark
DataStream<Event> stream = env.fromSource(...)
    .assignTimestampsAndWatermarks(
        WatermarkStrategy.<Event>forBoundedOutOfOrderness(Duration.ofSeconds(5))
            .withTimestampAssigner((event, ts) -> event.getEventTime())
    );
```

**Allowed lateness**: how long after the watermark a window remains open for late events. Flink allows specifying `allowedLateness` — late events within this period trigger window re-computation.

**Side outputs**: events arriving after the watermark + allowed lateness are routed to a side output for separate handling — never silently dropped.

The trade-off: tighter watermarks (less allowed lateness) reduce latency but risk dropping data; looser watermarks increase correctness at the cost of delayed results.

### 11. State Management in Streams

Stream processing is inherently stateful — counting events, maintaining aggregates, joining streams. State management challenges:

- **Keyed state**: state partitioned by key (e.g., per-customer totals). Enables parallel processing; each key's state is independent.
- **Operator state**: state local to an operator instance (e.g., a counter for all events regardless of key).
- **Checkpointing**: periodic snapshots of state for fault tolerance. On failure, restore from the last checkpoint — events are replayed from the source.
- **State backends**: RocksDB (disk-based, large state) vs heap (memory-based, fast but limited). Choose based on state size.
- **State TTL**: time-to-live for state entries — prevents unbounded growth for keys that stop appearing.

```java
// Flink keyed state example
ValueState<Double> total = getRuntimeContext().getState(
    new ValueStateDescriptor<>("total", Types.DOUBLE));

total.update(total.value() + order.getAmount());
```

### 12. Delivery Semantics: Formal Analysis

The three semantics form a spectrum:

- **At-most-once**: each event processed zero or one times. No duplicates, but may lose events. Achieved by committing offsets before processing. Fastest, least reliable.
- **At-least-once**: each event processed one or more times. No loss, but duplicates possible. Achieved by committing offsets after processing. Requires idempotent processing downstream.
- **Exactly-once**: each event processed exactly once — *effectively*, not literally. Achieved via transactions (Kafka) or two-phase commit (Flink) that atomically commit both the output and the offset. Complex, but provides the strongest guarantee.

**The key insight**: exactly-once is not magic — it's at-least-once delivery plus idempotent processing plus atomic commits. The "exactly-once" guarantee applies to the *effect* of processing, not the literal count of processing attempts.

```java
// Flink exactly-once: two-phase commit sink
env.enableCheckpointing(60000);
orders.map(...)
      .keyBy(Order::getCustomerId)
      .process(new RichProcessFunction<>() { ... })
      .addSink(new TwoPhaseCommitSink())
      .name("exactly-once-sink");
```

### 13. Lambda vs Kappa: The Architectural Debate

**Lambda architecture** (Marz, 2011): three layers — batch (accurate, slow), speed (approximate, fast), serving (merges both). Problems: two codebases to maintain, complex merging logic, batch/speed results may disagree.

**Kappa architecture** (Kreps, 2014): treat everything as a stream; replay from the log for batch recomputation. Problems: requires stream-native tools throughout, reprocessing large histories can be slow, operational complexity of stream systems for all workloads.

**The modern reality**: most systems use neither pure lambda nor pure kappa. Instead:

- **Stream processing for real-time needs** (dashboards, alerts).
- **Batch processing for comprehensive analytics** (reports, ML training).
- **Shared transformations** where possible (same logic in Spark batch and Flink stream, or unified APIs like Beam/Dataflow).

The lambda/kappa debate is largely historical — modern frameworks (Flink, Spark Structured Streaming, Beam) blur the batch/stream boundary, making the distinction less architecturally significant.

### 14. Framework Comparison

| Framework | Model | Strengths | Weaknesses | Best for |
|---|---|---|---|---|
| Apache Spark | Micro-batch (Structured Streaming) | Unified batch/stream API, large ecosystem, SQL/DataFrame/ML | Not true streaming (micro-batch latency ~100ms–seconds) | Unified batch+stream, ML pipelines |
| Apache Flink | True streaming | Low latency, advanced state/windows, exactly-once | Steeper learning curve, smaller ecosystem | Real-time analytics, complex event processing |
| Kafka Streams | Stream library on Kafka | Simple API, exactly-once, state stores | Requires Kafka, JVM-only | Kafka-centric architectures |
| Apache Beam/Dataflow | Unified model | Portable across runners, batch+stream abstraction | Abstraction overhead, less control | Multi-cloud, portable pipelines |
| AWS Kinesis + Lambda | Managed streaming | Serverless, AWS-integrated | Vendor lock-in, Lambda limits | AWS-native real-time |

### 15. Choosing Batch vs Stream: Decision Framework

| Question | If yes → | If no → |
|---|---|---|
| Does the decision need sub-second latency? | Stream | Batch |
| Is the data unbounded (never-ending)? | Stream | Batch |
| Is completeness more important than speed? | Batch | Stream |
| Is the volume very high (TBs/day)? | Batch (or hybrid) | Stream |
| Is the logic complex (multi-step joins)? | Batch (simpler) | Stream (if latency required) |
| Is state needed across events? | Stream | Batch |
| Can results be slightly stale? | Batch | Stream |

**Rule of thumb**: start with batch; add streaming only when latency requirements demand it. Most systems end up hybrid — stream for real-time signals, batch for comprehensive analytics.

### 16. Stream Processing Patterns

Common patterns for stream transformations:

- **Filter**: pass through events meeting a condition (`amount > 100`).
- **Map**: transform each event (`amount * exchange_rate`).
- **FlatMap**: one event → zero or more outputs (splitting a batch order into line items).
- **Reduce/Aggregate**: combine events into a single value (sum, count, average) within windows or over keyed state.
- **Join**: combine two streams on a key — stream-stream join (both unbounded, needs windowing), stream-table join (enrichment with reference data), table-table join (rare in streams).
- **Windowed aggregation**: the workhorse — count/sum/average within tumbling, sliding, or session windows.
- **Deduplication**: remove duplicate events using state (remember seen IDs) — critical for at-least-once sources.

```java
// Flink: stream-table join (enrich orders with product info)
DataStream<Order> orders = ...;
DataSet<Product> products = ...; // bounded reference data

orders.keyBy(Order::getProductId)
      .intervalJoin(productStream.keyBy(Product::getId))
      .between(Time.seconds(-5), Time.seconds(5))
      .process(new EnrichmentFunction());
```

### 17. Backpressure and Flow Control

When a stream processor can't keep up with input rate, **backpressure** propagates upstream — the system slows down consumption rather than dropping data. Mechanisms:

- **Bounded buffers**: when a buffer fills, the producer blocks or the consumer signals "slow down."
- **Credit-based flow control**: receivers grant credits to senders; no credit, no send.
- **Reactive streams**: the Reactive Streams specification formalizes backpressure for JVM libraries.

Backpressure is essential for correctness — it prevents unbounded memory growth and ensures the system degrades gracefully under load rather than crashing. The alternative, dropping data, trades correctness for availability.

### 18. Mini-batch vs True Streaming

Spark Structured Streaming uses **micro-batching** — it collects events into small batches (e.g., every 100ms) and processes them as batch jobs. This provides exactly-once semantics and reuses Spark's batch engine but introduces latency equal to the batch interval.

Flink uses **true streaming** — processes each event individually as it arrives, with sub-millisecond latency possible. More complex but lower latency.

The choice matters for latency-sensitive applications: fraud detection needing <100ms response requires true streaming; dashboards updating every few seconds can tolerate micro-batching.

### 19. Stream Processing Anti-patterns

- **Processing time dependence**: logic that assumes events arrive in order or on time — breaks when late/out-of-order events arrive. Use event time and watermarks.
- **Unbounded state**: keeping state for every key forever — memory grows until OOM. Use TTLs and state cleanup.
- **Ignoring backpressure**: assuming the system will keep up; under load, buffers fill and data is dropped or the system crashes. Design for backpressure.
- **At-least-once without idempotency**: duplicates downstream cause double-counting. Either use exactly-once or make processing idempotent.
- **Over-windowing**: too many small windows create overhead; too few lose granularity. Choose window size based on the decision latency needed.
- **No late-data handling**: dropping late events silently corrupts results. Use allowed lateness and side outputs.

### 20. Exercises

1. **Window calculation.** Given events at timestamps 10:00:01, 10:00:30, 10:01:00, 10:01:30, compute tumbling (1-min) and sliding (1-min, 30-sec slide) window counts.
2. **Watermark design.** For an IoT sensor stream with occasional 30-second delays, design a watermark strategy. What allowed lateness would you choose and why?
3. **Semantics comparison.** Explain the difference between at-least-once and exactly-once in terms of what guarantees they provide to downstream consumers.
4. **Architecture choice.** A fraud detection system needs to flag transactions within 100ms. A monthly report needs complete accuracy. Which architecture would you propose?
5. **State management.** Design keyed state for a "top 10 products by revenue" stream. How would you handle products that fall out of the top 10?

### 21. Further Reading

- Kleppmann, *Designing Data-Intensive Applications*, Ch. 11 — stream processing fundamentals.
- Akidau et al., *The Dataflow Model* (VLDB 2015) — windowing and watermarking theory.
- Apache Flink, Kafka Streams, Spark documentation — framework-specific guides.
- Kreps, "Questioning the Lambda Architecture" (2014) — the kappa architecture argument.

## Closing Checklist

Choosing and implementing batch vs stream processing verifies:

- [ ] The latency requirement is explicit: sub-second, seconds, minutes, or hours.
- [ ] Data boundedness is understood: finite datasets vs unbounded streams.
- [ ] Correctness semantics are defined: what does "correct" mean with late/out-of-order events?
- [ ] Windowing strategy matches the use case: tumbling, sliding, or session.
- [ ] Watermark and allowed-lateness settings balance latency vs completeness.
- [ ] State management has TTLs, checkpointing, and appropriate backends.
- [ ] Delivery semantics match requirements: at-least-once + idempotency, or exactly-once.
- [ ] Backpressure is handled; the system degrades gracefully under load.
- [ ] Late-data handling is explicit: side outputs, not silent drops.
- [ ] The choice of batch vs stream is driven by requirements, not fashion.

Batch and stream are complementary, not competing. The mature data platform uses batch for comprehensive analytics and stream for real-time responsiveness — with shared logic where possible and clear semantics everywhere.

**Key takeaways.** Batch optimizes throughput; stream optimizes latency. Bounded data suits batch; unbounded streams require windowing, watermarks, and state management. Event time is the correct time basis for stream analytics; watermarks handle lateness. Delivery semantics range from at-most-once to exactly-once — choose based on correctness requirements. Lambda and kappa architectures are largely historical; modern frameworks blur the boundary. Start with batch; add streaming only when latency demands it. Correct stream processing requires explicit semantics — never assume arrival order or timing. Document the chosen semantics; they are part of the system's contract with its consumers, and changing them silently breaks downstream correctness guarantees. When in doubt, prefer batch; add streaming only when the latency requirement truly demands it. The complexity cost of stream processing is real and should be justified by measurable business value rather than technological fashion or vendor pressure alone. Most organizations should expect a hybrid architecture in steady state, combining both paradigms where each excels.
