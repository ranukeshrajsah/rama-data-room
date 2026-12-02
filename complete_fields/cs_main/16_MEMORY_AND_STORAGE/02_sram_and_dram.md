---
title: "SRAM and DRAM: The Two Faces of Semiconductor Memory"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/02_sram_and_dram.md
document_type: document
last_reviewed: 2026-11-24
id: memstor-002
domain: memory_and_storage
subdomain: memory_devices
abstract: "A detailed comparison of static and dynamic random-access memory technologies — cell structure, fabrication, timing characteristics, power behavior, scaling limits, and the roles each plays in caches, main memory, and on-chip buffers."
keywords: "[SRAM, DRAM, 6T cell, 1T1C cell, refresh, sense amplifier, DDR, on-die ECC, row buffer, memory controller]"
agent: agent_systems
created: 2026-11-24
updated: 2026-11-24
version: 0.1
sources: "[\"Keeth et al., DRAM Circuit Design\", \"Rabaey, Digital Integrated Circuits\", \"ITRS/HBM and DDR5 JEDEC specifications\"]"
evidence_class: widely_accepted_practice
related: "[\"memstor-001\", \"memstor-003\", \"memstor-008\"]"
status: DRAFT COMPLETE
---

# SRAM and DRAM: The Two Faces of Semiconductor Memory

## 1. Introduction

Semiconductor memory divides into two dominant volatile technologies: SRAM (static RAM) and DRAM (dynamic RAM). The distinction is not marketing but physics — how a bit is stored, how it is read, and how long it can hold its charge. SRAM stores a bit as the stable state of a bistable circuit (typically six transistors per bit); DRAM stores a bit as charge trapped on a capacitor (typically one transistor and one capacitor per bit). These two cell structures create a trade-off space that maps directly onto the memory hierarchy: SRAM's speed and density-per-bit cost make it ideal for small, fast caches; DRAM's density and cost make it the substrate of main memory.

This treatise examines the circuit-level operation of both technologies, their timing and interface behavior (particularly the DDR family of DRAM standards), their power characteristics, and the roadmap challenges — capacitor scaling, row hammer, retention — that dominate modern memory engineering.

## 2. SRAM Technology

### 2.1 The six-transistor cell

A standard SRAM bit cell uses six transistors: four transistors form two cross-coupled inverters (a bistable latch) that hold the bit, and two access transistors connect the latch to the bitline pair when the cell is selected. The cross-coupled structure gives SRAM its name: as long as power is applied, the latch state is self-reinforcing and requires no refresh. Variants exist — 8T cells add read/write port separation for register files, 10T cells improve stability in low-voltage regimes, and single-ended cells reduce bitline count at the cost of sense complexity.

Because each cell is a full logic circuit, SRAM is built from the same CMOS processes as logic — often the same process node as the CPU it serves — enabling it to be placed on-die. This is why L1 caches can respond in ~4 cycles: the cache array is fabricated alongside the core logic with no off-die interconnect penalty.

### 2.2 Operation and timing

SRAM reads and writes are symmetric and fast. A read asserts the wordline, the selected cell drives the bitline pair differentially, and a sense amplifier (typically a regenerative latch-based sense amp) resolves the small voltage difference into a full-swing digital output. Write operations drive the bitlines to the desired values and turn on the access devices to overwrite the latch. Because the cell is regenerative, SRAM has no minimum access time for charge restoration — the sense amplifier completes the read, and the cell re-stabilizes on its own.

Key timing parameters include access time (typically <1 ns for L1 arrays in modern processes), cycle time (limited by bitline discharge and sense amp recovery), and standby current (dominated by leakage). Modern L1 caches use multiple banks and banking to sustain one access per cycle despite the multi-cycle sense-amp pipeline.

### 2.3 Variants and roles

SRAM appears throughout the system: on-die L1/L2/L3 caches, register files, TLBs, store buffers, and FIFO buffers in I/O controllers. Off-die SRAM exists in niche roles (battery-backed SRAM for firmware, some network buffers) but has been largely displaced by DRAM for main memory and flash for storage. Embedded SRAM in microcontrollers (often tens to hundreds of KB) is ubiquitous because it avoids the refresh overhead and interface complexity of DRAM.

SRAM scaling is constrained by the six-transistor cell area (~0.1–0.2 µm² in modern nodes) and by leakage current at low voltage thresholds. At advanced nodes, assist techniques (read/write voltage assist, negative bitline biasing) are required to maintain cell stability. The fundamental limit — SRAM needs roughly 100× the area per bit of DRAM — means caches can never hold more than a few percent of main-memory capacity at reasonable cost.

## 3. DRAM Technology

### 3.1 The one-transistor-one-capacitor cell

A DRAM cell stores a bit as charge on a capacitor accessed through an access transistor. To read, the wordline turns on the transistor, connecting the capacitor to a bitline. The capacitor's charge is tiny — a modern cell stores on the order of tens of femtocoulombs, representing a voltage difference of perhaps 100–200 mV against a reference bitline — far below a logic threshold. Therefore, the read cannot be destructive-free: connecting the cell to the bitline discharges it (the cell loses its charge), and a sense amplifier must detect and amplify the small differential before restoring the value.

This "destructive read" is DRAM's signature operation: every read must be followed by a restore (precharge and rewrite), and every cell must be periodically refreshed because leakage through the access transistor and dielectric slowly drains the capacitor. Retention times are on the order of tens to hundreds of milliseconds at room temperature, so every row must be refreshed roughly every 64 ms (the JEDEC standard window for DDR4/DDR5).

### 3.2 Organization: banks, rows, and the row buffer

DRAM is organized as an array of banks, each containing rows and columns. A read or write requires opening a row (activating the wordline, which connects all cells in the row to their bitlines — an operation called RAS or ACT), waiting for the sense amplifiers to resolve the row into the row buffer, then accessing columns within the open row (CAS). Subsequent accesses to the same row are fast "row hits"; switching rows requires precharging (closing the row) and is expensive. This row-buffer locality is why the memory controller and DRAM scheduling are critical: reordering requests to group accesses to the same bank and row ("row-buffer hits") dramatically improves effective bandwidth.

Modern devices use bank groups and pseudo-channels to expose more parallelism; a single DDR5 DIMM contains multiple ranks and banks, and a memory controller issues commands to many banks concurrently to sustain bandwidth.

### 3.3 The DDR interface family

Double Data Rate (DDR) DRAM transfers data on both clock edges, doubling the effective data rate. Each generation roughly doubled per-pin bandwidth while keeping the interface bus width at 64 bits (72 with ECC). DDR4 runs at 2133–3200 MT/s (17–25.6 GB/s per DIMM); DDR5 runs at 4800–8800 MT/s with on-die ECC and two 32-bit subchannels per DIMM. The interface is a synchronous parallel bus: command/address pins are shared, data pins are bidirectional, and timing is governed by strict setup/hold requirements managed by the memory controller and training sequences at boot.

Key timing parameters include tCAS (column access strobe latency), tRCD (row-to-column delay), tRP (row precharge time), and refresh interval tREFI. Modern systems expose these as "timings" in enthusiast overclocking, but in servers they are fixed by JEDEC profiles. On-die ECC in DDR5 adds an internal error-correcting code that catches single-bit errors before they reach the memory controller, reducing the need for host-side ECC DIMMs.

### 3.4 Refresh, retention, and data integrity

Refresh is managed by the memory controller issuing periodic refresh commands to every row within the 64 ms window. Refresh consumes bandwidth — roughly 5–8% of total DRAM bandwidth in DDR4/DDR5 — and its cost rises as density increases and retention margins shrink. Temperature strongly affects retention: cells at 85°C may retain data for far less than the 64 ms window, requiring reduced refresh intervals (e.g., 1x/2x/4x refresh) at high temperature or in "extended" temperature operation.

Row hammer is a disturbance failure mode: repeatedly activating a row can induce charge leakage in adjacent rows, flipping bits in victim rows. DDR4 mitigations include TRR (targeted row refresh) and increased refresh rates for "aggressor" rows; DDR5 adds more aggressive on-die mitigations (e.g., managed refresh, PRAC — per-row activation count). These are hardware-level reliability features invisible to software but critical for security (Rowhammer was demonstrated as a bit-flip primitive in DRAM).

## 4. Comparing SRAM and DRAM

| Property | SRAM | DRAM |
|---|---|---|
| Cell size | ~6 transistors, ~0.1–0.2 µm² | 1T1C, ~0.01–0.02 µm² (≈10× smaller) |
| Density | Low | High (dominates main memory) |
| Speed | <1 ns access, single-cycle | ~50–100 ns access, multi-cycle protocol |
| Power | Higher leakage, no refresh | Lower standby but refresh overhead |
| Volatility | Volatile | Volatile |
| Interface | Simple parallel bus, on-die | Complex synchronous protocol, off-die |
| Cost/bit | ~50–100× DRAM | Baseline for main memory |
| Refresh | None | Required every ~64 ms |
| Use | Caches, register files, buffers | Main memory, framebuffers, HBM stacks |

## 5. Emerging and Adjacent Technologies

### 5.1 High-Bandwidth Memory (HBM)

HBM stacks multiple DRAM dies vertically with through-silicon vias (TSVs), connecting to the logic die via a wide, short interconnect. Each HBM3 stack delivers ~819 GB/s in a package the size of a few square millimeters — far exceeding DDR5's ~50 GB/s per DIMM. HBM trades capacity for bandwidth and is dominant in GPUs and AI accelerators where bandwidth is the bottleneck.

### 5.2 LPDDR and mobile DRAM

Low-Power DDR (LPDDR) variants reduce I/O voltage and power through features like partial-array self-refresh and deeper sleep states. LPDDR5x is used in phones and ultrabooks where energy efficiency dominates over peak bandwidth.

### 5.3 Emerging memories

MRAM, ReRAM, PCM, and ferroelectric FETs (FeFET) are being explored as DRAM replacements offering non-volatility and higher density. None has yet displaced DRAM at scale, but MRAM is used in niche roles (e.g., last-level cache in some microcontrollers, non-volatile buffers). The "memory wall" — the growing gap between CPU speed and DRAM latency — continues to motivate research into processing-in-memory and near-memory compute.

## 6. System-Level Implications

### 6.1 Memory controllers

The memory controller (integrated into the CPU's memory controller hub or on the CPU die in modern systems) translates CPU requests into DRAM commands, schedules them across banks to maximize row-buffer hits, handles refresh, and performs error correction. Modern controllers implement sophisticated scheduling policies (FR-FCFS — first-ready, first-come-first-served) that prioritize row hits while preserving fairness.

### 6.2 ECC and reliability

Server-grade systems use ECC DRAM, adding 8 extra bits per 64-bit word (72-bit total) to detect and correct single-bit errors and detect double-bit errors. On-die ECC in DDR5 adds a second layer within the DRAM package. These are essential for data-center reliability where a single-bit flip can corrupt data or crash a system.

### 6.3 Power management

DRAM power is managed through multiple power states: active, idle, self-refresh, and deep power-down. LPDDR devices add package-level power management. The memory controller issues power-down commands during idle periods to save energy, and modern CPUs use per-bank power gating to reduce leakage in unused banks.

## 7. Worked Example: Why DRAM Needs a Whole Subsystem

Consider what a single 8-byte load from DRAM actually requires, because it explains why "memory" is a subsystem rather than a component. On a DDR5 system, the CPU issues a load that misses all caches. The miss goes to the memory controller, which must:

1. Translate the physical address into channel, rank, bank-group, bank, row, and column coordinates. A dual-socket server might have 8 channels × 2 ranks × 4 bank groups × 4 banks × 2 rows per bank-group of activation — the address bits select among hundreds of thousands of possible locations.
2. Check whether the target row is already open in the bank's row buffer. If not, issue a PRECHARGE to the currently open row, wait for it to complete (~tRP, tens of ns), then issue ACTIVATE to the target row (~tRCD, tens of ns). Only then can the column access proceed.
3. Issue the column READ command, wait for the data burst (BL16 on DDR5 — 16 beats of the data bus per access), and return the cache line over the on-package interconnect.

The row-buffer hit case — consecutive accesses to the same DRAM row — skips steps 2's precharge/activate entirely and can approach L3-cache-like latency (~40–60 ns). This is why memory controllers and DRAM schedulers reorder requests across banks: FR-FCFS (first-ready, first-come-first-served) scheduling prioritizes requests whose rows are already open, dramatically improving effective bandwidth on workloads with row locality. Row-buffer misses are the dominant source of DRAM latency variance, and why "random" access patterns to DRAM are so much slower than sequential ones even though both stream the same number of bytes.

The refresh requirement adds a second dimension. Every DRAM cell leaks charge; the controller must periodically read and rewrite every row (a REF command) before the charge decays below the sense-amplifier's detection threshold. Refresh is scheduled in the background but consumes both bandwidth (a refresh operation ties up a bank) and energy. LPDDR parts extend retention time to reduce refresh frequency; some server parts implement per-bank refresh so that banks not being actively accessed can be refreshed independently. The retention time distribution across cells is also why DRAM vendors bin parts by temperature and why "row hammer" — repeatedly activating one row to disturb adjacent rows — is a real security concern mitigated in hardware by TRR (target row refresh) logic.

## 8. System-Level Deep Dive: ECC, Patrol Scrub, and Power

### 8.1 ECC in practice

Server DRAM is almost universally ECC: each 64-bit channel word is stored with 8 check bits (72-bit wide DIMMs) so the controller can detect and correct single-bit errors and detect (but not correct) double-bit errors. The check is maintained on writes and verified on reads; a corrected error increments a counter visible via EDAC sysfs entries or vendor tools. Consumer desktops historically used non-ECC UDIMMs, but DDR5 client platforms increasingly ship with on-die ECC (OEDC) — ECC inside the DRAM package itself — which protects against internal cell failures without requiring wider DIMMs. The distinction matters: on-die ECC fixes errors before they leave the chip, invisible to the controller, while side-band ECC on the DIMM protects the data in flight across the channel.

### 8.2 Patrol scrub and demand scrub

Even with ECC, an uncorrectable multi-bit error is fatal to whatever data was in that cache line. Patrol scrub proactively reads every DRAM location on a schedule, verifies ECC, and if a correctable error is found, rewrites the line — preventing accumulation of multiple bit flips in the same line that would exceed ECC's correction capability. Linux exposes scrub control via EDAC drivers and vendor utilities; the scrub rate is a trade-off between background bandwidth consumption and the probability of a second failure landing before the first is fixed.

### 8.3 Power and thermal behavior

DRAM power splits into background power (refresh, leakage) and dynamic power (activations, reads, writes). DDR5's decision-feedback equalization (DFE) and on-DIMM temperature sensors let the memory controller adapt drive strength and timing per channel, closing timing margins that would otherwise require conservative settings. Thermal throttling of memory controllers is visible in server telemetry; a memory channel running near its thermal limit loses effective bandwidth well before it errors.

### 8.4 Why the cell physics still matters in 2026

Process scaling has made both cell types harder to manufacture: at advanced nodes, SRAM's six transistors per bit consume enormous leakage power per capacity, which is why L3 caches are "only" tens of megabytes rather than hundreds; DRAM's capacitor must hold charge against ever-leakier access transistors, pushing refresh rates up and retention margins down. This is the physical root of the "memory wall" — the hierarchy exists not because engineers prefer complexity, but because the physics of storing a bit reliably and reading it quickly impose contradictory demands that no single technology resolves. Every level in the pyramid — registers, SRAM caches, DRAM main memory, NAND flash, magnetic disk — is a different point in that trade-off space, and system performance is determined by how effectively data moves between them.

## 9. Exercises

1. **Cell-level analysis.** Sketch the 6T SRAM cell and the 1T1C DRAM cell side by side. For each, identify which transistors/capacitor dominate leakage and which dominate access speed. Explain why SRAM doesn't need refresh but DRAM does.

2. **Bank-parallelism calculation.** A DDR5 channel runs at 6400 MT/s (3200 MHz clock, double data rate) with a 64-bit bus and BL16 bursts. Compute the peak bandwidth per channel. If a workload issues only same-bank accesses, estimate the effective bandwidth penalty from bank conflicts and row-buffer misses, and explain how FR-FCFS scheduling recovers some of it.

3. **Refresh budget.** A DRAM device requires all rows refreshed every 64 ms (tREFI). If refresh occupies the bank for ~350 ns per refresh and a rank has 32k rows grouped into refresh groups, compute the fraction of time the rank spends refreshing and the effective bandwidth loss.

4. **ECC trade-off.** Compare a 72-bit ECC DIMM to a 64-bit non-ECC DIMM at the same density: what is the capacity overhead? Under what workload (read-mostly server vs. write-heavy scratch) does the overhead matter most?

5. **HBM vs. DDR5.** Using published typical numbers (DDR5 ~50–100 GB/s per channel multi-channel; HBM ~1–2 TB/s per stack), explain why GPUs use HBM despite higher cost per bit: what property of GPU workloads makes bandwidth-per-pin the binding constraint rather than capacity-per-dollar?

## 10. Conclusion

SRAM and DRAM are the two pillars of volatile semiconductor memory, each optimized for a different point in the hierarchy. SRAM's speed and on-die integration make it the substrate of caches; DRAM's density and cost make it the substrate of main memory. Their continued evolution — through process scaling, interface improvements (DDR5, HBM), and reliability features (on-die ECC, TRR, PRAC) — will determine whether the memory wall can be held at bay or whether fundamentally new technologies are needed. The next treatise examines how caches exploit SRAM to bridge the gap between processor speed and DRAM latency.
