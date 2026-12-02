---
id: os-003
title: Processes and Threads
domain: operating_systems
subdomain: process_thread
abstract: The fundamental units of execution — processes (isolated address spaces, resources) and threads (concurrent execution within a process) — their lifecycle, states, context switching, and the trade-offs between process-based and thread-based concurrency.
keywords: [process, thread, address space, context switch, fork, exec, thread pool, green thread, user thread, kernel thread]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation, processes", "POSIX Threads (pthreads) standard"]
evidence_class: widely_accepted_practice
related: ["os-001", "os-005", "os-006", "os-018"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/03_processes_and_threads.md
document_type: document
last_reviewed: 2026-11-25
---

# Processes and Threads

## 1. Introduction

Processes and threads are the fundamental units of execution in modern operating systems. A process is an instance of a running program with its own address space, resources, and state. A thread is a lightweight unit of execution within a process; threads share the process's address space but have their own stack and registers. Understanding processes and threads is essential for concurrent programming, systems programming, and OS design.

This treatise covers the process and thread abstractions: their lifecycle, states, context switching, and the trade-offs between process-based and thread-based concurrency. It builds on the OS foundations treatise and sets the stage for the detailed treatises on scheduling, synchronization, and context switching.

## 2. Processes

### 2.1 Process definition

A process is an instance of a running program. It consists of:

- **Address space**: private virtual memory containing code, data, heap, and stack.
- **Resources**: open files, sockets, pipes, shared memory segments.
- **State**: registers, program counter, stack pointer, signal mask.
- **Metadata**: process ID (PID), parent PID, user/group IDs, priority, scheduling parameters.

Processes are isolated: one process cannot directly access another's memory or resources (except through IPC or shared memory).

### 2.2 Process lifecycle

A process goes through states:

- **New**: being created.
- **Ready**: waiting for CPU time.
- **Running**: executing on CPU.
- **Blocked/Waiting**: waiting for I/O or event.
- **Terminated**: finished execution.

Transitions are managed by the OS: creation (fork/exec), scheduling (ready→running), blocking (running→blocked), and termination (exit).

### 2.3 Process creation

On Unix/Linux, processes are created with `fork()`: the child process is a copy of the parent (copy-on-write for efficiency). `exec()` replaces the child's memory image with a new program. On Windows, `CreateProcess()` creates a new process directly.

**Copy-on-write (COW)**: `fork()` doesn't copy the parent's memory; it marks pages as read-only and shared. On first write, the page is copied. This makes `fork()` fast even for large processes.

### 2.4 Process termination

Processes terminate via `exit()` or signals. The OS reclaims resources (memory, files, pipes) and notifies the parent (via `wait()` on Unix). Zombie processes (terminated but not reaped) consume minimal resources but should be avoided.

## 3. Threads

### 3.1 Thread definition

A thread is a unit of execution within a process. Threads share the process's address space, files, and resources but have their own:

- **Stack**: for function calls and local variables.
- **Registers**: including program counter and stack pointer.
- **Thread-local storage**: for thread-specific data.

Threads are lighter than processes: creating a thread is faster (no address space copy), context switching is faster (no TLB flush), and communication is easier (shared memory).

### 3.2 Thread types

**User threads**: managed by the user-space thread library (e.g., pthreads, Java threads). The kernel is unaware of them; the library schedules them on top of kernel threads. User threads are fast but can't take advantage of multiple CPUs (unless the library uses multiple kernel threads).

**Kernel threads**: managed by the kernel. Each kernel thread is scheduled independently. Kernel threads can use multiple CPUs but are heavier to create and switch.

**Green threads**: user threads on a single kernel thread. Used in early Java (green threads) and some languages (Go's goroutines are similar but use multiple kernel threads).

**Hybrid threads**: combination of user and kernel threads (e.g., pthreads on Linux uses kernel threads; Java on some platforms uses green threads on kernel threads).

### 3.3 Thread lifecycle

Threads go through states similar to processes: new, ready, running, blocked, terminated. The OS schedules threads on CPUs; within a process, threads can run concurrently on multiple CPUs or interleaved on a single CPU.

### 3.4 Thread synchronization

Threads share memory, so they need synchronization to avoid race conditions. Common primitives:

- **Mutexes**: mutual exclusion locks.
- **Semaphores**: counting semaphores for resource access.
- **Condition variables**: for signaling between threads.
- **Atomic operations**: lock-free synchronization.

### 3.5 Thread pools

Thread pools are a common pattern: a fixed number of worker threads process tasks from a queue. This avoids the overhead of creating/destroying threads and limits concurrency. Used in web servers, databases, and parallel computing.

## 4. Process vs. Thread

| Feature | Process | Thread |
|---|---|---|
| Address space | Private | Shared (within process) |
| Creation | Slow (fork/exec) | Fast (pthread_create) |
| Context switch | Slow (TLB flush) | Fast (no TLB flush) |
| Communication | IPC (pipes, sockets) | Shared memory |
| Isolation | Strong (separate address spaces) | Weak (shared address space) |
| Fault tolerance | High (one crash doesn't affect others) | Low (one crash can crash process) |
| Use case | Isolation, security | Concurrency, parallelism |

## 5. Context Switching

### 5.1 What is context switching?

Context switching saves the state of the current process/thread (registers, program counter, stack pointer) and restores the state of the next process/thread. It's how the OS switches between processes/threads, giving the illusion of concurrent execution.

### 5.2 Process context switch

Process context switch is expensive:
- Save/restore all registers.
- Switch address space (update page table base register, flush TLB).
- Switch kernel stack.
- Invalidate TLB entries for the old process.

Process context switches take ~1–10 µs on modern systems.

### 5.3 Thread context switch

Thread context switch is cheaper:
- Save/restore registers.
- Switch kernel stack (if different kernel stack).
- No TLB flush (same address space).
- No address space switch.

Thread context switches take ~0.1–1 µs on modern systems.

## 6. Modern Threading Models

### 6.1 POSIX threads (pthreads)

pthreads is the POSIX standard for threads on Unix/Linux. It provides `pthread_create()`, `pthread_join()`, mutexes, condition variables, and thread-local storage. It's widely used but has a complex API.

### 6.2 C++ threads

C++11 introduced `std::thread` for portable threading. It provides RAII wrappers for threads, mutexes, condition variables, and atomics. It's simpler than pthreads but less flexible.

### 6.3 Go goroutines

Go uses goroutines — lightweight threads managed by the Go runtime. Goroutines are multiplexed onto a small number of OS threads (typically one per CPU). They provide easy concurrency with channels for communication.

### 6.4 Java threads

Java uses platform threads (mapped to OS threads) or virtual threads (Java 21+). Virtual threads are lightweight threads managed by the JVM, providing high concurrency without the overhead of OS threads.

## 7. Conclusion

Processes and threads are the fundamental units of execution in modern OSes. Processes provide isolation and security; threads provide concurrency and efficiency. Understanding their lifecycle, context switching, and synchronization is essential for concurrent programming and systems design. The treatises that follow examine scheduling, synchronization, and other aspects of process/thread management in detail.

## 8. The Process Control Block in Detail

Every process is represented in the kernel by a *process control block* (PCB) — sometimes called a task struct. The PCB is the kernel's entire record of the process and is the anchor for nearly every OS operation. Its contents typically include:

- **Identity**: process ID, parent PID, process group, session ID, user and group IDs.
- **State**: current scheduling state (running, ready, blocked, stopped, zombie), plus the saved register context when not running.
- **Scheduling**: priority, nice value, real-time scheduling parameters, CPU affinity mask, accumulated CPU time.
- **Memory**: pointers to the process's page tables / address-space descriptor, memory limits (RSS, virtual size), and shared-memory segments.
- **I/O**: open file descriptors, current working directory, root directory, umask.
- **Signals**: pending signal set, blocked signal mask, signal handlers.
- **IPC**: references to pipes, message queues, sockets, shared-memory segments attached to the process.
- **Accounting**: creation time, exit status, resource usage statistics (for `wait4`/`getrusage`).

The PCB is the reason process creation is expensive: the kernel must allocate and initialize a PCB, set up the address space, install signal handlers, and link the process into scheduler and I/O data structures. Thread creation, by contrast, needs only a thread control block (TCB) — a much smaller structure holding the thread's registers, stack pointer, and scheduling state — because the address space, file descriptors, and signals are shared with the process.

## 9. Formalizing the Process State Machine

The process lifecycle can be modeled as a finite-state machine. Let the states be $N$ (new), $R$ (ready), $U$ (running), $B$ (blocked), and $T$ (terminated). The legal transitions are:

- $N \to R$: `fork`/`exec` completes and the process is admitted to the ready queue.
- $R \to U$: the scheduler selects the process.
- $U \to R$: the process is preempted (timer interrupt, higher-priority wakeup) or its time slice expires.
- $U \to B$: the process voluntarily blocks (e.g., `read` on an empty pipe, `wait` for a child).
- $B \to R$: the awaited event completes (I/O finishes, signal arrives, mutex released).
- $U \to T$: the process calls `exit` or is killed by a signal.
- $R \to T$: in some systems a process can be terminated while still ready (e.g., `kill` on a never-scheduled process).

Two invariants are worth stating explicitly. First, a process can be in at most one state at a time — the state field in the PCB is the single source of truth. Second, every process must eventually reach $T$; a process stuck in $B$ forever is effectively a resource leak (a hung process), which is why OSes provide timeouts and watchdog mechanisms.

The $U \to B$ and $B \to R$ transitions are where most scheduling subtleties live. When a process blocks, the scheduler immediately picks a replacement — typically the highest-priority ready process — which is why blocking I/O does not waste CPU. When the blocked process's event completes, it is moved back to $R$ (not directly to $U$), preserving the invariant that only the scheduler decides what runs next.

## 10. Worked Example: `fork` + `exec` with Copy-on-Write

Consider the classic shell pattern:

```c
pid_t pid = fork();
if (pid == 0) {
    // child
    execlp("grep", "grep", "pattern", "file", NULL);
}
// parent continues
```

Tracing what the OS does:

1. **`fork()` in the parent**: the kernel allocates a child PCB, duplicates the parent's file-descriptor table (with reference counts incremented), copies the parent's signal mask and scheduling parameters, and creates a new address space *lazily*: the child's page tables are built to point at the parent's physical pages, and all shared pages are marked read-only. No page contents are copied.

2. **First write by either process**: when the child (or parent) writes to a shared page, the page fault handler sees the read-only mapping, allocates a fresh physical page, copies the content, updates the faulting process's page table to point at the new page, and resumes. This is copy-on-write. A process that never writes to inherited pages pays almost nothing for `fork`.

3. **`exec()` in the child**: `execve` tears down the child's address space (releasing private pages; shared COW pages' reference counts drop), loads the new program's ELF segments, sets up the new stack with `argv`/`envp`, and jumps to the entry point. File descriptors that lack `O_CLOEXEC` survive `exec` — this is how the shell passes pipes to the child.

4. **Parent continues**: the parent returns from `fork` with the child's PID, typically calls `waitpid` to reap the child, and the child's exit status becomes available.

The efficiency of COW is why `fork`-and-`exec` remains viable even for processes with gigabytes of address space: the cost is proportional to the number of *written* pages, not the size of the address space. A pathological case is a program that forks a large child and then writes to most of the inherited heap — every written page is copied, making `fork` as expensive as a full copy.

## 11. Threads in Depth: Creation, Pools, and Safety

### 11.1 What a thread actually costs

Creating a thread (`pthread_create`) involves:

- Allocating a TCB and a user stack (default 8 MB on Linux pthreads, though only touched pages consume memory).
- Initializing the thread's register context so it starts at the thread's start routine.
- Linking the thread into the scheduler's run queue.

On Linux, threads are implemented as *tasks* — the kernel has a single task abstraction, and a thread group (a POSIX process) is a set of tasks sharing an address space. This is why `getpid` returns the same value for all threads in a process, while `gettid` distinguishes them.

Context switching between threads of the same process is cheaper than a process switch because the address space is unchanged: no page-table-base update, no TLB flush (on architectures without PCID), and the kernel stack may even be shared depending on the kernel's design.

### 11.2 Thread pools and work queues

Creating a thread per task is wasteful when tasks are short-lived or numerous. A *thread pool* maintains a fixed set of worker threads that pull tasks from a queue:

```c
// Simplified thread-pool worker
void *worker(void *arg) {
    for (;;) {
        Task t = queue_pop();        // blocks on condition variable when empty
        if (t == NULL) break;        // poison pill
        t.function(t.arg);
    }
    return NULL;
}
```

Benefits: thread-creation cost is amortized, concurrency is bounded (protecting against resource exhaustion), and the pool can implement backpressure — `queue_push` blocks when the queue is full, naturally throttling producers. Downsides: a blocked worker can reduce effective parallelism (head-of-line blocking), and pool sizing requires tuning — too few threads underutilize CPUs, too many cause contention and cache thrashing.

### 11.3 Thread safety categories

Not all functions are equally thread-safe. The standard taxonomy:

- **Thread-safe**: the function uses no shared mutable state, or protects it internally. Example: `snprintf` into a caller-provided buffer.
- **Reentrant**: the function keeps all state on its own stack; recursive calls are safe. Pure functions and functions using only local variables are reentrant.
- **Async-signal-safe**: a stricter subset — the function is safe to call from a signal handler, meaning it uses no locks that a suspended thread might hold. Only a small set qualifies (`write`, `_exit`, `sigaction`); most libc functions do not.
- **Not thread-safe**: the function uses static or global mutable state without synchronization. `strtok`, `rand` (pre-C11 semantics), and `asctime` are classic examples.

A common real-world bug is calling a non-reentrant function like `strtok` from multiple threads: the function stores its parse position in a static variable, so concurrent calls corrupt each other's state. The fix is `strtok_r`, which takes an explicit state pointer — the same pattern as `getopt`/`getopt_r`.

## 12. Fork in a Multithreaded Process: The Dangerous Case

Calling `fork()` from a multithreaded program is notoriously subtle. The child inherits only the calling thread — all other threads vanish — but inherits copies of *all* mutexes and locks in whatever state they were in at the moment of `fork`. If another thread held a mutex at that instant, the child inherits a permanently locked mutex with no thread to unlock it. If the child's post-fork code path tries to acquire that mutex (e.g., inside `exec`'s locale handling or malloc's arena locks), it deadlocks.

POSIX provides `pthread_atfork` to register handlers: a *prepare* handler runs before the fork in the parent (typically acquiring all internal locks), a *parent* handler runs after fork in the parent (releasing them), and a *child* handler runs in the child (reinitializing lock state). libc uses this mechanism so that `fork`+`exec` in a threaded program is safe — but only code that is careful (ideally, code that immediately calls an async-signal-safe `execve` variant) should run between fork and exec in the child.

The modern guidance is: **avoid `fork` in multithreaded programs**. Use `posix_spawn`, `vfork`+`exec` carefully, or better, `clone` with explicit flags, or — for most purposes — spawn a fresh process via a higher-level API. The shell pattern `fork`-then-`exec` is safe in a single-threaded shell; it becomes hazardous in a threaded server that also wants to launch subprocesses.

## 13. Green Threads, M:N Threading, and Modern Runtimes

The mapping between user-level threads and kernel threads has three classic models:

- **1:1** — each user thread is a kernel thread (Linux pthreads, Windows threads). Simple, truly parallel, but each thread costs a kernel stack and kernel scheduling overhead.
- **N:1** — all user threads run on one kernel thread (old Java green threads, early Erlang). Fast creation and switching, but a single blocking call blocks everything; cannot use multiple CPUs.
- **M:N** — M user threads multiplexed onto N kernel threads. The runtime schedules user threads onto kernel threads, blocking in kernel only when all user threads are blocked. This is the model used by Go's goroutines (a work-stealing scheduler multiplexes goroutines onto OS threads, one per P) and by modern JVM implementations for virtual threads.

Go's model deserves a mention because it popularized a specific design: goroutines start with a tiny stack (a few KB, grown on demand), are scheduled by the Go runtime rather than the OS, and communicate via channels. The runtime's scheduler is *work-stealing*: each OS thread (P) has a local run queue, and idle Ps steal work from busy ones. This keeps scheduling local (good cache behavior) while still balancing load. A blocked goroutine (e.g., on a channel or I/O) does not block its OS thread — the runtime parks it and runs another goroutine.

Java's virtual threads (Project Loom, finalized in Java 21) bring a similar model to the JVM: millions of virtual threads multiplexed onto a pool of platform threads, with blocking operations implemented via continuations rather than kernel blocking. The result is that thread-per-request servers no longer need to bound concurrency by OS thread count — they can spawn a virtual thread per request.

## 14. Exercises

1. **State machine.** Draw the process state machine and annotate each transition with the event that causes it. Identify a sequence of events that takes a process from new to terminated while visiting every state.

2. **COW accounting.** A process has a 1 GB heap of which 100 MB is modified after `fork`, and the child writes to 50 MB of the inherited pages. How much memory is actually copied? What is the `fork` latency approximately, and how does it compare to `exec`?

3. **Thread pool sizing.** A server handles requests that are 30% CPU-bound and 70% I/O-bound, with each request blocking on I/O for 10 ms and computing for 4 ms. Derive a reasonable thread-pool size for a 4-core machine and justify the calculation.

4. **Safety analysis.** Given three functions — `f1` uses only stack variables, `f2` uses a global counter incremented without a lock, `f3` uses a global buffer with a mutex — classify each as reentrant, thread-safe, or neither, and explain what breaks under concurrency for `f2`.

5. **Fork hazard.** Write a short C program that deadlocks when `fork` is called while another thread holds a mutex, and explain exactly which lock state is inherited by the child.

## 15. Further Reading

- Silberschatz, Galvin, and Gagne, *Operating System Concepts*, chapters on processes and threads.
- Stevens, *Advanced Programming in the UNIX Environment*, chapters on processes and threads — the definitive systems-programming reference.
- POSIX.1-2017 specification, Threads extension (`pthread_*`).
- The Go runtime documentation and the "Go Concurrency Patterns" talks by Rob Pike.
- JEP 444 (Virtual Threads) and the Project Loom documentation for Java's modern threading model.
