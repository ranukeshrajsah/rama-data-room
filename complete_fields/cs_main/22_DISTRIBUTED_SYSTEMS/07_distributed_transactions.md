---
id: ds-07-distributed-transactions
title: "Distributed Transactions Across Systems"
domain: distributed-systems
subdomain: transactions
description: "Transactions spanning multiple databases or services: two-phase commit (2PC), three-phase commit (3PC), XA transactions, sagas for long-lived processes, and modern alternatives (outbox pattern, event sourcing, idempotent APIs). Covers the blocking problem, failure modes, and practical implementation patterns."
abstract: "This treatise examines atomic commitment across distributed systems. It develops two-phase commit (2PC)—the classical protocol with prepare/commit phases and its blocking failure mode—then covers three-phase commit (3PC) and why it doesn't fully solve blocking. It examines XA transactions for database integration, the saga pattern for long-lived business processes with compensating actions, and modern microservices alternatives: the outbox pattern, idempotent receivers, event sourcing, and CQRS. It discusses failure modes, testing strategies, and provides practical guidance for choosing between distributed transactions and alternative patterns."
keywords: [distributed transaction, 2PC, 3PC, saga, XA, outbox pattern, atomicity, microservices]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Gray — 'Notes on Data Base Operating Systems', 1978"
  - "Garcia-Molina & Salem — 'Sagas', SIGMOD 1987"
  - "Richardson — 'Microservices Patterns', Ch. 4"
  - "Bernstein & Newcomer — 'Principles of Transaction Processing'"
evidence_class: widely_accepted_practice
related: [db-11-distributed-transactions, ds-05-consensus, ds-03-message-queues]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/22_DISTRIBUTED_SYSTEMS/07_distributed_transactions.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed Transactions Across Systems

## 1. The Problem

Single-database transactions are easy: one DBMS controls all participants. Distributed transactions span multiple databases, services, or microservices—each with its own transaction manager. No single entity can guarantee atomicity.

Example: e-commerce order requiring (1) inventory decrement, (2) payment charge, (3) order creation, (4) shipping notification. If any fails, all must roll back.

## 2. Two-Phase Commit (2PC)

### 2.1 Protocol

**Phase 1 — Prepare:**
- Coordinator sends `PREPARE` to all participants.
- Each participant executes its portion, writes prepare record to log, votes YES/NO.
- YES = promise to commit if coordinator says so; NO = cannot commit.

**Phase 2 — Commit/Abort:**
- All YES → coordinator sends `COMMIT`; participants commit.
- Any NO or timeout → coordinator sends `ABORT`; participants abort.

### 2.2 The Blocking Problem

If coordinator crashes after `PREPARE` but before `COMMIT`/`ABORT`, participants are stuck in **prepared** state: they've promised to commit but don't know the decision. They cannot unilaterally commit or abort. They must wait for coordinator recovery.

This is the **blocking problem**: coordinator failure can block all participants indefinitely.

### 2.3 Optimizations

- **Presumed abort**: if coordinator crashes, assume abort unless commit received—reduces log writes.
- **Heuristic decision**: participant unilaterally decides after timeout—can cause inconsistency.
- **Read-only optimization**: read-only participants respond immediately.

### 2.4 Implementation: XA

XA standard for distributed transactions across heterogeneous databases:

```sql
-- PostgreSQL XA
BEGIN;
INSERT INTO orders ...;
PREPARE TRANSACTION 'xid1';  -- prepares, waits for coordinator

-- Coordinator decides:
COMMIT PREPARED 'xid1';     -- or ROLLBACK PREPARED 'xid1';
```

XA requires all participants to support it; doesn't work across arbitrary services.

## 3. Three-Phase Commit (3PC)

Adds a third phase to avoid blocking:

- **Phase 1**: prepare (vote).
- **Phase 2**: pre-commit; participants acknowledge and enter pre-committed state.
- **Phase 3**: commit/abort.

Idea: if coordinator fails after pre-commit, participants can elect new coordinator via timeout. **However**, 3PC assumes synchronous communication and can violate atomicity with message delays. Rarely implemented.

## 4. The Saga Pattern

For long-lived transactions (minutes/hours/days), 2PC is inappropriate: holding prepared state kills concurrency. **Sagas** decompose into local transactions with compensating actions:

```
T1: reserve inventory → T2: charge card → T3: ship order
Compensations:
C1: release inventory ← C2: refund card ← C3: cancel shipment
```

If T3 fails, execute C2 then C1. If C2 fails, execute C1. Sagas provide **eventual consistency**: intermediate states visible; system converges to consistent state.

Challenges:
- **Isolation**: intermediate states visible to other transactions.
- **Compensation failures**: compensating actions can fail; need retry/alerting.
- **Semantic rollback**: compensation must undo business effects.

Implementations: Temporal, Cadence, AWS Step Functions, Camunda.

## 5. Modern Alternatives

The microservices literature advocates avoiding distributed transactions:

### 5.1 Outbox Pattern

Instead of writing to DB and publishing to broker in one transaction (impossible), write to **outbox table** in same DB transaction, then relay publishes:

```sql
BEGIN;
INSERT INTO orders ...;
INSERT INTO outbox (event_type, payload) VALUES ('order.created', ...);
COMMIT;
-- Relay reads outbox, publishes to Kafka, marks as sent
```

Guarantees: at-least-once delivery; consumers must be idempotent.

### 5.2 Idempotent Receivers

Design operations to be safely retryable: `PUT /orders/123` with same body is idempotent; `POST /payments` with idempotency key returns same result on retry.

### 5.3 Event Sourcing

Store state as sequence of events; current state derived by replaying. Events immutable and ordered; consumers process asynchronously.

### 5.4 CQRS

Separate write model (commands) from read model (queries). Commands update write store; events propagate to read store asynchronously.

### 5.5 Single-Writer / Partition by Aggregate

Design so each aggregate owned by exactly one service; cross-aggregate consistency via events/sagas.

## 6. When You Must Use Distributed Transactions

Despite alternatives, some cases require atomic commitment:

- **Financial transfers** across accounts in different banks.
- **Legacy system integration** where you can't change the other system.
- **Strict consistency** where eventual consistency is unacceptable.

Options: XA/2PC (with blocking risk), or consensus-based commit (Paxos/Raft) for the decision itself.

## 7. Consensus for Atomic Commitment

Modern approach: use consensus protocol (Paxos, Raft) to agree on commit/abort. Coordinator's decision replicated to majority before sending to participants; participants recover decision from consensus log even if coordinator fails. Eliminates blocking at cost of consensus overhead.

## 8. Failure Modes and Testing

- **Coordinator crash**: participants block until recovery.
- **Participant crash**: coordinator waits for timeout, aborts.
- **Network partition**: coordinator can't reach participant; blocks or aborts.
- **Heuristic commit**: rare; causes inconsistency.

Testing requires fault injection: kill processes, partition networks, delay messages. Tools: Jepsen, Chaos Monkey, Toxiproxy.

## 9. Practical Examples

### 9.1 PostgreSQL XA

```sql
-- Coordinator (e.g., Atomikos, Bitronix)
BEGIN;
INSERT INTO orders ...;
PREPARE TRANSACTION 'xid-orders';

-- Coordinator decides COMMIT:
COMMIT PREPARED 'xid-orders';
```

### 9.2 Kafka + Outbox

```java
// In same DB transaction:
orderRepository.save(order);
outboxRepository.save(new OutboxEvent("order.created", order.toJson()));
// Transaction commits

// Relay:
while (true) {
  List<OutboxEvent> events = outboxRepo.findUnpublished();
  for (event : events) {
    kafkaProducer.send("orders", event.getKey(), event.getPayload());
    outboxRepo.markPublished(event.getId());
  }
}
```

### 9.3 Saga with Temporal

```java
@WorkflowInterface
public interface OrderWorkflow {
  @WorkflowMethod
  void processOrder(Order order);
}
// Activities: reserveInventory → chargeCard → shipOrder
// Compensations: releaseInventory, refundCard, cancelShipment
```

## 10. Summary

Distributed transactions are the hardest problem in database systems: achieving atomicity across independent failure domains. 2PC provides the mechanism but suffers blocking; 3PC doesn't fully solve it; sagas provide eventual consistency for long processes; modern microservices avoid the problem via outbox, idempotency, and event sourcing. The choice depends on consistency requirements, latency tolerance, and operational complexity. When in doubt, prefer sagas and eventual consistency over 2PC—unless you have a compelling reason for strong atomicity.

## 11. Two-Phase Commit: Formal Analysis

### 11.1 The Protocol Precisely

2PC coordinates $n$ participants through a single coordinator:

**Phase 1 — Voting**:
- Coordinator sends `PREPARE(xid)` to all participants.
- Each participant executes its portion of the transaction locally, writes a prepare record to its log (enabling recovery), and votes YES or NO.
- YES means "I promise to commit if you tell me to"; NO means "I cannot commit."

**Phase 2 — Decision**:
- If all vote YES: coordinator writes commit record, sends `COMMIT(xid)`; participants commit.
- If any vote NO or coordinator times out: coordinator sends `ABORT(xid)`; participants abort.

### 11.2 The Blocking Problem Formalized

If coordinator crashes after sending `PREPARE` but before sending `COMMIT`/`ABORT`, participants are in **prepared** state. They cannot:

- **Commit unilaterally**: coordinator might have decided abort.
- **Abort unilaterally**: coordinator might have decided commit.

They must wait for coordinator recovery. If coordinator is permanently dead, participants block indefinitely (or until heuristic decision).

This is **blocking**: coordinator failure blocks all participants. The probability depends on coordinator reliability; in practice, coordinators are made highly available (clustered, replicated) but blocking remains possible.

### 11.3 Recovery Protocol

On restart, coordinator examines its log:

- If commit record exists: resend `COMMIT` to all participants.
- If abort record exists: resend `ABORT`.
- If no decision record: coordinator must block until it can contact all participants and determine their votes. If all voted YES, coordinator can decide commit; if any NO, abort.

Participants in prepared state periodically check with coordinator; on coordinator recovery, they get the decision.

### 11.4 Optimizations

- **Presumed abort**: if coordinator crashes, assume abort unless commit received. Reduces log writes (don't write abort records). Risk: if coordinator actually committed, data loss.
- **Heuristic decision**: participant unilaterally commits or aborts after timeout. Can cause inconsistency (some commit, some abort). Only for non-critical data.
- **Read-only optimization**: read-only participants respond immediately without preparing; coordinator doesn't wait for them in phase 2.
- **Nested 2PC**: for transactions spanning multiple coordinators; rarely used due to complexity.

## 12. Three-Phase Commit: Why It Doesn't Work

### 12.1 The Protocol

3PC adds a third phase to avoid blocking:

- **Phase 1**: prepare (vote) — same as 2PC.
- **Phase 2**: pre-commit — coordinator sends `PRE-COMMIT`; participants acknowledge and enter **pre-committed** state.
- **Phase 3**: commit/abort — coordinator sends `COMMIT` or `ABORT`.

Idea: if coordinator fails after pre-commit, participants can elect new coordinator via timeout and continue. Pre-committed state means "we're committed unless told otherwise."

### 12.2 Why 3PC Fails

3PC assumes **synchronous communication**: messages arrive within known time. In asynchronous systems, a participant can't distinguish "coordinator crashed" from "message delayed." If participant times out and elects new coordinator, but old coordinator is just slow, two coordinators may make conflicting decisions.

Formally, 3PC can violate **atomicity**: some participants commit while others abort, if network delays cause partition during phase 3. This is why 3PC is rarely implemented in practice—it's theoretically interesting but practically unreliable.

## 13. The Saga Pattern Deep Dive

### 13.1 Saga Structure

A saga decomposes a long-lived transaction into a sequence of **local transactions**, each with a **compensating action**:

```
T1: reserve inventory     → C1: release inventory
T2: charge payment        → C2: refund payment
T3: create shipment       → C3: cancel shipment
T4: send confirmation     → C4: send cancellation
```

If $T_k$ fails, execute $C_{k-1}, C_{k-2}, ..., C_1$ in reverse order. Each $C_i$ undoes the business effect of $T_i$.

### 13.2 Saga Execution Models

**Choreography**: each service publishes events; other services react. No central coordinator. Simple but hard to track state.

**Orchestration**: central coordinator (Temporal, Cadence, Step Functions) directs services. Easier to manage complex flows; single point of failure (but durable execution mitigates).

### 13.3 Saga Challenges

- **Isolation**: intermediate states visible to other transactions. E.g., inventory reserved but payment not yet charged; another transaction sees reserved inventory.
- **Compensation failures**: $C_i$ can fail; need retry, alerting, manual intervention.
- **Semantic rollback**: $C_i$ must undo business effects, not just data changes. E.g., refund may have different semantics than original charge (fees, partial refunds).
- **Ordering**: compensations must run in reverse order; concurrent failures complicate this.

### 13.4 Saga vs 2PC

| Aspect | 2PC | Saga |
|---|---|---|
| Duration | Short (seconds) | Long (minutes–days) |
| Isolation | Strong (prepared state) | Weak (intermediate states visible) |
| Consistency | Atomic | Eventual |
| Failure handling | Blocking | Compensating actions |
| Concurrency | Low (locks held) | High (no locks) |
| Complexity | Coordinator + participants | Saga definition + compensations |

## 14. Modern Alternatives: Detailed Patterns

### 14.1 Outbox Pattern

**Problem**: write to database and publish to message broker atomically—impossible (two systems, no shared transaction).

**Solution**: write event to `outbox` table in same DB transaction as business write; relay process polls outbox and publishes to broker.

```sql
BEGIN;
INSERT INTO orders (id, customer, total) VALUES (...);
INSERT INTO outbox (id, aggregate_id, event_type, payload, created_at)
VALUES (..., 'order.created', '{...}', now());
COMMIT;
```

**Relay**: polls `outbox` for unpublished rows, publishes to Kafka/RabbitMQ, marks as published. Guarantees at-least-once; consumers must be idempotent.

**Variants**:
- **Polling relay**: simple; adds latency (poll interval).
- **Transaction log tailing**: Debezium reads DB WAL/binlog; captures outbox inserts; streams to Kafka. Lower latency, more complex.
- **Kafka Connect**: managed CDC; Debezium source connector.

### 14.2 Idempotent Receivers

Design operations to be safely retryable:

- **Natural idempotency**: `PUT /orders/123` with same body; `DELETE /orders/123`.
- **Idempotency keys**: `POST /payments` with `Idempotency-Key: uuid`; server stores response keyed by UUID; replay returns stored response.
- **Deduplication**: server stores processed message IDs; ignores duplicates.

Stripe's idempotency keys are the canonical example: client generates UUID per logical operation; retries with same key return same result.

### 14.3 Event Sourcing

Store state as sequence of events; current state derived by replaying. Benefits: complete audit trail, temporal queries, easy debugging. Costs: schema evolution, snapshot management, eventual consistency.

### 14.4 CQRS

Separate write model (commands → events) from read model (projections → queries). Commands update write store; events propagate to read store asynchronously. Benefits: read models optimized for queries; write model stays normalized. Costs: eventual consistency, operational complexity.

### 14.5 Single-Writer / Aggregate Ownership

Design so each aggregate owned by exactly one service; cross-aggregate consistency via events/sagas. This is the microservices principle: avoid distributed transactions by design.

## 15. Consensus for Atomic Commitment

### 15.1 Consensus-Based Commit

Modern approach: use consensus protocol (Paxos, Raft) to agree on commit/abort. Coordinator's decision replicated to majority before sending to participants; participants recover decision from consensus log even if coordinator fails. Eliminates blocking at cost of consensus overhead.

### 15.2 When to Use

- **Financial transfers** across accounts in different banks.
- **Legacy system integration** where you can't change the other system.
- **Strict consistency** where eventual consistency is unacceptable.

### 15.3 Implementation

- **etcd/Raft**: coordinator writes decision to etcd; participants watch for decision key.
- **Custom consensus**: implement 2PC decision via Paxos/Raft directly.
- **Cloud services**: AWS DynamoDB transactions, Azure Cosmos DB transactions provide atomic commitment across partitions.

## 16. Failure Modes and Testing

### 16.1 Failure Modes

- **Coordinator crash**: participants block until recovery (2PC) or continue via consensus (modern).
- **Participant crash**: coordinator waits for timeout, aborts.
- **Network partition**: coordinator can't reach participant; blocks or aborts.
- **Heuristic commit**: rare; causes inconsistency.
- **Compensation failure**: saga compensation fails; needs retry/manual.

### 16.2 Testing Strategies

- **Fault injection**: kill processes, partition networks, delay messages. Tools: Jepsen, Chaos Monkey, Toxiproxy.
- **Model checking**: verify protocol correctness under all failure scenarios.
- **Integration testing**: test with real databases, brokers, services.
- **Chaos engineering**: deliberately introduce failures in production to test resilience.

## 17. Practical Examples

### 17.1 PostgreSQL XA

```sql
-- Coordinator (e.g., Atomikos, Bitronix)
BEGIN;
INSERT INTO orders ...;
PREPARE TRANSACTION 'xid-orders';

-- Coordinator decides COMMIT:
COMMIT PREPARED 'xid-orders';
```

XA requires all participants to support it; doesn't work across arbitrary services.

### 17.2 Kafka + Outbox

```java
// In same DB transaction:
orderRepository.save(order);
outboxRepository.save(new OutboxEvent("order.created", order.toJson()));
// Transaction commits

// Relay:
while (true) {
  List<OutboxEvent> events = outboxRepo.findUnpublished();
  for (event : events) {
    kafkaProducer.send("orders", event.getKey(), event.getPayload());
    outboxRepo.markPublished(event.getId());
  }
}
```

### 17.3 Saga with Temporal

```java
@WorkflowInterface
public interface OrderWorkflow {
  @WorkflowMethod
  void processOrder(Order order);
}
// Activities: reserveInventory → chargeCard → shipOrder
// Compensations: releaseInventory, refundCard, cancelShipment
```

## 18. Exercises

1. **2PC simulation.** Simulate 2PC with 3 participants: coordinator sends PREPARE, all vote YES, coordinator crashes before COMMIT. Show participant state and recovery.

2. **Saga design.** Design a saga for hotel booking: reserve room → charge card → confirm booking → send confirmation email. Define compensations for each step.

3. **Outbox implementation.** Implement an outbox relay in pseudocode: poll unpublished events, publish to Kafka, handle failures, ensure at-least-once.

4. **Idempotency key design.** Design idempotency for `POST /payments`: specify request schema, server dedup table, replay behavior, TTL policy.

5. **Consistency choice.** Your e-commerce site needs: order creation, payment, inventory. Choose between 2PC, saga, outbox+events. Justify with consistency, latency, complexity trade-offs.

## 19. Further Reading

- Gray, "Notes on Data Base Operating Systems" (1978) — 2PC original.
- Garcia-Molina & Salem, "Sagas" (SIGMOD 1987) — saga pattern.
- Richardson, *Microservices Patterns*, Ch. 4 — distributed transactions in microservices.
- Bernstein & Newcomer, *Principles of Transaction Processing* — comprehensive transaction theory.
- Vogels, "Eventually Consistent" (CACM 2009) — consistency models.

## 20. Worked Example: E-Commerce Order Saga

**Business process**: customer places order → system must (1) reserve inventory, (2) charge payment, (3) create shipment, (4) send confirmation.

**Saga definition** (orchestration with Temporal):

```java
@WorkflowInterface
public interface OrderWorkflow {
  @WorkflowMethod
  void processOrder(Order order);

  @ActivityMethod
  void reserveInventory(Order order);

  @ActivityMethod
  void chargePayment(Order order);

  @ActivityMethod
  void createShipment(Order order);

  @ActivityMethod
  void sendConfirmation(Order order);

  // Compensations
  @ActivityMethod
  void releaseInventory(Order order);

  @ActivityMethod
  void refundPayment(Order order);

  @ActivityMethod
  void cancelShipment(Order order);
}
```

**Execution flow**:

1. `reserveInventory(order)` → success; inventory reserved.
2. `chargePayment(order)` → success; payment charged.
3. `createShipment(order)` → **fails** (shipping API down).
4. Saga executes compensations in reverse:
   - `refundPayment(order)` → payment refunded.
   - `releaseInventory(order)` → inventory released.
5. Order marked as failed; customer notified.

**Failure scenarios**:

- `chargePayment` fails: execute `releaseInventory` only.
- `sendConfirmation` fails: execute `cancelShipment`, `refundPayment`, `releaseInventory`.
- Compensation fails: retry with exponential backoff; alert if persistent failure.

## 21. Distributed Transaction Anti-Patterns

- **Using 2PC for long-lived transactions**: holding prepared state for minutes/hours kills concurrency. Fix: use sagas for long processes.
- **Ignoring compensation failures**: if compensation fails, system inconsistent; need retry/alerting/manual. Fix: robust compensation with monitoring.
- **Dual-write without outbox**: writing to DB and publishing to broker separately; can lose one. Fix: outbox pattern or CDC.
- **Non-idempotent receivers**: retries cause duplicate processing. Fix: idempotency keys, dedup tables.
- **Assuming exactly-once**: transport provides at-least-once; exactly-once requires idempotency. Fix: design for at-least-once + idempotent consumers.
- **No fault injection testing**: not testing coordinator/participant crashes; bugs in production. Fix: Jepsen, Chaos Monkey, fault injection.
- **Overusing distributed transactions**: when possible, design to avoid them (single-writer, aggregate ownership). Fix: microservices principles.

## 22. Choosing the Right Pattern: Decision Guide

| Requirement | Recommended pattern | Why |
|---|---|---|
| Short transaction, few participants, strict atomicity | 2PC/XA | Strong consistency; acceptable blocking risk |
| Long-lived process (minutes–days) | Saga | No locks; eventual consistency; compensations |
| Microservices, avoid coupling | Outbox + events | No distributed transaction; at-least-once delivery |
| High-throughput, tolerant of duplicates | Idempotent receivers | Simple; safe retries |
| Audit trail, temporal queries | Event sourcing | Complete history; replayable |
| Read/write separation | CQRS | Optimized reads; eventual consistency |
| Legacy integration | 2PC or consensus commit | Can't change other system; need atomicity |

The art is matching the pattern to your consistency, latency, and complexity requirements—not forcing one pattern everywhere.
