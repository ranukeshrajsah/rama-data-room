---
id: "15-02"
title: "Memory Controllers and DRAM Architecture: From DDR to HBM"
domain: "Hardware Design"
subdomain: "Memory Controllers"
abstract: "A detailed treatment of memory controllers and DRAM architecture: DRAM fundamentals, DDR generations (DDR4, DDR5), memory controller design, HBM (High Bandwidth Memory), LPDDR for mobile, and the memory subsystem's role in system performance."
keywords: ["memory controller", "DRAM", "DDR", "DDR4", "DDR5", "HBM", "LPDDR", "memory subsystem", "JEDEC"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.7"
sources:
  - "JEDEC DDR/DDR5/HBM standards"
  - "Jacob et al., 'DRAM Codes'"
  - "Hennessy & Patterson, Computer Architecture"
evidence_class: "officially_specified"
related: ["13-09", "15-04"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/15_HARDWARE_DESIGN/02_memory_controllers_and_dram.md
document_type: document
last_reviewed: 2026-11-25
---

# Memory Controllers and DRAM Architecture

## 1. DRAM Fundamentals

**DRAM (Dynamic Random Access Memory)** stores data as charge in capacitors:

- **Cell**: 1T1C (1 transistor + 1 capacitor).
- **Destructive read**: reading discharges capacitor; must restore.
- **Refresh**: charge leaks; must refresh every ~64ms.
- **Row/column access**: activate row, read/write columns.

DRAM is dense and cheap but slow compared to SRAM. Used for main memory.

## 2. DDR Generations

**DDR (Double Data Rate)** transfers data on both clock edges:

- **DDR1** (2000): 2.5V, 200-400 MT/s.
- **DDR2** (2003): 1.8V, 400-800 MT/s.
- **DDR3** (2007): 1.5V, 800-2133 MT/s.
- **DDR4** (2014): 1.2V, 1600-3200 MT/s.
- **DDR5** (2020): 1.1V, 3200-8400+ MT/s.
- **DDR6** (expected ~2026): further improvements.

Each generation doubles bandwidth via higher data rates and wider buses.

### DDR5 Features

- **On-DIE ECC**: error correction on memory die.
- **Higher density**: 16Gb+ chips.
- **Lower voltage**: 1.1V.
- **Improved power management**: more power states.
- **Decision feedback equalization (DFE)**: signal integrity.

## 3. Memory Controller

The **memory controller** manages DRAM access:

- **Scheduling**: reorder requests to maximize bandwidth.
- **Refresh**: issue refresh commands.
- **Power management**: enter/exit low-power states.
- **Error handling**: ECC, retry.

Memory controllers are critical for performance: poor scheduling wastes
bandwidth; good scheduling hides DRAM latency.

### Scheduling Policies

- **FR-FCFS (First-Ready, First-Come-First-Served)**: prioritize ready
  requests.
- **FR-FCFS with write batching**: batch writes to reduce turnaround.
- **ATLAS, Hawkeye, Mockingjay**: ML-based scheduling for complex
  patterns.

## 4. HBM (High Bandwidth Memory)

**HBM** stacks DRAM dies vertically with through-silicon vias (TSVs):

- **3D stacking**: 4-16 DRAM dies stacked.
- **Wide interface**: 1024+ bits vs. DDR's 64 bits.
- **High bandwidth**: 1-4 TB/s (vs. DDR5's ~50-100 GB/s).
- **Low latency**: shorter interconnect.
- **Used in**: GPUs, AI accelerators, high-end CPUs.

HBM generations:

- **HBM1** (2013): 128GB/s per stack.
- **HBM2** (2016): 256GB/s per stack.
- **HBM2e** (2019): 3.6 Gbps per pin.
- **HBM3** (2022): 819 GB/s per stack.
- **HBM3e** (2024): further improvements.
- **HBM4** (expected 2025+): more bandwidth.

## 5. LPDDR for Mobile

**LPDDR (Low-Power DDR)** optimized for mobile/embedded:

- **Lower power**: aggressive power management.
- **Lower bandwidth**: narrower bus, lower data rate.
- **Package-on-package (PoP)**: DRAM stacked on SoC.

Used in smartphones, tablets, IoT.

## 6. Memory System Architecture

```
CPU Core
  ↓
L1/L2/L3 Cache
  ↓
Memory Controller
  ↓
DRAM/HBM (main memory)
```

Memory controller connects to:

- **Multiple channels**: parallel access to different DRAM ranks.
- **Ranks**: groups of DRAM chips sharing command bus.
- **Banks**: independent DRAM arrays for parallelism.

Channel interleaving distributes addresses across channels for bandwidth.

## 7. Performance Considerations

- **Bandwidth**: total data rate (channels × data rate × bus width).
- **Latency**: DRAM access latency (~50-100ns).
- **Refresh overhead**: ~5-10% of bandwidth lost to refresh.
- **Power**: DRAM is significant power consumer.

## 8. Emerging Technologies

- **GDDR**: Graphics DDR, higher bandwidth for GPUs.
- **HBM4**: next-gen HBM.
- **CXL (Compute Express Link)**: memory expansion, pooling.
- **NVM/PCM**: non-volatile memory (phase-change, resistive).
- **3D DRAM**: vertically stacked DRAM cells.

## 10. Worked Example: DDR5 Timing Parameters

DDR5-6400 (real standard) key timings:

```
tCL (CAS latency):    32 cycles = 10 ns
 tRCD (RAS to CAS):    32 cycles = 10 ns
tRP (row precharge):   32 cycles = 10 ns
tRAS (row active):     48 cycles = 15 ns
tRC (row cycle):       80 cycles = 25 ns
```

**Effective bandwidth calculation:**

```
Peak: 6400 MT/s × 64 bits / 8 = 51.2 GB/s per channel
Real-world: ~70-80% efficiency due to refresh, bank conflicts, read/write turnaround
Effective: ~35-40 GB/s per channel
```

A dual-channel DDR5-6400 system: ~70-80 GB/s effective — still far
below HBM3's ~1 TB/s per stack.

## 11. Memory Controller Architecture

The memory controller sits between CPU and DRAM:

```
CPU cores → L3 cache → Memory controller → DRAM channels
                                    ↓
                              Scheduling, refresh, ECC
```

**Key functions:**
- **Scheduling:** reorder memory requests to maximize row-buffer hits
  (FR-FCFS — first-ready, first-come-first-served).
- **Refresh:** DRAM cells leak — must be refreshed every ~64ms.
  Refresh steals bandwidth (~5-8% overhead).
- **ECC:** error-correcting codes detect/correct bit errors.
- **Power management:** DVFS for DRAM, self-refresh for idle.

**Memory-level parallelism (MLP):** issue multiple requests to
different banks/rows concurrently — hides latency. Modern controllers
support 10-20 outstanding requests per channel.

## 12. GDDR vs. DDR vs. HBM

| Type | Bus width | Speed | Bandwidth | Use case |
|---|---|---|---|---|
| DDR5 | 64-bit/channel | 6.4 GT/s | ~51 GB/s | Desktop/server |
| GDDR6X | 256-bit bus | 21 GT/s | ~1 TB/s | GPUs |
| GDDR7 | 256-bit bus | 32 GT/s | ~1.5 TB/s | Next-gen GPUs |
| HBM2e | 1024-bit (4 stacks) | 3.2 GT/s | ~460 GB/s/stack | AI/HPC |
| HBM3 | 1024-bit | 6.4 GT/s | ~819 GB/s/stack | AI training |
| HBM3e | 1024-bit | 9.6 GT/s | ~1.2 TB/s/stack | AI inference |

**GDDR** is optimized for graphics: wide bus, high clock, lower density.
**HBM** is optimized for bandwidth: narrow interface, high density,
3D stacking — but expensive and complex.

## 13. Emerging Memory Technologies

- **LPDDR5/5X:** mobile-optimized DDR — lower voltage (0.5–1.1V),
  on-package (PoP) or on-board. Powers smartphones/laptops.
- **HBM4:** next-gen HBM — 2048-bit interface, ~2 TB/s/stack, for
  Rubin-class GPUs (NVIDIA, 2025+).
- **CXL Memory:** DDR attached via CXL — coherent, poolable, disaggregated.
  Enables memory pooling across servers.
- **Processing-in-Memory (PIM):** logic in DRAM base die — compute
  where data lives. UPMEM, Samsung HBM-PIM, SK Hynix AiM.

## 14. Exercises

1. Calculate effective bandwidth for DDR5-5600 dual-channel with 75%
   efficiency. Compare to HBM3e single stack.
2. A memory controller has 8 channels, each supporting 16 outstanding
   requests. Max MLP? If each request is 64B, what's max in-flight data?
3. Refresh overhead is 5% for DDR5. If you halve refresh rate (higher
   temperature), what's the bandwidth gain? What's the reliability cost?
4. Design a memory hierarchy for a 100 GB working set: L1 (48KB), L2
   (1MB), L3 (32MB), DRAM (128GB). What fraction hits each level?

## 15. Memory Channel Architecture

Modern CPUs have multiple memory channels for bandwidth:

**Channel organization:**
- Each channel: 64-bit data bus + ECC + control.
- Channels can be populated independently.
- Interleaving spreads addresses across channels.

**Channel counts:**
- Desktop: 2 channels (dual-channel).
- Workstation: 4–8 channels.
- Server: 8–16 channels (EPYC: 12 channels, Xeon: 8 channels).

**Bandwidth scaling:**
- DDR5-6400 single channel: ~51 GB/s peak.
- 8-channel server: ~400 GB/s peak — approaching GPU HBM territory.

## 16. Rank and Bank Organization

**Rank:** set of DRAM chips sharing a chip-select — can operate
independently.

- Single-rank DIMM: 1 rank (16 chips for x64 + ECC).
- Dual-rank DIMM: 2 ranks — more capacity, slightly higher latency.

**Bank:** DRAM internal organization — each bank has independent
row buffer.

- 8 banks per chip (DDR4/DDR5).
- 16–32 banks (HBM).
- More banks = more parallelism, better row-buffer hit rate.

**Bank groups:** DDR5 introduced bank groups — 4 groups × 4 banks —
enabling more concurrent operations.

## 17. Refresh and Power Management

**Refresh:**
- DRAM cells leak — must refresh every ~64ms.
- Refresh steals ~5–8% of bandwidth.
- DDR5 uses per-bank refresh — refresh one bank while others operate.

**Power states:**
- **Active:** normal operation.
- **Idle:** lower power, faster wake.
- **Self-refresh:** DRAM refreshes itself, memory controller can sleep.
- **Power-down:** deepest sleep, slowest wake.

## 18. Exercises (continued)

5. A server has 12 DDR5-6400 channels. Max theoretical bandwidth?
   If efficiency is 75%, what's effective?
6. Single-rank vs. dual-rank DIMM: which has better latency? Which has
   better bandwidth?
7. Refresh overhead is 5%. If you use per-bank refresh (DDR5), what's
   the bandwidth gain vs. all-bank refresh (DDR4)?
8. Design a memory controller for 8 channels: how do you interleave
   addresses for maximum bandwidth?

## 18. Memory Channel Architecture

Modern CPUs have multiple memory channels for bandwidth:

**Channel organization:**
- Each channel: 64-bit data bus + ECC + control.
- Channels can be populated independently.
- Interleaving spreads addresses across channels.

**Channel counts:**
- Desktop: 2 channels (dual-channel).
- Workstation: 4–8 channels.
- Server: 8–16 channels (EPYC: 12 channels, Xeon: 8 channels).

**Bandwidth scaling:**
- DDR5-6400 single channel: ~51 GB/s peak.
- 8-channel server: ~400 GB/s peak — approaching GPU HBM territory.

## 19. Rank and Bank Organization

**Rank:** set of DRAM chips sharing a chip-select — can operate
independently.

- Single-rank DIMM: 1 rank (16 chips for x64 + ECC).
- Dual-rank DIMM: 2 ranks — more capacity, slightly higher latency.

**Bank:** DRAM internal organization — each bank has independent
row buffer.

- 8 banks per chip (DDR4/DDR5).
- 16–32 banks (HBM).
- More banks = more parallelism, better row-buffer hit rate.

**Bank groups:** DDR5 introduced bank groups — 4 groups × 4 banks —
enabling more concurrent operations.

## 20. Refresh and Power Management

**Refresh:**
- DRAM cells leak — must refresh every ~64ms.
- Refresh steals ~5–8% of bandwidth.
- DDR5 uses per-bank refresh — refresh one bank while others operate.

**Power states:**
- **Active:** normal operation.
- **Idle:** lower power, faster wake.
- **Self-refresh:** DRAM refreshes itself, memory controller can sleep.
- **Power-down:** deepest sleep, slowest wake.

## 21. Exercises (continued)

17. A server has 12 DDR5-6400 channels. Max theoretical bandwidth?
    If efficiency is 75%, what's effective?
18. Single-rank vs. dual-rank DIMM: which has better latency? Which has
    better bandwidth?
19. Refresh overhead is 5%. If you use per-bank refresh (DDR5), what's
    the bandwidth gain vs. all-bank refresh (DDR4)?
20. Design a memory controller for 8 channels: how do you interleave
    addresses for maximum bandwidth?

## 22. Emerging Memory Technologies

- **LPDDR5/5X:** mobile-optimized DDR — lower voltage (0.5–1.1V),
  on-package (PoP) or on-board. Powers smartphones/laptops.
- **HBM4:** next-gen HBM — 2048-bit interface, ~2 TB/s/stack, for
  Rubin-class GPUs (NVIDIA, 2025+).
- **CXL Memory:** DDR attached via CXL — coherent, poolable, disaggregated.
  Enables memory pooling across servers.
- **Processing-in-Memory (PIM):** logic in DRAM base die — compute
  where data lives. UPMEM, Samsung HBM-PIM, SK Hynix AiM.

## 23. Memory Controller Scheduling Policies

The memory controller's scheduler determines effective bandwidth:

- **FCFS (first-come-first-served):** simple, fair, but poor row-buffer
  hit rate.
- **FR-FCFS (first-ready, first-come-first-served):** prioritize
  requests to already-open rows — ~20–30% bandwidth improvement.
- **PAR-BS (parallelism-aware batching):** batch requests to same bank
  group, prioritize row hits — used in modern controllers.

**Bank-level parallelism:** requests to different banks can proceed
concurrently — the scheduler exploits this to hide latency.

## 24. Exercises (continued)

21. Calculate effective bandwidth for DDR5-5600 dual-channel with 75%
    efficiency. Compare to HBM3e single stack.
22. A memory controller has 8 channels, each supporting 16 outstanding
    requests. Max MLP? If each request is 64B, what's max in-flight data?
23. Refresh overhead is 5% for DDR5. If you halve refresh rate (higher
    temperature), what's the bandwidth gain? What's the reliability cost?
24. Design a memory hierarchy for a 100 GB working set: L1 (48KB), L2
    (1MB), L3 (32MB), DRAM (128GB). What fraction hits each level?

## 25. Memory Timing Parameters

**Key DDR5 timings (DDR5-6400):**

```
tCL (CAS latency):    32 cycles = 10 ns
tRCD (RAS to CAS):    32 cycles = 10 ns
tRP (row precharge):   32 cycles = 10 ns
tRAS (row active):     48 cycles = 15 ns
tRC (row cycle):       80 cycles = 25 ns
```

**Effective bandwidth:**

```
Peak: 6400 MT/s × 64 bits / 8 = 51.2 GB/s per channel
Real-world: ~70-80% efficiency due to refresh, bank conflicts, read/write turnaround
Effective: ~35-40 GB/s per channel
```

A dual-channel DDR5-6400 system: ~70-80 GB/s effective — still far
below HBM3's ~1 TB/s per stack.

## 26. Memory Controller Architecture

The memory controller sits between CPU and DRAM:

```
CPU cores → L3 cache → Memory controller → DRAM channels
                                    ↓
                              Scheduling, refresh, ECC
```

**Key functions:**
- **Scheduling:** reorder memory requests to maximize row-buffer hits
  (FR-FCFS — first-ready, first-come-first-served).
- **Refresh:** DRAM cells leak — must be refreshed every ~64ms.
  Refresh steals bandwidth (~5-8% overhead).
- **ECC:** error-correcting codes detect/correct bit errors.
- **Power management:** DVFS for DRAM, self-refresh for idle.

**Memory-level parallelism (MLP):** issue multiple requests to
different banks/rows concurrently — hides latency. Modern controllers
support 10-20 outstanding requests per channel.

## 27. Exercises (continued)

25. A memory controller has 8 channels, each supporting 16 outstanding
    requests. Max MLP? If each request is 64B, what's max in-flight data?
26. Refresh overhead is 5% for DDR5. If you halve refresh rate (higher
    temperature), what's the bandwidth gain? What's the reliability cost?
27. Design a memory hierarchy for a 100 GB working set: L1 (48KB), L2
    (1MB), L3 (32MB), DRAM (128GB). What fraction hits each level?
28. Compare DDR5-6400 dual-channel (~80GB/s) vs. HBM3e single stack
    (~1.2TB/s): what's the bandwidth ratio? When does each make sense?

## 9. Summary

- DRAM: capacitor-based, destructive read, needs refresh.
- DDR generations: DDR1-DDR5, increasing bandwidth/efficiency.
- DDR5: on-die ECC, higher density, lower voltage.
- Memory controller: scheduling, refresh, power management.
- HBM: 3D stacked DRAM, high bandwidth for GPUs/AI.
- LPDDR: low-power for mobile.
- Performance: bandwidth, latency, refresh overhead, power.
- Emerging: GDDR, HBM4, CXL, NVM, 3D DRAM.

## 28. DRAM Command Sequence: A Worked Example

A DRAM read is not a single operation — it is a protocol of commands.
Consider reading 64 bytes from a DDR5-6400 device (tCK = 1/6400 MHz
data rate → command clock tCK_c ≈ 1.5625 ns for the 3200 MHz command
rate):

```
1. PRE   — precharge the row currently open in the target bank
           (tRP ≈ 32 cmd cycles ≈ 10 ns) — skipped if row already closed
2. ACT   — activate (open) the row containing the target column
           (tRCD ≈ 32 cycles ≈ 10 ns before data can be read)
3. CAS   — issue the read command after tRCD
4. Data  — burst of 8 transfers on the 64-bit bus (BL8) begins
           after tCL (CAS latency) ≈ 32 cycles ≈ 10 ns
5. PRE/other — bank can be precharged after tRAS and before reuse
```

Total latency for an open-row hit: roughly tCL + transfer ≈ 10 ns + 1 ns.
For a row miss (closed or wrong row open): tRP + tRCD + tCL ≈ 30 ns.
This ~3× latency difference between row-buffer hits and misses is why
memory-controller scheduling (FR-FCFS) is worth 20–30% of system
bandwidth: it reorders the request queue so reads to already-open rows
execute first.

**Bank parallelism.** If requests target different banks, steps 1–4 can
proceed concurrently in each bank — 8–16 banks per DDR5 chip (4 bank
groups × 4 banks) means up to that many independent activate/read
streams. This is the physical basis of memory-level parallelism: issuing
N requests to N distinct banks can overlap their latencies almost
entirely.

## 29. Refresh Mathematics

DRAM cells leak charge; retention is guaranteed only if every row is
refreshed within the retention window (commonly 64 ms at 85 °C for
JEDEC-standard parts, longer at lower temperature). For a device with
32,768 rows per bank × 8 banks = 262,144 rows:

```
Required refresh commands: 262,144 rows / tREFI
(8192 rows per refresh interval → 32 refresh commands per 64 ms)
Time per refresh command: ~350 ns (tRFC)
Total refresh time: 32 × 350 ns ≈ 11.2 µs per 64 ms
Refresh overhead: 11.2 µs / 64 ms ≈ 0.0175%  (per-bank refresh)
```

Wait — that figure is the *command-time* floor; real overhead is higher
because each refresh command blocks its bank group for tRFC ≈ 350 ns and
the controller must schedule around it. Measured DDR5 refresh overhead
is typically quoted at ~2–4% of peak bandwidth (down from ~5–8% in
DDR4 thanks to per-bank and same-bank refresh). DDR5 same-bank refresh
lets one bank group refresh while another group serves reads — the
mechanism behind the improvement.

**Temperature dependence.** Retention roughly halves every ~10 °C
(Data-retention behavior is exponential in 1/T). At 95 °C versus 65 °C
the required refresh rate can be 4–8× higher — this is why server DIMMs
use temperature sensors (SPD hub, DDR5's on-DIMM temperature reporting)
to trigger faster refresh or throttle.

## 30. Error Correction: SECDED Worked Example

Standard ECC on a 64-bit data bus uses an extra 8 bits to form a
72-bit codeword with single-error-correct, double-error-detect (SECDED)
capability. The construction: 64 data bits + 7 Hamming parity bits for
single-error correction (covering 127 bits) + 1 overall parity bit for
double-error detection.

**Encoding (conceptual).** Bit positions that are powers of two hold
parity bits; each parity bit covers all positions whose index has that
bit set:

```
Position:  1   2   3   4   5   6   7   8   9  ...  72
         P1  P2 D1  P4 D2  D3  D4  P8 D5  D6 ... D64 P0
```

Parity P1 = XOR of all odd-position bits; P2 = XOR of bits at positions
2–3, 6–7, 10–11, ...; and so on. The final P0 is XOR of all 71 other
bits.

**Decoding.** On read: compute syndrome = XOR of parities; syndrome 0
means no error; nonzero syndrome is the binary index of the flipped bit
→ flip it. If P0 disagrees with the recomputed overall parity, a second
uncorrectable error exists → flag uncorrectable. Hardware cost: ~1–2%
of memory controller area; power overhead a few percent. This is why
server DIMMs are ECC and consumer DIMMs often are not.

## 31. DDR4 vs. DDR5 vs. HBM3e Comparison

| Property | DDR4-3200 | DDR5-6400 | HBM3e (per stack) |
|---|---|---|---|
| Data rate | 3200 MT/s | 6400 MT/s | 9.6 Gb/s/pin |
| Channel width | 64-bit (+8 ECC) | 32-bit sub-channels ×2 | 1024-bit pseudo-channel |
| Peak BW/channel | ~25.6 GB/s | ~51.2 GB/s (×2 sub-ch) | ~1.2 TB/s/stack |
| Banks/chip | 8 (4 bg × 2 in DDR4 terms) | 16 (4 bg × 4) | 32 pseudo-banks |
| Voltage | 1.2 V | 1.1 V | ~1.1 V |
| Refresh | all-bank | per-bank / same-bank | independent per pseudo-channel |
| Error correction | external ECC DIMM | on-die ECC + external | on-die ECC |
| Package | DIMM/SODIMM | RDIMM/UDIMM | 3D TSV stack (12–16 dies) |
| Typical latency | ~14 ns tCL | ~10 ns tCL | ~latency higher per bit, hidden by bandwidth |

The architectural shift in DDR5 is **sub-channeling**: each 64-bit
channel splits into two independent 32-bit sub-channels with separate
command/address paths, doubling bank-level parallelism without widening
the DIMM connector. HBM goes further — an entire memory "channel" is a
1024-bit interface into a silicon stack, which is why AI accelerators
put HBM next to the compute die rather than across a board.

## 32. Further Exercises

29. Given tCL = tRCD = tRP = 32 cmd cycles at 3200 MT/s, compute the
    minimum time to perform two reads to different rows in the same
    bank, versus two reads to the same open row.
30. A DDR5 system has 8 channels × 2 sub-channels. How many independent
    bank groups does it present? How does this compare to an equivalent
    HBM configuration for bank-level parallelism?
31. Using the retention rule-of-thumb (retention halves per ~10 °C),
    estimate how refresh rate changes between 55 °C and 85 °C operation.
    Which mitigation — faster refresh or lower voltage — is cheaper?
32. SECDED corrects any single-bit error. Show that two bit flips in
    positions 3 and 5 produce the same syndrome as a single error at
    position 6 — and explain why the overall parity bit is needed to
    *detect* this case rather than silently "correct" it.
