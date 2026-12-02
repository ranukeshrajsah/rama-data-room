---
id: conc-001
title: Concurrency Foundations
domain: concurrency_and_parallelism
subdomain: concurrency_foundations
abstract: The fundamental concepts of concurrency — processes vs. threads, race conditions, critical sections, atomicity, interleaving, and the challenges of reasoning about concurrent programs.
keywords: [concurrency, race condition, critical section, atomicity, interleaving, parallelism, thread, process, concurrent programming]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Leslie Lamport — Time, Clocks, and the Ordering of Events", "Herlihy & Shavit — The Art of Multiprocessor Programming", "Silberschatz, Galvin & Gagne"]
evidence_class: widely_accepted_practice
related: ["os-003", "os-006", "conc-004", "conc-005"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/01_concurrency_foundations.md
document_type: document
last_reviewed: 2026-11-25
---

# Concurrency Foundations

## 1. Introduction

Concurrency is the composition of independently executing computations — processes, threads, or tasks — that may interact with each other. It's fundamental to modern computing: multicore processors, distributed systems, and asynchronous programming all rely on concurrency. Understanding concurrency requires reasoning about interleavings, race conditions, and synchronization — the fundamental challenges of concurrent programming.

This treatise covers the fundamental concepts of concurrency: processes vs. threads, race conditions, critical sections, atomicity, interleaving, and the challenges of reasoning about concurrent programs. It builds on the OS treatises and sets the stage for the detailed treatises on synchronization, parallel algorithms, and performance.

## 2. Concurrency vs. Parallelism

### 2.1 Concurrency

Concurrency is about dealing with multiple things at once — it doesn't imply simultaneous execution. Concurrent programs may interleave their execution on a single CPU or run in parallel on multiple CPUs.

### 2.2 Parallelism

Parallelism is about doing multiple things at once — simultaneous execution. Parallel programs require multiple CPUs or cores.

### 2.3 Relationship

Concurrency is a superset of parallelism: all parallel programs are concurrent, but not all concurrent programs are parallel. Concurrency is about structure (how computations are organized); parallelism is about execution (how computations are performed).

## 3. Race Conditions

### 3.1 What is a race condition?

A race condition occurs when the outcome of a program depends on the timing of concurrent operations. Two or more threads access shared data concurrently, and at least one access is a write. The result is nondeterministic and may be incorrect.

### 3.2 Example

```c
int counter = 0;

void increment() {
    counter++;  // Not atomic: read, increment, write
}

// Two threads call increment() concurrently
Thread1: counter++  // Reads 0, increments to 1, writes 1
Thread2: counter++  // Reads 0, increments to 1, writes 1
// Result: counter = 1, not 2
```

The `counter++` operation is not atomic: it's a sequence of read, increment, write. If two threads execute it concurrently, one increment may be lost.

### 3.3 Race condition types

**Read-write race**: one thread reads while another writes. The reader may see a stale or inconsistent value.

**Write-write race**: two threads write concurrently. The final value is nondeterministic.

**Read-modify-write race**: a thread reads, modifies, and writes; another thread does the same concurrently. One modification may be lost.

## 4. Critical Sections

### 4.1 What is a critical section?

A critical section is a section of code that accesses shared resources and must be executed atomically — no other thread may access the shared resources while a thread is in the critical section.

### 4.2 Critical section requirements

- **Mutual exclusion**: only one thread in critical section at a time.
- **Progress**: if no thread is in critical section, some thread must be able to enter.
- **Bounded waiting**: no thread waits forever to enter critical section.

### 4.3 Solutions

**Locks/mutexes**: ensure mutual exclusion.
**Semaphores**: counting semaphores for resource access.
**Atomic operations**: lock-free synchronization.
**Transactional memory**: atomic transactions for critical sections.

## 5. Atomicity

### 5.1 What is atomicity?

Atomicity means an operation appears to execute as a single indivisible unit: either it completes entirely or not at all. No other thread observes an intermediate state.

### 5.2 Atomic operations

- **Hardware atomics**: test-and-set, compare-and-swap, fetch-and-add.
- **Atomic types**: `std::atomic` in C++, `AtomicInteger` in Java, `atomic` in Go.
- **Transactions**: database transactions, transactional memory.

### 5.3 Atomicity vs. atomicity in databases

Database transactions provide atomicity (all-or-nothing), consistency (valid state), isolation (concurrent transactions don't interfere), and durability (committed changes persist) — the ACID properties. These are different from hardware atomicity but related.

## 6. Interleaving

### 6.1 What is interleaving?

Interleaving is the way concurrent executions can be ordered. For n threads, there are exponentially many possible interleavings. This makes reasoning about concurrent programs difficult.

### 6.2 Interleaving example

For two threads each executing 3 operations, there are 6!/(3!3!) = 20 possible interleavings. For n threads with m operations each, the number of interleavings grows exponentially.

### 6.3 Happens-before

The happens-before relationship defines the partial order of events in a concurrent execution. If event A happens-before event B, then A's effects are visible to B. This is used to reason about memory consistency and synchronization.

## 7. Challenges of Concurrent Programming

### 7.1 Nondeterminism

Concurrent programs are nondeterministic: the same input may produce different outputs depending on timing. This makes testing and debugging difficult.

### 7.2 Deadlock

Deadlock occurs when threads wait for each other in a circular chain. No thread can proceed.

### 7.3 Livelock

Livelock occurs when threads are active but make no progress (e.g., two threads keep retrying to acquire a lock but never succeed).

### 7.4 Starvation

Starvation occurs when a thread never gets CPU time or resources because other threads always take priority.

### 7.5 Priority inversion

Priority inversion occurs when a high-priority thread is blocked by a low-priority thread. Mitigated by priority inheritance or priority ceiling.

## 8. Concurrent Programming Models

### 8.1 Shared memory

Threads share memory and synchronize via locks, semaphores, or atomic operations. Common in multithreaded programs.

### 8.2 Message passing

Processes/threads communicate via messages (send/receive). No shared memory; synchronization is implicit in message passing. Used in distributed systems and some parallel programming models (MPI, actors).

### 8.3 Actor model

Actors are concurrent entities that communicate via asynchronous messages. Each actor has its own state and processes messages sequentially. Used in Erlang, Akka, and some languages.

### 8.4 CSP (Communicating Sequential Processes)

CSP is a formal model for concurrent systems based on message passing and channels. Used in Go (goroutines + channels), Occam, and some languages.

## 9. Conclusion

Concurrency is a fundamental concept in modern computing, enabling multitasking, parallelism, and distributed systems. Understanding race conditions, critical sections, atomicity, and interleaving is essential for concurrent programming. The treatises that follow examine synchronization primitives, parallel algorithms, and performance in detail.

## 10. Formal Models of Concurrency

### 10.1 Interleaving semantics

The simplest formal model of concurrency is **interleaving semantics**. Given a set of concurrent threads, each executing a sequence of atomic steps, an execution is any interleaving of those step sequences that respects each thread's program order. If thread T1 executes steps a₁, a₂, a₃ and thread T2 executes b₁, b₂, then a₁a₂a₃b₁b₂, a₁b₁a₂b₂a₃, and every shuffle of the two sequences is a legal execution. The number of interleavings for n threads each executing m steps is the multinomial coefficient (nm)!/(m!)ⁿ, which grows faster than any polynomial — this is why exhaustive testing of concurrent programs is hopeless and why reasoning must rely on invariants and happens-before relations rather than enumeration.

Interleaving semantics deliberately abstracts away from real hardware: it assumes each "atomic step" really is atomic, that threads never fail, and that there is no notion of time beyond the partial order of events. Real executions add weak memory behavior, cache effects, and scheduling nondeterminism on top.

### 10.2 Lamport's happens-before

Leslie Lamport's "Time, Clocks, and the Ordering of Events in a Distributed System" (1978) introduced the **happens-before** relation, the standard tool for reasoning about concurrent and distributed executions. For a single thread, program order gives happens-before: every operation happens-before the next operation in that thread. For synchronization, acquire and release actions create cross-thread edges: if thread A releases a lock and thread B subsequently acquires the same lock, every operation in A before the release happens-before every operation in B after the acquire. Transitivity completes the relation.

Happens-before is a **partial order**, not a total order: two operations in different threads that share no synchronization edge are *concurrent* — neither happens-before the other — and their relative order is unconstrained. A program is correct if it produces the same result for every execution consistent with the happens-before order. Data races are precisely the dangerous case: two accesses to the same location, at least one a write, that are unordered by happens-before. Lamport's formulation also underlies the formal semantics of memory models in Java (JSR-133), C++ (the C++ memory model adopted in C++11), and Rust.

### 10.3 Mazurkiewicz traces

An alternative formalization is the **Mazurkiewicz trace** model: executions are equivalence classes of interleavings under commutativity of independent actions. Two actions commute if they touch disjoint state; reordering them yields an equivalent execution. Traces compress the interleaving space by quotienting out irrelevant reorderings, which makes them attractive for model checking and for proving that a program's observable behavior is invariant under scheduling.

### 10.4 Process calculi

CSP (Communicating Sequential Processes) and the π-calculus give algebraic semantics to concurrency: processes are terms, parallel composition is an operator, and channel operations (send/receive) are the only interactions. CSP underlies Go's goroutines-and-channels design and Tony Hoare's original CSP language; the actor model (Hewitt, 1973) underlies Erlang and Akka. These calculi let one prove properties like deadlock freedom compositionally rather than by enumerating interleavings.

## 11. Memory Consistency and the Hardware Reality

A crucial point often missed in introductory treatments: **the abstract interleaving model is not what hardware executes.** Modern CPUs reorder memory operations, buffer writes in store queues, and keep per-core caches. Without explicit synchronization, a thread can observe writes in an order different from program order, and even reads can be reordered with other reads. This is why a "correct" concurrent program at the language level can still misbehave on real hardware unless it uses proper acquire/release semantics.

The spectrum of consistency models, from strongest to weakest, includes:

- **Sequential consistency (SC)**: there exists a single total order of all memory operations consistent with each thread's program order, and every thread observes that order. Simplest to reason about, expensive to implement — it requires flushing or fencing on nearly every access.
- **Processor consistency / TSO (total store order)**: stores may be buffered per core (as on x86-64), so a core's own stores appear in order to itself but other cores may observe them late; loads are not reordered with other loads. x86-64 gives TSO for free.
- **Weak memory models (ARM, POWER)**: almost any reordering is permitted unless explicit fence instructions (`dmb`, `dsb` on ARM; `sync` on POWER) or acquire/release atomic operations constrain it. ARM is the model that surprises programmers: even dependent loads can be reordered.
- **Release/acquire (RCsc, C++ `memory_order_acquire/release`)**: synchronizing operations create happens-before edges; ordinary accesses may be reordered across them only in constrained ways. This is what real languages actually guarantee.

The practical rule: **unsynchronized shared reads and writes are undefined behavior territory** in C++ and a data race in Java; you must use atomics or mutexes, and the atomics' memory-order parameters control exactly how much reordering is allowed.

## 12. Classic Concurrency Bugs as Case Studies

### 12.1 The double-checked locking idiom

A canonical example of why "it looked atomic" fails:

```cpp
if (instance == nullptr) {          // read 1
    lock(mutex);
    if (instance == nullptr) {      // read 2
        instance = new Foo();       // allocation + store, NOT atomic
    }
    unlock(mutex);
}
return instance;                    // may see partially constructed object
```

`new Foo()` compiles to (a) allocate memory, (b) run the constructor, (c) store the pointer. A second thread can observe the non-null pointer between (c) and the constructor's writes if no release/acquire fence orders them — the famous "partially constructed object" bug. Fixed correctly in Java 5+ via `volatile` and in C++11 via `std::atomic<std::shared_ptr>` or careful `memory_order_release`/`acquire` pairing. This example shows that reasoning about concurrency requires reasoning about *compiler and hardware* reorderings, not just thread interleavings.

### 12.2 Lost update in check-then-act

```java
if (!map.containsKey(k)) {
    map.put(k, computeExpensiveValue());
}
```

Two threads can both pass the `containsKey` check and both put — a classic **time-of-check to time-of-use (TOCTOU)** race. The fix is to make the check-and-act atomic: `map.computeIfAbsent(k, ...)` in Java, or `ConcurrentHashMap`'s atomic methods, or a mutex around the whole block.

### 12.3 Priority inversion in the Mars Pathfinder

The 1997 Mars Pathfinder resets were traced to priority inversion: a low-priority bus-management task held a mutex needed by a high-priority task, and a medium-priority task starved the low-priority one so it couldn't release the lock — the system effectively deadlocked until a watchdog reset it. The fix was enabling **priority inheritance** on the VxWorks mutexes (the OS supported it; it just wasn't turned on). This remains the standard cautionary tale for real-time concurrent systems.

## 13. Concurrency vs. Asynchrony vs. Parallelism

These terms are routinely conflated:

- **Concurrency**: structuring a program as multiple independent computations that may overlap in time. A property of the *program structure*.
- **Parallelism**: actually executing multiple computations simultaneously on multiple processors. A property of the *execution*.
- **Asynchrony**: a specific mechanism — non-blocking initiation of an operation whose completion is delivered later (callback, future, event). Asynchrony is often used to implement concurrency on a single thread (event loops, JavaScript's model) where true parallelism doesn't exist.
- **Multiplexing**: time-slicing a single processor among tasks — concurrency without parallelism.

A single-threaded event loop (Node.js, browser JavaScript) is concurrent but not parallel; it achieves responsiveness through asynchrony. A vectorized inner loop is parallel but may not be "concurrent" in the interleaving sense. Modern systems combine all three: async I/O for latency hiding, thread pools for CPU parallelism, SIMD/GPU for data parallelism.

## 14. Exercises

1. **Interleaving counting.** Two threads each execute 4 atomic steps. How many distinct interleavings exist? Now suppose steps within each thread have a dependency (step i must precede step i+1) — how many remain? (Answer: C(8,4)=70 unconstrained; still 70 with program order since program order is already imposed — the multinomial count assumes each thread's order is fixed, so the answer is 70. The interesting follow-up: if each thread's steps could also reorder internally, the count grows.)

2. **Happens-before.** Draw the happens-before partial order for two threads that communicate only through a single mutex acquisition/release pair, plus one unsynchronized read of a shared flag. Which pairs of operations are concurrent?

3. **Memory model.** On an ARM processor, can the following program print 0? Explain using weak-ordering rules and say what fence/atomic ordering would change the answer.
   ```c
   // shared: int x = 0, y = 0;
   // Thread 1: x = 1; r1 = y;
   // Thread 2: y = 1; r2 = x;
   ```

4. **Race identification.** In the following Java code, identify all data races and explain which fixes are correct: (a) `synchronized` method, (b) `volatile` field, (c) `AtomicInteger`.
   ```java
   class Counter { int value; int increment() { return ++value; } }
   ```

5. **Priority inversion.** Construct a three-thread scenario (high, medium, low priority) demonstrating unbounded priority inversion, then show how priority inheritance bounds it.

6. **TOCTOU.** Find a TOCTOU race in a file-based protocol (e.g., check-then-create a lock file). Sketch a fix using atomic filesystem operations (`O_CREAT|O_EXCL`).

## 15. Further Reading

- Lamport, L. "Time, Clocks, and the Ordering of Events in a Distributed System." *Communications of the ACM*, 1978 — the foundational paper on happens-before.
- Herlihy, M. and Shavit, N. *The Art of Multiprocessor Programming*, 2nd ed. — the standard graduate text; interleaving models, memory consistency, and lock-free algorithms.
- Silberschatz, Galvin, Gagne. *Operating System Concepts* — process/thread models and classical concurrency problems (producer-consumer, readers-writers, dining philosophers).
- Adve, S. V. and Gharachorloo, K. "Shared Memory Consistency Models: A Tutorial." *IEEE Computer*, 1996 — survey of consistency models.
- Goetz, B. et al. *Java Concurrency in Practice* — practical treatment including the double-checked locking saga.

## Appendix A: Concurrency Design Patterns and Anti-Patterns

### A.1 Pattern catalog

**Thread-per-connection** (classic server model): accept a connection, spawn a thread to serve it. Simple and correct for modest concurrency, but thread creation cost and memory (stack per thread) cap it at thousands of connections. Modern servers use event loops or coroutine runtimes instead.

**Thread pool / worker queue**: decouple task submission from execution; bounds concurrency and reuses threads. The workhorse of server-side concurrency (Java `ExecutorService`, Go's scheduler, C++ thread pools). Failure mode: unbounded queues under overload — always define a rejection or backpressure policy.

**Producer–consumer / bounded buffer**: decouples rates between stages; the bounded buffer provides natural backpressure. Requires correct condition-variable usage (covered in the synchronization treatise).

**Fork–join**: recursive decomposition with a join at each level. Natural for divide-and-conquer; requires a cutoff to amortize fork/join overhead. `std::async`, Java `ForkJoinPool`, OpenMP tasks, Cilk.

**Pipeline**: stages connected by queues; each stage runs concurrently. Throughput = slowest stage; add buffers to decouple jitter. Common in media processing and ETL.

**Actor model**: each actor owns private state and processes messages sequentially — no shared mutable state, no locks. Erlang/OTP built an entire telecom infrastructure on "let it crash" supervision trees. Akka (JVM) and Orleans (.NET) bring it to mainstream platforms. Trade-off: message-passing overhead and harder global reasoning.

**CSP / channels**: Go's goroutines + channels; processes communicate only via typed channels, making data flow explicit and races structurally impossible on the channel boundary. `select` enables multiplexing.

**Structured concurrency**: scope-bound task lifetimes — a parent cannot exit until children complete (Java `StructuredTaskScope`, Swift `async let` scopes, Kotlin coroutines' `coroutineScope`). Eliminates the "orphaned thread" class of bugs that plagues callback-based code.

**Async/await**: syntactic sugar over state machines/futures — the function suspends at `await` and resumes on completion. Same thread can serve thousands of suspended tasks; ideal for I/O-bound servers. Beware: `await` inside a lock, or blocking calls inside async functions, silently destroy the concurrency benefit.

### A.2 Anti-patterns worth memorizing

- **Check-then-act without atomicity**: `if (!contains) put(...)` — always use atomic `computeIfAbsent`-style APIs or a lock spanning both.
- **Holding locks across I/O or callbacks**: lock hold time explodes; convoy effects. Release before calling out.
- **Lock ordering violations**: two code paths acquiring A→B and B→A deadlock. Enforce a global hierarchy or use try-lock with backoff.
- **Spawning unbounded threads**: one thread per request under load = thread explosion. Bound the pool; shed load instead.
- **Swallowing InterruptedException / cancellation**: interrupts are the cooperative cancellation mechanism; ignoring them makes shutdown hang.
- **Double-checked locking without volatile/atomics**: the classic partially-constructed-object bug (see §12.1).
- **Sharing non-thread-safe objects**: `ArrayList`, `HashMap`, `StringBuilder`, most iterators — assume single-threaded unless documented otherwise.
- **Assuming `volatile`/`atomic` makes compound operations atomic**: `volatile int` makes reads/writes atomic but `i++` is still three operations — use `AtomicInteger` or locks for read-modify-write.

### A.3 Choosing a concurrency model

The decision roughly follows workload shape: CPU-bound independent work → data parallelism (threads + partitioning); I/O-bound many-connections → async/event loop or virtual threads; shared-state complex coordination → actor model or disciplined lock usage; safety-critical real-time → minimal sharing, static thread counts, priority-aware scheduling. There is no universally best model — the goal is minimizing *shared mutable state*, because every eliminated shared write eliminates an entire class of bugs.
