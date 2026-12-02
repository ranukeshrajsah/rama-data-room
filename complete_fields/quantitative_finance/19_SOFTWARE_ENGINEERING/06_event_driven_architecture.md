---
title: "19.06 — Event-Driven Architecture for Trading Systems"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/06_event_driven_architecture.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.06 — Event-Driven Architecture for Trading Systems

## 1. The Event-Driven Paradigm

Financial markets are inherently event-driven: prices tick, orders fill,
connections drop, timers fire, news breaks. An event-driven architecture (EDA)
structures the system as a network of producers and consumers connected by an
event bus or message queue, where components react to events rather than
polling for state. This paradigm dominates modern trading infrastructure
because it provides:

- **Decoupling** — producers and consumers don't know each other; new
  consumers subscribe without modifying producers.
- **Scalability** — consumers scale independently; a slow analytics consumer
  doesn't block the trading path.
- **Auditability** — the event log is a complete record of what happened and
  when; replay for debugging, compliance, and research.
- **Latency** — push-based notification eliminates polling overhead; the
  fastest systems use shared-memory ring buffers with ~100 ns latency.

## 2. Core Concepts

### 2.1 Events vs Commands vs Queries

In Domain-Driven Design terms:

- **Events** — facts that have happened: `TickReceived`, `OrderFilled`,
  `PositionChanged`. Past tense, immutable, broadcast to all interested parties.
- **Commands** — requests for action: `PlaceOrder`, `CancelOrder`,
  `UpdateRiskLimit`. Imperative, may be rejected.
- **Queries** — requests for information: `GetPosition`, `GetMarketData`.
  Read-only, synchronous or cached.

Trading systems use all three, but the event backbone carries the high-volume
traffic: market data ticks (10⁵–10⁷/sec per venue), order events, and position
updates.

### 2.2 Event structure

A well-designed market event carries everything needed to process it without
additional lookups:

```python
@dataclass(frozen=True)
class TickEvent:
    symbol: str           # instrument identifier
    exchange_ts: int      # nanoseconds since epoch, exchange timestamp
    local_ts: int         # nanoseconds since epoch, local receive time
    price: float          # or fixed-point int
    size: int
    side: Side            # BUY/SELL/TRADE
    sequence: int         # for gap detection
    feed_id: str          # which feed/venue
```

Key fields: **timestamps** (exchange vs local — latency measurement and
ordering), **sequence numbers** (gap detection, ordering guarantees), and
**instrument ID** (routing key). Missing any of these makes downstream
processing fragile.

### 2.3 Ordering and causality

Events within a single feed are totally ordered by sequence number; events
across feeds are only partially ordered. Strategies that depend on cross-venue
state must define their own ordering (e.g., "process all events with
exchange_ts < T before generating signal at T"). Vector clocks or hybrid
logical clocks provide causality tracking for distributed systems.

## 3. Transport Mechanisms

### 3.1 In-process (shared memory)

For single-process or tightly-coupled multi-process systems on one host:

- **SPSC ring buffers** — fastest (~50–100 ns), but only one producer and one
  consumer per buffer. Use multiple buffers or MPMC queues for fan-out.
- **`boost::lockfree::spsc_queue`, LMAX Disruptor** — battle-tested
  implementations with wait-free guarantees.
- **Shared memory segments** — fixed-layout structs in `mmap`'d regions;
  zero-copy, but requires careful lifecycle management.

### 3.2 Inter-process (IPC)

- **ZeroMQ** — `PUB/SUB`, `PUSH/PULL`, `REQ/REP` patterns over TCP/inproc/ipc.
  ~1–5 µs latency, easy to use, handles reconnection.
- **nanomsg** — simpler than ZeroMQ, similar performance.
- **Aeron** — UDP-based messaging with flow control and archival; used by
  LMAX and major exchanges; ~5–20 µs latency.
- **Shared memory + signals** — fastest IPC (~200–500 ns) but platform-specific.

### 3.3 Message brokers (distributed)

- **Kafka** — durable, replicated log; excellent for event sourcing and
  replay; ~1–10 ms latency (too slow for trading path, ideal for analytics).
- **NATS** — lightweight pub/sub with JetStream persistence; ~100 µs–1 ms.
- **RabbitMQ** — AMQP broker; flexible routing but higher latency (~1–5 ms).
- **Redis Streams** — simple, fast (~100 µs), but limited persistence guarantees.

### 3.4 FIX protocol

The Financial Information eXchange (FIX) protocol is the industry standard for
order routing and market data between institutions. FIX is a text-based protocol
with session management, sequence numbers, and gap recovery. Modern low-latency
systems use **FIX over TCP with binary encoding** or proprietary binary
protocols (OUCH, ITCH) for venue-native feeds.

## 4. Event Processing Patterns

### 4.1 Event Sourcing

Store the sequence of events as the source of truth; derive current state by
replaying events. Advantages: complete audit trail, time-travel debugging,
deterministic replay. Disadvantages: storage growth, complexity of snapshots,
event schema evolution. Used by major exchanges and some HFT firms for
compliance and research.

Implementation: append-only event log (Kafka, Chronicle Queue, custom LSM
tree) + periodic snapshots + projection to current state. For trading, the
event log IS the regulatory record.

### 4.2 CQRS (Command Query Responsibility Segregation)

Separate write model (commands → events → state updates) from read model
(optimized queries). Trading systems naturally split: the trading path
(commands + events) is optimized for latency; the analytics/reporting path
(queries) is optimized for throughput and flexibility. Different storage,
different scaling characteristics.

### 4.3 Stream Processing

For real-time analytics on event streams: windowed aggregations, pattern
detection, anomaly detection. Frameworks: Apache Flink, Kafka Streams,
ksqlDB. In finance: real-time P&L attribution, risk monitoring, execution
quality analysis (TWAP/VWAP slippage vs arrival price).

### 4.4 Saga Pattern for Distributed Transactions

Multi-step operations across services (e.g., "allocate trade across venues,
confirm fills, update positions, notify risk") use the saga pattern: each step
has a compensating action for rollback. Avoids distributed transactions
(2PC) which are slow and fragile. Critical for order routing across multiple
venues.

## 5. Reliability Patterns

### 5.1 Idempotency

Events may be delivered more than once (at-least-once delivery). Consumers
must be idempotent: processing the same event twice produces the same result.
Techniques: deduplication by event ID, sequence number tracking, or
state-machine guards ("ignore Fill event if order already Filled").

### 5.2 Dead Letter Queues (DLQ)

Events that fail processing after N retries go to a DLQ for manual inspection.
Prevents poison messages from blocking the stream. Critical for market data
gaps or malformed FIX messages.

### 5.3 Circuit Breakers

If a downstream service (broker, exchange, risk engine) fails repeatedly,
the circuit breaker opens and fails fast rather than hanging. Prevents cascade
failures. In trading: if the order gateway is unresponsive, the circuit
breaker rejects new orders rather than queueing them indefinitely.

### 5.4 Backpressure

When consumers can't keep up, producers must slow down or drop. In trading:
if the strategy engine falls behind on ticks, the market data handler drops
stale ticks (with gap detection and recovery) rather than building an
unbounded queue. LMAX Disruptor's wait-free overwrite strategy is the canonical
backpressure mechanism.

### 5.5 Exactly-Once Semantics (effectively)

True exactly-once is impossible in distributed systems (Two Generals Problem),
but effectively-once is achievable via: idempotent consumers + transactional
outbox pattern (write event to DB and message queue atomically) + deduplication.
For trading, the pragmatic approach is at-least-once delivery + idempotent
processing + sequence-number gap detection.

## 6. Latency Budget for Event-Driven Trading

A tick-to-trade path through an event-driven system:

```
NIC → kernel bypass (DPDK/VMA) → shared memory ring buffer
  → market data decoder (C++, ~100-500ns)
  → event bus dispatch (SPSC queue, ~50-100ns)
  → strategy engine (C++, ~100-1000ns)
  → risk check (C++, ~50-200ns)
  → order encoder (C++, ~100-300ns)
  → NIC transmit
```

Total: ~1–3 µs p99 for the hot path. Every hop through a message broker,
database, or Python interpreter adds microseconds to milliseconds — acceptable
for analytics, fatal for trading.

## 7. Worked Example: Minimal Event-Driven Backtester

```python
import asyncio
from dataclasses import dataclass
from collections import deque

@dataclass(frozen=True)
class Tick:
    ts: int
    symbol: str
    price: float
    size: int

class EventBus:
    def __init__(self):
        self._subs: dict[str, list] = {}
    def subscribe(self, topic, handler):
        self._subs.setdefault(topic, []).append(handler)
    async def publish(self, topic, event):
        for h in self._subs.get(topic, []):
            await h(event)

class MarketDataFeed:
    def __init__(self, bus, ticks):
        self.bus, self.ticks = bus, iter(ticks)
    async def run(self):
        for tick in self.ticks:
            await self.bus.publish(f"tick.{tick.symbol}", tick)
            await asyncio.sleep(0)  # yield to consumers

class Strategy:
    def __init__(self, bus, broker):
        bus.subscribe("tick.AAPL", self.on_tick)
        self.broker = broker
    async def on_tick(self, tick):
        if tick.price > self.threshold:
            await self.broker.submit(Order(tick.symbol, "BUY", tick.size))

class SimulatedBroker:
    def __init__(self):
        self.orders = []
    async def submit(self, order):
        self.orders.append(order)
        # simulate fill at next tick
```

This is the research-scale version; production uses C++ ring buffers and
compiled strategies.

## 8. Anti-Patterns

1. **Polling instead of events** — `while True: check_for_new_data()` wastes
   CPU and adds latency. Use push-based notification.
2. **Synchronous processing in the event handler** — a slow database write in
   `on_tick` blocks all subsequent ticks. Offload to async tasks or queues.
3. **Unbounded queues** — a consumer that falls behind causes memory growth.
   Implement backpressure (drop stale, block producer, or spill to disk).
4. **Missing sequence numbers** — without them, gaps are undetectable and
   ordering is ambiguous. Always include sequence + timestamp.
5. **Logging every event synchronously** — I/O in the hot path. Buffer and
   flush asynchronously.
6. **God event bus** — a single bus for all events creates a bottleneck and
   coupling. Partition by domain (market data, orders, risk, analytics).

## 9. Key References

- Hohpe & Woolf, *Enterprise Integration Patterns* — messaging patterns.
- Vernon, V., *Implementing Domain-Driven Design* — event sourcing, CQRS.
- LMAX Disruptor documentation and papers.
- Apache Kafka documentation; NATS documentation.
- FIX Protocol specification (FIX Trading Community).
- *Designing Data-Intensive Applications* (Kleppmann) — distributed systems
  fundamentals.
