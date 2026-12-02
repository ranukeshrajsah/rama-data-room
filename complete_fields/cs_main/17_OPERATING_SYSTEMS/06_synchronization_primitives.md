---
id: os-006
title: Synchronization Primitives
domain: operating_systems
subdomain: synchronization
abstract: The mechanisms for coordinating concurrent processes and threads — mutexes, semaphores, condition variables, readers-writer locks, spinlocks, and atomic operations — their implementation, semantics, and the problems they solve and create.
keywords: [mutex, semaphore, condition variable, readers-writer lock, spinlock, atomic operation, race condition, critical section, deadlock]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "POSIX Threads standard", "Linux kernel documentation, locking"]
evidence_class: widely_accepted_practice
related: ["os-003", "os-007", "os-008", "conc-005", "conc-007"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/06_synchronization_primitives.md
document_type: document
last_reviewed: 2026-11-25
---

# Synchronization Primitives

## 1. Introduction

Synchronization is the coordination of concurrent processes/threads to ensure correct execution when they share resources. Without synchronization, race conditions can occur: two threads access shared data simultaneously, leading to incorrect results. Synchronization primitives — mutexes, semaphores, condition variables, locks — provide the mechanisms to prevent race conditions and ensure orderly access to shared resources.

This treatise covers the major synchronization primitives: their semantics, implementation, and the problems they solve and create. It builds on the processes and threads treatise and sets the stage for the deadlocks and IPC treatises.

## 2. The Critical Section Problem

### 2.1 Definition

The critical section problem is ensuring that only one process/thread accesses shared resources at a time. Requirements:

- **Mutual exclusion**: only one process in critical section at a time.
- **Progress**: if no process is in critical section, some process must be able to enter.
- **Bounded waiting**: no process waits forever to enter critical section.

### 2.2 Solutions

**Peterson's algorithm**: software solution using flags and turn variable. Works for two processes but doesn't scale.

**Test-and-set**: atomic operation that reads and writes a variable. Used to implement spinlocks.

**Hardware support**: atomic instructions (test-and-set, compare-and-swap, fetch-and-add) provided by CPUs for efficient synchronization.

## 3. Mutexes

### 3.1 Mutex (Mutual Exclusion)

A mutex is a lock that ensures only one thread holds it at a time. Threads must acquire the mutex before entering the critical section and release it after. If the mutex is held by another thread, the calling thread blocks until it's released.

**Operations**:
- `lock()`: acquire the mutex (block if held).
- `unlock()`: release the mutex.
- `trylock()`: attempt to acquire without blocking.

**Implementation**: mutexes are typically implemented with atomic operations (test-and-set, compare-and-swap) and a wait queue. When a thread tries to lock a held mutex, it's added to the wait queue and sleeps; when the mutex is released, the next waiting thread is woken.

### 3.2 Mutex semantics

- **Non-recursive**: a thread can't lock the same mutex twice (deadlock).
- **Recursive**: a thread can lock the same mutex multiple times (must unlock same number of times).
- **Error checking**: detects double-locking and unlocking.

### 3.3 Mutex vs. semaphore

A mutex is a special case of a binary semaphore (0 or 1). Mutexes have ownership (only the holder can unlock); semaphores don't. Mutexes are used for mutual exclusion; semaphores for resource counting.

## 4. Semaphores

### 4.1 Semaphore definition

A semaphore is a synchronization primitive that maintains a count. Operations:

- `wait()` (P, down): decrement count; if count < 0, block.
- `signal()` (V, up): increment count; if count <= 0, wake a waiting thread.

Semaphores can be used for:
- **Mutual exclusion**: binary semaphore (count 0 or 1).
- **Resource counting**: count = number of available resources (e.g., database connections).
- **Signaling**: one thread signals another that an event occurred.

### 4.2 Counting semaphores

Counting semaphores have a count > 1, representing the number of available resources. For example, a semaphore with count 3 allows 3 threads to access a resource simultaneously.

### 4.3 Semaphore pitfalls

- **Lost wakeup**: if a signal is sent when no thread is waiting, it's lost. Use condition variables or robust semaphores.
- **Priority inversion**: a low-priority thread holds a semaphore, blocking a high-priority thread. Use priority inheritance.

## 5. Condition Variables

### 5.1 Condition variable definition

A condition variable allows threads to wait for a condition to become true. It's always used with a mutex to protect the condition.

**Operations**:
- `wait()`: atomically release mutex and block until signaled.
- `signal()`: wake one waiting thread.
- `broadcast()`: wake all waiting threads.

**Pattern**:
```c
pthread_mutex_lock(&mutex);
while (!condition) {
    pthread_cond_wait(&cond, &mutex);
}
// do work
pthread_mutex_unlock(&mutex);
```

### 5.2 Why condition variables?

Condition variables solve the "lost wakeup" problem: without them, a thread might check a condition, find it false, and then the condition becomes true before the thread sleeps — the wakeup is lost. Condition variables atomically release the mutex and block, ensuring no wakeup is missed.

## 6. Readers-Writer Locks

### 6.1 Readers-writer lock

A readers-writer lock allows multiple readers to access shared data simultaneously but excludes writers. This is useful for data that's read frequently but written rarely.

**Operations**:
- `read_lock()`: acquire read lock (shared).
- `read_unlock()`: release read lock.
- `write_lock()`: acquire write lock (exclusive).
- `write_unlock()`: release write lock.

**Variants**:
- **Reader preference**: readers have priority; writers may starve.
- **Writer preference**: writers have priority; readers may starve.
- **Fair**: alternates between readers and writers.

## 7. Spinlocks

### 7.1 Spinlock definition

A spinlock is a lock where the thread spins (busy-waits) until it can acquire the lock. It's implemented with atomic operations (test-and-set, compare-and-swap).

**Advantages**: no context switch overhead for short critical sections.
**Disadvantages**: wastes CPU cycles while spinning; can cause priority inversion.

### 7.2 When to use spinlocks

Spinlocks are appropriate for:
- Very short critical sections (< ~1 µs).
- Interrupt handlers (can't sleep).
- Real-time systems (deterministic timing).

For longer critical sections, use mutexes or semaphores (which block and sleep).

## 8. Atomic Operations

### 8.1 Atomic operations

Atomic operations are indivisible: they either complete entirely or not at all. Common atomic operations:

- **test-and-set**: atomically read and write a variable.
- **compare-and-swap (CAS)**: atomically compare and swap a variable if it matches expected value.
- **fetch-and-add**: atomically add to a variable and return old value.
- **load-link/store-conditional**: load value, perform operations, store if unchanged.

### 8.2 Lock-free programming

Atomic operations enable lock-free programming: data structures that don't require locks. Examples: lock-free stacks, queues, hash tables. Lock-free algorithms are complex but can provide better performance and avoid deadlock.

## 9. Synchronization Pitfalls

### 9.1 Race conditions

Race conditions occur when two threads access shared data concurrently and the result depends on timing. They can cause data corruption, crashes, or security vulnerabilities.

### 9.2 Deadlock

Deadlock occurs when two or more threads wait for each other to release resources, creating a cycle. No thread can proceed. Deadlocks are prevented by careful lock ordering, lock timeouts, or deadlock detection.

### 9.3 Priority inversion

Priority inversion occurs when a low-priority thread holds a resource needed by a high-priority thread, and the low-priority thread is preempted by an even lower-priority thread. The high-priority thread is blocked indirectly. Mitigated by priority inheritance or priority ceiling.

## 10. Conclusion

Synchronization primitives are essential for coordinating concurrent threads and preventing race conditions. Understanding their semantics, implementation, and pitfalls is critical for concurrent programming. The treatises that follow examine deadlocks, IPC, and other aspects of concurrency in detail.

## 11. Peterson's Algorithm and Dekker's Algorithm: Software Solutions

Before hardware atomic instructions were universal, the critical-section problem was solved in software for two processes. Peterson's algorithm (1981) is the canonical solution:

```c
// Shared: int flag[2] = {0, 0}; int turn = 0;

void process_i(int i, int j) {
    while (1) {
        flag[i] = 1;              // I intend to enter
        turn = j;                 // yield to j
        while (flag[j] && turn == j)  // wait while j wants in and has turn
            ;                     // (spin)
        // critical section
        flag[i] = 0;
    }
}
```

The protocol works because each process first declares intent (`flag[i] = 1`), then yields (`turn = j`), then checks whether the other process wants to enter *and* has priority. If both processes reach the check simultaneously, `turn` can hold only one value, so at least one sees `turn != j` and proceeds. Peterson's algorithm satisfies mutual exclusion, progress, and bounded waiting for two processes, but it requires shared memory between the processes and does not scale beyond two without generalization (e.g., filter locks / tournament algorithms for $n$ processes, at $O(\log n)$ contention depth).

Dekker's earlier algorithm achieves the same for two processes with a different structure (checking the other's flag, then own flag, then turn). The historical significance: these algorithms proved the critical-section problem was solvable in principle, motivating hardware support. The first practical primitive was the *test-and-set* instruction, which made mutual exclusion a one-instruction operation.

## 12. Implementing a Mutex with Atomic Instructions

A mutex's fast path is a single atomic operation. The classic test-and-set spinlock:

```c
// lock: 0 = free, 1 = held
void lock(volatile int *lock) {
    while (test_and_set(lock))   // atomically: old = *lock; *lock = 1; return old
        ;                        // spin while it was already held
}
void unlock(volatile int *lock) {
    *lock = 0;                   // release (with proper memory ordering!)
}
```

This is correct but wasteful: the loser burns CPU spinning. Real mutexes add a slow path — when the lock is contended, the thread enqueues itself on a wait queue and sleeps (a *futex*-style mechanism on Linux: the kernel only wakes a waiter when the lock is released). The result is a *two-phase* lock: an optimistic spin for a few iterations (the holder may release before the waiter even sleeps), then a blocking wait.

The memory-ordering subtlety is worth stating: `test_and_set` and the unlock store must be at least *acquire* and *release* operations respectively, so that critical-section memory accesses cannot be reordered outside the lock. On weakly-ordered architectures (ARM, POWER) a naive implementation is incorrect — the compiler or CPU may hoist loads above the lock acquisition or sink stores below the release. C++ `std::atomic` with `memory_order_acquire`/`release` and `std::mutex` handle this correctly; hand-rolled atomics must specify orderings explicitly.

## 13. The Producer–Consumer Pattern: Semaphores in Action

The bounded-buffer (producer–consumer) problem is the canonical semaphore exercise. With buffer size $N$ and two counting semaphores — `empty` (initialized to $N$, counting free slots) and `full` (initialized to 0, counting occupied slots) — plus a mutex protecting the buffer itself:

```c
// Producer
sem_wait(&empty);        // wait for a free slot
sem_wait(&mutex);        // enter critical section
buffer[in] = item;       // produce
in = (in + 1) % N;
sem_post(&mutex);
sem_post(&full);         // signal a filled slot

// Consumer
sem_wait(&full);         // wait for a filled slot
sem_wait(&mutex);
item = buffer[out];      // consume
out = (out + 1) % N;
sem_post(&mutex);
sem_post(&empty);        // signal a freed slot
```

The ordering of semaphore waits matters: taking `empty`/`full` *before* `mutex` prevents deadlock (holding `mutex` while waiting for `empty` would block consumers that need `mutex` to free slots). This is a concrete instance of the lock-ordering rule from the deadlocks treatise.

Counting semaphores also solve the *readers–writers* problem when combined with a mutex for writer exclusion, though dedicated readers–writer locks are more efficient.

## 14. Readers–Writer Locks in Depth

The readers–writer problem generalizes mutual exclusion: many readers may hold the lock simultaneously, but a writer must exclude everyone. The implementation is subtle because of the transition rules:

- A reader may acquire the read lock only if no writer holds or is *waiting for* the write lock (to prevent writer starvation).
- A writer acquires the write lock only when no readers hold it and no other writer holds it.

A standard implementation uses two semaphores (`mutex` for reader-count updates, `rw` for writer exclusion) plus a reader counter:

```c
void read_lock() {
    sem_wait(&mutex);          // protect reader count
    if (++readers == 1)        // first reader must exclude writers
        sem_wait(&rw);
    sem_post(&mutex);
}
void write_lock() {
    sem_wait(&rw);             // exclude all readers and writers
}
```

Variants differ in fairness: *reader-preference* (readers never wait if a reader holds the lock) can starve writers; *writer-preference* can starve readers; *fair* alternates. Linux's `pthread_rwlock` defaults differ from `rwlock(3)` on some systems — a portability trap worth knowing.

## 15. Condition Variables: Correct Usage

The canonical condition-variable pattern must be a `while` loop, not an `if`:

```c
// WRONG — missed wakeup / spurious wakeup hazard
if (!queue_nonempty)
    pthread_cond_wait(&cv, &mutex);

// RIGHT
while (!queue_nonempty)
    pthread_cond_wait(&cv, &mutex);
```

Two reasons for `while`: (1) *spurious wakeups* are permitted by POSIX — `pthread_cond_wait` may return without a corresponding signal, so the predicate must be re-checked; (2) even without spurious wakeups, when multiple threads wait on one condition variable, a single `signal` wakes only one — the others must keep waiting, which the loop handles correctly.

Signal-vs-broadcast choice: `signal` wakes one waiter (efficient when each signal corresponds to one available resource); `broadcast` wakes all (necessary when the condition is "state changed" rather than "one unit freed"). Broadcast is expensive — every woken thread re-contends the mutex — so the rule is: signal when the predicate is a count of available items, broadcast when it's a state flag.

## 16. Memory Ordering: The Hardware Subtext

Synchronization primitives are only as strong as the memory model beneath them. Modern CPUs reorder memory operations for performance: stores may be buffered, loads may be speculated, and different cores may observe writes in different orders. The C++ memory model and hardware architectures expose this explicitly:

- **Sequential consistency** (the naive assumption): all threads observe all memory operations in a single global order. This is what programmers *wish* locks gave them, and what `seq_cst` atomics provide — at a performance cost.
- **Acquire/release**: weaker but sufficient for most locking. A lock acquisition is an *acquire* (no subsequent memory op may move before it); a lock release is a *release* (no prior memory op may move after it). This creates a *happens-before* edge: everything the holder did before `unlock` is visible to the next acquirer.
- **Relaxed**: no ordering guarantees — used only for counters and statistics where ordering doesn't matter.

The classic bug this prevents is the "store buffering" litmus test: two threads each write their own flag then read the other's, and both read 0 despite the writes being "simultaneous." Sequentially consistent execution forbids this outcome; weakly ordered hardware allows it. Mutexes and condition variables establish the necessary happens-before edges automatically — which is why using them correctly is easier than hand-rolling atomics.

## 17. Deadlock, Livelock, and Starvation: Definitions

These three failure modes are often conflated:

- **Deadlock**: threads wait cyclically for resources; no thread can proceed; detected by circular wait in a wait-for graph.
- **Livelock**: threads are *running* (not blocked) but make no progress — e.g., two threads repeatedly yield to each other in a way that neither completes. Detectable only by observing progress, not by wait-for analysis.
- **Starvation**: a thread is perpetually denied a resource it needs — e.g., a low-priority thread never scheduled, or a reader that keeps losing the writer-preference race. The thread is runnable but never selected.

All three are liveness failures; safety (mutual exclusion, no data races) is a separate property. A system can be deadlock-free but livelock-prone (e.g., aggressive retry loops) or starvation-free but deadlock-prone.

## 18. Priority Inheritance and Priority Ceiling

Priority inversion — a low-priority thread holding a lock needed by a high-priority thread, itself preempted by medium-priority work — famously delayed the Mars Pathfinder mission in 1997. The fix was already known: the VxWorks kernel supported *priority inheritance*, but it was disabled. When enabled remotely, the problem vanished.

**Priority inheritance**: when a high-priority thread blocks on a lock held by a lower-priority thread, the holder temporarily inherits the blocked thread's priority. If the holder is itself preempted by a medium-priority thread, it now outranks that thread and runs to completion, releasing the lock sooner. The mechanism bounds priority-inversion delay to at most two context switches beyond the ideal.

**Priority ceiling**: a static alternative — each lock has a ceiling equal to the highest priority of any thread that may hold it; a thread holding a lock runs at max(own priority, ceiling). Simpler (no dynamic propagation) but requires knowing the worst-case priority at lock-creation time, which is hard in systems with dynamic priorities.

Linux implements PI (priority inheritance) futexes — `FUTEX_LOCK_PI` — used by PI-aware mutexes (`PTHREAD_PRIO_INHERIT`). The mechanism is subtle: the futex's wait queue encodes the owner, and the kernel's scheduler boosts the owner's effective priority while the inversion persists. Real-time systems depend on this; general-purpose systems often accept bounded inversion because the critical sections are short.

### 18.1 A Note on Robustness

The primitives described so far assume well-behaved clients: lock/unlock pairing is balanced, condition variables are always used with their mutex, semaphores are posted exactly once per wait. Real systems violate these invariants — a thread crashes while holding a mutex, an error path forgets `sem_post`. Robust variants exist for exactly this reason: `PTHREAD_MUTEX_ROBUST` mutexes return `EOWNERDEAD` to the next acquirer when the owner died holding the lock (the acquirer must repair any inconsistent state the dead owner may have left); robust process-shared semaphores similarly report owner death; `pthread_mutex_consistent` marks the mutex usable again. The general principle: synchronization primitives protect against *race conditions*; robustness features protect against *faults* — different threats requiring different mechanisms.

## 19. Exercises

1. **Implement.** Write Peterson's algorithm for two threads and a test harness that runs it millions of iterations. Then break it (e.g., remove the `turn` yield) and show the race.

2. **Analyze.** In the producer–consumer code of §13, what happens if the producer takes `mutex` before `empty`? Construct the interleaving that deadlocks.

3. **Reason.** Explain why `while` is required around `pthread_cond_wait` even on a system with no spurious wakeups, using a two-consumer-one-producer scenario.

4. **Memory ordering.** Given `flag = 1; data = 42;` on thread A and `while (!flag); print(data);` on thread B, explain what can go wrong on ARM without barriers, and what minimal orderings fix it.

5. **Design.** Implement a fair readers–writer lock that alternates between reader groups and writers without starving either. State your invariant and prove bounded waiting.

## 20. Further Reading

- Silberschatz, Galvin, and Gagne, *Operating System Concepts*, chapters on process synchronization.
- Butenhof, *Programming with POSIX Threads* — the pthreads reference.
- Herlihy & Shavit, *The Art of Multiprocessor Programming* — lock-free algorithms and memory models.
- Linux kernel documentation: `Documentation/locking/` — kernel-internal locking primitives.
- C++ standard, `[atomics]` and `[thread]` clauses for the memory-model specification.
