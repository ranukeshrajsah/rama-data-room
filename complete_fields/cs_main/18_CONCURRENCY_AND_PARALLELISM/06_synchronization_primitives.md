---
id: conc-006
title: Synchronization Primitives for Concurrency
domain: concurrency_and_parallelism
subdomain: synchronization
abstract: The mechanisms for coordinating concurrent threads — mutexes, semaphores, condition variables, readers-writer locks, spinlocks, barriers, and atomic operations — their implementation, semantics, and usage patterns.
keywords: [mutex, semaphore, condition variable, readers-writer lock, spinlock, barrier, atomic operation, synchronization, race condition]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Herlihy & Shavit — The Art of Multiprocessor Programming", "C++ Concurrency in Action", "POSIX Threads standard"]
evidence_class: widely_accepted_practice
related: ["conc-001", "conc-005", "conc-007", "os-006"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/06_synchronization_primitives.md
document_type: document
last_reviewed: 2026-11-25
---

# Synchronization Primitives for Concurrency


## 1. Introduction

Synchronization primitives are the mechanisms for coordinating concurrent threads to prevent race conditions and ensure correct execution. They include mutexes, semaphores, condition variables, readers-writer locks, spinlocks, barriers, and atomic operations. Understanding these primitives is essential for concurrent programming.

This treatise covers synchronization primitives for concurrency: their semantics, implementation, and usage patterns. It builds on the multithreading and concurrency foundations treatises and complements the lock-free data structures treatise.

## 2. Mutexes

### 2.1 What is a mutex?

A mutex (mutual exclusion) is a lock that ensures only one thread holds it at a time. Threads must acquire the mutex before entering the critical section and release it after.

### 2.2 Mutex operations

- `lock()`: acquire the mutex (block if held).
- `unlock()`: release the mutex.
- `trylock()`: attempt to acquire without blocking.

### 2.3 Mutex implementation

Mutexes are typically implemented with atomic operations (test-and-set, compare-and-swap) and a wait queue. When a thread tries to lock a held mutex, it's added to the wait queue and sleeps; when the mutex is released, the next waiting thread is woken.

### 2.4 Mutex pitfalls

- **Deadlock**: two threads each hold a mutex and try to acquire the other's.
- **Priority inversion**: a low-priority thread holds a mutex, blocking a high-priority thread.
- **Forgotten unlock**: forgetting to unlock a mutex can cause deadlock.

## 3. Semaphores

### 3.1 What is a semaphore?

A semaphore is a synchronization primitive that maintains a count. Operations:

- `wait()` (P, down): decrement count; if count < 0, block.
- `signal()` (V, up): increment count; if count <= 0, wake a waiting thread.

### 3.2 Semaphore types

**Binary semaphore**: count is 0 or 1. Used for mutual exclusion.

**Counting semaphore**: count > 1. Used for resource counting (e.g., database connections).

### 3.3 Semaphore pitfalls

- **Lost wakeup**: if a signal is sent when no thread is waiting, it's lost.
- **Priority inversion**: a low-priority thread holds a semaphore, blocking a high-priority thread.

## 4. Condition Variables

### 4.1 What is a condition variable?

A condition variable allows threads to wait for a condition to become true. It's always used with a mutex to protect the condition.

### 4.2 Condition variable operations

- `wait()`: atomically release mutex and block until signaled.
- `signal()`: wake one waiting thread.
- `broadcast()`: wake all waiting threads.

### 4.3 Condition variable pattern

```c
pthread_mutex_lock(&mutex);
while (!condition) {
    pthread_cond_wait(&cond, &mutex);
}
// do work
pthread_mutex_unlock(&mutex);
```

## 5. Readers-Writer Locks

### 5.1 What is a readers-writer lock?

A readers-writer lock allows multiple readers to access shared data simultaneously but excludes writers. This is useful for data that's read frequently but written rarely.

### 5.2 Readers-writer lock operations

- `read_lock()`: acquire read lock (shared).
- `read_unlock()`: release read lock.
- `write_lock()`: acquire write lock (exclusive).
- `write_unlock()`: release write lock.

### 5.3 Readers-writer lock variants

- **Reader preference**: readers have priority; writers may starve.
- **Writer preference**: writers have priority; readers may starve.
- **Fair**: alternates between readers and writers.

## 6. Spinlocks

### 6.1 What is a spinlock?

A spinlock is a lock where the thread spins (busy-waits) until it can acquire the lock. It's implemented with atomic operations (test-and-set, compare-and-swap).

### 6.2 Spinlock advantages and disadvantages

**Advantages**: no context switch overhead for short critical sections.
**Disadvantages**: wastes CPU cycles while spinning; can cause priority inversion.

### 6.3 When to use spinlocks

Spinlocks are appropriate for very short critical sections (< ~1 µs) or interrupt handlers (can't sleep).

## 7. Barriers

### 7.1 What is a barrier?

A barrier is a synchronization point where all threads wait until all have arrived. It's used in parallel algorithms to synchronize phases.

### 7.2 Barrier operations

- `barrier_wait()`: wait until all threads have arrived.
- `barrier_init()`: initialize barrier with expected count.
- `barrier_destroy()`: destroy barrier.

## 8. Atomic Operations

### 8.1 What are atomic operations?

Atomic operations are indivisible: they either complete entirely or not at all. Common atomic operations:

- **test-and-set**: atomically read and write a variable.
- **compare-and-swap (CAS)**: atomically compare and swap a variable if it matches expected value.
- **fetch-and-add**: atomically add to a variable and return old value.
- **load-link/store-conditional**: load value, perform operations, store if unchanged.

### 8.2 Atomic types

C++ provides `std::atomic<T>` for atomic types. Operations on atomic types are atomic by default. Java provides `AtomicInteger`, `AtomicLong`, etc.

## 9. Synchronization Patterns

### 9.1 Lock ordering

To prevent deadlock, impose a global order on locks; acquire them in order.

### 9.2 Try-lock

Use `trylock()` instead of `lock()`: if the lock can't be acquired immediately, fail and try a different approach.

### 9.3 Lock timeouts

Use lock timeouts: if a lock can't be acquired within a timeout, fail and retry with backoff.

### 9.4 Condition variables for signaling

Use condition variables to signal between threads when a condition becomes true.

## 10. Conclusion

Synchronization primitives are essential for coordinating concurrent threads and preventing race conditions. Understanding their semantics, implementation, and usage patterns is critical for concurrent programming. The treatises that follow examine lock-free data structures, parallel algorithms, and performance in detail.

## 11. Implementation-Level Detail

### 11.1 Mutex internals

A production mutex is more than a flag. A typical Linux `pthread_mutex_t` (glibc) uses a 32-bit atomic word packing: locked bit, waiters count, owner TID (for robust/error-checking variants), and recursion count (for `PTHREAD_MUTEX_RECURSIVE`). Fast path: `lock()` is a single CAS from 0→1; slow path (contended) enqueues the thread on a futex-backed wait queue — the kernel sleeps the thread instead of spinning. Unlock does a release-store and wakes one waiter if any are queued. `PTHREAD_MUTEX_RECURSIVE` allows the same thread to lock multiple times but must be unlocked the same number of times — handy for callbacks into locked code, dangerous if forgotten.

Adaptive mutexes (`PTHREAD_MUTEX_ADAPTIVE_NP`) spin briefly before sleeping — a middle ground between spinlocks and pure sleep locks, valuable when critical sections are short but occasional contention occurs.

### 11.2 Futexes: the substrate

Almost every blocking primitive (mutex, condvar, semaphore) bottoms out in **futexes** (fast userspace mutexes): `FUTEX_WAIT` sleeps the caller until another thread calls `FUTEX_WAKE` on the same address — but only if the value still matches what the waiter expected. This lets the uncontended fast path avoid the kernel entirely: the lock word lives in userspace, and only contended acquisitions pay a syscall (~0.5–1 µs). The design insight — put the synchronization word in user memory, let the kernel only handle the sleeping/waking — is why modern locks are so fast in the uncontended case.

### 11.3 Counting semaphore correctness

Dijkstra's original semaphore (1965) defines `wait` as: atomically decrement; if result < 0, block until count rises above 0. `signal`: atomically increment; if old count < 0, wake one waiter. The subtle invariant: the count may go negative, with |count| equal to the number of blocked waiters — this is what makes signal/wait pairing lossless. A common student bug: implementing `if (count > 0) count--` non-atomically, which loses wakeups under races. The fix is always an atomic fetch-and-add plus a futex-style wait.

### 11.4 Condition variables and missed signals

The atomicity requirement is the heart of condvars: `wait()` must release the mutex and block **atomically** — otherwise a signal between "check predicate" and "sleep" is lost. POSIX guarantees this by making `pthread_cond_wait` one call. Always predicate-check with `while`, because (a) signals can be spurious (allowed by POSIX), and (b) `signal` wakes only one waiter which may not be the one you meant — use `broadcast` when multiple distinct conditions share the condvar or when unsure.

## 12. Readers-Writer Locks: Algorithms and Starvation

The readers-writer problem has multiple valid semantics, and which you get matters:

- **Reader-preference**: readers acquire a shared count under a mutex, writers wait for count==0. New readers can barge in while a writer waits → writer starvation under continuous read load.
- **Writer-preference**: a `writers_waiting` flag blocks new readers once a writer queues. Writers can't starve, but readers can.
- **Fair (alternating)**: queue readers and writers in arrival order; a writer waiting blocks subsequent readers but not already-active ones. `pthread_rwlock_t` on Linux defaults to reader-preference; `std::shared_mutex` is implementation-defined.

Implementation sketch (writer-preference):

```
read_lock:  lock(m); while (writer_active || writers_waiting) wait(cv_r, m);
            readers++; unlock(m)
read_unlock: lock(m); if (--readers == 0) signal(cv_w); unlock(m)
write_lock: lock(m); writers_waiting++; while (readers > 0 || writer_active)
            wait(cv_w, m); writers_waiting--; writer_active = true; unlock(m)
write_unlock: lock(m); writer_active = false; broadcast(cv_r); broadcast(cv_w); unlock(m)
```

Note `broadcast` on writer-unlock: both waiting readers *and* waiting writers must be reconsidered (a queued writer may have priority). Getting these signals wrong is the most common rwlock bug.

## 13. Spinlocks: When Busy-Waiting Wins

A spinlock is `while (!test_and_set(&lock)) pause();` — no kernel involvement. It wins when:

- **Critical sections are tiny** (< ~1 µs): the cost of a futex sleep+wake (~2–5 µs round trip) exceeds the spin time.
- **In interrupt handlers or with interrupts disabled**: sleeping is illegal.
- **On real-time kernels**: bounded, predictable latency.

It loses badly under contention: a spinning thread burns a full core and pollutes the cache the holder needs. Production guidance: spin-then-block hybrids — spin for a bounded number of iterations (~100–1000 `pause` instructions), then fall back to a futex sleep. `PTHREAD_MUTEX_ADAPTIVE_NP` does exactly this. On SMT/hyperthreaded cores, spinning is especially harmful because the spinner and the lock holder share the same physical core's execution resources — prefer yielding (`sched_yield`) or sleeping.

## 14. Barriers and Phased Parallelism

Barriers synchronize *phases*: all threads must arrive before any proceeds. Implementations:

- **Central counter + generation counter**: last arrival resets the count and bumps generation; waiters sleep on a futex keyed by generation. O(1) per arrival amortized.
- **Dissemination barrier**: log₂(p) rounds of pairwise synchronization — wait-free-ish, used in MPI and hardware barriers.
- **Tree barrier**: hardware sense-reversing barriers on multi-socket machines.

Pitfalls: calling barrier functions conditionally (different thread counts → deadlock); nested barriers inside `#pragma omp for` loops where trip counts differ; barriers inside divergent OpenMP regions. `MPI_Barrier`, OpenMP `#pragma omp barrier`, and `pthread_barrier_wait` all share the same failure modes.

## 15. The Progress Hierarchy

Block-based primitives give **obstruction-freedom** at best (a thread holding a lock can be delayed by a descheduled thread). The hierarchy, weakest to strongest:

| Guarantee | Definition | Example |
|---|---|---|
| Deadlock-free | Some thread always completes | Mutex with ordered locking |
| Starvation-free | Every thread eventually completes | Fair locks |
| Obstruction-free | A thread running in isolation completes | CAS loops |
| Lock-free | Some thread completes in bounded steps | Treiber stack |
| Wait-free | Every thread completes in bounded steps | Atomic counters |

Each stronger guarantee costs implementation complexity. Mutexes are deadlock-free (if used correctly) but not starvation-free without fair scheduling; CAS-based structures can reach lock-free or wait-free at the price of the ABA problem and memory-reclamation complexity (covered in the next treatise).

## 16. Exercises

1. **Semaphore proof.** Prove that Dijkstra's semaphore maintains the invariant `count = initial − (signals − waits issued)` and that no signal is ever lost.

2. **Condvar bug hunt.** This code occasionally hangs. Identify the bug:
   ```c
   // producer
   lock(m); buf[tail++] = x; count++; signal(cv); unlock(m);
   // consumer
   lock(m); if (count == 0) wait(cv, m); x = buf[head++]; count--; unlock(m);
   ```

3. **rwlock starvation.** Under continuous reader arrivals, show that a reader-preference rwlock starves a writer indefinitely; modify it to be fair.

4. **Futex design.** Explain why `pthread_mutex_lock`'s fast path doesn't enter the kernel, and what happens on the slow path. Why is the wait word in userspace rather than kernel memory?

5. **Spinlock threshold.** A critical section takes 50 ns uncontended, 500 ns contended. A futex sleep+wake costs ~3 µs. At what contention probability does spin-then-block beat pure blocking?

6. **Barrier correctness.** Write a sense-reversing centralized barrier and prove that a thread can't pass the barrier twice for the same generation.

## 17. Further Reading

- Herlihy & Shavit, *The Art of Multiprocessor Programming* — chapters on mutual exclusion and the progress hierarchy.
- Dijkstra, E. W. "Solution of a Problem in Concurrent Programming Control." *Comm. ACM*, 1965 — the original semaphore.
- Butenhof, *Programming with POSIX Threads* — definitive pthreads reference.
- Linux `futex(2)` man page and `Documentation/locking/` — kernel-side implementation details.
- "Futexes Are Tricky" (Ulrich Drepper) and subsequent analyses — subtle futex semantics.

## Appendix A: Deadlock, Livelock, and Starvation — Formal Treatment

### A.1 Coffman conditions

Deadlock requires all four conditions simultaneously:

1. **Mutual exclusion** — resources are non-shareable.
2. **Hold and wait** — a thread holds resources while requesting more.
3. **No preemption** — resources can't be forcibly taken.
4. **Circular wait** — a cycle exists in the wait-for graph.

Breaking *any one* prevents deadlock:

- Break mutual exclusion → use shareable resources (rarely possible for locks).
- Break hold-and-wait → require threads to request all resources at once (atomic multi-acquire) or release before requesting.
- Break no-preemption → allow resource preemption (e.g., lock timeouts that force release — dangerous but used in practice).
- Break circular wait → impose a global lock ordering (the standard solution).

### A.2 Deadlock detection vs. prevention

**Prevention** (design-time): lock ordering, try-lock protocols, resource hierarchies. Cheap at runtime, constrains design.

**Detection** (runtime): build the **wait-for graph** — nodes are threads, edge Tᵢ→Tⱼ means Tᵢ waits for a resource held by Tⱼ. A cycle indicates deadlock. Detection runs periodically (e.g., every few seconds in DBMSs) or on demand; recovery requires choosing a victim to abort/rollback — viable in transactional systems, nearly impossible for arbitrary thread code.

**Avoidance** (Banker's algorithm): at each request, check whether granting it leaves the system in a *safe state* — one where all threads' future requests can still be satisfied from available resources. Safe-state checking is O(n²·m) per request — too slow for OS scheduling, but it's the theoretical foundation of deadlock avoidance in resource-allocation theory.

### A.3 Livelock and the convoy effect

Livelock differs from deadlock: threads are *running* but make no progress. Canonical example — two threads repeatedly try to acquire a spinlock with randomized backoff and keep colliding. Detection is harder than deadlock (no static wait-for cycle), and recovery is manual (add jitter, exponential backoff, or yield). The **convoy effect** is the performance cousin: a low-priority thread holding a lock forces all contenders to queue; when it releases, they stampede — throughput collapses briefly. Mitigation: keep critical sections tiny, use fair locks, or reduce contention via sharding.

### A.4 Priority protocols

**Priority inheritance**: when a high-priority thread blocks on a lock held by a low-priority thread, the holder temporarily inherits the waiter's priority — prevents unbounded inversion (the Mars Pathfinder fix). Cost: priority changes on every blocking event.

**Priority ceiling**: each lock has a ceiling = max priority of any thread that may take it; a thread holding a lock runs at max(its priority, ceiling). Prevents inversion *a priori* but can cause unnecessary priority boosts and requires knowing all lock users in advance.

### A.5 Semaphore implementation sketch

A counting semaphore on a futex:

```
struct Sem { atomic<int> count; };
wait(sem):
  loop:
    c = sem.count.load(acquire)
    if c > 0 and CAS(&sem.count, c, c-1): return   // fast path
    futex_wait(&sem.count, c)                        // sleep while count==c
signal(sem):
  old = sem.count.fetch_add(1, release)
  if old < 0: futex_wake(&sem.count, 1)              // wake one waiter
```

The invariant: `count` may be negative; |negative| = number of waiters blocked in `futex_wait`. `signal` wakes exactly one waiter per increment — no lost wakeups because the value check inside `futex_wait` guarantees the waiter only sleeps if count hasn't changed since it read it.

## Appendix B: Choosing the Right Primitive

A practical decision table for synchronization:

| Need | Primitive | Why |
|---|---|---|
| Exclusive access, short critical section | `std::mutex` / spin-then-block | Simple, correct, fast uncontended |
| Counting resources (DB connections, permits) | Counting semaphore | Generalizes mutex (N=1) |
| Wait for a condition | Condition variable + mutex | Can't poll; must pair with predicate loop |
| Many readers, rare writers | `std::shared_mutex` / rwlock | Read concurrency without writer starvation (check variant!) |
| Flag/counter, no waiting | `std::atomic` | Lock-free, wait-free, minimal overhead |
| Phase barrier in parallel region | `std::barrier` / `#pragma omp barrier` | All threads must sync together |
| One-shot signal | `std::once_flag` / `pthread_once` | Exactly-once initialization |
| Producer-consumer queue | Mutex + 2 condvars, or lock-free queue | Bounded buffer = backpressure |
| Read-mostly shared data | RCU / seqlock / immutable copy | Reads never block writers |

Two rules of thumb that prevent most synchronization bugs: (1) **hold locks for the shortest possible time** — compute outside, only mutate inside; (2) **prefer higher-level abstractions** — `std::lock_guard`, `std::scoped_lock` for multiple mutexes (deadlock-free ordered acquisition), `std::shared_mutex` over hand-rolled rwlocks, concurrent containers over hand-rolled locked maps.

## Appendix C: Anti-Patterns in Synchronization Code

Patterns that look correct but fail under stress:

- **Nested locking without ordering**: `lock(A); ...; lock(B)` in one path and `lock(B); ...; lock(A)` in another → deadlock. Fix: global order or `std::scoped_lock`.
- **Unlocking in the wrong scope**: early `return` before `unlock` → mutex stays locked forever. Fix: RAII guards (`lock_guard`) — the lock releases on scope exit, exception-safe.
- **Signal without holding the lock**: `pthread_cond_signal` while not holding the mutex is legal but can cause missed wakeups in some implementations — always signal *after* unlocking or while holding it (POSIX allows both; the safe idiom is signal-then-unlock or unlock-then-signal, but predicate-check loops make either correct).
- **Busy-wait on a flag**: `while (!flag) {}` burns CPU and can starve the setter on a single-core machine. Fix: condvar wait or `std::atomic_flag` test-and-test-and-set with `pause`.
- **Recursive mutex as a design smell**: `PTHREAD_MUTEX_RECURSIVE` often hides a design flaw (the same thread re-entering locked code). Use it deliberately, not as a fix for deadlocks.
- **Semaphore as a mutex**: binary semaphore ≠ mutex — a semaphore doesn't track ownership, so any thread can `signal` (unlock) a mutex another thread holds. Use mutexes for mutual exclusion; semaphores for counting/signaling.
