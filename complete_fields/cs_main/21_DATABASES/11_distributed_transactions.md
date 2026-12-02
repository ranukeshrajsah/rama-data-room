---
id: db-11-distributed-transactions
title: "Distributed Transactions"
domain: databases
subdomain: distributed
description: "Transactions spanning multiple databases or services: the two-phase commit (2PC) protocol and its blocking problem, three-phase commit and its limitations, XA transactions, the saga pattern for long-lived transactions, consensus protocols for commit decisions, and modern alternatives (outbox pattern, event sourcing, idempotent receivers) that avoid distributed transactions entirely."
abstract: "This treatise examines how atomicity is achieved across multiple independent databases or services. It presents two-phase commit (prepare/commit) in detail—its protocol, the blocking failure mode, and optimizations (presumed abort, heuristic decisions)—then covers three-phase commit (and why it doesn't fully solve blocking), XA distributed transactions, and the saga pattern for compensating transactions. It surveys modern alternatives that sidestep distributed transactions: the outbox pattern, idempotent APIs, event sourcing, and the 'avoid distributed transactions' guidance from microservices literature. Practical examples use PostgreSQL, Kafka, and real-world failure scenarios."
keywords: [distributed transaction, two-phase commit, 2PC, 3PC, saga, XA, outbox pattern, atomicity, consensus]
agent: agent_data_infra
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Gray — 'Notes on Data Base Operating Systems', 1978"
  - "Bernstein & Newcomer — 'Principles of Transaction Processing', 1997"
  - "Garcia-Molina & Salem — 'Sagas', SIGMOD 1987"
  - "Richardson — 'Microservices Patterns', Ch. 4 (sagas, outbox)"
evidence_class: widely_accepted_practice
related: [db-07-transactions, db-09-recovery, ds-05-consensus, ds-07-distributed-transactions]
verification_status: reviewed
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/21_DATABASES/11_distributed_transactions.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed Transactions

## 1. The Problem

A single-database transaction is managed by one DBMS that controls all participants. When an operation spans multiple databases, services, or microservices—each with its own transaction manager—no single entity can guarantee atomicity. Distributed transactions extend the transaction abstraction across process and machine boundaries.

The canonical example: an e-commerce order that must (1) decrement inventory in the inventory DB, (2) charge the customer's card via a payment service, (3) create an order record in the orders DB, (4) notify the shipping service. If any step fails, all prior steps must be undone. Without distributed transactions, this requires careful application-level orchestration.

## 2. Two-Phase Commit (2PC)

2PC is the classical protocol for atomic commitment across multiple participants. It assumes a **coordinator** (transaction manager) and **participants** (resource managers, typically DBMSs).

### 2.1 Protocol

**Phase 1 — Prepare:**
1. Coordinator sends `PREPARE` to all participants.
2. Each participant executes its portion of the transaction, writes all changes to its local log (including a prepare record), and votes:
   - **YES**: promise to commit if coordinator says so (durable decision).
   - **NO**: cannot commit; must abort.
3. Participant responds with vote and enters **prepared** state.

**Phase 2 — Commit/Abort:**
- If all vote YES: coordinator sends `COMMIT` to all; participants commit.
- If any vote NO or timeout: coordinator sends `ABORT` to all; participants abort.

### 2.2 The Blocking Problem

If the coordinator fails after sending `PREPARE` but before sending `COMMIT`/`ABORT`, participants are stuck in **prepared** state: they've promised to commit but don't know the decision. They cannot unilaterally commit or abort (committing risks inconsistency if coordinator aborts; aborting risks inconsistency if coordinator commits). They must wait for the coordinator to recover.

This is the **blocking problem**: a coordinator failure can block all participants indefinitely. In practice, coordinator recovery (from its log) resolves this, but the window of blocking can be long.

### 2.3 Optimizations

- **Presumed abort**: if coordinator crashes, participants assume abort unless they receive commit. Reduces log writes for aborts.
- **Presumed nothing**: participants must wait for coordinator decision.
- **Heuristic decision**: a participant that has waited too long may unilaterally decide (commit or abort) based on local policy. This can cause inconsistency if wrong, but avoids indefinite blocking. Rarely used in practice.
- **Read-only optimization**: participants that only read can respond immediately without prepare.

### 2.4 Implementation: XA

The XA standard (X/Open) defines the interface between transaction managers and resource managers. PostgreSQL supports XA via `PREPARE TRANSACTION` / `COMMIT PREPARED` / `ROLLBACK PREPARED`. A typical XA flow:

```sql
-- Application or middleware coordinates
BEGIN;
INSERT INTO orders ...;
PREPARE TRANSACTION 'xid1';  -- PostgreSQL: prepares, waits for commit

-- Coordinator decides, then:
COMMIT PREPARED 'xid1';     -- or ROLLBACK PREPARED 'xid1';
```

XA requires all participants to support two-phase commit; it doesn't work across heterogeneous systems unless they implement XA. Performance overhead: two round-trips per transaction, log writes for prepare/commit.

## 3. Three-Phase Commit (3PC)

3PC adds a third phase to avoid blocking:

- **Phase 1**: same as 2PC prepare (vote).
- **Phase 2**: coordinator sends `PRE-COMMIT` to all; participants acknowledge and enter pre-committed state.
- **Phase 3**: coordinator sends `COMMIT`/`ABORT`; participants finalize.

The idea: if coordinator fails after pre-commit, participants can elect a new coordinator via timeout and reach consensus. **However**, 3PC assumes synchronous communication and does not work in asynchronous networks (it can violate atomicity if messages are delayed). It's rarely implemented; Paxos/Raft-based consensus is the modern solution.

## 4. The Saga Pattern

For long-lived transactions (business processes spanning minutes/hours/days), 2PC is inappropriate: holding locks/prepared state for that long kills concurrency. **Sagas** (Garcia-Molina & Salem, 1987) decompose a transaction into a sequence of local transactions, each with a compensating action:

```
T1: reserve inventory → T2: charge card → T3: ship order
Compensations:
C1: release inventory ← C2: refund card ← C3: cancel shipment
```

If T3 fails, execute C2 then C1. If C2 fails, execute C1. Sagas provide **eventual consistency**: intermediate states are visible; the system converges to a consistent state.

Challenges:
- **Isolation**: intermediate states are visible to other transactions (dirty reads across saga steps).
- **Compensation failures**: compensating actions can fail; need retry/alerting.
- **Semantic rollback**: compensation must undo business effects, not just data changes.

Implementations: Temporal, Cadence, AWS Step Functions, Camunda, custom orchestrators.

## 5. Modern Alternatives: Avoid Distributed Transactions

The microservices literature (Richardson, "Microservices Patterns") advocates avoiding distributed transactions entirely:

### 5.1 Outbox Pattern

Instead of writing to DB and publishing to message broker in one transaction (impossible—two systems), write to an **outbox table** in the same DB transaction, then a relay publishes to the broker:

```sql
BEGIN;
INSERT INTO orders ...;
INSERT INTO outbox (event_type, payload) VALUES ('order.created', ...);
COMMIT;
-- Relay process reads outbox, publishes to Kafka, marks as sent
```

Guarantees: at-least-once delivery (relay may publish twice; consumers must be idempotent). No distributed transaction needed.

### 5.2 Idempotent Receivers

Design operations to be safely retryable: `PUT /orders/123` with same body is idempotent; `POST /payments` with idempotency key returns same result on retry. This handles at-least-once delivery and retries without transactions.

### 5.3 Event Sourcing

Store state as a sequence of events; current state is derived by replaying events. Events are immutable and ordered; consumers process them asynchronously. Provides audit trail and temporal queries; requires event schema evolution and snapshotting for performance.

### 5.4 CQRS (Command Query Responsibility Segregation)

Separate write model (commands) from read model (queries). Commands update write store; events propagate to read store asynchronously. Read store can be eventually consistent; write store handles consistency.

### 5.5 Single-Writer / Partition by Aggregate

Design services so each aggregate (order, customer) is owned by exactly one service; cross-aggregate consistency via events/sagas, not transactions.

## 6. When You Must Use Distributed Transactions

Despite the alternatives, some cases require atomic commitment:

- **Financial transfers** across accounts in different banks (rare; usually via payment networks).
- **Legacy system integration** where you can't change the other system.
- **Strict consistency requirements** where eventual consistency is unacceptable.

In these cases, options: XA/2PC (with blocking risk), or consensus-based commit (Paxos/Raft) for the decision itself.

## 7. Consensus for Atomic Commitment

Modern approach: use a consensus protocol (Paxos, Raft) to agree on commit/abort across participants. The coordinator's decision is replicated to a majority before being sent to participants; participants can recover the decision from the consensus log even if coordinator fails. This eliminates blocking at the cost of consensus overhead. Implementations: Google Chubby (lock service), etcd (Raft-based), custom solutions.

## 8. Practical Examples

### 8.1 PostgreSQL XA

```sql
-- Coordinator (e.g., Atomikos, Bitronix, Narayana)
-- Participant 1: orders DB
BEGIN;
INSERT INTO orders ...;
PREPARE TRANSACTION 'xid-orders';

-- Participant 2: inventory DB
BEGIN;
UPDATE inventory SET qty = qty - 1 WHERE sku = 'ABC';
PREPARE TRANSACTION 'xid-inventory';

-- Coordinator decides COMMIT:
COMMIT PREPARED 'xid-orders';
COMMIT PREPARED 'xid-inventory';
```

If coordinator crashes after prepare, on restart it reads its log and sends commit/abort to all prepared transactions.

### 8.2 Kafka + Outbox

```java
// In same DB transaction:
orderRepository.save(order);
outboxRepository.save(new OutboxEvent("order.created", order.toJson()));
// Transaction commits

// Relay (Debezium, custom):
while (true) {
  List<OutboxEvent> events = outboxRepo.findUnpublished();
  for (event : events) {
    kafkaProducer.send("orders", event.getKey(), event.getPayload());
    outboxRepo.markPublished(event.getId());
  }
}
```

### 8.3 Saga with Temporal

```java
@WorkflowInterface
public interface OrderWorkflow {
  @WorkflowMethod
  void processOrder(Order order);
}

// Activities:
// reserveInventory(order) → chargeCard(order) → shipOrder(order)
// Compensations: releaseInventory, refundCard, cancelShipment
```

Temporal handles retries, timeouts, and compensation automatically.

## 9. Failure Modes and Testing

- **Coordinator crash**: participants block until recovery; test by killing coordinator mid-2PC.
- **Participant crash**: coordinator waits for timeout, aborts; participant recovers and rolls back.
- **Network partition**: coordinator can't reach participant; blocks or aborts depending on timeout.
- **Heuristic commit**: rare; causes inconsistency; monitor for `XAER_HEURCOM`/`XAER_HEURRB` errors.

Testing distributed transactions requires fault injection: kill processes, partition networks, delay messages. Tools: Jepsen (Kyle Kingsbury), Chaos Monkey, Toxiproxy.

## 10. Scope Note: This Treatise vs the Systems-Level View

This treatise takes the **DBMS-internal** perspective: how a database engine implements atomic commitment when *it* is a participant in a wider transaction—XA resource managers, `PREPARE TRANSACTION`, transaction-manager logs, and how DB-level guarantees interact with application-level patterns. The sister treatise `22_DISTRIBUTED_SYSTEMS/07_distributed_transactions.md` takes the **systems-level** perspective: service choreography, saga orchestration frameworks, message-driven workflows, and the microservices patterns (outbox, inbox, idempotent consumer) that avoid distributed transactions at the application tier. Read both: this one explains what happens *inside* the database when it joins a distributed transaction; that one explains what happens *between* services when you choose not to use one.

## 11. XA and Two-Phase Commit Inside the Database

The X/Open XA standard defines the interface between a **transaction manager (TM)** and **resource managers (RMs)**—typically DBMS instances. The protocol:

```
TM                                    RM (PostgreSQL)
 |-- xa_open -------------------------------->|
 |-- xa_start(xid='xid:12345') ------------->|  BEGIN; work happens
 |        ... application does INSERT/UPDATE ...
 |-- xa_end(OK) ---------------------------->|
 |-- xa_prepare(xid) ----------------------->|  PREPARE TRANSACTION 'xid:12345';
 |        (RM durably records prepared state, |
 |         holds locks, cannot roll back)    |
 |         <-- xa_prepare returns OK --------|
 |-- xa_commit(xid) ------------------------>|  COMMIT PREPARED 'xid:12345';
 |         <-- xa_commit returns OK ---------|
 |-- xa_close ------------------------------>|
```

PostgreSQL implements the RM side with `PREPARE TRANSACTION` and `COMMIT PREPARED`:

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
PREPARE TRANSACTION 'xid:order-42-inventory-7';  -- durable prepared state
-- Later, after TM decides:
COMMIT PREPARED 'xid:order-42-inventory-7';
-- or ROLLBACK PREPARED 'xid:...';
```

Key DB-internal facts:

- `PREPARE TRANSACTION` writes a **prepared transaction record** to disk (`pg_twophase`, `pg_prepared_xacts`). The transaction survives even if the session disconnects.
- Prepared transactions **hold all locks** until resolved—this is why 2PC blocking propagates into the database: a prepared-but-uncommitted transaction pins rows and can block unrelated writers.
- `max_prepared_transactions` must be > 0 (default 0 in PostgreSQL, meaning `PREPARE TRANSACTION` fails unless configured). Production systems using XA set it explicitly.
- Recovery: on restart, PostgreSQL scans `pg_prepared_xacts` and resolves prepared transactions according to the TM's decision (which itself must be durable via its own log).

## 12. The Outbox Pattern at the Database Level

The outbox pattern is the most practical alternative to distributed transactions for "database + message broker" atomicity. The DBMS-internal mechanics:

```sql
CREATE TABLE outbox (
  id BIGSERIAL PRIMARY KEY,
  aggregate_id UUID NOT NULL,
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL,
  created_at TIMESTAMPTZ DEFAULT now(),
  published_at TIMESTAMPTZ
);

-- In the SAME transaction as the business write:
BEGIN;
UPDATE inventory SET qty = qty - 1 WHERE sku = 'WIDGET';
INSERT INTO outbox (aggregate_id, event_type, payload)
VALUES ('ord-123', 'inventory.reserved',
        '{"sku":"WIDGET","qty":1}'::jsonb);
COMMIT;
```

A relay process polls `outbox WHERE published_at IS NULL`, publishes to Kafka/RabbitMQ, then marks `published_at`. Because the business write and the outbox row commit atomically, the event is guaranteed to exist if the state change exists. The relay must be **idempotent** (consumers dedupe by event ID) and **at-least-once** (crash between publish and mark → duplicate publish).

PostgreSQL-specific optimization: `LISTEN/NOTIFY` can wake the relay instantly instead of polling, though NOTIFY is not durable—use it as a hint, not the mechanism. Logical decoding (`pgoutput`, Debezium) generalizes this: the WAL itself becomes the outbox, and change-data-capture streams every committed change to Kafka with exactly the durability guarantees WAL provides.

## 13. Exercises

1. **XA walkthrough.** Trace `xa_prepare`/`xa_commit` for a transaction spanning PostgreSQL and MySQL. Identify the exact point of no return and what each RM guarantees before and after it.

2. **Outbox correctness proof.** Prove that the outbox pattern provides atomicity between the business write and event publication. Identify the failure window (relay crash after publish, before mark) and the deduplication requirement on consumers.

3. **Prepared transaction inspection.** Write SQL to list all prepared transactions, their age, and what locks they hold (`pg_locks` joined to `pg_prepared_xacts`). Explain why a stale prepared transaction is an operational emergency.

4. **Saga vs 2PC decision.** An order workflow has 5 steps with compensations. Argue for saga vs XA-based 2PC based on: step latency, compensation feasibility, consistency requirements, and operational complexity.

5. **CDC vs outbox.** Compare Debezium logical decoding against the manual outbox table: which is simpler to operate, which has lower latency, which handles schema evolution better?

## 14. Summary

Distributed transactions are the hardest problem in database systems: achieving atomicity across independent failure domains. 2PC provides the mechanism but suffers blocking; 3PC doesn't fully solve it; sagas provide eventual consistency for long processes; modern microservices avoid the problem via outbox, idempotency, and event sourcing. The choice depends on consistency requirements, latency tolerance, and operational complexity. When in doubt, prefer sagas and eventual consistency over 2PC—unless you have a compelling reason for strong atomicity.

## 15. The Blocking Problem, Formalized

The 2PC blocking scenario deserves a precise statement because it is the impossibility result that motivates every alternative:

**Theorem (blocking).** In an asynchronous system, no protocol guarantees both *non-blocking* (participants never wait indefinitely for a decision) and *atomic commitment* (all participants commit or all abort) when the coordinator may fail. This is a direct consequence of the FLP impossibility result applied to the commit decision.

**The precise failure window.** After a participant votes YES in phase 1, it holds its locks and its prepared record is durable. If the coordinator fails before broadcasting the phase-2 decision, the participant faces a dilemma:

- **Commit unilaterally?** If the coordinator had already decided ABORT (and logged it), committing creates a state where this participant applied changes the others didn't—violating atomicity.
- **Abort unilaterally?** Symmetric risk if the coordinator decided COMMIT.
- **Wait?** Safe but potentially forever—until the coordinator's log is recovered by a standby or operator intervention.

2PC chooses safety over liveness: participants *must* wait. This is why production deployments pair 2PC with: (a) fast coordinator failover (transaction manager on a replicated log, e.g., etcd-backed), (b) aggressive timeouts that convert "wait" into "abort" only when the coordinator is *provably* dead (not merely partitioned), and (c) heuristic escapes for true disasters.

## 16. Coordinator Recovery and the Transaction Manager Log

The coordinator is itself a database: it must durably record its own decision before acting on it. The TM log records:

```
BEGIN xid
  PREPARED xid → participant votes (all YES?)
  DECISION xid = COMMIT | ABORT   ← the point of no return
  END xid
```

On restart, the TM scans its log:

- Transactions with BEGIN but no DECISION: the TM must re-drive phase 1 or abort—participants that prepared are still waiting; the TM queries them (`xa_recover`) to learn their state.
- Transactions with DECISION=COMMIT but incomplete phase-2 delivery: resend COMMIT to all participants (idempotent—`COMMIT PREPARED` on an already-committed xid is a no-op or error the TM treats as success).
- Transactions with DECISION=ABORT: resend ABORT.

**The subtle case**: TM crashes *between* writing DECISION=COMMIT and sending it. On recovery it finds DECISION=COMMIT and re-sends—correct, because the decision was durable before any participant could have learned otherwise. The invariant: **the DECISION record must be flushed before the first phase-2 message is sent**. Violate it and a participant could commit while the TM's log says abort.

**`xa_recover`**: participants expose prepared transactions via `xa_recover`; the TM uses this on startup to resynchronize—any xid the participant has prepared that the TM doesn't know about is adopted (the TM must have logged BEGIN for it, or it's an orphan requiring manual resolution).

## 17. XA Pitfalls and Operational Realities

XA is powerful but operationally treacherous:

- **`max_prepared_transactions = 0` (PostgreSQL default)**: `PREPARE TRANSACTION` fails outright. Setting it >0 enables XA but every prepared transaction consumes shared memory and holds locks—an unbounded number of prepared transactions is a denial-of-service vector. Monitor `pg_prepared_xacts` religiously.
- **Stuck prepared transactions**: a prepared transaction that never resolves pins rows and blocks vacuum (its xmin horizon never advances). `SELECT * FROM pg_prepared_xacts` plus age should alert at >minutes, not hours.
- **Heuristic outcomes**: XA defines `XAER_HEURCOM` (heuristically committed) and `XAER_HEURRB` (heuristically rolled back) return codes for when a participant unilaterally decided. These are *inconsistency alarms*—the transaction may be half-committed across participants. Treat any heuristic outcome as a Sev-1 requiring manual reconciliation.
- **Nested/chained transactions**: XA supports `xa_start` with `TMJOIN` (join an existing global transaction—savepoint-like) and `TMRESUME`/`TMSUSPEND` (suspend and resume). These flags are widely misused; `TMJOIN` requires the xid to already exist and be prepared-compatible, and misuse produces subtle isolation violations.
- **Performance**: 2PC costs two synchronous round-trips plus durable prepare/commit records per participant. For a 5-participant transaction that's ~10 network hops and 10 fsyncs minimum. This is why XA is reserved for cases where atomicity genuinely requires it—not as a default.

## 18. The Decision Framework

Choosing between the mechanisms:

| Requirement | Recommended approach |
|---|---|
| Cross-service atomicity, low latency tolerance | Saga + compensations |
| DB + message broker atomicity | Outbox pattern (+ idempotent consumers) |
| Legacy XA-compliant systems must interoperate | 2PC/XA with TM failover |
| Strong atomicity, few participants, rare transactions | 2PC with presumed-abort optimization |
| Long-running business process (minutes–days) | Saga (Temporal/Cadence/Step Functions) |
| Read-heavy cross-service queries | CQRS + eventual consistency |
| Exactly-once effect across services | Idempotency keys + dedup, not transactions |

The meta-principle from the microservices literature: **distributed transactions are a design smell**. If you find yourself needing 2PC, ask whether the boundary is drawn wrong—whether the two "participants" should be one service, one database, or one aggregate. The patterns that avoid distributed transactions (outbox, inbox, idempotent receiver, single-writer aggregates) aren't workarounds; they're better designs that happen to also avoid the hardest problem in distributed systems.
