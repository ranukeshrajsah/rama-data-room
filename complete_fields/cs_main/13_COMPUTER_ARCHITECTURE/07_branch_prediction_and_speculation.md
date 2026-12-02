---
id: "13-07"
title: "Branch Prediction and Speculation: Keeping the Pipeline Fed"
domain: "Computer Architecture"
subdomain: "Microarchitecture"
abstract: "A detailed treatment of branch prediction — the microarchitectural technique that guesses branch outcomes to keep pipelines fed — and speculation, the execution of instructions before their necessity is confirmed. Covers prediction accuracy, predictor types (1-bit, 2-bit, gshare, TAGE, perceptron), misprediction cost, speculative execution security implications, and the interaction between prediction and pipeline depth."
keywords: ["branch prediction", "speculation", "misprediction", "pipeline", "TAGE", "gshare", "Spectre", "control flow"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-12-01"
version: "0.8"
sources:
  - "Hennessy & Patterson, Computer Architecture: A Quantitative Approach"
  - "Seznec, 'A case for the TAGE branch predictor'"
  - "Jimenez & Lin, 'Dynamic branch prediction with perceptrons'"
  - "Kocher et al., 'Spectre Attacks' (2018)"
evidence_class: "widely_accepted_practice"
related: ["13-05", "13-06", "13-11"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/13_COMPUTER_ARCHITECTURE/07_branch_prediction_and_speculation.md
document_type: document
last_reviewed: 2026-12-01
---

# Branch Prediction and Speculation





## 1. The Branch Problem

Branches (conditional jumps) are fundamental to programming but create a
pipeline hazard: the pipeline doesn't know which path to fetch until the
branch condition is evaluated, which happens late in the pipeline. Without
prediction, the pipeline must stall or fetch both paths (impractical).

**Branch prediction** guesses the outcome; **speculation** executes the
guessed path. If the guess is wrong, the pipeline is flushed and restarted
at the correct path — the **misprediction penalty**.

## 2. The Cost of Misprediction

The misprediction penalty depends on pipeline depth:

- 5-stage pipeline: ~3-cycle penalty (flush IF, ID, EX).
- 15-stage pipeline: ~15-cycle penalty.
- 20-stage pipeline: ~20-cycle penalty.

With ~20% of instructions being branches and ~5-10% misprediction rate,
branch misses can consume 10-20% of pipeline slots. Accurate prediction is
critical for high IPC.

## 3. Prediction Schemes

### Static Prediction

Always predict not-taken (or always taken). Simple but ~50% accuracy on
unpredictable branches. Used as fallback and for cold-start.

### 1-bit Predictor

A single bit per branch remembers the last outcome. Predicts same as last
time. Suffers on alternating patterns (taken, not-taken, taken...) — predicts
wrong every time.

### 2-bit (Saturating Counter) Predictor

Two bits per branch implement a saturating counter: states Strongly-Not-Taken,
Weakly-Not-Taken, Weakly-Taken, Strongly-Taken. Requires two consecutive
mispredictions to flip direction. ~90-95% accuracy on typical code.

### Global/Local Hybrid (gshare)

Uses a global history register (recent branch outcomes) XORed with branch
address to index a pattern history table. Captures correlations between
branches (e.g., "if branch A taken, branch B likely taken"). Significantly
better than simple 2-bit on correlated branches.

### Tournament Predictors

Combine multiple predictors (e.g., local and global) with a selector that
learns which predictor is more accurate for each branch. Modern high-
performance cores use tournament or TAGE predictors.

### TAGE (Tagged Geometric History Length)

State-of-the-art predictor used in modern cores (e.g., AMD Zen, Intel since
~Skylake). Uses multiple tagged tables with geometrically increasing history
lengths; a branch's history selects the most specific matching table. Achieves
~95-98% accuracy on general-purpose code.

### Perceptron Predictor

Uses a linear classifier (perceptron) over branch history features. Jimenez &
Lin (2001) showed perceptrons outperform TAGE on some workloads. Used in some
research and commercial designs.

### Neural/ML Predictors

Recent research explores ML-based branch prediction (e.g., using small neural
networks). Not yet mainstream in commercial cores but an active research area.

## 4. Speculative Execution

Speculation executes instructions before knowing if they're needed:

- **Branch speculation**: fetch and execute the predicted path; flush if wrong.
- **Memory disambiguation speculation**: assume loads don't alias earlier
  stores; replay if wrong.
- **Value prediction** (rare): predict operand values to break dependencies;
  mostly research, not mainstream.

Speculation is essential for high IPC: without it, every branch would stall
the pipeline. With accurate prediction, speculation provides most of the
ILP.

## 5. Speculation Security: Spectre and Meltdown

Speculative execution creates side channels:

- **Spectre (2018)**: attacker trains branch predictor to speculatively
  execute a path that leaks secret data via cache timing, even though the
  path is architecturally incorrect and later squashed.
- **Meltdown (2018)**: exploits speculative execution to read kernel memory
  before privilege checks complete.

Mitigations:

- **Retpolines**: indirect branch prediction barriers.
- **Speculation barriers**: architectural instructions to prevent speculation
  (Arm `SSBB`, x86 `LFENCE`).
- **Kernel page-table isolation (KPTI)**: separate user/kernel page tables.
- **Microcode updates**: disable vulnerable speculation paths.
- **Speculation control registers**: Armv8.5-A `SSBS`/`PSSBB`, RISC-V
  speculation control extensions.

## 6. Branch Prediction in Different Contexts

- **General-purpose cores**: sophisticated predictors (TAGE, perceptron,
  tournament) achieving >95% accuracy.
- **In-order embedded cores**: simpler predictors (2-bit, gshare) or static
  prediction; lower accuracy acceptable due to shallower pipelines.
- **GPUs**: SIMT architecture means all threads in a warp execute the same
  instruction; divergent branches are handled by predication or serialization,
  not traditional branch prediction. Warp-level divergence is the GPU
  equivalent.
- **VLIW/DSP**: compiler handles scheduling; branch prediction may be absent
  or simple.

## 7. Interaction with Pipeline Depth

Deeper pipelines increase misprediction penalty, making prediction accuracy
more critical. This is one reason modern designs favor moderate pipeline
depths (12-17 stages) rather than extreme depth — the marginal clock frequency
gain isn't worth the misprediction penalty increase.

## 9. Worked Example: A Tournament Predictor in Action

A gshare-style predictor keeps a 4096-entry table of 2-bit saturating
counters indexed by a hash of recent branch history. Simulate four
branches in a loop (pattern T,T,N,T repeating — 75% taken):

```
History   Index(hash)  Counter  Prediction  Actual   Update
------    -----------  -------  ----------  ------   ------
start     h0           00(SN)   N           T        ->01(WN)
T         h1           00(SN)   N           T        ->01(WN)
T         h2           00(SN)   N           N        stays 00? (SN->SN)
N         h3           01(WN)   T           T        ->11(ST)
... pattern repeats, counter saturates at ST for the T-heavy indices
```

After warmup, indices dominated by T-outcomes saturate to Strongly
Taken and predict correctly ~75%+ of the time. The residual 25% misses
are the *unpredictable* N positions — exactly the pattern a loop with
an early-exit `if` produces.

**Mispredict cost on a 15-stage core:** ~12-cycle flush. If this branch
is 5% of dynamic instructions at 75% accuracy: CPI penalty ≈
0.05 × 0.25 × 12 = 0.15 — still the largest single CPI contributor on
branchy code.

## 10. Modern Predictor Anatomy (Real-World, Illustrative)

Shipping cores use hybrid multi-level predictors (details are
proprietary, but the published architecture literature describes the
family):

- **TAGE-style (Tagged Geometric History Length):** multiple predictor
  tables indexed by *different* history lengths (4, 8, 16, 32, ...
  branches back), each tagged to avoid aliasing. A longer-history table
  wins when it has useful information; a meta-predictor chooses among
  them per branch. This captures both short patterns (loop exits) and
  long-range correlations (call/return pairing, phase changes).
- **Loop predictors:** detect single-exit loops and predict "not taken"
  until the final iteration — near-perfect on `for` loops.
- **Indirect-target predictors:** BTB (branch target buffer) caches
  targets of indirect jumps/calls; modern cores use ITTAGE-style
  predictors with history-based target selection because virtual calls
  and switch statements have multiple hot targets.
- **Return-address stack (RAS):** a small stack (16–64 deep) predicts
  `ret` targets perfectly for matched call/return pairs — crucial since
  returns are ~20–25% of all branches on call-heavy code.

## 11. Speculation Beyond Branches: Memory and Values

Branch prediction is the famous one, but modern cores speculate on more:

- **Memory dependence speculation** (store-to-load forwarding): a load
  issues before an older store's address is known, predicting no alias.
  On alias, the load replays — a second speculation layer.
- **Value prediction** (mostly research/limited deployment): predict an
  operand value (e.g., a load's data) to break the load→use latency.
  Rarely used because mispredict cost is high and accuracy is workload-
  dependent; some embedded DSPs use it for fixed-point streams.
- **Path / trace prediction:** fetch along predicted paths rather than
  single branches — the line between "predictor" and "fetch policy".

## 12. The Security Boundary: Spectre and the Limits of Speculation

Speculative execution is architecturally invisible but microarchitect-
ally observable through side channels (cache timing, port contention,
execution-unit power). Spectre (2018) showed that a mistrained branch
predictor can be used to speculatively execute a bounds check bypass
and leak secrets via cache state — even though nothing was committed.

Mitigations, in increasing cost:

- **lfence / speculation barriers:** serialize speculation at security
  boundaries (kernel entry/exit, indirect branches) — cheap, targeted.
- **Retpolines / return thunks:** replace indirect branches with safe
  sequences that don't use the BTB for attacker-controlled targets.
- **eIBRS / IBPB / STIBP:** hardware features isolating branch-predictor
  state across privilege domains (Intel CET, ARM CSV2).
- **Selective flushing:** flush predictor state on context switch —
  costly, hurts performance, used only where required.

The deeper lesson for architects: **anything that influences timing is
part of the security model**. This permanently changed how branch
predictors, caches, and prefetchers are designed and verified (15-07).

## 13. Exercises

1. A loop runs N=1000 iterations with one data-dependent exit branch
   (taken once). Show why a loop predictor achieves ~99.9% accuracy
   where a gshare predictor might reach only ~90%.
2. Compute the CPI benefit of adding a return-address stack: returns
   are 22% of branches, RAS predicts 98% of them vs. 70% for a generic
   predictor, flush cost 12 cycles. Net CPI change at 4 IPC baseline?
3. A BTB has 4096 entries, 4-way, tagged. Two hot indirect call sites
   alias to the same set. Explain the conflict-miss behavior and how a
   larger BTB or skewed indexing helps.
4. Spectre PoC sketch: write pseudocode showing how `if (x < len) {
   y = array[x]; }` leaks `array[secret]` via cache timing when the
   bounds check is speculatively bypassed. Identify which predictor
   state must be mistrained first.

## 14. Predictor Hardware: Area, Power, and the Accuracy Curve

Branch predictors are among the largest single structures in a modern
core. A TAGE-style predictor with ~100K+ entries, multiple history
registers, and a meta-predictor can occupy several mm² and consume
measurable dynamic power — every fetched branch does table lookups in
parallel across all history lengths.

**Accuracy vs. size:** predictor accuracy follows a diminishing-returns
curve. A 4K-entry gshare might reach ~90%; a 64K-entry TAGE ~95–97%;
doubling again buys <1%. This is why predictors are sized to fit the
fetch bandwidth — a 6-wide core fetching ~24 branches/1000 cycles needs
capacity for the working set of branch PCs, not the program's total
branch count.

**Power gating:** predictors are active every cycle (speculation never
stops), so they can't be aggressively power-gated. Some designs split
"warm" predictors (always on) from "cold" deep-history tables (gated
when branch density is low).

## 15. Fetch, Decode, and the Branch-Prediction Interface

Prediction happens at fetch time, but the *target* must be known to
fetch the right bytes. Two structures cooperate:

- **Direction predictor** (taken/not-taken): TAGE/gshare family.
- **Target predictor** (BTB + indirect-target predictor): for taken
  branches and indirect jumps, the target address itself is predicted.

A taken conditional branch needs both correct → joint accuracy is the
product. A BTB miss on an indirect jump (`call rax`, `jmp [table+idx]`)
is a fetch bubble — the front end must wait for decode to discover the
target, then redirect fetch. This is why switch-statement-heavy code
(vtable dispatch, jump tables) stresses indirect predictors and why
compilers sometimes convert switches to compare chains on unpredictable
data.

**Return stack buffer (RSB):** call/return pairs are predicted by a
small LIFO of return addresses — depth ~16–32 on in-order cores, deeper
with shadow stacks. RSB overflow (deep recursion or mismatched
call/ret) causes target misses.

## 16. Misprediction Recovery Microarchitecture

When a branch resolves as mispredicted:

1. The resolve stage signals the front end.
2. All fetch/decode/rename work for wrong-path instructions is
   discarded — ROB tail truncated, RAT checkpoint restored, LSQ
   entries freed.
3. Fetch redirects to the correct target.
4. The wrong-path work's *side effects* must not escape: stores are
   held in the store queue until commit (so speculative stores never
   reach memory), and exceptions from wrong-path instructions are
   suppressed by sequence-number checks.

The recovery latency = resolve_stage + redirect + refetch ≈ 10–20
cycles on a deep core. This is why "branchless" code (CMOV, predication,
lookup tables) is profitable for short unpredictable conditionals even
at the cost of extra work on both paths.

## 17. Branch Prediction in GPUs and SIMT Cores

GPU SIMT diverges at the warp level, not the thread level: when threads
in a warp take different paths, the warp serializes both paths with
masks. GPUs therefore use *convergence* optimizations (reconvergence
points at join addresses) rather than deep branch prediction — a warp
scheduler doesn't speculate across divergent branches the way a CPU
core does. Some recent GPU ISAs add independent thread scheduling
(NVIDIA Volta+ class) to let divergent warps' paths progress
independently, recovering some of the lost parallelism.

## 18. Exercises (continued)

5. A TAGE predictor has 5 tables with history lengths 4, 8, 16, 32, 64
   and a meta-predictor. For a branch whose behavior correlates with
   history-32 events only, which table wins and why do the shorter-
   history tables fail?
6. Estimate the fetch bandwidth wasted by BTB misses: a core fetches
   32 B/cycle, 25% of dynamic instructions are indirect branches with
   3% BTB miss rate, miss penalty 8 cycles. CPI contribution?
7. Design a loop predictor for `while (i < n) { ... if (rare) break; }`
   — what state does it need, and what's its accuracy vs. gshare?
8. A security researcher mistrains the RAS by executing 40 nested calls
   then returning — pushing legitimate return addresses out. What does
   this enable, and which hardware feature (shadow stack) defeats it?

## 19. TAGE Predictors: A Deeper Look

The TAGE (Tagged Geometric history length) predictor is the dominant
modern design (used in Intel, AMD, and academic proposals). Its key
ideas:

**Multiple history lengths.** Instead of one global history register,
TAGE keeps separate tables indexed by *different* history lengths —
e.g., 4, 8, 16, 32, 64, 128 branches back. A branch that correlates with
a long-range pattern (e.g., "taken iff the call 50 branches ago returned
false") is captured by the long-history table; short patterns by the
short tables.

**Tagged entries.** Each table entry stores a tag (partial branch PC +
history fingerprint) to avoid aliasing — two different branches mapping
to the same index don't corrupt each other.

**Meta-predictor.** A separate small table learns *which* TAGE table is
most accurate for each branch — the "useful life" concept. When the
long-history table has been right recently, the meta-predictor prefers
it; when it's been wrong, it falls back to shorter history or a simple
bimodal predictor.

**Update policy.** Only the "best" table (per meta-predictor) and the
provider table get updated — prevents thrashing.

## 20. Indirect Branch Prediction

Indirect branches (`call rax`, `jmp [table+idx]`) are harder than
conditional branches because the *target* is data-dependent:

- **BTB (Branch Target Buffer):** caches PC → target mappings. A hit
  gives the target in 1 cycle; a miss requires decode to discover it.
- **ITAGE/ITTAGE:** indirect-target TAGE — predicts targets using
  branch history, not just last-seen target. Critical for virtual
  calls (C++ vtables) and switch statements where multiple targets are
  hot.
- **Return stack buffer (RSB):** predicts `ret` targets via a LIFO of
  call return addresses — near-perfect for matched call/return.

**Real-world impact:** virtual-function-heavy C++ code (game engines,
browsers) stresses indirect predictors — a BTB miss costs ~10–15 cycles
of fetch bubbles.

## 21. Misprediction Recovery in Detail

When a branch resolves incorrectly:

1. **Detection:** at the resolve stage (EX or later), the actual outcome
   differs from prediction.
2. **Redirect:** front-end fetch redirects to the correct target.
3. **Flush:** all wrong-path instructions in IF/ID/EX/MEM/WB are
   discarded — ROB entries freed, RAT rolled back, LSQ entries
   invalidated.
4. **Refill:** fetch restarts from the correct target — pipeline refill
   takes `depth − resolve_stage` cycles.

**Cost model:** mispredict penalty ≈ (pipeline depth − resolve stage) +
redirect latency + fetch refill ≈ 10–20 cycles on modern cores.

**Mitigations:**
- **Loop predictors:** detect single-exit loops, predict "not taken"
  until final iteration — near-perfect on `for` loops.
- **Path history:** track which path led to this branch — helps with
  correlated branches.
- **Confidence counters:** only speculate when confidence is high —
  reduces wrong-path work on uncertain branches.

## 22. Exercises (continued)

9. A TAGE predictor has 5 tables with history lengths 4, 8, 16, 32, 64.
   A branch's behavior depends on the outcome 40 branches ago. Which
   table captures it? Why do shorter-history tables fail?
10. Estimate the BTB miss cost: 25% indirect branches, 3% miss rate,
    15-cycle penalty, 4-wide fetch at 32 B/cycle. CPI contribution?
11. Design a loop predictor for `while(i<n){...if(rare)break;}`. What
    state does it need? Accuracy vs. gshare?
12. A security researcher mistrains the RAS with 40 nested calls. What
    does this enable? Which hardware feature (shadow stack) defeats it?

## 23. Mispredict Recovery and Pipeline Flush

When a branch resolves as mispredicted:

1. **Detection:** at the resolve stage (EX or later), the actual
   outcome differs from prediction.
2. **Redirect:** front-end fetch redirects to the correct target.
3. **Flush:** all wrong-path instructions in IF/ID/EX/MEM/WB are
   discarded — ROB entries freed, RAT rolled back, LSQ entries
   invalidated.
4. **Refill:** fetch restarts from the correct target — pipeline
   refill takes `depth − resolve_stage` cycles.

**Cost model:** mispredict penalty ≈ (pipeline depth − resolve stage) +
redirect latency + fetch refill ≈ 10–20 cycles on modern cores.

**Mitigations:**
- **Loop predictors:** detect single-exit loops, predict "not taken"
  until final iteration — near-perfect on `for` loops.
- **Path history:** track which path led to this branch — helps with
  correlated branches.
- **Confidence counters:** only speculate when confidence is high —
  reduces wrong-path work on uncertain branches.

## 24. Branch Prediction in GPUs and SIMT

GPU SIMT diverges at the warp level, not the thread level:

- **Warp divergence:** when threads in a warp take different paths,
  the warp serializes both paths with masks.
- **Convergence:** GPUs optimize for reconvergence at join points —
  `__syncwarp()` or compiler-inserted reconvergence.
- **Independent thread scheduling** (NVIDIA Volta+): divergent warps'
  paths can progress independently — recovers some lost parallelism.

**Branch prediction on GPUs:** less sophisticated than CPUs — GPUs
prioritize throughput over single-thread performance, and divergence
is handled by masking rather than deep speculation.

## 25. Exercises (continued)

13. A TAGE predictor has 5 tables with history lengths 4, 8, 16, 32, 64.
    A branch's behavior depends on the outcome 40 branches ago. Which
    table captures it?
14. Estimate the BTB miss cost: 25% indirect branches, 3% miss rate,
    15-cycle penalty, 4-wide fetch at 32 B/cycle. CPI contribution?
15. Design a loop predictor for `while(i<n){...if(rare)break;}`. What
    state does it need? Accuracy vs. gshare?
16. A security researcher mistrains the RAS with 40 nested calls. What
    does this enable? Which hardware feature defeats it?

## 23. Mispredict Recovery and Pipeline Flush

When a branch resolves as mispredicted:

1. **Detection:** at the resolve stage (EX or later), the actual
   outcome differs from prediction.
2. **Redirect:** front-end fetch redirects to the correct target.
3. **Flush:** all wrong-path instructions in IF/ID/EX/MEM/WB are
   discarded — ROB entries freed, RAT rolled back, LSQ entries
   invalidated.
4. **Refill:** fetch restarts from the correct target — pipeline
   refill takes `depth − resolve_stage` cycles.

**Cost model:** mispredict penalty ≈ (pipeline depth − resolve stage) +
redirect latency + fetch refill ≈ 10–20 cycles on modern cores.

**Mitigations:**
- **Loop predictors:** detect single-exit loops, predict "not taken"
  until final iteration — near-perfect on `for` loops.
- **Path history:** track which path led to this branch — helps with
  correlated branches.
- **Confidence counters:** only speculate when confidence is high —
  reduces wrong-path work on uncertain branches.

## 24. Branch Prediction in GPUs and SIMT

GPU SIMT diverges at the warp level, not the thread level:

- **Warp divergence:** when threads in a warp take different paths,
  the warp serializes both paths with masks.
- **Convergence:** GPUs optimize for reconvergence at join points —
  `__syncwarp()` or compiler-inserted reconvergence.
- **Independent thread scheduling** (NVIDIA Volta+): divergent warps'
  paths can progress independently — recovers some lost parallelism.

**Branch prediction on GPUs:** less sophisticated than CPUs — GPUs
prioritize throughput over single-thread performance, and divergence
is handled by masking rather than deep speculation.

## 25. Exercises (continued)

13. A TAGE predictor has 5 tables with history lengths 4, 8, 16, 32, 64.
    A branch's behavior depends on the outcome 40 branches ago. Which
    table captures it?
14. Estimate the BTB miss cost: 25% indirect branches, 3% miss rate,
    15-cycle penalty, 4-wide fetch at 32 B/cycle. CPI contribution?
15. Design a loop predictor for `while(i<n){...if(rare)break;}`. What
    state does it need? Accuracy vs. gshare?
16. A security researcher mistrains the RAS with 40 nested calls. What
    does this enable? Which hardware feature defeats it?

## 8. Summary

- Branch prediction guesses branch outcomes; speculation executes the guess.
- Misprediction penalty scales with pipeline depth (~1 cycle per stage).
- Predictors evolved: 1-bit → 2-bit → gshare → tournament → TAGE → perceptron.
- Modern predictors achieve >95% accuracy on general-purpose code.
- Speculation enables ILP but creates security vulnerabilities (Spectre).
- GPUs handle divergence differently (predication, serialization).
- Prediction accuracy is critical for high IPC in deep pipelines.
