---
id: "13-05"
title: "CPU Pipeline Design: Stages, Hazards, and Performance"
domain: "Computer Architecture"
subdomain: "Microarchitecture"
abstract: "A detailed treatment of instruction pipelining: the fundamental performance technique that overlaps instruction execution across multiple stages. Covers pipeline stages (IF, ID, EX, MEM, WB), structural/data/control hazards, forwarding and stalling, pipeline depth trade-offs, superpipelining, and the relationship between pipeline design and ISA characteristics."
keywords: ["pipeline", "instruction-level parallelism", "hazards", "forwarding", "stall", "superpipeline", "throughput", "latency"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.7"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Patterson & Hennessy, Computer Organization and Design"
  - "Kogge, The Architecture of Pipelined Computers"
evidence_class: "widely_accepted_practice"
related: ["13-06", "13-07", "13-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/05_cpu_pipeline_design.md
document_type: document
last_reviewed: 2026-12-01
---

# CPU Pipeline Design

## 1. The Pipeline Concept

Instruction pipelining is the dominant technique for improving processor
efficiency. Instead of completing one instruction before starting the next,
pipelining overlaps the execution of multiple instructions, each at a
different stage. The classic analogy is an assembly line: each stage performs
one step of instruction processing, and multiple instructions are in flight
simultaneously.

A **k-stage pipeline** can sustain up to **1 instruction per cycle** (IPC = 1)
in steady state, compared to a multi-cycle non-pipelined design that might take
several cycles per instruction. The speedup is bounded by pipeline fill/drain
overhead and hazard stalls.

## 2. Classic Five-Stage Pipeline

The canonical RISC pipeline (from Patterson & Hennessy) has five stages:

1. **IF (Instruction Fetch)**: fetch the instruction at the program counter.
2. **ID (Instruction Decode)**: decode the instruction, read source registers.
3. **EX (Execute)**: perform ALU operation or compute memory address.
4. **MEM (Memory)**: access data memory for loads/stores (or pass through).
5. **WB (Write Back)**: write result to destination register.

Each stage takes one clock cycle. In steady state, one instruction completes
per cycle (CPI = 1 ideal). The pipeline requires:

- **Instruction memory** and **data memory** (Harvard organization at the
  pipeline level, or unified memory with arbitration).
- **Register file** with multiple read ports (for ID stage) and write port
  (for WB stage).
- **ALU** for EX stage.
- **Pipeline registers** between stages to hold intermediate results.

## 3. Pipeline Hazards

Hazards are situations where the pipeline cannot proceed as expected:

### Structural Hazards

When two instructions need the same hardware resource in the same cycle.
Example: single-port memory needed for both instruction fetch (IF) and data
access (MEM). Solutions:

- **Duplicate resources**: Harvard organization (separate I/D memories),
  multiple register file ports, multiple ALUs.
- **Stall**: delay one instruction until the resource is free (inefficient).

Modern processors minimize structural hazards by providing sufficient
resources (multiple execution units, dual-ported caches, etc.).

### Data Hazards

When an instruction depends on the result of a previous instruction that
hasn't completed yet. Example:

```asm
add r1, r2, r3    # r1 = r2 + r3
sub r4, r1, r5    # r4 = r1 - r5 (depends on add's result)
```

The `sub` needs `r1` in EX, but `add` doesn't write `r1` until WB — a
**load-use** or **ALU-ALU** dependency creates a hazard.

Solutions:

- **Stalling**: insert NOPs (bubbles) until the dependency resolves. Simple
  but wastes cycles.
- **Forwarding (bypassing)**: route the ALU result directly from EX/MEM output
  to the next instruction's EX input, bypassing the register file. Eliminates
  most ALU-ALU hazards with one-cycle penalty.
- **Operand forwarding networks**: more complex forwarding for multi-cycle
  operations (multiply, divide).
- **Compiler scheduling**: reorder instructions to separate dependent
  operations (software pipelining, instruction scheduling).

### Control Hazards

When a branch instruction's outcome isn't known until late in the pipeline,
but the pipeline has already fetched subsequent instructions speculatively.
If the branch is taken, the fetched instructions are wrong and must be
discarded (flushed).

Solutions:

- **Stall until branch resolves**: simple but slow (3-cycle penalty for 5-stage
  pipeline).
- **Branch prediction**: predict the branch direction, fetch speculatively,
  flush if wrong. Modern processors achieve >95% prediction accuracy on
  typical code.
- **Delayed branches**: architecturally visible delay slot after branch
  (MIPS, some ARM) — the next instruction always executes; compiler fills
  with useful work or NOP. Largely abandoned in modern designs due to
  complexity.

## 4. Pipeline Depth Trade-offs

Pipeline depth is a critical design parameter:

- **Shallow pipelines** (5–8 stages): lower branch-miss penalty, lower
  power, but lower maximum clock frequency. Typical of in-order embedded
  cores.
- **Deep pipelines** (15–20+ stages): higher clock frequency potential, but
  larger branch-miss penalty, higher power (more pipeline registers), and
  harder timing closure. Typical of high-performance out-of-order cores.
- **Optimal depth** depends on: target clock frequency, branch prediction
  accuracy, power budget, and workload characteristics.

The trend has been toward deeper pipelines for higher clock frequencies, but
power constraints and the diminishing returns of frequency scaling have led
modern designs to favor moderate depths (12–17 stages) with wider issue
(superscalar) rather than extreme depth.

## 5. Superpipelining and Clock Frequency

**Superpipelining** increases clock frequency by subdividing pipeline stages
into smaller, faster stages. A 10-stage pipeline can run at higher frequency
than a 5-stage pipeline with the same total work, because each stage does
less. However:

- Pipeline register overhead increases (more registers to clock).
- Branch-miss penalty increases (more stages to flush).
- Diminishing returns: below a certain stage granularity, register overhead
  and clock distribution dominate.

The historical trend (1980s-2000s) saw clock frequencies rise from ~20 MHz to
~5 GHz via superpipelining and process scaling. Post-2005, power density
("power wall") ended frequency scaling; modern designs emphasize IPC (more
instructions per cycle) via superscalar width, out-of-order execution, and
better branch prediction rather than higher frequency.

## 6. Pipeline Performance Metrics

- **CPI (Cycles Per Instruction)**: average cycles per instruction. Ideal CPI
  = 1 for single-issue, 1/N for N-wide superscalar.
- **IPC (Instructions Per Cycle)**: inverse of CPI. Modern high-performance
  cores achieve IPC of 3–6 on typical workloads.
- **Branch miss rate**: fraction of branches mispredicted. Each miss costs
  pipeline-depth cycles. Modern predictors achieve <5% miss rate on
  general-purpose code, higher on branchy code.
- **Memory stall cycles**: cycles lost waiting for cache/memory. Dominated by
  cache miss latency; mitigated by prefetching, larger caches, and
  memory-level parallelism.
- **Effective CPI**: actual CPI accounting for all stalls and penalties.

## 7. ISA Impact on Pipelining

The ISA affects pipeline design:

- **Fixed vs. variable instruction length**: variable-length x86 instructions
  complicate IF stage (need to determine instruction length before fetching
  next); modern x86 decoders use pre-decode and caching of instruction
  boundaries.
- **Complex addressing modes**: multi-cycle effective address computation
  extends EX stage; RISC's simple addressing simplifies pipelining.
- **Load/store architecture**: RISC's register-only ALU operations simplify
  EX stage; CISC's memory-to-memory operations create more complex MEM
  handling.
- **Delay slots**: architecturally visible delay slots (MIPS, some ARM)
  expose pipeline timing to software; modern designs avoid this for compiler
  simplicity.
- **Condition codes**: flag-setting instructions create dependencies that
  constrain instruction scheduling; RISC designs often separate flag-setting
  from flag-using operations.

## 8. Modern Pipeline Variations

- **Superscalar pipelines**: multiple instructions issued per cycle (2–6+).
  Requires multiple execution units, register renaming, and wider decode.
- **Out-of-order pipelines**: instructions execute when operands ready, not
  in program order. Requires register renaming, reorder buffer, reservation
  stations, and complex scheduling. Modern high-performance cores are all
  OOO.
- **Speculative pipelines**: execute instructions speculatively before branch
  resolution; requires branch prediction and pipeline flush/recovery.
- **Simultaneous multithreading (SMT)**: multiple threads share pipeline
  resources, hiding latency. Intel Hyper-Threading is the canonical example.
- **Very-long instruction word (VLIW)**: compiler explicitly schedules
  parallel operations; no dynamic scheduling hardware. Used in DSPs (TI C6000)
  and some embedded processors.

## 10. Worked Example: A Load-Use Hazard Through the Pipeline

Five-stage pipeline: IF (instruction fetch) → ID (decode/register read)
→ EX (ALU/address) → MEM (memory access) → WB (writeback). Consider:

```
Cycle:    1   2   3   4   5   6
I1: lw r1, 0(r2)     IF  ID  EX  MEM WB
I2: add r3, r1, r4         IF  ID  EX  MEM WB
I3: sub r5, r3, r1             IF  ID  EX  MEM WB
```

Without forwarding, `add` reads r1 in cycle 3 but `lw` writes it in
cycle 5 → I2 would read a stale value. Two standard fixes:

**Forwarding (bypass).** Route MEM/WB-stage results back to EX-stage
ALU inputs through muxes. With forwarding, the load result is available
at the *end* of MEM (cycle 4); `add` needs it at the *start* of EX —
still one cycle short. So load-use incurs a **1-cycle stall** even with
perfect forwarding. ALU-use (`add`→`add`) has zero stall because WB
results reach EX in time via forwarding.

```
With forwarding + 1 stall bubble:
I1: lw   IF  ID  EX  MEM WB  -
I2: add      IF  ID  -   EX  MEM WB   (bubble at EX)
```

**CPI impact (illustrative):** if 30% of instructions are loads and each
creates a dependent ALU op, CPI ≈ 1 + 0.3×1 = 1.3 on this simple model.
Real cores hide this with out-of-order execution (13-06) and memory-
level parallelism — the scoreboard fills the bubble with independent
work.

## 11. Branch Hazards and the Fetch Bubble

A taken branch resolves only at EX (or later). Until then the front end
has fetched *sequential* instructions that may be wrong:

```
I1: beq r1, r2, L1      IF  ID  EX(taken!)
I2: add r3, r4, r5           IF  ID  X  <- squash
I3: sub r6, r7, r8               IF  X  <- squash
I4: (target at L1)                         IF  ID ...
```

A mispredict costs `pipeline_depth − resolve_stage` cycles of flushed
work. On a 15-stage Intel-class core resolving at ~stage 5, a mispredict
costs ~10–15 cycles. At 95% prediction accuracy and 20% branch frequency:
CPI penalty ≈ 0.20 × 0.05 × 12 ≈ 0.12 — comparable to the load-use cost.
This is why branch prediction (13-07) is the single highest-leverage
microarchitectural technique on modern cores.

## 12. Structural Hazards and Resource Partitioning

Pipelines fail when two stages need the same hardware simultaneously:

- **Single-port memory** feeding both IF (instruction fetch) and MEM
  (data access) → Harvard split caches (13-02) or dual-ported L1.
- **Register file with 2 read ports**: an instruction needing 3 register
  operands (`add rD, rA, rB` needs rA, rB reads + rD write) requires
  2R1W ports; `add rD, rA, rD` still 2 reads. Three-operand reads
  (rare) or `push [mem]` may need a third port → multi-cycle or
  register-file banking.
- **Multiplier/divider sharing:** on in-order cores a `div` occupies
  the ALU pipe for 20–90 cycles, stalling everything behind it. OOO
  cores dedicate a separate divider and let other work proceed.

**Diagram — hazard resolution matrix:**

```
Hazard type      Detection point     Resolution              Penalty
Data (RAW)       ID/EX               Forwarding or stall     0-2 cyc
Data (WAR/WAW)   rename stage        renaming eliminates     0
Control (branch) EX/resolve          predict+flush or delay   0-n cyc
Structural       design time         extra ports/banking     throughput
```

## 13. Pipeline Depth vs. Clock Frequency — The Classic Trade-off

Deeper pipelines allow higher clock frequency (each stage's logic is
smaller) but increase hazard penalties and branch-miss cost. Empirically
(illustrative, order-of-magnitude):

| Depth | Cycle time (rel.) | Branch miss cost | IPC ceiling |
|---|---|---|---|
| 5 | 1.0 | ~4 cyc | ~1.0 |
| 10 | 0.6 | ~9 cyc | ~0.9 |
| 20 | 0.35 | ~19 cyc | ~0.75 |

Performance ≈ frequency × IPC. The optimum depends on branch density and
predictability — server workloads with unpredictable branches favor
shallower pipelines; throughput-oriented code favors deeper. This trade-
off drove the historical "Megahertz vs. IPC" marketing war of the late
1990s and is why modern cores are *heterogeneous*: P-cores (deep, wide)
+ E-cores (shallow, narrow) on the same die (13-13).

## 14. Exercises

1. Extend the 5-stage pipeline to a `store r1, 0(r2)` followed by
   `lw r3, 0(r2)`. Does store-to-load forwarding exist? What data must
   be forwarded and from which stage? What's the stall if absent?
2. Compute CPI for: 40% ALU, 25% loads (50% have dependent use next),
   15% stores, 20% branches (95% predicted, miss cost 12). Compare to
   the same machine with perfect branch prediction.
3. A 20-stage pipeline runs at 4 GHz; a 10-stage at 2.8 GHz. Both have
   95% branch accuracy and identical IPC otherwise. Which is faster for
   branch-dense code? Show the break-even branch frequency.
4. Sketch the forwarding mux network for a pipeline where ALU results
   forward from EX/MEM and MEM/WB, and load results only from MEM/WB.
   Label which hazard classes each path covers.

## 19. Pipeline Variants Beyond Classic 5-Stage

Modern pipelines are far more complex than the textbook 5-stage:

- **Superscalar:** multiple instructions per stage — 4–8-wide fetch,
  decode, issue, execute, commit.
- **Superpipeline:** deeper pipelines (10–20 stages) for higher
  frequency — Intel NetBurst was 20 stages; modern cores ~12–15.
- **VLIW:** compiler packs multiple operations into one instruction —
  Itanium, older DSPs. Simple hardware, complex compiler.
- **EPIC:** Itanium's explicit parallelism — instructions have
  templates specifying which operations can execute together.

**In-order vs. out-of-order:**
- **In-order:** instructions execute in program order — simpler,
  lower power, but stalls on dependencies.
- **Out-of-order:** instructions execute as operands become available —
  complex, power-hungry, but hides latency.

Most modern high-performance cores are OOO; efficiency cores (ARM
Cortex-A5/A55 class, Intel Gracemont) are in-order or partially OOO.

## 20. Branch Delay Slots and Predication

**Branch delay slot:** the instruction after a branch always executes —
even if branch is taken. Compiler must fill slot with useful work or
insert NOP.

```
MIPS example:
  beq $t0, $t1, .L1
  add $t2, $t3, $t4   ; delay slot — always executes
  ...
.L1:
```

Modern ISAs dropped delay slots once dynamic prediction made static
scheduling obsolete — the hardware predicts and speculates instead.

**Predication:** convert branches to conditional execution — both
sides execute, result selected by condition. ARM predicated execution,
x86 CMOVcc, Itanium explicit predication.

- **Win:** short conditional branches become straight-line code — no
  mispredict penalty.
- **Lose:** both paths execute — wasted work if one path is expensive
  or has side effects.

## 21. Exercises (continued)

17. A 10-stage pipeline runs at 4 GHz; a 5-stage at 2 GHz. Both have
    identical IPC otherwise. Which is faster? At what branch frequency
    does the deeper pipeline lose?
18. Branch delay slot: write MIPS code for `if (a > b) c = a - b;`
    filling the delay slot with useful work.
19. Predication: convert `if (x > 0) y = x * 2; else y = x + 1;` to
    predicated code. What's the instruction count vs. branched?
20. Compare in-order vs. OOO for a workload with 30% load-use stalls:
    which recovers more performance?

## 22. Pipeline Interlocks and Scoreboarding

Early pipelined machines used **interlocks** — hardware that detects
hazards and stalls the pipeline:

- **Data hazard:** instruction needs operand not yet written — stall
  until ready, or forward (bypass) the result.
- **Structural hazard:** two instructions need same hardware — stall
  or replicate resources.
- **Control hazard:** branch outcome unknown — stall until resolved,
  or predict and flush on mispredict.

**Scoreboarding** (CDC 6600, 1964): a central scoreboard tracks which
instructions can execute — instructions issue when operands ready and
functional unit available. In-order issue, out-of-order completion —
a precursor to modern OOO.

**Tomasulo's algorithm** (IBM 360/91, 1967): adds register renaming
via reservation stations — instructions wait in stations until operands
ready, then execute out-of-order. The foundation of modern OOO.

## 23. Pipeline Depth and Frequency: The Empirical Curve

Historical data (illustrative, order-of-magnitude):

| Era | Pipeline depth | Clock | IPC | Notes |
|---|---|---|---|---|
| 1985 | 5 stages | 10 MHz | ~0.8 | MIPS R2000 |
| 1995 | 5 stages | 200 MHz | ~1.0 | Pentium |
| 2000 | 10 stages | 1.5 GHz | ~1.2 | Pentium 4 (NetBurst) |
| 2010 | 14 stages | 3.8 GHz | ~1.5 | Core i7 (Nehalem) |
| 2020 | 19 stages | 5.0 GHz | ~1.8 | Golden Cove (12th gen) |
| 2024 | 20+ stages | 5.5 GHz | ~2.0 | Raptor Cove / Zen 5 |

Deeper pipelines → higher frequency but worse branch-miss penalty and
more complexity. The sweet spot shifted as branch prediction improved
— modern predictors make deep pipelines viable.

## 24. Exercises (continued)

21. A 5-stage pipeline has a load-use stall of 1 cycle for 30% of
    instructions. CPI = 1 + 0.3 = 1.3. If you add forwarding, does
    CPI change? Why or why not?
22. Scoreboarding vs. Tomasulo: what's the key difference? Which
    enables more ILP?
23. A 20-stage pipeline has branch-miss cost 15 cycles. At 95% accuracy
    and 20% branch frequency, CPI penalty = 0.2 × 0.05 × 15 = 0.15.
    Is this acceptable?
24. Research: pick a real CPU (e.g., Apple M2, AMD Zen4). What's its
    pipeline depth? How does it compare to the historical curve?

## 22. Pipeline Interlocks and Scoreboarding

Early pipelined machines used **interlocks** — hardware that detects
hazards and stalls the pipeline:

- **Data hazard:** instruction needs operand not yet written — stall
  until ready, or forward (bypass) the result.
- **Structural hazard:** two instructions need same hardware — stall
  or replicate resources.
- **Control hazard:** branch outcome unknown — stall until resolved,
  or predict and flush on mispredict.

**Scoreboarding** (CDC 6600, 1964): a central scoreboard tracks which
instructions can execute — instructions issue when operands ready and
functional unit available. In-order issue, out-of-order completion —
a precursor to modern OOO.

**Tomasulo's algorithm** (IBM 360/91, 1967): adds register renaming
via reservation stations — instructions wait in stations until operands
ready, then execute out-of-order. The foundation of modern OOO.

## 23. Pipeline Depth and Frequency: The Empirical Curve

Historical data (illustrative, order-of-magnitude):

| Era | Pipeline depth | Clock | IPC | Notes |
|---|---|---|---|---|
| 1985 | 5 stages | 10 MHz | ~0.8 | MIPS R2000 |
| 1995 | 5 stages | 200 MHz | ~1.0 | Pentium |
| 2000 | 10 stages | 1.5 GHz | ~1.2 | Pentium 4 (NetBurst) |
| 2010 | 14 stages | 3.8 GHz | ~1.5 | Core i7 (Nehalem) |
| 2020 | 19 stages | 5.0 GHz | ~1.8 | Golden Cove (12th gen) |
| 2024 | 20+ stages | 5.5 GHz | ~2.0 | Raptor Cove / Zen 5 |

Deeper pipelines → higher frequency but worse branch-miss penalty and
more complexity. The sweet spot shifted as branch prediction improved
— modern predictors make deep pipelines viable.

## 24. Exercises (continued)

21. A 5-stage pipeline has a load-use stall of 1 cycle for 30% of
    instructions. CPI = 1 + 0.3 = 1.3. If you add forwarding, does
    CPI change? Why or why not?
22. Scoreboarding vs. Tomasulo: what's the key difference? Which
    enables more ILP?
23. A 20-stage pipeline has branch-miss cost 15 cycles. At 95% accuracy
    and 20% branch frequency, CPI penalty = 0.2 × 0.05 × 15 = 0.15.
    Is this acceptable?
24. Research: pick a real CPU (e.g., Apple M2, AMD Zen4). What's its
    pipeline depth? How does it compare to the historical curve?

## 9. Summary

- Pipelining overlaps instruction execution across stages, improving
  throughput toward 1 instruction/cycle.
- Classic 5-stage pipeline: IF, ID, EX, MEM, WB.
- Hazards: structural (resource conflicts), data (dependencies), control
  (branches). Solved by resource duplication, forwarding, branch prediction.
- Pipeline depth trades clock frequency vs. branch-miss penalty vs. power.
- Post-2005, focus shifted from frequency scaling to IPC scaling (superscalar,
  OOO, SMT).
- ISA characteristics (instruction length, addressing modes, delay slots)
  significantly affect pipeline design complexity.
- Modern pipelines are superscalar, out-of-order, speculative, and often
  multithreaded.
