---
id: "13-06"
title: "Superscalar and Out-of-Order Execution: Modern High-Performance Microarchitecture"
domain: "Computer Architecture"
subdomain: "Microarchitecture"
abstract: "A detailed treatment of superscalar execution (multiple instructions per cycle) and out-of-order execution (instructions execute when ready, not in program order). Covers issue width, register renaming, reservation stations, reorder buffers, memory disambiguation, store buffers, and the complexity/power costs of OOO execution. Distinguishes architectural state from physical state."
keywords: ["superscalar", "out-of-order", "OOO", "register renaming", "reorder buffer", "reservation station", "issue width", "ILP"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.7"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Smith & Pleszkun, 'Implementation of Precise Interrupts in Pipelined Processors'"
  - "Intel/AMD microarchitecture documentation"
evidence_class: "widely_accepted_practice"
related: ["13-05", "13-07", "13-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/06_superscalar_and_out_of_order.md
document_type: document
last_reviewed: 2026-12-01
---

# Superscalar and Out-of-Order Execution

## 1. From Scalar to Superscalar

A **scalar** processor executes at most one instruction per cycle. A
**superscalar** processor can execute multiple instructions per cycle —
typically 2–6 instructions issued in parallel. Superscalar execution requires:

- **Multiple execution units**: separate ALUs, FPUs, load/store units,
  branch units, etc.
- **Multiple issue ports**: the ability to dispatch multiple instructions to
  different units in the same cycle.
- **Register renaming**: to eliminate false dependencies (WAR, WAW hazards)
  that would otherwise serialize execution.
- **Instruction window**: a buffer of instructions available for issue.

The **issue width** (number of instructions issued per cycle) is a key
microarchitectural parameter. Modern high-performance cores are typically
4–6 wide; server cores may be wider.

## 2. In-Order vs. Out-of-Order

**In-order** processors issue instructions in program order — instruction N+1
cannot issue until instruction N has issued. Even if instruction N is stalled
(waiting for operands or a functional unit), N+1 cannot proceed.

**Out-of-order (OOO)** processors can issue instructions when their operands
are ready, regardless of program order. This exploits **instruction-level
parallelism (ILP)**: independent instructions can execute while earlier
instructions are stalled.

Example:

```asm
load r1, [addr1]    # long-latency load
add  r2, r3, r4     # independent, can execute while load pending
add  r5, r6, r7     # independent
add  r8, r1, r2     # depends on load result
```

In-order: instructions execute 1,2,3,4 in order — instruction 4 stalls until
load completes. OOO: instructions 2,3 execute while 1 is pending; 4 waits
for 1's result.

## 3. Register Renaming

Register renaming eliminates **false dependencies** (anti-dependencies and
output dependencies) that are artifacts of the ISA's limited register set:

- **WAR (Write After Read)**: instruction writes a register that a previous
  instruction reads. False dependency — the write doesn't affect the read.
- **WAW (Write After Write)**: two instructions write the same register.
  False dependency — only the last write matters.

**True dependencies** (RAW — Read After Write) are real data dependencies that
must be respected.

Renaming works by maintaining a **physical register file** (much larger than
the architectural register file) and a **rename table** that maps
architectural register numbers to physical register numbers. When an
instruction writes a register, it allocates a new physical register; readers
of that architectural register get the new physical register.

Example: architectural register `r1` might map to physical register `p47`
for one instruction's write and `p52` for the next, eliminating false
dependencies.

## 4. Out-of-Order Execution Machinery

OOO execution requires several key structures:

### Reservation Stations (RS)

Buffers that hold instructions waiting for operands. Each RS entry tracks:
- The instruction and its destination.
- Which operands are ready.
- Which functional unit it needs.

When operands become ready, the instruction can issue to the appropriate
functional unit, regardless of program order.

### Reorder Buffer (ROB)

A FIFO queue that tracks all in-flight instructions in program order. The ROB:
- Ensures instructions **commit** (update architectural state) in program
  order, preserving the illusion of sequential execution.
- Enables precise exceptions: if an exception occurs, all instructions
  before the faulting one have committed; all after are discarded.
- Tracks which instructions have completed execution.

### Load/Store Queue (LSQ)

Manages memory operations:
- **Load queue**: holds pending loads, checks for dependencies with earlier
  stores.
- **Store queue**: holds pending stores until they can commit.
- **Memory disambiguation**: predicts whether loads alias earlier stores.
  Mispredictions require pipeline flush/replay.

### Register File

Physical register file with many more registers than architectural (e.g.,
168–200+ physical registers vs. 16–32 architectural on x86/Arm). Enables
renaming and eliminates false dependencies.

## 5. The OOO Execution Flow

1. **Fetch**: instructions fetched sequentially (with branch prediction).
2. **Rename**: architectural registers mapped to physical registers;
   instructions allocated physical registers.
3. **Dispatch**: instructions placed in reservation stations and ROB.
4. **Issue**: instructions issue to functional units when operands ready
   (out of order).
5. **Execute**: functional units perform operations.
6. **Writeback**: results written to physical register file.
7. **Commit**: instructions retire in program order, updating architectural
   state. ROB head commits when all older instructions complete.

The ROB ensures that architecturally visible state changes happen in program
order, preserving the sequential execution illusion for exceptions, interrupts,
and self-modifying code detection.

## 6. Superscalar Issue

Superscalar processors issue multiple instructions per cycle:

- **Static scheduling**: compiler determines instruction order and parallelism
  (VLIW — very long instruction word).
- **Dynamic scheduling**: hardware determines issue order at runtime (OOO).
- **Mixed**: compiler hints + hardware scheduling.

Modern high-performance cores use dynamic OOO scheduling with superscalar
issue. The combination of OOO and superscalar exploits ILP far better than
either alone.

## 7. Memory-Level Parallelism (MLP)

OOO execution also exploits **memory-level parallelism**: multiple outstanding
memory operations (loads/stores) that can proceed concurrently. The LSQ
enables multiple loads to be in flight simultaneously, hiding memory latency.
Modern cores support 10–20+ outstanding cache misses.

## 8. Complexity and Power Costs

OOO execution is complex and power-hungry:

- **Area**: reservation stations, ROB, LSQ, register renaming logic consume
  significant die area.
- **Power**: renaming, scheduling, and commit logic are power-intensive;
  the ROB must track all in-flight instructions.
- **Design complexity**: OOO correctness is hard — bugs in renaming,
  memory disambiguation, or exception handling can cause subtle failures.
- **Verification**: formal verification of OOO processors is extremely
  challenging due to the enormous state space.

This has led to a trend toward **simpler in-order cores** for power-
constrained applications (mobile, embedded) where OOO's power cost isn't
justified, and toward **wide OOO cores** for servers where performance justifies
the cost.

## 9. Speculative Execution Security

OOO execution is inherently speculative (executes instructions before knowing
if they're needed, e.g., before branch resolution). This has security
implications:

- **Spectre/Meltdown** (2018): speculative execution leaks information through
  side channels (cache timing) even when the speculative path is later
  squashed. Mitigations include retpolines, speculation barriers, and
  microcode updates.
- **Speculative side channels**: any speculation that affects observable
  state (timing, power, cache) can leak secrets.
- **Speculation control**: newer ISAs (Armv8.5-A, RISC-V) add architectural
  speculation barriers and controls.

## 11. Worked Example: Out-of-Order Execution of a Dependency Chain

Consider this instruction stream on a 4-wide OOO core (illustrative):

```
I1:  lw   r1, 0(r10)     ; load A
I2:  lw   r2, 4(r10)     ; load B  (independent of I1)
I3:  add  r3, r1, r2     ; needs both loads
I4:  mul  r4, r3, r5     ; needs I3
I5:  lw   r6, 8(r10)     ; independent load — KEY
I6:  add  r7, r6, r8     ; independent of the I1-I4 chain
I7:  sw   r4, 12(r10)    ; needs I4
```

**In-order view:** I1 (4 cyc load latency) → I3 waits → I4 waits → I5
can't start until I4 issues. The independent loads I2, I5 and the I6
chain sit idle — the "dependency chain" serializes everything.

**OOO view:** the front end renames all 7 instructions into physical
registers and enqueues them in the **reservation stations** (Intel:
scheduler; AMD: dispatch queues). The loads issue to the LSU as soon as
their addresses are ready — I1, I2, I5 issue *back-to-back* because
they're independent (memory-level parallelism, typically 10–16
concurrent misses on modern cores). I6 issues when r6 arrives. Only
I3, I4, I7 wait on their true dependencies. The reorder buffer (ROB)
commits in program order, preserving the illusion of sequential
execution.

```
Time:   1    2    3    4    5    6    7    8
I1 lw              [====miss====]
I2 lw        [====]
I3 add                    [==]      (after I1,I2)
I4 mul                          [==]
I5 lw   [========]               <- issued despite being "after" I4 in program order
I6 add              [==]
I7 sw                        [==]
ROB commits in order: I1..I7 retire top-down once complete
```

The win: independent work (I5, I6) filled what would have been bubbles.
This is the entire point of OOO — *exploit instruction-level parallelism
beyond what the program order exposes*.

## 12. The Rename Stage and Register Renaming

Why rename? To eliminate **WAR** (write-after-read) and **WAW**
(write-after-write) false dependencies and to enable speculation:

- Architectural `r1` written by I1, then overwritten by I10 while I3
  still needs the *old* r1 → rename gives each write a fresh physical
  register; the ROB tracks which physical register each architectural
  name currently maps to (the **register alias table**, RAT).
- On mispredict/exception, the RAT is restored from a checkpoint —
  free rollback of all speculative state.

**Physical register file size** is a real design parameter: ~180 regs
(early Core) to ~350–500 (Zen 4/5 class — real families). Too few →
stalls when free regs run out; too many → bigger, slower RF and more
rename bandwidth needed.

## 13. Speculation and the Reorder Buffer

OOO cores speculate on branches: instructions past a predicted-taken
branch are fetched, decoded, renamed, and may even execute — all
marked with the branch's sequence number. On mispredict, everything
after the branch is squashed: reservation stations flushed, ROB tail
truncated, RAT rolled back. Cost ≈ flush penalty (13-05 §11) plus wasted
energy.

Speculation also covers **memory disambiguation**: a store followed by
a load to a possibly-aliasing address. The core predicts "no alias"
(memory disambiguation predictor), lets the load execute speculatively,
and replays it if the store turns out to alias — a second speculation
layer beyond branches.

**Security consequence (foreshadowing 13-09/15-07):** speculative
execution created the Spectre/Meltdown class — secret data can leak via
cache side channels even though architecturally nothing was committed.
The hardware must now reason about "what may speculatively execute"
as a security boundary.

## 14. Complexity Budget: What OOO Costs

A modern OOO core spends transistors on: multi-level decode (13-04),
rename (RAT + RAT checkpoint), ~100+ entry ROB, ~60–100 uop scheduler,
multiple ALUs/FPU/AGU/LSU pipes, load/store queues, branch predictors,
and memory-disambiguation + store-to-load-forwarding predictors. Rule of
thumb (illustrative): the OOO machinery is ~40–60% of core area and a
large share of power — which is why in-order cores (ARM Cortex-A5/A55
class, older MIPS) persist for efficiency, and why big.LITTLE pairs an
OOO big core with in-order LITTLE cores (13-13, 15-01).

## 15. Exercises

1. In the example above, suppose I1 misses to DRAM (200 cycles) while
   I5 hits L1 (4 cycles). With 12-entry load buffers and in-order
   commit, does I5's result wait for I1? Explain the difference between
   *execution* order and *commit* order.
2. A program has a loop `for i: a[i] = b[i] * c[i]`. Identify which
   dependencies are true (RAW through memory), which are false (WAR/WAW
   on registers), and which speculation the core must perform.
3. Estimate the energy cost of a mispredicted branch on a 500 mW core:
   ~15 flushed uops × ~50 pJ/uop issue+execute. Compare to the energy
   of one DRAM access (~10 nJ). Which dominates system energy?
4. Why can't a purely in-order core achieve the same ILP as the OOO
   core in exercise 1 without stalling? What microarchitectural feature
   (other than OOO) could recover some of it — e.g., software pipelining?

## 21. The Reorder Buffer and Precise Exceptions

The ROB is the heart of OOO execution — it tracks all in-flight
instructions in program order:

```
ROB entry: [seq_num, dest_reg, value, flags, mem_addr, uop_type, ...]
```

**Commit:** instructions retire (write results to architectural state)
in program order — oldest first. This ensures:

- **Precise exceptions:** if instruction N faults, all instructions
  after N are discarded — architectural state is as if N never executed.
- **Precise interrupts:** external interrupts are taken at instruction
  boundaries — no partial state.
- **Memory ordering:** stores commit in order — memory sees a sequential
  stream.

**ROB size:** ~100–500 entries on modern cores. Larger ROB → more
ILP but more complexity and power. ROB-full stalls occur when the
commit rate can't keep up with issue rate — common on memory-bound
workloads.

## 22. Store Buffers and Memory Disambiguation

Stores are speculative until commit — they sit in the **store buffer**
(or store queue) waiting for:

- **Address resolution:** the store's address must be computed.
- **Data availability:** the store's data must be ready.
- **Ordering:** older instructions must commit first.
- **Alias check:** a younger load to the same address must see the
  store's data (store-to-load forwarding).

**Memory disambiguation predictor:** predicts whether a load aliases an
older store. If predicted "no alias," the load executes speculatively;
if wrong, the load replays after the store commits.

**Store-to-load forwarding:** when a load hits a pending store's
address, the store's data is forwarded directly to the load — avoids
waiting for the store to commit. Critical for pointer-chasing code.

## 23. Exercises (continued)

21. A ROB has 200 entries. Instructions issue at 4/cycle, commit at
    4/cycle, but a long-latency load blocks commit for 50 cycles.
    How many ROB entries are wasted?
22. Store buffer: a store to address X is pending, then a load from X
    arrives. What happens? How does memory disambiguation help?
23. Precise exceptions: why can't a store retire before an older load
    that might fault? What would happen if it did?
24. Compare ROB-based OOO vs. simpler scoreboard (in-order issue,
    OOO completion): which is faster? Which is simpler?

## 24. Physical Register File and Renaming

The architectural register file (16 x86 GPRs, 31 ARM GPRs) is too small
for OOO execution — the physical register file (PRF) has hundreds:

- **x86-64:** ~180–350 physical registers (Core→Zen 4/5 class).
- **ARM:** ~100–200 physical registers.
- **RISC-V:** ~64–128 physical registers.

**Renaming:** each architectural register write allocates a fresh
physical register. The RAT (register alias table) maps architectural
names → physical registers. On instruction issue, source operands are
read from the PRF via the RAT.

**Free list:** tracks unallocated physical registers. When an
instruction commits, its old physical register returns to the free
list — reused by future renames.

**PRF size trade-off:**
- Larger PRF → more ILP, fewer rename stalls, but bigger/slower.
- Smaller PRF → less area/power, but stalls when free list empties.

## 25. Reservation Stations and Schedulers

Instructions wait in **reservation stations** (RS) until operands
ready:

```
RS entry: [uop, dest_phys_reg, src1_phys_reg, src2_phys_reg, ready_bits]
```

**Scheduler:** scans RS each cycle, issues ready instructions to
functional units (ALU, FPU, AGU, LSU). Prioritizes by age (oldest
first) or criticality.

**RS size:** ~50–100 entries on modern cores — limits how far ahead
of commit the core can look. RS-full stalls occur when instructions
can't issue fast enough.

**Load/store queues:** separate queues for memory operations —
load queue (loads in flight), store queue (stores pending commit).
Memory-level parallelism limited by queue depth (~10–16 outstanding
misses on modern cores).

## 26. Exercises (continued)

25. A PRF has 250 registers. A program has 16 architectural registers.
    How many physical registers are available for renaming? If ROB has
    300 entries, is PRF or ROB the bottleneck?
26. RS has 80 entries. Instructions issue at 4/cycle, execute at 3/cycle.
    How many cycles until RS fills? What's the steady-state behavior?
27. Load queue depth 12. A program has 20 independent loads. How many
    can be in flight? What's the MLP limit?
28. Compare PRF size: 180 vs. 350 registers. What's the area/power
    difference? When does larger PRF help?

## 24. Physical Register File and Renaming

The architectural register file (16 x86 GPRs, 31 ARM GPRs) is too small
for OOO execution — the physical register file (PRF) has hundreds:

- **x86-64:** ~180–350 physical registers (Core→Zen 4/5 class).
- **ARM:** ~100–200 physical registers.
- **RISC-V:** ~64–128 physical registers.

**Renaming:** each architectural register write allocates a fresh
physical register. The RAT (register alias table) maps architectural
names → physical registers. On instruction issue, source operands are
read from the PRF via the RAT.

**Free list:** tracks unallocated physical registers. When an
instruction commits, its old physical register returns to the free
list — reused by future renames.

**PRF size trade-off:**
- Larger PRF → more ILP, fewer rename stalls, but bigger/slower.
- Smaller PRF → less area/power, but stalls when free list empties.

## 25. Reservation Stations and Schedulers

Instructions wait in **reservation stations** (RS) until operands
ready:

```
RS entry: [uop, dest_phys_reg, src1_phys_reg, src2_phys_reg, ready_bits]
```

**Scheduler:** scans RS each cycle, issues ready instructions to
functional units (ALU, FPU, AGU, LSU). Prioritizes by age (oldest
first) or criticality.

**RS size:** ~50–100 entries on modern cores — limits how far ahead
of commit the core can look. RS-full stalls occur when instructions
can't issue fast enough.

**Load/store queues:** separate queues for memory operations —
load queue (loads in flight), store queue (stores pending commit).
Memory-level parallelism limited by queue depth (~10–16 outstanding
misses on modern cores).

## 26. Exercises (continued)

25. A PRF has 250 registers. A program has 16 architectural registers.
    How many physical registers are available for renaming? If ROB has
    300 entries, is PRF or ROB the bottleneck?
26. RS has 80 entries. Instructions issue at 4/cycle, execute at 3/cycle.
    How many cycles until RS fills? What's the steady-state behavior?
27. Load queue depth 12. A program has 20 independent loads. How many
    can be in flight? What's the MLP limit?
28. Compare PRF size: 180 vs. 350 registers. What's the area/power
    difference? When does larger PRF help?

## 27. Speculation and Security: Spectre/Meltdown

Speculative execution created a new attack surface:

- **Spectre:** mistrain branch predictor, speculatively execute bounds
  check bypass, leak secret via cache timing — even though nothing was
  committed architecturally.
- **Meltdown:** exploit out-of-order execution to read kernel memory
  from user space — the load speculatively executes before the page-
  fault check completes.

**Mitigations:**
- **KPTI (Kernel Page Table Isolation):** separate user/kernel page
  tables — kernel pages unmapped in user mode. ~5–30% syscall overhead.
- **IBRS/STIBP:** isolate branch predictor state across privilege
  domains.
- **Retpolines:** replace indirect branches with safe sequences.
- **eIBRS:** enhanced IBRS — hardware-managed predictor isolation.

**Lesson:** anything that influences timing is part of the security
model — speculation, caches, prefetchers all need security analysis.

## 28. Exercises (continued)

29. Spectre requires mistraining the branch predictor. What hardware
    features limit this? (IBRS, STIBP, eIBRS)
30. KPTI costs ~5–30% performance on syscalls. Why does it cost so
    much? What workloads are most affected?
31. Compare Intel SGX vs. ARM TrustZone vs. RISC-V Keystone: which is
    more secure? Which is more practical?
32. Rowhammer flips DRAM bits. What mitigations exist? (TRR, ECC,
    higher refresh rate)

## 10. Summary

- Superscalar: multiple instructions per cycle (2–6+ typical).
- Out-of-order: instructions execute when operands ready, not in program
  order, exploiting ILP.
- Register renaming eliminates false dependencies via physical register file.
- Key structures: reservation stations, reorder buffer, load/store queue.
- ROB ensures in-order commit for precise exceptions.
- OOO is complex and power-hungry; trend toward in-order for mobile,
  wide OOO for servers.
- Speculative execution creates security vulnerabilities (Spectre/Meltdown).
