---
id: os-004
title: CPU Scheduling
domain: operating_systems
subdomain: scheduling
abstract: The algorithms and mechanisms the OS uses to allocate CPU time among processes — scheduling criteria, algorithms (FCFS, SJF, RR, priority, MLQ, MLFQ, CFS, EEVDF), preemption, and real-time scheduling.
keywords: [CPU scheduling, FCFS, SJF, round-robin, priority scheduling, CFS, EEVDF, preemptive, real-time scheduling, deadline]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Linux kernel documentation, scheduler", "POSIX real-time scheduling standard"]
evidence_class: widely_accepted_practice
related: ["os-001", "os-003", "os-005", "os-016"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/04_cpu_scheduling.md
document_type: document
last_reviewed: 2026-11-25
---

# CPU Scheduling

## 1. Introduction

CPU scheduling is the process by which the OS decides which process/thread runs on the CPU and for how long. It's fundamental to multitasking: the OS must allocate CPU time among competing processes, balancing efficiency (maximize CPU utilization), fairness (prevent starvation), and responsiveness (minimize latency). Scheduling affects every aspect of system performance — from interactive response time to batch throughput to real-time deadlines.

This treatise covers scheduling criteria, algorithms (FCFS, SJF, RR, priority, MLQ, MLFQ, CFS, EEVDF), preemption, and real-time scheduling. It builds on the processes and threads treatise and sets the stage for the context switching and synchronization treatises.

## 2. Scheduling Criteria

### 2.1 CPU utilization

The fraction of time the CPU is busy. High utilization is desirable but not sufficient — a system can have 100% utilization but poor responsiveness if processes wait too long.

### 2.2 Throughput

The number of processes completed per unit time. High throughput indicates efficient processing but doesn't measure fairness or latency.

### 2.3 Turnaround time

The time from process submission to completion. For batch systems, minimizing turnaround time is important.

### 2.4 Waiting time

The time a process spends waiting in the ready queue. Minimizing waiting time improves responsiveness.

### 2.5 Response time

The time from process submission to first response (for interactive systems). Minimizing response time is critical for interactive applications.

### 2.6 Fairness

Each process should get a fair share of CPU time. Starvation (a process never getting CPU time) must be prevented.

## 3. Scheduling Algorithms

### 3.1 First-Come, First-Served (FCFS)

FCFS schedules processes in order of arrival. Simple but can cause convoy effects (short processes wait behind long ones). Non-preemptive.

### 3.2 Shortest Job First (SJF)

SJF schedules the process with the shortest estimated CPU burst next. Optimal for minimizing average waiting time but requires knowing future CPU usage (impossible). Preemptive version is SRTF (Shortest Remaining Time First).

### 3.3 Round-Robin (RR)

RR gives each process a fixed time slice (quantum) and cycles through the ready queue. Preemptive. Good for interactive systems but can be inefficient for processes with short CPU bursts.

### 3.4 Priority Scheduling

Each process has a priority; the highest-priority ready process runs. Can cause starvation (low-priority processes never run) unless aging is used. Preemptive or non-preemptive.

### 3.5 Multilevel Queue (MLQ)

Processes are assigned to different queues based on priority or type (e.g., system, interactive, batch). Each queue has its own scheduling algorithm. Queues are scheduled in priority order.

### 3.6 Multilevel Feedback Queue (MLFQ)

Processes start in a high-priority queue and are demoted to lower-priority queues if they use their time slice. This approximates SJF without knowing future CPU usage. Used in early Unix and some modern systems.

## 4. Modern Schedulers

### 4.1 Completely Fair Scheduler (CFS)

Linux's CFS is a proportional fair scheduler: it aims to give each process a fair share of CPU time proportional to its weight (nice value). It uses a red-black tree to order processes by their "virtual runtime" — the time they've run adjusted by their weight. The process with the lowest virtual runtime runs next. CFS is preemptive and provides low-latency scheduling for interactive processes.

### 4.2 EEVDF (Earliest Eligible Virtual Deadline First)

EEVDF is a newer Linux scheduler (merged in 2024) that improves on CFS by providing better latency guarantees and fairness. It uses virtual deadlines to schedule processes, ensuring that each process gets its fair share while minimizing latency.

### 4.3 Windows Scheduler

Windows uses a priority-based scheduler with 32 priority levels (0–31). Real-time priorities (16–31) are for real-time threads; dynamic priorities (1–15) are for normal threads; idle priority (0) is for idle threads. The scheduler uses a combination of priority, quantum, and I/O completion to decide which thread runs.

### 4.4 macOS Scheduler

macOS uses a Mach-based scheduler with BSD priorities. It supports real-time threads (via `thread_policy_set`) and provides good responsiveness for interactive applications.

## 5. Preemption

### 5.1 Preemptive vs. non-preemptive

**Preemptive**: the OS can interrupt a running process to schedule another. Modern OSes are preemptive — necessary for multitasking and responsiveness.

**Non-preemptive**: a process runs until it voluntarily yields or completes. Used in some embedded systems and early OSes.

### 5.2 Preemption points

Preemption occurs at:
- **Timer interrupts**: periodic timer interrupts allow the scheduler to check for higher-priority processes.
- **System calls**: entry/exit from kernel mode allows scheduling.
- **I/O completion**: when I/O completes, the waiting process may be scheduled.

### 5.3 Preemption latency

Preemption latency is the time from when a higher-priority process becomes ready to when it starts running. It includes interrupt latency, scheduler overhead, and context switch time. Real-time systems require low preemption latency.

## 6. Real-Time Scheduling

### 6.1 Hard real-time

Hard real-time systems require guaranteed response times. Missing a deadline is a system failure. Examples: avionics, medical devices, industrial control.

### 6.2 Soft real-time

Soft real-time systems tolerate occasional deadline misses. Examples: multimedia, VoIP, gaming.

### 6.3 Real-time scheduling algorithms

**Rate-Monotonic (RM)**: fixed-priority scheduling for periodic tasks. Optimal for fixed-priority scheduling of periodic tasks.

**Earliest Deadline First (EDF)**: dynamic-priority scheduling. Optimal for scheduling periodic and aperiodic tasks but complex to implement.

**Deadline-Monotonic (DM)**: similar to RM but uses deadline instead of period.

### 6.4 Real-time OSes

RTOSes (VxWorks, QNX, FreeRTOS) provide deterministic scheduling, low latency, and priority inversion prevention. They're used in embedded systems, automotive, and industrial control.

## 7. Scheduling in Multi-Core Systems

### 7.1 Symmetric multiprocessing (SMP)

In SMP, all CPUs are equal and share memory. The scheduler assigns processes to CPUs to balance load. Load balancing is critical to avoid idle CPUs.

### 7.2 NUMA scheduling

In NUMA systems, memory access time depends on which node owns the memory. The scheduler tries to keep processes on the same node as their memory to minimize remote access. Linux's NUMA balancing migrates processes and pages to improve locality.

### 7.3 CPU affinity

CPU affinity binds a process to specific CPUs. This is used for performance (NUMA locality), isolation (dedicated cores), and real-time (guaranteed CPU time).

## 8. Conclusion

CPU scheduling is a fundamental OS function that affects every aspect of system performance. The algorithms described here — FCFS, SJF, RR, priority, MLQ, MLFQ, CFS, EEVDF — represent the evolution of scheduling from simple batch systems to sophisticated modern schedulers. Understanding scheduling is essential for performance tuning, real-time systems, and OS design.

## 9. Worked Examples: Comparing Algorithms on One Instance

Consider four processes arriving at time 0 with CPU bursts $P_1 = 8$, $P_2 = 4$, $P_3 = 9$, $P_4 = 5$ (in arbitrary arrival order; assume arrival order $P_1, P_2, P_3, P_4$). We compute turnaround time $T_i = C_i - r_i$ and waiting time $W_i = T_i - P_i$ for each algorithm.

### 9.1 FCFS

Run in arrival order: $P_1$ finishes at 8, $P_2$ at 12, $P_3$ at 21, $P_4$ at 26.

| Process | Completion | Turnaround | Waiting |
|---|---|---|---|
| $P_1$ | 8 | 8 | 0 |
| $P_2$ | 12 | 12 | 8 |
| $P_3$ | 21 | 21 | 12 |
| $P_4$ | 26 | 26 | 21 |

Average waiting time: $(0+8+12+21)/4 = 10.25$.

### 9.2 SJF (non-preemptive)

At each point, run the shortest remaining job. Order: $P_2(4), P_4(5), P_1(8), P_3(9)$.

Completion times: $P_2$=4, $P_4$=9, $P_1$=17, $P_3$=26. Waiting: $P_2$=0, $P_4$=4, $P_1$=9, $P_3$=17. Average waiting: $(0+4+9+17)/4 = 7.5$.

### 9.3 SRTF (preemptive SJF)

Same set, but preemption on arrival. All arrive at 0, so initially run $P_2(4)$, then $P_4(5)$, then $P_1(8)$, then $P_3(9)$ — identical to non-preemptive SJF here because all arrive together. To see preemption matter, add a job $P_5$ arriving at $t=2$ with burst 2: at $t=4$, $P_2$ finishes, and $P_5$ (remaining 0 after running 2–4... it arrives at 2, runs 2 units to 4) — the schedule becomes $P_2$[0–2], $P_5$[2–4], $P_4$[4–9], $P_1$[9–17], $P_3$[17–26]. Average waiting drops further, illustrating why preemptive SJF minimizes average waiting time.

### 9.4 Round-Robin, quantum $q = 2$

Processes cycle: each gets 2 time units per round. The Gantt chart is
$P_1,P_2,P_3,P_4,P_1,P_2,P_3,P_4,P_1,P_3,P_1,P_3$ (positions compressed). Completion: $P_2$ at 6, $P_4$ at 12, $P_1$ at 18, $P_3$ at 26. The key observation: RR equalizes *response* time (every process gets CPU within one round, $\le n \cdot q$) at the cost of higher average turnaround for short jobs. Choosing $q$ is the central tuning problem: $q \to \infty$ degenerates to FCFS; $q \to 0$ maximizes context-switch overhead and never lets any job finish.

The classic rule of thumb: $q$ should be large enough that most short jobs finish within one quantum but small enough that interactive jobs feel responsive — typically tens of milliseconds on modern systems.

## 10. Starvation and Aging

Priority-based schedulers can starve low-priority processes. The standard remedy is *aging*: gradually increase a waiting process's effective priority as it waits. A common formulation:

$$prio_{eff}(p) = prio_{base}(p) + \left\lfloor \frac{waited(p)}{aging\_interval} \right\rfloor$$

or, in continuous form, effective priority rises linearly with waiting time. Aging guarantees eventual service *if* priority increases without bound as waiting time grows — a low-priority process that waits long enough will eventually outrank even the highest-priority newcomers. Linux implements this through CFS's virtual-runtime mechanism rather than explicit priority boosts: a process that waits accrues no virtual runtime, so its virtual runtime falls behind and it becomes the leftmost node in the red-black tree, guaranteeing it runs next. Nice values modulate the rate at which virtual runtime accrues, providing proportional fairness without explicit aging.

Starvation can also occur in subtler ways: a process that always finds its lock contended may never acquire it even though it is runnable — a liveness failure distinct from scheduling starvation but with the same practical effect.

## 11. MLFQ in Detail: The Four Rules

The classic multilevel feedback queue (from OSTEP / Corbato's CTSS lineage) is specified by four rules:

1. If priority($A$) > priority($B$), $A$ runs before $B$.
2. If priority($A$) = priority($B$), $A$ and $B$ run in round-robin.
3. When a job enters the system, it is placed at the highest priority.
4. When a job uses up its time slice at a given priority level, its priority is demoted (moves to a lower queue); if it gives up the CPU before using its full slice (e.g., blocks on I/O), its priority is kept or promoted.

Rule 4 is the feedback mechanism: CPU-bound jobs that consume their whole slice get demoted, while I/O-bound jobs that block quickly keep their priority. Over time, interactive jobs migrate to high-priority queues and batch jobs sink to low-priority queues — approximating SJF without knowing burst times in advance.

The problems with naive MLFQ motivated refinements: jobs could starve at the bottom (solved by periodic priority boosts), and a job could game the system by yielding just before its slice expired (solved by tracking CPU usage, not just voluntary yields). Modern Linux abandoned MLFQ in favor of CFS's proportional-fair approach, which achieves similar ends with a cleaner invariant.

## 12. CFS Mathematics: Virtual Runtime

The Completely Fair Scheduler can be understood precisely. Each task $i$ has:

- a **weight** $w_i$ derived from its nice value ($w_i = 1024 \cdot 1.25^{-nice}$ in Linux's approximation — nice $-20$ gives weight $88761$, nice $+19$ gives $15$);
- a **virtual runtime** $v_i$ that tracks how much CPU the task has received, scaled by weight.

The scheduler always runs the task with the minimum $v_i$. When task $i$ runs for real time $\Delta t$, its virtual runtime advances by

$$\Delta v_i = \Delta t \cdot \frac{w_{\min}}{w_i}$$

where $w_{\min}$ is the weight of the minimum-weight (highest nice) task — this normalization keeps virtual runtimes comparable. A high-weight (low nice) task accrues virtual runtime *slowly*, so it stays near the left of the tree longer and gets more CPU; a low-weight task accrues fast and yields quickly.

The red-black tree is keyed by $v_i$, giving $O(\log n)$ pick-next and pick-prev operations. The scheduler picks the leftmost task; when a task's real runtime exceeds its *latency target* (derived from `sysctl_sched_latency` divided among runnable tasks, bounded below by `sysctl_sched_min_granularity`), it is preempted. This yields both fairness (virtual runtimes converge) and bounded latency (the minimum-virtual-runtime task runs within a computable delay).

## 13. Real-Time Scheduling Bounds: Liu and Layland

For periodic tasks with deadline equal to period, the classic result of Liu and Layland (1973) gives an exact characterization for rate-monotonic (RM) scheduling:

> **Theorem (Liu–Layland).** A set of $n$ periodic tasks with utilization $U = \sum_i C_i/T_i$ is schedulable by RM if $U \le n(2^{1/n} - 1)$. As $n \to \infty$, this bound approaches $\ln 2 \approx 0.693$.

The bound is *sufficient but not necessary*: many task sets with $U > 0.693$ are still RM-schedulable, and the exact test requires checking all critical instant phasings. For *deadline-monotonic* (priorities assigned by deadline rather than period) the same utilization bound applies when deadline equals period.

For **earliest-deadline-first (EDF)**, the result is exact and much stronger:

> **Theorem.** A set of periodic tasks is EDF-schedulable if and only if $U \le 1$.

EDF is optimal — if any scheduler can meet all deadlines, EDF can — but it requires dynamic priority assignment on every scheduling decision and provides no isolation guarantees: an overrun in one task can cause every other task to miss deadlines. This is why practical real-time systems often use RM or fixed-priority-with-arithmetic for hard real-time tasks, and EDF for soft real-time or server-based designs.

## 14. Multi-Core Scheduling Realities

On SMP systems the scheduler's job expands: it must decide not just *when* a task runs but *where*. Key complications:

- **Load balancing**: the kernel periodically checks for imbalance and migrates tasks. Linux's load balancer runs on a timer tick and on load events; excessive migration destroys cache locality, so migration is deliberately conservative.
- **Cache affinity**: a task rescheduled on the same CPU finds its cache lines warm. This is why schedulers prefer the previous CPU when load permits.
- **NUMA**: on NUMA machines, memory access latency depends on which node owns the page. The scheduler (Linux's NUMA balancing) periodically samples page faults and migrates tasks toward the nodes holding their memory — or migrates pages toward the task, whichever is cheaper.
- **Real-time partitioning**: hard real-time multi-core systems often statically partition CPUs (e.g., ARINC-653 partitions) so that timing analysis remains tractable; general-purpose scheduling would invalidate worst-case response-time bounds.

## 15. Scheduler Tunables and Observability

Modern schedulers expose a great deal of control, and reading the right counters is the difference between guessing and knowing:

- **Linux**: `/proc/<pid>/sched` exposes se.sum_exec_runtime, vruntime, nr_switches, and wait statistics; `/proc/<pid>/schedstat` gives a compact `(time on CPU, wait time, timeslices)` triple; `sched_debug` and tracepoints (`sched_switch`) give per-switch detail. `chrt`, `nice`, `ionice`, and cgroups (`cpu.weight`, `cpu.max`) control placement and share.
- **Real-time**: `SCHED_FIFO`, `SCHED_RR`, and `SCHED_DEADLINE` (Linux's EDF-based class) are set via `sched_setscheduler`; `SCHED_DEADLINE` accepts an explicit `(runtime, period, deadline)` triple per thread — the most direct expression of the Liu–Layland model in a production kernel.
- **Windows**: thread priorities 0–31, `SetThreadPriority`, processor groups for >64 logical processors, and the `HKLM\...\PriorityControl` knobs for dynamic boost behavior.

A practical diagnostic: if an interactive process feels laggy while a batch job runs, check whether the batch job's scheduling class is starving it — on Linux, a `SCHED_IDLE` or low `cpu.weight` cgroup would prevent this; on a default system, CFS's fairness should already protect the interactive task, so lag usually indicates lock contention, IRQ affinity, or frequency scaling rather than scheduling policy.

### 15.2 Energy and Thermal Dimensions

Scheduling also affects power: running fewer cores at higher utilization can be more energy-efficient than spreading work thinly, because leakage and idle-power costs dominate at low utilization on modern silicon. Linux exposes this through the `sched_energy` model and EAS (Energy Aware Scheduling), which biases task placement toward energy-efficient cores (e.g., ARM big.LITTLE). The general lesson: the scheduler optimizes a multi-objective function — latency, throughput, fairness, and now energy — and the "right" trade-off depends on the deployment context (battery vs. datacenter).

### 15.1 A Diagnostic Example

Suppose a web server shows high latency under load while `top` reports low CPU utilization. Scheduling analysis suggests checking whether worker threads are *blocked* rather than *runnable*: if request handlers spend most time waiting on I/O (database queries, upstream calls), adding CPUs or changing scheduler policy will not help — the bottleneck is concurrency, not scheduling. The fix is more in-flight requests per worker (async I/O, more threads) rather than more CPU share. Conversely, if CPU utilization is pinned at 100% and latency is high, the scheduler is working correctly but the workload is oversubscribed; the remedy is reducing per-request cost, adding cores, or deprioritizing batch work. Distinguishing "scheduler problem" from "capacity problem" is the first skill of performance tuning.

## 16. Exercises

1. **Computation.** For the process set in §9, compute average waiting time under SJF, SRTF, and RR($q=2$). Verify which minimizes average waiting time and explain why SJF is optimal for that criterion.

2. **Design.** Propose an aging scheme that guarantees a low-priority process runs at least once every $k$ seconds under a priority scheduler. State the invariant your scheme maintains and prove eventual service.

3. **MLFQ trace.** Simulate the four-rule MLFQ on three CPU-bound jobs and two I/O-bound jobs over 30 seconds with 3 queues and quantum 5,10,20. Show each job's queue trajectory.

4. **CFS math.** Two tasks, nice values 0 and 10, run continuously on one CPU. Compute their steady-state CPU shares and their virtual-runtime advance rates.

5. **Real-time analysis.** Three periodic tasks: $(C,T) = (1,4), (2,6), (1,10)$. Compute utilization, check the Liu–Layland bound for RM, and determine whether EDF can schedule the set.

## 17. Further Reading

- Silberschatz, Galvin, and Gagne, *Operating System Concepts*, scheduling chapters.
- OSTEP (Arpaci-Dusseau & Arpaci-Dusseau), chapters 7–9 — exceptionally clear treatment of scheduling algorithms.
- Liu and Layland, "Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment" (1973).
- Linux kernel documentation: `Documentation/scheduler/` — authoritative description of CFS and EEVDF.
- `sched(7)`, `sched_setscheduler(2)` man pages for the POSIX scheduling interface.
