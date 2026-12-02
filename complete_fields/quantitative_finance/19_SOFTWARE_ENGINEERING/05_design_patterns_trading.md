---
title: "19.05 — Design Patterns for Trading and Research Systems"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/19_SOFTWARE_ENGINEERING/05_design_patterns_trading.md
document_type: document
last_reviewed: 2026-11-30
---
# 19.05 — Design Patterns for Trading and Research Systems

## 1. The Case for Patterns in Quantitative Code

Trading systems and research platforms share a common structural problem:
they must be simultaneously *correct*, *fast*, and *maintainable*. Correctness
demands determinism and auditability; speed demands avoiding abstraction
overhead in hot paths; maintainability demands that the code can evolve as
strategies, regulations, and infrastructure change. Design patterns — reusable
solutions to recurring structural problems — help reconcile these tensions by
providing proven structures that separate concerns without sacrificing
performance where it matters.

This chapter catalogs the patterns that dominate production quant code, with
concrete Python/C++ implementations and the trade-offs each entails.


## 2. Creational Patterns

### 2.1 Factory / Abstract Factory

Market-data handlers, order types, and instrument types proliferate. A factory
centralizes construction:

```python
class OrderFactory:
    _registry = {}
    @classmethod
    def register(cls, name):
        def deco(klass): cls._registry[name] = klass; return klass
        return deco
    @classmethod
    def create(cls, name, **kwargs):
        return cls._registry[name](**kwargs)

@OrderFactory.register("limit")
class LimitOrder(Order): ...
@OrderFactory.register("iceberg")
class IcebergOrder(Order): ...
```

The registry pattern lets plugins register new order types without modifying
core code — critical for multi-venue systems where each exchange has its own
order dialect.

### 2.2 Builder

For complex objects with many optional parameters (e.g., a backtest
configuration with 30 fields), the builder avoids telescoping constructors:

```python
backtest = (BacktestBuilder()
    .with_data(prices, volumes)
    .with_strategy(momentum, params={"lookback": 20})
    .with_costs(fee_bps=2, slippage_bps=5)
    .with_risk(max_drawdown=0.20)
    .build())
```

In C++, builders returning `std::unique_ptr` or move-only objects avoid copying
large config structs.

### 2.3 Dependency Injection (DI)

The single most important pattern for testable quant code: components receive
their dependencies (data sources, clocks, RNGs, loggers) rather than
constructing them. This enables:

- **Testing:** inject a fake clock for deterministic backtests; inject a mock
  market-data feed for unit tests.
- **Configuration:** swap implementations (SimulatedBroker vs LiveBroker) via
  config.
- **Parallelism:** inject thread pools or async runtimes.

Python example:

```python
class Strategy:
    def __init__(self, data_feed, broker, clock, rng):
        self.feed, self.broker, self.clock, self.rng = data_feed, broker, clock, rng
```

The anti-pattern — a strategy that does `import yfinance; yfinance.download(...)`
internally — is untestable and un-reproducible.

## 3. Structural Patterns

### 3.1 Adapter

Wrap a third-party API (Bloomberg B-PIPE, broker FIX API, exchange native
protocol) behind a uniform internal interface:

```python
class MarketDataAdapter(ABC):
    @abstractmethod
    def subscribe(self, symbols): ...
    @abstractmethod
    def on_tick(self, callback): ...

class BloombergAdapter(MarketDataAdapter): ...   # B-PIPE
class RefinitivAdapter(MarketDataAdapter): ...   # RFA/EMA
class CsvReplayAdapter(MarketDataAdapter): ...   # backtest replay
```

The adapter pattern is what makes backtests honest: the same strategy code runs
against live Bloomberg data and historical CSV replay without modification.

### 3.2 Facade

A simplified interface over a complex subsystem. A `TradingEngine` facade hides
the market-data parser, strategy registry, risk engine, order router, and
position tracker behind `engine.on_tick(tick)` and `engine.get_state()`. This
is the API boundary between the hot-path C++ core and the Python research
layer.

### 3.3 Composite

Hierarchical strategies: a `PortfolioStrategy` contains `List[Strategy]` and
delegates `on_tick` to each, aggregating signals. Composite pattern enables
strategy trees (e.g., "momentum sleeve + mean-reversion sleeve + risk overlay").

### 3.4 Decorator

Cross-cutting concerns wrapped around strategies: logging decorators, risk
checks, slippage models, metrics collection. A decorator chain:

```python
strategy = LoggingDecorator(RiskDecorator(MomentumStrategy(), max_pos=100))
```

In Python, decorators are syntactic sugar for this; in C++, template wrappers
achieve zero-overhead composition (see §5).

## 4. Behavioral Patterns

### 4.1 Observer / Publish-Subscribe

The backbone of event-driven trading: market data publishes ticks, strategies
subscribe to symbols, risk subscribes to order events, monitors subscribe to
logs. Python's `asyncio`/`pubsub` or dedicated message buses (ZeroMQ, NATS,
Kafka) implement this. In C++, the Observer pattern with `std::function`
callbacks or intrusive observer lists avoids allocation.

### 4.2 Strategy Pattern

The strategy pattern IS the trading strategy: an interface (`on_tick`,
`on_order`, `on_timer`) with swappable implementations. In C++, use templates
or `std::variant` for zero-cost polymorphism; virtual dispatch is fine for
low-frequency decisions but adds ~2–5 ns per call — acceptable for strategy
logic, not for order-book updates.

### 4.3 State Machine

Order lifecycle (New → PartiallyFilled → Filled → Canceled), connection state
(Disconnected → Connecting → Connected → Degraded), and instrument state
(Halted → Auction → Continuous) are all finite-state machines. Implement with
explicit state enums and transition tables, not scattered `if` statements:

```cpp
enum class OrderState { New, Working, Partial, Filled, Canceled, Rejected };
// Transition table: state -> event -> new_state, with validation
```

State machines are auditable — regulators and risk officers can inspect the
transition table — and testable (enumerate all state×event pairs).

### 4.4 Command Pattern

Encapsulate actions (place order, cancel order, modify order) as command
objects supporting undo/redo, queuing, logging, and replay. Critical for
reproducing trading decisions: the command log IS the audit trail. In backtests,
the same command objects execute against simulated vs live brokers.

### 4.5 Chain of Responsibility

Risk checks form a chain: pre-trade checks (price collar, max order size,
position limit) → credit checks → compliance checks → execution checks. Each
handler can approve, reject, or pass to the next. This maps naturally to
middleware pipelines and is how exchanges implement pre-trade risk.

## 5. Concurrency and Performance Patterns

### 5.1 Actor Model

Each component (strategy, risk engine, order gateway) is an actor with a
private mailbox and event loop. No shared state, no locks — actors communicate
only via messages. Languages: Akka (JVM), Orleans (.NET), or hand-rolled in
C++/Python with `asyncio`/queues. The actor model is the dominant architecture
for distributed trading systems because it scales horizontally and isolates
failures.

### 5.2 Disruptor Pattern (LMAX)

The single-writer/multi-reader ring buffer with sequence numbers and
cache-line padding — the highest-performance IPC pattern for market data.
Producers write to a ring buffer; consumers track their own sequence numbers;
the writer never blocks on slow consumers (they catch up or drop). Used by
LMAX Exchange, and the conceptual basis for Aeron, Chronicle Queue, and many
HFT feeds.

### 5.3 Object Pool

Pre-allocate a fixed pool of objects (orders, messages, buffers) at startup;
acquire/release instead of new/delete. Eliminates allocator overhead and
fragmentation in hot paths. In C++, combine with placement new and explicit
destructors for non-trivial types.

### 5.4 Copy-on-Write for Reference Data

Market data like symbol master, calendars, and risk limits are read-mostly.
Copy-on-write: readers hold immutable snapshots; writers create a new version
and atomically swap a pointer (`std::atomic<std::shared_ptr<const T>>` or RCU).
Readers never block; writers never invalidate readers.

### 5.5 Zero-Copy Serialization

For IPC between processes, avoid serialize→deserialize: use shared memory with
fixed-layout structs, or Arrow/FlatBuffers for zero-copy columnar access. A
200-byte FIX message serialized to JSON and parsed is ~10× slower than reading
a struct directly from a shared-memory ring buffer.

## 6. Anti-Patterns in Quant Code

1. **God objects** — a `TradingSystem` class with 5000 lines doing everything.
   Split by responsibility; use facades for the public API.
2. **Premature abstraction** — abstracting a single exchange's order API
   "for future flexibility" adds complexity without benefit. Abstract when the
   second implementation arrives.
3. **Virtual calls in hot loops** — a `for (auto& order : orders) order->update()`
   with virtual `update()` costs ~2–5 ns × N per iteration; for 10⁶ orders,
   that's milliseconds. Use templates, `std::variant`, or devirtualization.
4. **Shared mutable state without synchronization** — data races are UB in C++
   and produce Heisenbugs. Use the actor model or explicit synchronization.
5. **Logging in hot paths** — `printf`/`std::cout`/Python `print` in a per-tick
   loop costs microseconds and can block on I/O. Use lock-free SPSC queues to
a dedicated logging thread, or compile out logging in release builds.
6. **Exception handling for control flow** — exceptions in C++ cost ~1000× a
   normal return; use `std::expected`/`std::optional` for expected failures
   (order rejects, timeouts). Reserve exceptions for truly exceptional conditions.
7. **Copying large objects** — pass by `const&`/`std::span`/views; a vector
   copy in a hot loop is a cache miss factory.

## 7. Worked Example: Composing a Strategy Stack

```python
# Research layer: pure Python, testable
class Signal:
    def __init__(self, weights, metadata): ...

class MomentumSignal:
    def compute(self, prices: pd.DataFrame) -> Signal:
        returns = prices.pct_change(lookback).mean()
        return Signal(weights=returns / returns.abs().sum(), ...)

# Execution layer: C++ core via bindings
class ExecutionEngine:
    def submit(self, signal: Signal): ...   # calls into C++ order router

# Composition with cross-cutting concerns
class AuditedStrategy:
    def __init__(self, inner, audit_log):
        self.inner, self.audit_log = inner, audit_log
    def on_tick(self, tick):
        signal = self.inner.on_tick(tick)
        self.audit_log.record(tick.ts, signal)
        return signal

# Wire it together
strategy = AuditedStrategy(
    RiskLimitedStrategy(MomentumSignal(lookback=20), max_position=0.05),
    audit_log=JsonlAuditLog("decisions.jsonl"))
engine = ExecutionEngine(strategy, broker=LiveBroker(...))
```

Each layer is independently testable: `MomentumSignal` with synthetic prices,
`RiskLimitedStrategy` with mock signals, `AuditedStrategy` with a fake audit
log, `ExecutionEngine` with a simulated broker.

## 8. Testing Strategies for Pattern-Based Code

- **Unit tests per component** — mock dependencies via DI.
- **Contract tests** — verify adapters implement the interface correctly
  (e.g., all `MarketDataAdapter`s produce identical tick sequences from the
  same input).
- **Integration tests** — wire real components with fake external systems
  (replay market data, simulate broker).
- **Property-based tests** — for invariants like "portfolio delta never exceeds
  limit" or "order state machine never reaches Filled from New without Working".
- **Regression tests** — golden files of expected outputs for fixed inputs;
  critical for numerical code where refactoring must not change results.

## 9. Key References

- Gamma et al., *Design Patterns: Elements of Reusable Object-Oriented Software*
  (1994) — the canonical catalog.
- *Pattern-Oriented Software Architecture* (Buschmann et al.) — architectural
  patterns for distributed systems.
- LMAX Disruptor technical paper and source (`github.com/LMAX-Exchange/disruptor`).
- *A Pattern Language for Concurrent Systems* — concurrency patterns.
- `pybind11` docs for C++/Python boundary patterns.
- Martin Fowler's bliki on patterns and refactoring (`martinfowler.com`).
