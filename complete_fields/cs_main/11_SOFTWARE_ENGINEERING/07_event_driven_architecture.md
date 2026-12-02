---
id: se-11-07
title: "Event-Driven Architecture: Events, Messaging, Streaming, and Temporal Decoupling"
domain: "Software Engineering"
subdomain: "Event-Driven and Messaging Architecture"
abstract: "A comprehensive treatment of event-driven architecture (EDA): the event concept and its types (domain, integration, system events), messaging patterns (pub/sub, event notification, event-carried state transfer, event sourcing, CQRS), message brokers and streaming platforms (Kafka, RabbitMQ, Pulsar), delivery semantics (at-most-once, at-least-once, exactly-once), ordering and partitioning, schema evolution, temporal and spatial decoupling, failure modes (poison messages, thundering herds, event storms), and when EDA is the right structural choice versus when it adds complexity without benefit."
keywords: [event-driven architecture, pub/sub, message broker, Kafka, RabbitMQ, event sourcing, CQRS, delivery semantics, exactly-once, schema registry, temporal decoupling]
agent: "agent_se_testing"
created: "2026-11-24"
version: "0.1"
sources:
  - "Hohpe & Woolf, 'Enterprise Integration Patterns', Addison-Wesley, 2003"
  - "Kleppmann, 'Designing Data-Intensive Applications', O'Reilly, 2017"
  - "Richardson, 'Microservices Patterns', Manning, 2018"
  - "Fowler, 'Event Sourcing', martinfowler.com"
  - "Apache Kafka documentation and KIP process"
evidence_class: "widely_accepted_practice"
related: ["se-11-04", "se-11-06", "se-11-08", "se-11-17"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/07_event_driven_architecture.md
document_type: document
last_reviewed: 2026-11-24
---

# Event-Driven Architecture

## 1. The Event Concept

An event is an immutable record that something happened: `OrderPlaced`, `PaymentCaptured`, `UserRegistered`. Unlike a command (an instruction to do something) or a query (a request for information), an event is a **fact** — it describes reality that already occurred and cannot be undone. This distinction is architecturally fundamental: commands are directed and demand responses; events are broadcast and demand reactions.

Event-driven architecture (EDA) organizes a system around the production, routing, and consumption of events rather than around synchronous request-response chains. Components called **producers** emit events; a **broker** (message queue, pub/sub system, or event stream) routes them; **consumers** react — updating state, triggering workflows, notifying other systems. The architectural consequence is **decoupling in both time and space**: producers don't know who consumes their events (or whether anyone does), consumers don't know who produced them, and neither needs the other to be simultaneously available.

## 2. Types of Events and EDA Variants

EDA spans a spectrum from simple notification to full event-sourced systems:

- **Event notification**: lightweight signals carrying minimal data ("something changed, go look"). Consumers must query the source for details — simple but creates back-pressure and coupling through the query.
- **Event-carried state transfer**: events carry the data needed to update consumer state without querying the source — richer payloads, weaker coupling, at the cost of payload size and potential inconsistency windows.
- **Domain events**: events representing business-meaningful occurrences within a bounded context — `OrderShipped`, `InventoryDepleted`. The lingua franca of domain-driven microservices; published to an enterprise event bus for cross-service integration.
- **Integration events**: events specifically designed for inter-system communication, typically carrying stable identifiers rather than internal object graphs.
- **System/technical events**: infrastructure events — node failures, deployment notifications, metric thresholds — consumed by operational tooling rather than business logic.
- **Event sourcing**: the extreme variant where events are not merely notifications but the **authoritative record** of system state. State is reconstructed by replaying the event log; current state is a projection. Enables complete audit trails, temporal queries, and debugging by replay — at the cost of conceptual complexity, schema evolution challenges, and the need for snapshotting at scale.
- **CQRS (Command Query Responsibility Segregation)**: often paired with event sourcing — separate models for writes (commands producing events) and reads (projections optimized for queries). The write side commands; the read side queries materialized views.

## 3. Messaging Infrastructure

The broker layer is where EDA's operational reality lives:

- **Message queues** (RabbitMQ, Amazon SQS, Azure Service Bus): point-to-point or competing-consumer delivery; messages are typically deleted after acknowledgment. Best for task distribution and work queues.
- **Publish-subscribe systems** (SNS, Redis Pub/Sub, NATS): broadcast to all subscribers; may or may not persist messages.
- **Event streaming platforms** (Apache Kafka, Pulsar, Redpanda): durable, replicated, ordered log abstractions. Producers append; consumers track offsets; messages persist for configurable retention (days to forever). Kafka's log model enables replay, multiple independent consumer groups, and stream processing — making it the dominant platform for event-driven data pipelines and event sourcing at scale.

The critical architectural choice is **queue vs. log semantics**: queues delete on consumption (fire-and-forget task distribution); logs retain (replayable event streams). Logs cost more storage but buy temporal decoupling — consumers can lag arbitrarily and catch up.

## 4. Delivery Semantics and Failure Modes

Distributed messaging cannot deliver exactly-once end-to-end in the general case; systems must choose failure semantics explicitly:

- **At-most-once**: messages may be dropped; acceptable for metrics, telemetry, notifications where loss is tolerable.
- **At-least-once**: messages may be duplicated; consumers must be idempotent. The practical default for most business events — implement idempotency via deduplication keys, idempotent consumers, or transactional outbox patterns.
- **Exactly-once**: achievable only within bounded scopes (Kafka transactions, stream processing frameworks like Kafka Streams/Flink) via coordinated offsets and state — never across arbitrary heterogeneous systems. Claims of "exactly-once" without scope qualification are a red flag.

Ordering is equally subtle: brokers guarantee ordering only within a **partition/key**; global ordering across partitions is unavailable at scale. Systems that require ordered processing must partition by the ordering key (e.g., all events for `orderId=42` to the same partition). Failure modes include poison messages (a message that crashes its consumer repeatedly — needs dead-letter queues), thundering herds (a burst overwhelming consumers — needs backpressure and autoscaling), and event storms (recursive event production — needs circuit breakers).

## 5. Schema Evolution and Contract Management

Events are contracts between producers and consumers that may be developed by different teams on different schedules — making schema evolution a first-class concern. A producer changing an event schema can break consumers deployed months later. Mitigations:

- **Schema registries** (Confluent Schema Registry, Apicurio): central versioned stores enforcing compatibility rules — backward (new schema reads old data), forward (old schema reads new data), full compatibility.
- **Additive-only evolution**: add optional fields, never remove or rename; consumers ignore unknown fields. The safest evolution strategy.
- **Consumer-driven contracts**: consumers publish the schemas they depend on; CI verifies producers satisfy them (Pact, Spring Cloud Contract).
- **Versioned event types**: `OrderPlacedV1`, `OrderPlacedV2` as distinct event types — explicit but multiplies consumer complexity.

The discipline parallels API versioning but is harder because events are asynchronous — a consumer may be running code from six months ago.

## 6. The Transactional Outbox Pattern

The hardest problem in EDA is **atomicity**: how to update a database and publish an event atomically. If you commit the DB change then publish, a crash between loses the event; if you publish then commit, a crash produces an event for uncommitted state. The **transactional outbox** solves this: the service writes the event to an `outbox` table in the same database transaction as the state change; a separate relay process reads the outbox and publishes to the broker. This pattern — or its CDC-based variant using Debezium to stream database changes — is the standard for reliable event publication. Its cost is eventual delivery latency and outbox table management.

## 7. When EDA Is Right — and When It Isn't

EDA excels when: workflows are naturally asynchronous (order fulfillment, payment processing, notification fan-out); multiple independent consumers need the same events; systems must integrate across organizational or technological boundaries; audit and replay are valuable (event sourcing); and scale requires decoupled processing. EDA is wrong when: request-response semantics dominate (CRUD APIs); teams lack distributed-systems maturity; debugging and operational simplicity are paramount; or the "events" are actually commands masquerading as events ("DoThisThing" events that demand execution are commands, not facts).

The failure mode to avoid is **EDA as fashion**: introducing Kafka because it's fashionable when REST calls would suffice. Every event-driven system pays the operational tax — broker management, schema governance, consumer lag monitoring, idempotency engineering — and that tax is only justified by genuine decoupling benefits.

## 8. Event-Driven Architecture in the Larger Landscape

EDA sits at the intersection of several architectural concerns: it is the communication fabric of microservices, the storage model of event-sourced systems, the processing model of stream analytics (Flink, Kafka Streams, ksqlDB), and the integration backbone of event-driven microservices patterns (Richardson's saga, outbox, CQRS). Its deepest contribution to software architecture is the **temporal decoupling** principle — the recognition that not all interactions need synchronous immediacy, and that the system's responsiveness can be improved by allowing components to operate at their own pace.

## 10. A Worked Event Flow: Order Fulfillment

Trace a single business process through an event-driven architecture to see the patterns in operation:

```
1. OrderService receives POST /orders
   → validates, persists Order (status=PENDING)
   → publishes OrderPlaced event to "orders" topic
     (via transactional outbox)

2. PaymentService consumes OrderPlaced
   → charges payment gateway
   → publishes PaymentCaptured (or PaymentFailed)

3. InventoryService consumes OrderPlaced AND PaymentCaptured
   → reserves stock only after payment confirmed
   → publishes InventoryReserved

4. ShippingService consumes InventoryReserved
   → creates shipment, publishes ShipmentCreated

5. NotificationService consumes ShipmentCreated
   → sends customer email/SMS

6. AnalyticsService consumes ALL events
   → builds real-time dashboard projections
```

Key properties visible in this flow: each service owns its state and reacts only to events it cares about; a new consumer (e.g., a fraud-detection service subscribing to `PaymentCaptured`) requires **zero changes** to existing services — this is the spatial decoupling payoff; and every event is replayable — if NotificationService was down for an hour, it catches up by reading the retained log.

The failure paths are equally instructive: if PaymentService crashes mid-charge, the `OrderPlaced` event is already consumed — recovery requires either saga orchestration (a compensating `PaymentFailed` event triggering order cancellation) or manual intervention. If NotificationService crashes after sending but before committing its offset, at-least-once delivery means the customer might get two emails — acceptable for notifications, unacceptable for charges, which is why idempotency design differs per consumer.

## 11. Delivery Semantics: A Decision Table

| Semantic | Guarantee | Implementation | Cost | Use when |
|---|---|---|---|---|
| At-most-once | May drop | Fire-and-forget, no ack | Data loss possible | Metrics, telemetry, ephemeral signals |
| At-least-once | May duplicate | Ack after processing, retry on failure | Consumers must be idempotent | Most business events |
| Exactly-once | No loss, no dup | Kafka transactions, Flink checkpoints | Only within bounded scope, high complexity | Stream processing, financial ledgers |
| Effectively-once | At-least-once + idempotent consumer | Dedup keys, idempotency table | Consumer-side complexity | The practical default for business systems |

The "effectively-once" row deserves emphasis: production systems almost never achieve literal exactly-once across heterogeneous components; they achieve it *effectively* by combining at-least-once delivery with idempotent consumers. A consumer is idempotent when processing the same event twice produces the same result as processing it once — implemented via deduplication tables (`processed_event_ids`), natural keys (`INSERT ... ON CONFLICT DO NOTHING`), or state-machine guards (only transition if current state allows).

## 12. Schema Evolution: Compatibility Rules in Practice

A producer evolves `OrderPlaced` from:

```json
{"orderId": "123", "total": 99.99, "items": [...]}
```

to:

```json
{"orderId": "123", "total": 99.99, "currency": "USD", "items": [...],
 "couponCode": null}
```

Under **backward compatibility** (new schema reads old data): adding `currency` and `couponCode` as optional/nullable is backward-compatible — old events without `currency` still parse (default applied). Under **forward compatibility** (old schema reads new data): old consumers ignore unknown fields — compatible if the consumer's deserializer ignores unknowns (Avro with `ignoreUnknownFields`, Protobuf's natural tolerance). Under **full compatibility**: both directions hold — the safest choice for long-lived topics.

The dangerous changes: renaming fields (`orderId` → `id` breaks all consumers), changing types (`total` from number to string), removing fields consumers depend on, and changing semantics without changing schema (adding a new event type for the same business occurrence). Schema registries enforce these rules automatically — a producer attempting an incompatible change fails CI before deployment.

## 13. Exercises

1. **Event design.** For a ride-sharing platform, design the event types for: rider requests ride, driver accepts, ride starts, ride completes, payment processed, rider cancels. For each: payload fields, partitioning key, consumers, and idempotency strategy.

2. **Outbox implementation.** Sketch the transactional outbox pattern for a service that must update an order and notify a shipping service. Include: the outbox table schema, the relay mechanism, failure handling, and how you'd detect a stuck outbox row.

3. **Consumer lag analysis.** A Kafka consumer group processing `PaymentCaptured` events falls 2 hours behind during a traffic spike. Describe: how you'd detect this (metrics), the immediate mitigation (scale consumers, increase partitions), the correctness risks (are events still valid? has state changed?), and the long-term fix (autoscaling, backpressure).

4. **EDA judgment.** Evaluate whether EDA is appropriate for: (a) a CRUD user-profile API, (b) a fraud-detection pipeline processing transaction events, (c) a real-time inventory sync across 50 warehouses, (d) a simple contact-form submission handler. For each, name the EDA benefit or explain why synchronous would be better.

## 15. Event Sourcing: Deep Dive

Event sourcing is EDA's most powerful and most misunderstood variant:

**Core concept**: The event log is the authoritative record. Current state is a projection — a cache derived by replaying events. There is no "current state" table; state is always computed from events.

**Write path**: Command → validate → append event(s) to log → update projections asynchronously.

**Read path**: Query projections (materialized views optimized for reads) — never query the event log directly for reads.

**Benefits**: complete audit trail (every state change is an event); temporal queries ("what was the state at time T?"); debugging by replay; natural fit for CQRS; event-driven integration.

**Costs**: conceptual complexity (no current state to inspect); schema evolution (events are immutable — changing event schema requires upcasting); snapshotting needed at scale (replaying 1M events per aggregate is slow); eventual consistency (projections lag the log).

**When appropriate**: audit-critical domains (financial ledgers, healthcare records), complex workflows needing replay, systems where "what happened" matters as much as "what is." When inappropriate: simple CRUD, systems where current state is all that matters, teams without distributed-systems maturity.

## 16. CQRS: Separating Read and Write Models

Command Query Responsibility Segregation (CQRS) separates the write model (commands mutate state) from the read model (queries return optimized views):

- **Write side**: commands → domain logic → events → event store. Optimized for correctness and consistency.
- **Read side**: events → projections → read-optimized views. Optimized for query performance.

CQRS is often paired with event sourcing but doesn't require it — you can have CQRS with a traditional database (separate read replicas, materialized views).

**When appropriate**: read-heavy workloads with complex queries; write and read models diverge significantly; scalability requires independent scaling of reads and writes. **When inappropriate**: simple CRUD, small systems where the complexity isn't justified, teams that would struggle with eventual consistency.

## 17. Capstone Exercises

1. **Event sourcing implementation.** For a domain you know, design an event-sourced system: event types, aggregate roots, snapshot strategy, projection design, schema evolution approach.

2. **CQRS design.** For a read-heavy system, design a CQRS architecture: write model, read model, projection mechanism, consistency guarantees, failure handling.

3. **EDA failure analysis.** For a real event-driven system, analyze failure modes: what happens when a consumer is down? When events arrive out of order? When the broker fails? Document recovery procedures.

4. **Schema evolution test.** Evolve an event schema: add a field, rename a field, change a type, remove a field. For each, specify compatibility strategy and test with old consumers.

## 19. EDA Observability: Monitoring Event Systems

Event-driven systems require specialized observability:

- **Consumer lag**: how far behind consumers are — the leading indicator of processing delays.
- **Event throughput**: events/second per topic — capacity planning and anomaly detection.
- **Processing latency**: time from event production to consumption — end-to-end latency measurement.
- **Dead letter queues**: failed events accumulate — alert on DLQ depth, investigate causes.
- **Schema compatibility**: registry violations, consumer failures from schema changes — compatibility monitoring.
- **End-to-end tracing**: trace events through producers → broker → consumers — distributed tracing for async systems.

The observability challenge: events are asynchronous — a request may complete before all downstream processing finishes. Tracing must follow the event flow, not just the synchronous request path.

## 20. EDA Anti-Patterns

- **Event-driven for everything**: using events for simple request-response — adds complexity without benefit.
- **Event sourcing without need**: event sourcing for CRUD systems — complexity without audit/replay benefits.
- **Shared event schemas**: all services consuming the same event types — tight coupling through schema.
- **God topic**: one topic for all events — consumers receive irrelevant events, filtering overhead.
- **Synchronous events**: "events" that demand immediate response — these are commands, not events.
- **Event storms**: recursive event production — one event triggers another triggers another — need circuit breakers.

## 21. Capstone Exercises

1. **EDA design review.** For a real event-driven system, review design: are events used appropriately? Are delivery semantics correct? Is schema evolution managed? Identify improvements.

2. **Consumer lag troubleshooting.** For a real Kafka/RabbitMQ system, diagnose consumer lag: identify slow consumers, scale appropriately, optimize processing, set up lag alerting.

3. **Event sourcing implementation.** For a domain you know, implement event sourcing: event types, aggregate roots, snapshot strategy, projection design. Verify replay correctness.

4. **EDA observability setup.** For a real EDA system, implement observability: consumer lag metrics, event throughput, processing latency, dead letter queue monitoring, end-to-end tracing.

## 22. Summary

Event-driven architecture replaces synchronous dependency chains with fact-based communication through durable logs. Its strengths — temporal and spatial decoupling, replayability, natural fit for asynchronous workflows — come at the cost of distributed-systems complexity that must be engineered deliberately: idempotent consumers, ordered partitioning, schema governance, and the transactional outbox for reliable publication. Used judiciously, EDA is the architecture of systems that must integrate, scale, and evolve asynchronously; used fashionably, it is the architecture of systems that couldn't be bothered to design synchronous boundaries properly.
