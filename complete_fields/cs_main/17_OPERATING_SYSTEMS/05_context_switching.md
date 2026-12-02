---
id: os-005
title: Context Switching
domain: operating_systems
subdomain: context_switching
abstract: The mechanism by which the OS saves and restores process/thread state — register save/restore, stack switching, address space switching, TLB management, and the performance costs and optimizations of context switching.
keywords: [context switch, register save, stack switch, address space switch, TLB flush, preemption, scheduler, performance]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation, context switch", "Intel SDM Vol. 3A"]
evidence_class: widely_accepted_practice
related: ["os-003", "os-004", "os-006", "memstor-005"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/05_context_switching.md
document_type: document
last_reviewed: 2026-11-25
---

# Context Switching

## 1. Introduction

Context switching is the mechanism by which an operating system switches the CPU from one process/thread to another. It saves the state of the current execution context (registers, program counter, stack pointer) and restores the state of the next context. Context switching is fundamental to multitasking: it allows the OS to run multiple processes concurrently on a single CPU, giving the illusion of parallel execution.

This treatise covers the context switching mechanism in detail: what state is saved and restored, the steps involved, the performance costs, and the optimizations that reduce context switch overhead. It builds on the processes and threads treatise and complements the CPU scheduling treatise.

## 2. What is Context Switching?

### 2.1 Definition

Context switching is the process of saving the state of the current process/thread and loading the state of the next process/thread. The "context" is the minimal state needed to resume execution: registers, program counter, stack pointer, and any processor-specific state (e.g., floating-point registers, segment registers).

### 2.2 Why context switch?

Context switching enables:
- **Multitasking**: multiple processes share a single CPU.
- **Preemption**: interrupt a running process to run a higher-priority one.
- **I/O waiting**: switch to another process while one waits for I/O.
- **Time slicing**: give each process a fair share of CPU time.

## 3. What State is Saved?

### 3.1 CPU registers

The CPU has several register categories:

- **General-purpose registers**: RAX, RBX, RCX, RDX, RSI, RDI, RBP, RSP (x86-64). Used for computation and addressing.
- **Program counter (RIP)**: points to the next instruction to execute.
- **Stack pointer (RSP)**: points to the top of the stack.
- **Flags register (RFLAGS)**: contains condition codes (zero, carry, sign, overflow) and control flags (interrupt enable, direction).
- **Segment registers**: CS (code), DS (data), SS (stack), ES, FS, GS (additional segments). On x86-64, most are unused in 64-bit mode.
- **Floating-point/SSE/AVX registers**: XMM, YMM, ZMM registers for SIMD operations. These are saved/restored lazily (only if used) to reduce overhead.
- **Control registers**: CR0, CR2, CR3, CR4, etc. These are mostly not saved/restored during context switch (CR3 is updated for address space switch).

### 3.2 Kernel state

The kernel maintains per-process state:

- **Process control block (PCB)**: contains process metadata (PID, state, priority, memory maps, open files, etc.).
- **Kernel stack**: each process has a kernel stack for kernel-mode execution. The kernel stack pointer is saved/restored.
- **Signal handlers**: pending signals and signal handlers.
- **Scheduling parameters**: priority, nice value, real-time parameters.

### 3.3 Address space state

For process context switches (not thread context switches), the address space must be switched:

- **Page table base register**: CR3 on x86, TTBR0/TTBR1 on ARM. Points to the process's page table.
- **TLB entries**: TLB entries for the old process must be invalidated (or tagged with ASID/PCID).
- **Segment registers**: on x86, segment registers may need to be updated.

## 4. Context Switch Steps

### 4.1 Process context switch

A process context switch involves:

1. **Save current state**: save all registers, program counter, stack pointer, flags, and floating-point registers to the process's kernel stack or PCB.
2. **Switch kernel stack**: change the kernel stack pointer to the next process's kernel stack.
3. **Switch address space**: update CR3 (page table base) to the next process's page table. Invalidate TLB entries for the old process (unless using PCID/ASID).
4. **Restore next state**: restore all registers, program counter, stack pointer, flags, and floating-point registers from the next process's saved state.
5. **Return to user mode**: restore the user-mode stack pointer and return to user mode.

### 4.2 Thread context switch

A thread context switch is simpler:

1. **Save current state**: save all registers, program counter, stack pointer, flags, and floating-point registers to the thread's kernel stack or TCB (thread control block).
2. **Switch kernel stack**: change the kernel stack pointer to the next thread's kernel stack.
3. **Restore next state**: restore all registers, program counter, stack pointer, flags, and floating-point registers from the next thread's saved state.
4. **Return to user mode**: restore the user-mode stack pointer and return to user mode.

Thread context switches don't switch address space (threads share the same address space), so no TLB flush is needed.

## 5. Performance Costs

### 5.1 Register save/restore

Saving and restoring ~20–30 registers takes ~50–100 cycles. This is the smallest component of context switch overhead.

### 5.2 Stack switch

Switching kernel stacks is fast (~10 cycles) but may cause cache misses if the new stack is cold.

### 5.3 Address space switch

Switching address space (process context switch) is expensive:
- Update CR3 (page table base).
- Invalidate TLB entries (unless using PCID/ASID).
- TLB flush takes ~1000–5000 cycles on modern systems.

### 5.4 Cache pollution

Context switching can pollute caches: the new process's data may evict the old process's data, causing cache misses when the old process resumes. This is called "cache thrashing."

### 5.5 Total cost

Typical context switch costs:
- **Thread context switch**: ~0.5–2 µs (500–2000 cycles).
- **Process context switch**: ~1–10 µs (1000–10000 cycles), dominated by TLB flush.

## 6. Optimizations

### 6.1 Lazy FPU save/restore

Floating-point/SSE/AVX registers are large (512 bytes for AVX-512) and slow to save/restore. Modern CPUs use lazy FPU context switching: FPU registers are only saved/restored if the process actually uses them. This reduces context switch overhead for processes that don't use floating-point.

### 6.2 PCID/ASID

Process-Context Identifiers (PCID) on x86 and Address Space Identifiers (ASID) on ARM tag TLB entries with a process ID. This allows switching between processes without flushing the TLB — the TLB entries for different processes coexist. This dramatically reduces context switch cost.

### 6.3 Kernel stack optimization

Using per-CPU kernel stacks or a shared kernel stack reduces stack switching overhead. Some OSes use a single kernel stack for all processes (with careful synchronization).

### 6.4 Scheduler optimizations

Reducing context switches by:
- **Larger time slices**: fewer switches but worse responsiveness.
- **Better scheduling**: reduce unnecessary switches (e.g., avoid switching to a process that will immediately block).
- **CPU affinity**: keep processes on the same CPU to preserve cache locality.

## 7. Context Switching in Different Systems

### 7.1 Linux

Linux uses a `switch_to` macro for context switching. It saves/restores callee-saved registers, switches kernel stacks, and updates the page table base. Linux supports PCID for faster process switches.

### 7.2 Windows

Windows uses `KiSwapContext` for context switching. It saves/restores registers, switches kernel stacks, and updates the address space. Windows supports PCID.

### 7.3 macOS

macOS uses Mach's `machine_switch_context` for context switching. It saves/restores registers and switches kernel stacks. macOS supports PCID.

## 8. Conclusion

Context switching is a fundamental OS mechanism that enables multitasking and preemption. Understanding what state is saved, the steps involved, and the performance costs is essential for OS design and performance tuning. The optimizations described here — lazy FPU switching, PCID/ASID, and scheduler improvements — reduce context switch overhead and improve system responsiveness. The treatises that follow examine scheduling, synchronization, and other aspects of process/thread management in detail.

## 9. The Anatomy of a Switch: From Interrupt to Resume

A context switch is almost never initiated directly; it is triggered by an event. The full path from "the timer fires" to "the next process runs" has several distinct phases, each with its own cost:

1. **Interrupt delivery**: the timer interrupt (or IPI, or device interrupt) arrives at the CPU. The CPU finishes the current instruction, saves minimal state (RFLAGS, CS, RIP) onto the current kernel stack or the interrupt stack, and vectors through the interrupt descriptor table (IDT on x86) to the kernel's interrupt handler.

2. **Interrupt handler**: the handler acknowledges the device, records the event (e.g., updates scheduler statistics), and — crucially — decides whether a reschedule is warranted. In Linux this is `scheduler_tick`, which updates the current task's runtime statistics and, if its timeslice is exhausted or a higher-priority task is now runnable, sets the `TIF_NEED_RESCHED` flag.

3. **Exit-to-scheduler check**: before returning to user mode, the kernel checks the thread-info flags. If `TIF_NEED_RESCHED` is set, it calls `schedule()` instead of returning directly.

4. **`schedule()`**: the scheduler selects the next task (CFS picks the leftmost red-black-tree node; other schedulers scan run queues), updates scheduling statistics, and invokes the architecture-specific `context_switch`.

5. **`context_switch`**: saves callee-saved registers of the outgoing task, switches kernel stacks, optionally updates the page-table base (process switch) or not (thread switch), and restores the incoming task's registers.

6. **Return path**: `schedule()` returns into the incoming task's kernel context, which unwinds to the point where *it* last entered the kernel (or, for a newly created task, to its first entry), eventually executing `iret`/`sysret` back to user mode.

Steps 1–3 are interrupt overhead that exists regardless of whether a switch occurs; step 4 is scheduler overhead; step 5 is the pure context-switch cost. When people quote "context switch costs X microseconds," they usually mean steps 4–5 measured via `getrusage`/perf, not the full interrupt path.

## 10. Voluntary vs. Involuntary Switches

`/proc/<pid>/status` exposes `voluntary_ctxt_switches` and `nonvoluntary_ctxt_switches`, and the distinction matters for diagnosis:

- **Voluntary switches** occur when a process blocks or yields: `read` on an empty pipe, `nanosleep`, `sched_yield`, `wait`. These are *chosen* — the process gave up the CPU because it had nothing to do.
- **Involuntary switches** occur when the scheduler preempts: timeslice expiry, a higher-priority wakeup. These are *imposed* — the process was runnable but lost the CPU.

A process with high voluntary switches and low CPU usage is I/O-bound and healthy. A process with high involuntary switches is being starved of CPU — either by oversubscription or by a misbehaving neighbor. `top`'s `%CPU` is a coarse view; the ctxt-switch counters reveal *why* a process isn't getting CPU time.

## 11. What Exactly Gets Saved: A Register Inventory

The set of state saved depends on the architecture and on what the OS chooses to preserve. For x86-64 Linux, the `switch_to` path saves the callee-saved registers that the C calling convention requires — RBX, RBP, R12–R15 — plus the stack pointer (via the kernel stack switch) and, for a process switch, updates CR3. Notably, it does **not** save:

- **Caller-saved registers** (RAX, RCX, RDX, RSI, RDI, R8–R11): these are assumed dead across the `schedule()` call because the compiler treats `schedule()` as a normal function call that clobbers caller-saved registers. The values are preserved because the compiler spilled them to the stack before calling `schedule`.
- **Floating-point/SSE/AVX state**: saved lazily via the FPU's own lazy-switch mechanism (see §6.1 of the original treatise). On modern kernels using XSAVE, the FPU state is only written to memory when a task that used the FPU is switched out *and* another task that will use the FPU is switched in.
- **Segment registers and debug registers**: mostly static in 64-bit mode; debug registers are saved only when ptrace is in use.

The kernel stack switch is the subtle part: each task has its own kernel stack, and the stack pointer is switched as part of the context switch. The kernel stack holds the task's kernel-mode frames — its syscall entry frame, interrupt frames, and any in-progress kernel work. Switching stacks means the incoming task resumes with *its own* kernel stack intact, exactly as it left it.

## 12. The Cost Model in Detail

Breaking down where cycles go during a typical thread context switch:

| Component | Approximate cost | Notes |
|---|---|---|
| Save/restore GPRs | ~50–100 cycles | ~15 registers, spill/fill |
| Kernel stack switch | ~10–50 cycles | Pointer swap + cache effects |
| TLB/PCID update | ~0 cycles (PCID) to ~1000+ cycles (flush) | Process switches only |
| Scheduler logic | ~500–2000 cycles | Run-queue operations, stats |
| Cache pollution | Indirect | Working set of outgoing task evicted |

The cache-pollution term is the least obvious but often the largest: if task A's working set is 1 MB and task B's is 1 MB on a 256 KB L2, every switch evicts A's lines, so when A resumes it pays capacity misses on data it "should" have had cached. This is why CPU affinity and reducing switch frequency matter more than shaving a few cycles off the register save.

## 13. Pseudocode: A Minimal Context Switch

For concreteness, here is a simplified x86-64-flavored sketch of a thread context switch (real kernels do more — FPU handling, instrumentation, scheduler hooks — but this captures the essential structure):

```asm
; outgoing task's state is on its kernel stack
; next_task points to incoming task's TCB

context_switch:
    ; save callee-saved registers of outgoing task
    push rbx
    push rbp
    push r12
    push r13
    push r14
    push r15

    ; save outgoing kernel stack pointer into its TCB
    mov  rax, rsp
    mov  [current_task + KSP], rax

    ; switch to incoming task
    mov  rax, next_task
    mov  current_task, rax

    ; switch to incoming kernel stack
    mov  rsp, [rax + KSP]

    ; restore incoming callee-saved registers
    pop  r15
    pop  r14
    pop  r13
    pop  r12
    pop  rbp
    pop  rbx

    ; return into incoming task's kernel context
    ret
```

For a *process* switch, the same code adds `mov cr3, [rax + PGD]` (or the ARM equivalent `msr ttbr0_el1`) before restoring registers, and — absent PCID/ASID — an INVLPG/TLB shootdown. With PCID, CR3 is loaded with the incoming PCID in its low 12 bits, and the TLB retains entries tagged with the outgoing PCID, so no flush is needed.

## 14. Reducing Switch Frequency

The cheapest context switch is the one that never happens. Techniques:

- **Longer timeslices** reduce switch rate but worsen latency for other tasks; CFS avoids fixed quanta entirely by deriving preemption points from virtual-runtime fairness.
- **Busy-waiting / spinning** for very short waits (e.g., a mutex held for a few microseconds) avoids a switch entirely — at the cost of burning CPU.
- **Batching wakeups**: if many tasks become runnable on the same event (e.g., a network interrupt completing 100 I/O requests), waking them all at once causes a thundering-herd of scheduling activity. Linux mitigates this with "wakeup coalescing" and per-CPU run queues.
- **Avoiding migration**: switching a task to a different CPU costs more than switching on the same CPU (cold caches, TLB shootdowns on the old CPU). Scheduler affinity hints help.

## 15. Measuring Context Switches

Several standard tools expose switch behavior:

- **`/proc/<pid>/status`**: `voluntary_ctxt_switches` and `nonvoluntary_ctxt_switches` counters, readable at any time.
- **`getrusage(RUSAGE_SELF)`**: `ru_nvcsw` and `ru_nivcsw` fields — the same counters in C.
- **`perf stat`**: `context-switches` and `cpu-migrations` hardware/PMU-independent counters.
- **`pidstat -w`** (sysstat): per-process voluntary/nonvoluntary switch rates over an interval.
- **`strace -c`**: counts of syscalls (a proxy for voluntary switch opportunities, since blocking syscalls cause switches).

To measure the *cost* of a switch itself rather than the count, microbenchmark it: run two threads that ping-pong a mutex with a fixed spin delay, and compare wall time against the same loop with the delay replaced by `sched_yield()`. The difference approximates switch overhead. For process switches, the classic benchmark forks a child that immediately execs a trivial program and measures fork+exec latency — dominated by address-space setup and TLB effects rather than the register save.

### 15.1 Context Switches in Virtualized Environments

Under virtualization, a "context switch" can mean three different things: a guest thread switch inside the VM (same as native), a VM exit/entry pair when the guest touches something the hypervisor must handle (a *VM exit*, costing hundreds to thousands of cycles), and a physical context switch on the host between vCPUs of different VMs. Performance engineering for virtualized workloads therefore cares about VM-exit frequency — which is why paravirtualized drivers (virtio) and hardware-assisted virtualization (VT-x, AMD-V) exist: they minimize exits by letting the guest handle I/O and timer operations without trapping to the hypervisor. When benchmarking context-switch cost in a VM, always check whether measured switches include hypervisor exits — the difference can be an order of magnitude.

### 15.2 Context Switches and Hyperthreading

On simultaneous multithreading (SMT/Hyper-Threading) cores, two logical processors share execution resources. A context switch on one hyperthread can evict the other's pipeline state and cache footprint, so switch-heavy workloads can degrade SMT siblings disproportionately. This is one reason schedulers expose SMT-aware topology (`/sys/devices/system/cpu/cpu*/topology/thread_siblings_list`) and why high-performance workloads sometimes pin threads to physical cores only. The general principle: context-switch cost is not a fixed constant — it depends on what else is sharing the core's resources.

## 16. Exercises

1. **Trace.** Walk through the interrupt-to-resume path for a timer tick that causes a process switch. Identify which steps occur even when no switch happens.

2. **Quantify.** A system does 100,000 context switches per second, each costing 2 µs of pure switch overhead plus 5 µs of cache-miss penalty. What fraction of CPU is lost? How much would halving the switch rate save?

3. **Diagnose.** A latency-sensitive process shows 90% nonvoluntary context switches and 30% CPU usage. What does this pattern suggest, and what would you check next?

4. **Design.** Compare switching cost for: (a) two threads in the same process, (b) two processes, (c) two threads on different NUMA nodes. Rank them and justify.

5. **Implementation.** Extend the pseudocode in §13 to handle a process switch with PCID. What changes, and what invariants must hold for the TLB to remain correct?

## 17. Further Reading

- Silberschatz, Galvin, and Gagne, *Operating System Concepts*, context-switching sections.
- Linux kernel source: `kernel/sched/core.c` (`context_switch`, `__schedule`) and `arch/x86/kernel/process_64.c` — the authoritative implementation.
- Intel SDM Volume 3, chapters on task management and PCID.
- ARM ARM, chapters on translation-table management and ASID/TLBI.
- OSTEP chapter on scheduling for the conceptual framing.
