---
id: ds-03-message-queues
title: "Message Queues and Event Streaming"
domain: distributed-systems
subdomain: communication
description: "Asynchronous communication via message queues and event streaming systems: message queue fundamentals (producers, consumers, brokers, exchanges), delivery semantics (at-most-once, at-least-once, exactly-once), Apache Kafka architecture (partitions, replication, consumer groups), RabbitMQ/AMQP, and use cases for decoupling, buffering, and event-driven architectures."
abstract: "This treatise examines message-oriented middleware for distributed systems. It covers message queue fundamentals—producers, consumers, brokers, queues, exchanges, routing—and delivery semantics (at-most-once, at-least-once, effectively-once via idempotency). It develops Apache Kafka in depth: topic-partition architecture, producer/consumer mechanics, consumer groups, replication, compaction, and exactly-once semantics via transactions. It compares RabbitMQ (AMQP, flexible routing) and other systems (Pulsar, NATS, SQS). It discusses patterns: work queues, pub/sub, event sourcing, CQRS, and dead letter queues, plus operational concerns (ordering, backpressure, monitoring)."
keywords: [message queue, Kafka, RabbitMQ, event streaming, pub/sub, delivery semantics, partitions, consumer groups]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Kreps et al. — 'Kafka: A Distributed Messaging System for Log Processing', NetDB 2011"
  - "AMQP 0-9-1 specification; RabbitMQ documentation"
  - "Apache Pulsar documentation; NATS documentation"
  - "Richardson — 'Microservices Patterns', Ch. 3"
evidence_class: widely_accepted_practice
related: [ds-02-communication, ds-10-consistency-models, ds-14-distributed-databases]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/03_message_queues.md
document_type: document
last_reviewed: 2026-11-25
---

# Message Queues and Event Streaming

## 1. Why Message Queues

Synchronous RPC couples sender and receiver: if receiver is down, sender fails. Message queues decouple them: producer sends to queue, consumer processes asynchronously. Benefits:

- **Decoupling**: producer doesn't know consumer; consumer doesn't know producer.
- **Buffering**: absorb traffic spikes; smooth processing rate.
- **Reliability**: messages persist until consumed; retries on failure.
- **Asynchrony**: producer continues without waiting for consumer.
- **Scalability**: multiple consumers process queue in parallel.

## 2. Fundamentals

### 2.1 Components

- **Producer/Publisher**: sends messages.
- **Consumer/Subscriber**: receives messages.
- **Broker/Server**: middleware storing and routing messages.
- **Queue/Topic**: named channel for messages.
- **Exchange** (RabbitMQ): routes messages to queues based on rules.

### 2.2 Delivery Semantics

- **At-most-once**: message delivered zero or one times; lost on failure. Fastest, least reliable.
- **At-least-once**: message delivered one or more times; duplicates possible. Requires idempotent consumers.
- **Exactly-once**: message delivered exactly once. Hard; achieved via transactions + idempotency or deduplication.

In practice, most systems provide **at-least-once** with idempotent consumers, or **effectively-once** via Kafka transactions.

### 2.3 Message Structure

```
Key: optional partitioning/routing key
Headers: metadata (timestamp, correlation ID, trace ID)
Payload: serialized data (JSON, protobuf, Avro)
```

## 3. Apache Kafka

Kafka is a distributed, partitioned, replicated commit log. It's not just a message queue—it's an event streaming platform.

### 3.1 Architecture

- **Topic**: named stream of messages; partitioned into **partitions** (ordered, immutable logs).
- **Partition**: append-only log; replicated across **brokers** (servers) for durability.
- **Producer**: writes to topic partitions; chooses partition by key (for ordering) or round-robin.
- **Consumer**: reads from partitions; tracks **offset** (position in log).
- **Consumer group**: group of consumers cooperating to consume a topic; each partition assigned to one consumer in group.
- **Broker**: Kafka server; stores partitions; leader/follower replication.

### 3.2 Producer Mechanics

```java
ProducerRecord<String, String> record = new ProducerRecord<>("orders", orderId, orderJson);
producer.send(record, (metadata, exception) -> {
  if (exception != null) log.error("Send failed", exception);
  else log.info("Sent to partition {} offset {}", metadata.partition(), metadata.offset());
});
producer.flush();
```

- **Ack levels**: `acks=0` (no wait), `acks=1` (leader only), `acks=all` (all replicas)—durability vs latency.
- **Idempotent producer**: `enable.idempotence=true` prevents duplicates on retry.
- **Transactions**: `transactional.id` enables atomic multi-partition writes (exactly-once).

### 3.3 Consumer Mechanics

```java
Properties props = new Properties();
props.put("bootstrap.servers", "localhost:9092");
props.put("group.id", "order-processors");
props.put("key.deserializer", StringDeserializer.class.getName());
props.put("value.deserializer", StringDeserializer.class.getName());
props.put("enable.auto.commit", "false");

KafkaConsumer<String, String> consumer = new KafkaConsumer<>(props);
consumer.subscribe(Arrays.asList("orders"));
while (true) {
  ConsumerRecords<String, String> records = consumer.poll(Duration.ofMillis(100));
  for (ConsumerRecord<String, String> record : records) {
    process(record.key(), record.value());
    consumer.commitSync(); // or commitAsync
  }
}
```

- **Offset management**: auto-commit (periodic) or manual (after processing). Manual is safer.
- **Rebalancing**: when consumers join/leave, partitions reassigned; may cause duplicates.
- **Exactly-once**: Kafka transactions + idempotent producer + read_committed consumer.

### 3.4 Replication and Durability

- **Replication factor**: copies per partition (default 3).
- **Leader/follower**: one leader handles reads/writes; followers replicate.
- **ISR (In-Sync Replicas)**: followers caught up; leader considers them for acks.
- **Unclean leader election**: if all ISR fail, elect out-of-sync leader (data loss possible).

### 3.5 Log Compaction

Kafka can compact topics: retain latest value per key, discard older. Useful for state stores (KTables in Kafka Streams).

### 3.6 Kafka Streams

Stream processing library: consume, transform, produce within Kafka. Provides stateful operations (aggregations, joins) with exactly-once semantics.

## 4. RabbitMQ and AMQP

RabbitMQ implements AMQP (Advanced Message Queuing Protocol):

- **Exchange**: receives messages from producers, routes to queues.
- **Exchange types**: direct (routing key match), topic (pattern match), fanout (broadcast), headers (header match).
- **Queue**: stores messages; consumers pull or push.
- **Binding**: links exchange to queue with routing key.
- **Acknowledgments**: consumer acks message; unacked messages requeued on disconnect.
- **Dead letter exchange**: route failed messages for inspection.

```python
import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()
channel.queue_declare(queue='tasks')
channel.basic_qos(prefetch_count=1)  # fair dispatch

method, properties, body = channel.basic_get(queue='tasks')
if method:
  process(body)
  channel.basic_ack(delivery_tag=method.delivery_tag)
```

RabbitMQ excels at flexible routing, complex topologies, and traditional message queue patterns. Kafka excels at high throughput, replay, and stream processing.

## 5. Other Systems

- **Apache Pulsar**: multi-tenant; tiered storage (BookKeeper); geo-replication; functions.
- **NATS**: lightweight; pub/sub + request/reply; JetStream for persistence.
- **AWS SQS/SNS**: managed; simple; SQS for queues, SNS for pub/sub; FIFO variants for ordering.
- **Google Pub/Sub**: managed; at-least-once; ordering keys.
- **Redis Streams**: lightweight; consumer groups; persistence optional.

## 6. Patterns

### 6.1 Work Queue

Multiple consumers compete for messages; each message processed once. Used for task distribution.

### 6.2 Pub/Sub

One message to multiple subscribers. Used for event notification, fan-out.

### 6.3 Event Sourcing

Store state as sequence of events; rebuild state by replaying. Kafka is ideal: topic = event store; consumers = projections.

### 6.4 CQRS

Separate write model (commands → events) from read model (projections). Kafka bridges them.

### 6.5 Dead Letter Queue

Messages that fail processing repeatedly go to DLQ for inspection and replay. Prevents poison messages from blocking queues.

## 7. Operational Concerns

- **Ordering**: Kafka guarantees order per partition; partition by key for per-entity ordering. RabbitMQ doesn't guarantee global order.
- **Backpressure**: slow consumers cause lag; monitor consumer lag (Kafka `kafka-consumer-groups --describe`).
- **Monitoring**: broker metrics (throughput, lag, disk), consumer lag, producer errors.
- **Security**: SASL/SSL for Kafka, TLS for RabbitMQ, IAM for cloud services.
- **Retention**: Kafka time-based or size-based; RabbitMQ TTL or queue length limits.

## 8. Choosing a System

| Requirement | Kafka | RabbitMQ | Pulsar | SQS |
|---|---|---|---|---|
| High throughput | Excellent | Good | Excellent | Good |
| Replay | Yes | No | Yes | No |
| Ordering | Per partition | Per queue | Per topic | FIFO variant |
| Complexity | Higher | Lower | Higher | Lowest |
| Stream processing | Kafka Streams | No | Pulsar Functions | No |
| Managed | Confluent, MSK | CloudAMQP | StreamNative | AWS native |

## 9. Summary

Message queues and event streaming decouple producers from consumers, buffer traffic, and enable event-driven architectures. Kafka dominates for high-throughput, replayable streams; RabbitMQ for flexible routing and traditional queues; Pulsar for multi-tenancy; cloud services for simplicity. Delivery semantics range from at-most-once to effectively-once; idempotent consumers are essential. Understanding partitions, consumer groups, and ordering guarantees is key to building reliable systems on these platforms.

## 10. Kafka Internals: The Log as the System of Record

Kafka's design insight is treating the message stream as a durable, ordered, replayable log rather than a transient queue. Everything else—consumer groups, compaction, stream processing—follows from that choice.

### 10.1 Topics, Partitions, and Offsets

A topic is a logical name; the physical unit is the partition. A topic with 12 partitions and replication factor 3 has 36 log segments spread across brokers. Each partition is an append-only sequence of records identified by a monotonically increasing **offset** (64-bit integer starting at 0). The log is segmented into files (default ~1GB or time-based rolls) for efficient deletion and replication.

Offsets give Kafka its superpower: **replay**. A consumer can seek to any offset and re-read history. This enables:

- **Reprocessing**: fix a bug in a stream processor, reset consumer group offset to yesterday, replay.
- **New consumers**: a new service can join a topic and read from offset 0 (or any point) without affecting existing consumers.
- **Audit**: the log *is* the audit trail; nothing is deleted until retention expires.

### 10.2 The Write Path

When a producer sends a batch:

1. The producer's `partitioner` chooses a partition: by key hash (if key present) or sticky round-robin (if not).
2. Records accumulate in a per-partition buffer; when full or after `linger.ms`, the batch is sent to the partition **leader**.
3. The leader appends to its local log, then replicates to followers per the `acks` level:
   - `acks=0`: fire and forget; leader doesn't wait.
   - `acks=1`: leader acks after local write; follower replication is async.
   - `acks=all`: leader waits until all **in-sync replicas (ISR)** acknowledge.
4. On ISR quorum, the leader responds to the producer with the assigned offset.

The ISR mechanism is subtle: followers that fall too far behind are kicked out of the ISR. `acks=all` means "all *in-sync* replicas," not "all replicas"—a lagging follower doesn't block writes but also doesn't count toward durability. If all ISR members fail, the leader may do an **unclean leader election**, electing an out-of-sync follower and losing acknowledged writes. Setting `unclean.leader.election.enable=false` prevents data loss at the cost of availability.

### 10.3 The Read Path and Consumer Groups

Consumers subscribe to topics; the **group coordinator** (a broker) assigns partitions to group members. Each partition is consumed by exactly one member per group—this is how Kafka scales consumption horizontally: add consumers up to the partition count; beyond that, partitions are shared.

A consumer's position is its **committed offset**, stored in `__consumer_offsets` (an internal compacted topic). Committing is decoupled from processing:

- **Auto-commit**: consumer commits periodically (default 5s) regardless of processing success—simple but can lose or duplicate work on crash.
- **Manual commit**: application calls `commitSync()`/`commitAsync()` after processing. Safer but requires discipline: commit *after* side effects complete, not before.

The dangerous pattern: commit before processing → crash loses work. Commit after processing → crash between process and commit duplicates work. Since exactly-once is impossible, choose at-least-once and make processing idempotent.

### 10.4 Rebalancing

When a consumer joins, leaves, or is considered dead (no heartbeat within `session.timeout.ms`), the group rebalances: partitions are reassigned. During rebalance, consumption pauses. Frequent rebalances cause lag spikes. Mitigations:

- **Static membership** (`group.instance.id`): a restarting consumer reclaims its partitions without full rebalance.
- **Cooperative sticky assignor**: revokes only partitions that must move, not the whole assignment.
- **Incremental cooperative rebalancing** (KIP-429): further reduces disruption.

### 10.5 Log Compaction and Retention

Kafka offers two cleanup policies per topic:

- **Delete** (default): retain records until `retention.ms` (time) or `retention.bytes` (size) is exceeded, then delete oldest segments.
- **Compact**: retain the latest record per key indefinitely; older values for the same key are removed. Used for state stores, changelog topics in Kafka Streams, and `__consumer_offsets` itself.

Compaction runs in the background; it's eventual, not immediate. For topics needing both, configure `cleanup.policy=compact,delete`.

## 11. RabbitMQ and AMQP in Depth

RabbitMQ's model differs fundamentally from Kafka's: it's a **message broker** with explicit routing, not a log.

### 11.1 The AMQP Object Model

- **Exchange**: receives messages from producers; routes them to queues. Four types:
  - `direct`: route by exact routing-key match.
  - `topic`: route by wildcard pattern (`orders.*.created` matches `orders.us.created`).
  - `fanout`: broadcast to all bound queues; routing key ignored.
  - `headers`: route by matching message headers (rarely used).
- **Queue**: stores messages; consumers pull via `basic.get` or receive pushes via `basic.consume`.
  - Classic queues: replicated via mirrored queues (deprecated) or quorum queues.
  - **Quorum queues**: Raft-replicated; durable; at-least-once; the modern default.
  - Streams: append-only log inside RabbitMQ (added 3.9); Kafka-like semantics.
- **Binding**: links exchange to queue with a routing key (and optional arguments for headers exchange).
- **Message**: properties (content-type, delivery-mode, message-id, timestamp, headers) + body.

### 11.2 Acknowledgments and Reliability

RabbitMQ's reliability story centers on **consumer acknowledgments**:

- `auto_ack=false` (recommended): consumer must explicitly `basic.ack` each message. Unacked messages are requeued if the consumer disconnects.
- `auto_ack=true`: broker considers message delivered on write; lost if consumer crashes before processing. Only for truly disposable messages.
- `basic.nack(requeue=true)`: return message to queue for redelivery—use for transient failures; beware infinite redelivery loops (use dead-lettering after $N$ attempts).
- **Publisher confirms**: broker confirms message persisted; producer retries on nack/timeout. Without confirms, published messages can be silently lost if broker crashes.

### 11.3 Dead Letter Exchanges

When a message is rejected (`basic.reject`/`basic.nack` with `requeue=false`), expires (TTL), or exceeds queue length limit, it can be routed to a **dead-letter exchange** (DLX) and then to a dead-letter queue. DLQs are essential for:

- Poison messages: a message that crashes the consumer repeatedly would otherwise loop forever.
- Inspection: operators examine DLQ to understand why messages failed.
- Replay: after fixing the consumer bug, republish DLQ messages.

### 11.4 When RabbitMQ vs Kafka

Choose RabbitMQ when you need: complex routing topologies, per-message priority, traditional task queues with competing consumers, or simpler operational model. Choose Kafka when you need: high throughput (millions msg/s), replay, stream processing, long retention, or log-based event sourcing. They're not interchangeable; many systems use both (Kafka for event backbone, RabbitMQ for task distribution).

## 12. Event Streaming Patterns

### 12.1 Event Sourcing

Instead of storing current state, store the sequence of events that produced it. `OrderCreated`, `OrderPaid`, `OrderShipped` are immutable facts; current state is a projection. Benefits: complete audit trail, temporal queries ("what was the state at time T?"), easy debugging (replay events). Costs: schema evolution of events, snapshot management for performance, eventual consistency of projections.

Kafka is the natural event store: topics are ordered, durable, replayable. Each aggregate's events go to a partition keyed by aggregate ID, preserving per-aggregate order.

### 12.2 CQRS

Command Query Responsibility Segregation: separate the write model (commands → events) from the read model (projections → queries). Writes go through a command handler that validates and emits events; events update read models asynchronously. Benefits: read models optimized for queries (denormalized, materialized views); write model stays normalized. Costs: eventual consistency between write and read; operational complexity of two models.

### 12.3 Change Data Capture (CDC)

CDC captures database changes (inserts, updates, deletes) as events, streaming them to Kafka. Tools: Debezium (Postgres/MySQL/MongoDB binlog/WAL), AWS DMS. Use cases: keep search indexes in sync, propagate to data warehouse, enable event-driven microservices without modifying the database. CDC turns your OLTP database into an event source without application changes.

### 12.4 The Outbox Pattern (Broker Integration)

The dual-write problem: you need to update the database *and* publish an event atomically. Two separate systems can't share a transaction. The outbox pattern solves it: write the event to an `outbox` table in the same DB transaction as the business write; a relay process polls the outbox and publishes to Kafka/RabbitMQ. Guarantees at-least-once; consumers must be idempotent. Variants: transaction log tailing (Debezium on the outbox table), polling relay, or Kafka Connect.

## 13. Operational Playbook

### 13.1 Monitoring Essentials

- **Consumer lag**: `records_lag` per partition; alert on sustained growth. Lag is the primary health metric.
- **Producer errors**: `record-error-rate`, retry counts, `record-send-rate`.
- **Broker health**: under-replicated partitions (`UnderReplicatedPartitions`), ISR shrinkage, disk usage, request latency.
- **End-to-end latency**: timestamp in message headers; measure produce-to-consume delay.

### 13.2 Common Failure Modes

- **Poison message**: one bad record crashes consumer repeatedly → consumer lag grows, partition stuck. Fix: dead-letter after $N$ attempts, fix consumer, replay DLQ.
- **Rebalance storm**: consumers flapping (OOM, slow processing) trigger constant rebalances → throughput collapses. Fix: static membership, larger `session.timeout.ms`, fix the underlying crash.
- **Disk full**: Kafka retains logs; if disk fills, broker goes offline. Fix: monitor disk, set retention policies, add capacity.
- **Hot partition**: one partition gets all traffic (bad key choice) → one consumer bottleneck. Fix: choose better partition keys or increase partitions.

### 13.3 Security

- **Kafka**: SASL/SSL for authentication/encryption; ACLs for authorization; client certs for mTLS.
- **RabbitMQ**: TLS for AMQPS; SASL mechanisms; vhost isolation; management UI auth.
- **Cloud services**: IAM policies; VPC endpoints to avoid public internet.

## 14. Exercises

1. **Partition sizing.** You expect 50K msg/s peak, 10KB average message, 7-day retention. Calculate required storage per partition and total cluster size for replication factor 3. How many partitions do you need for 10 consumers?

2. **Idempotent consumer.** Design an idempotent consumer for `order.created` events: what does the dedup table look like, what key do you use, and how do you handle out-of-order delivery?

3. **Exactly-once illusion.** Explain why Kafka's "exactly-once semantics" is really "effectively-once": what guarantees does it provide, and what can still go wrong (e.g., consumer side effects outside Kafka)?

4. **DLQ design.** Design a dead-letter strategy for RabbitMQ: when to dead-letter, how many retries, how to alert, and how to replay safely.

5. **Comparison decision.** Your team needs: 500K msg/s throughput, 30-day replay, stream processing, and per-key ordering. Which system fits? What compromises would you make if you chose RabbitMQ instead?

## 15. Further Reading

- Kreps et al., "Kafka: A Distributed Messaging System for Log Processing" (NetDB 2011) — the original paper.
- Apache Kafka documentation — producer/consumer configs, replication, transactions.
- RabbitMQ documentation and the AMQP 0-9-1 spec — exchanges, queues, acks.
- Richardson, *Microservices Patterns*, Ch. 3 — message broker patterns.
- Shapiro et al., "Conflict-free Replicated Data Types" (2011) — for state merge problems.

## 16. Worked Example: Sizing a Kafka Cluster

**Requirements**: 50K msg/s peak, 10KB average message, 7-day retention, replication factor 3.

**Storage calculation**:
- Daily volume: 50,000 × 10,000 bytes × 86,400s = 43.2 TB/day
- 7-day retention: 43.2 × 7 = 302.4 TB raw
- With RF=3: 302.4 × 3 = 907.2 TB total cluster storage
- Headroom (20%): ~1.1 PB

**Partition sizing**:
- Target: 10MB/s per partition max → 50K × 10KB = 500MB/s → 50 partitions minimum
- For consumer parallelism: 10 consumers → ≥10 partitions; choose 50 for headroom
- Partitions per topic: 50; with RF=3, that's 150 partition replicas

**Broker count**:
- Each broker: ~100GB/s network, ~500MB/s disk write, ~10TB usable storage
- 1.1PB / 10TB = ~110 brokers minimum; round to 120 for even distribution
- Realistically: fewer brokers with larger disks (e.g., 20 brokers × 60TB)

**Key decisions**:
- Message key: `orderId` for per-order ordering; avoid hot keys (e.g., `null` key → round-robin)
- Compression: LZ4 or Snappy; ~3x reduction → ~300GB/day effective
- Retention: 7 days time-based; monitor disk usage
- Consumer groups: separate groups for different consumers (analytics, notifications, inventory)

## 17. Message Queue Anti-Patterns

- **Using a queue as a database**: storing state in messages; no query, no update. Fix: use a real database; queue for events only.
- **Ignoring consumer lag**: lag grows unboundedly; consumers fall behind; data stale. Fix: monitor lag, scale consumers, optimize processing.
- **No dead-letter queue**: poison messages block queues; infinite retries. Fix: DLQ after N attempts, alert, replay.
- **Tight coupling via message schema**: producer and consumer must agree on schema; changes break consumers. Fix: schema registry, versioned schemas, backward-compatible changes.
- **Synchronous processing in consumer**: consumer blocks on slow operation; lag grows. Fix: async processing, bounded queues, backpressure.
- **No idempotency**: retries cause duplicate processing. Fix: idempotent consumers, dedup keys.
- **Ordering assumptions**: expecting global order; Kafka only guarantees per-partition. Fix: partition by key for per-entity ordering; design for unordered where possible.
