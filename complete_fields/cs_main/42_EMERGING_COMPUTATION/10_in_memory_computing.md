---
id: em-010
title: "In-Memory Computing Architectures"
domain: "Emerging Computation"
subdomain: "Memory-Centric Computing"
abstract: "In-memory computing architectures: processing-in-memory (PIM), compute-in-memory (CIM), memory-centric architectures, 3D stacking, and overcoming the memory wall through computation near data."
keywords: ["in-memory computing", "PIM", "CIM", "processing-in-memory", "compute-in-memory", "memory wall", "3D stacking", "HBM-PIM", "near-memory computing"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.3"
sources:
  - "Wulf & McKee, 'Hitting the memory wall' (1995)."
  - "Mutlu et al., 'Processing data where it makes sense' (2019)."
  - "Ke et al., 'Near-memory processing' (2019)."
  - "Sebastian et al., 'Memory devices and applications for in-memory computing' (2020)."
verification_status: "unverified_draft"
evidence_class: "experimentally_demonstrated"
related: ["em-002", "em-006", "em-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/42_EMERGING_COMPUTATION/10_in_memory_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# In-Memory Computing Architectures

## 1. The Memory Wall: Quantifying the Problem

In 1995, Wulf and McKee observed that processor speed was growing roughly twice as fast as DRAM latency, so the fraction of time a CPU spent stalled waiting for memory was increasing without bound — the "memory wall." Four decades later the wall is steeper than ever:

- A modern GPU core issues one FMA per clock, requiring 2 bytes of weight traffic per operation at minimum. With ~10^13 FLOP/s throughput and DRAM bandwidth of ~1–3 TB/s, arithmetic intensity (FLOPs per byte) must exceed ~3000 for the machine to be compute-bound rather than memory-bound.
- Energy tells the same story more starkly. Moving one 64-bit word from DRAM costs roughly 100–1000× more energy than performing one arithmetic operation on it. For large-model inference, 60–90% of total energy is spent not on computation but on moving weights and activations.
- Dennard scaling ended around 2005; clock frequencies plateaued and multicore scaling hit the same wall. The industry's response — cache hierarchies, HBM, tensor cores — is incremental; the structural fix is to move computation toward the data.

In-memory computing (IMC) is the umbrella term for any architecture that relocates computation from a separate processor into or adjacent to the memory array. The field splits along two axes: *where* (inside the array vs. near it) and *how* (analog physics vs. digital logic). A precise taxonomy matters because the trade-offs differ sharply.

### 1.1 The spectrum of proximity

| Location | Name | Latency saved | Flexibility |
|---|---|---|---|
| Inside the memory array | In-memory / CIM | Maximum | Lowest (physics-determined ops) |
| Between banks and interface | Near-memory | High | Medium |
| In the logic die of a 3D stack | Logic-base / 3D PIM | Medium-high | High |
| In the host SoC near controllers | Near-memory processing (NMP) | Medium | High |
| At the storage device | Processing-in-storage | Medium | Medium |

## 2. Processing-in-Memory (PIM)

### 2.1 Definition and placement taxonomy

PIM adds processing capability to a memory subsystem. Three placements exist:

- **Near-memory**: a small programmable core sits between DRAM banks and the memory controller (e.g., on the logic die of HBM or beside LPDDR channels). It sees all traffic and can filter, aggregate, or transform data before it crosses the expensive external bus. UPMEM and Samsung HBM-PIM are commercial examples.
- **In-memory**: logic is distributed inside the array itself — sense amplifiers gain arithmetic capability, or banks include compute units. This maximally reduces data movement but complicates the memory's core job (refresh, timing).
- **Near-storage**: computation on or near SSDs/SSDs' controllers, exploiting that storage bandwidth, not just DRAM, is a bottleneck for data-intensive workloads (graph analytics, large joins, ML training on datasets that don't fit in RAM).

### 2.2 Memory technologies as compute substrates

Different memory technologies have different physics, hence different IMC capabilities:

- **DRAM-PIM**: Dense, cheap, volatile; read destructively (needs restore), refresh overhead; best suited to near-memory processing because in-array analog compute is hard when every read disturbs the cell.
- **ReRAM/RRAM-PIM**: Resistive cells store conductance; Ohm's law and Kirchhoff's laws perform matrix-vector multiplication natively in crossbar arrays (see §3). Non-volatile, but suffers device variability and limited endurance for frequent writes.
- **Flash-PIM**: Charge-trap cells; computation limited to simple accumulation or pattern matching inside the array; attractive because SSDs already dominate cold storage capacity.
- **MRAM-PIM**: Magnetic tunnel junctions give fast, non-volatile, low-power cells; emerging as a candidate for dense IMC arrays.
- **SRAM-PIM**: Fastest, most reliable, but area-hungry; used in accelerators and caches where density matters less.

## 3. Compute-in-Memory (CIM): Analog Crossbar Arrays

The most radical IMC variant performs computation *with the physics of the memory device itself*. A resistive crossbar array implements matrix-vector multiplication in a single step:

Consider an $M \times N$ array where each crosspoint stores a conductance $G_{ij}$ proportional to a weight $w_{ij}$, input voltages $V_j$ are applied to columns, and row currents are summed by Kirchhoff's current law:

$$I_i = \sum_{j=1}^{N} G_{ij} V_j = \sum_{j=1}^{N} w_{ij} V_j \cdot g_{scale}.$$

The entire $N$-term dot product happens in parallel, in one analog operation, with energy dominated by charging the column wires — not by arithmetic. This is the physical basis of memristive neural accelerators and is covered in depth in `em-006`.

### 3.1 Accuracy, noise, and the digital fallback

Analog CIM faces three physics-level problems:

- **Device variability**: each $G_{ij}$ differs from its programmed value by a few percent (process variation, cycle-to-cycle noise). For neural-network weights this is tolerable — networks are robust to weight noise — but it breaks exact arithmetic workloads.
- **Read noise and sneak paths**: current summation includes leakage through unselected cells; techniques like half-select schemes and nonlinear selectors mitigate this.
- **Precision**: analog conductances give ~4–8 effective bits; high-precision workloads must either accept it or use digital CIM.

Digital CIM keeps computation in the array but uses ordinary digital logic: bit-serial accumulators in each sense amplifier, content-addressable memory (CAM) for pattern matching, or in-bank arithmetic units. It sacrifices the elegance of analog physics for determinism and precision.

## 4. 3D Stacking and the Memory Hierarchy Reimagined

3D integration — TSVs (through-silicon vias), hybrid bonding, and wafer-on-wafer stacking — changes the IMC calculus by collapsing the physical distance between memory and logic:

- **HBM (High Bandwidth Memory)**: stacks of DRAM dies bonded to a logic base die via TSVs; delivers ~1–3 TB/s per stack. Samsung's **HBM-PIM** (Aquabolt) places programmable near-bank compute units inside each DRAM layer, targeting operations like ReLU and accumulation *inside* the refresh cycle — exploiting that DRAM banks are idle ~50% of the time waiting for refresh. SK Hynix **AiM** (Accelerator-in-Memory) and Micron's **Automata** pursue similar designs.
- **Hybrid bonding**: copper-to-copper bonding at sub-micron pitch enables far denser vertical interconnect than TSVs, making monolithic 3D stacks practical.
- **Logic-in-memory**: the base die of a 3D stack hosts compute (e.g., ARM cores, NPUs) that sit microns from DRAM banks rather than centimeters away on a motherboard. UPMEM's DRAM-PIM modules and several research prototypes use this placement.
- **Near-storage / computational storage**: SmartSSDs and computational storage drives place FPGA or fixed-function engines inside the storage enclosure; Microsoft, Samsung, and researchers have demonstrated graph analytics and database filters running at storage bandwidth.

The hierarchy is no longer "memory far from compute" but a continuum: register file → SRAM → DRAM → HBM base die → storage, each level offering a different compute-capability/energy/latency point.

## 5. Programming Models and System Integration

IMC's hardest unsolved problem is software. Unlike a GPU — one ISA, one memory model — IMC hardware is heterogeneous: each vendor's PIM units have different capabilities, precision, and access patterns. Approaches:

- **Kernel offload**: annotate hot loops (vector ops, reductions, matrix multiplies) for PIM execution; compilers partition work between host and PIM units. Samsung's HBM-PIM exposes a standard C-like API; academic systems use OpenMP-like pragmas.
- **Transparent offloading**: runtime profiles memory traffic and migrates eligible kernels automatically; requires deep hardware introspection.
- **Dataflow programming**: graph-based models (TensorFlow, ONNX) map naturally onto arrays of processing elements, but mapping to *physical* memory layout remains manual.
- **Persistent memory frameworks**: systems like SNIA's computational storage API standardize how host code dispatches work to storage/PIM devices.

## 6. Commercial and Research Landscape

| Product | Vendor | Type | Status |
|---|---|---|---|
| HBM-PIM (Aquabolt) | Samsung | Near-bank PIM in HBM3 | Commercial (2022+) |
| AiM | SK Hynix | Accelerator-in-memory | Commercial sampling |
| Automata | Micron | Processing-in-memory | Product line |
| UPMEM PIM | UPMEM (France) | DRAM-PIM DIMMs | Commercial |
| MX-CIM / ReRAM crossbars | Academic | Analog CIM | Research |
| Computational storage (SmartSSD) | Samsung/Xilinx | Near-storage | Commercial |

## 7. Applications

- **AI inference**: matrix-vector multiplication dominates transformer and CNN inference; analog CIM crossbars can perform it at ~100× lower energy, making large-model inference feasible on edge devices.
- **Databases and analytics**: scans, joins, and aggregations are memory-bandwidth-bound; PIM filters and reduces rows in memory, cutting data movement by orders of magnitude.
- **Graph processing**: random-access neighbor lookups thrash caches; near-memory processing keeps traversals local.
- **Scientific computing**: stencil codes and sparse operations benefit when each memory bank owns a slice of the computation.
- **Cryptography**: AES and hashing are bit-manipulation-heavy; digital PIM units can accelerate them as side tasks.

## 8. Honest Maturity Assessment

In-memory computing is **experimentally demonstrated and entering early commercialization**. Samsung HBM-PIM is shipping in products; analog CIM chips exist in research fabs and a few startups; computational storage is commercially available. But the field is far from displacing GPUs for general-purpose computing:

- **Programming remains the bottleneck**: there is no CUDA-for-PIM; every deployment requires custom kernel work.
- **Analog CIM precision limits** it to ML inference, not general computing.
- **Economics**: DRAM vendors can add PIM cheaply because the logic die is already there; novel memory technologies (ReRAM) must justify manufacturing cost against entrenched DRAM/NAND.
- **Realistic role**: IMC will likely be a *complement* — accelerators for bandwidth-bound kernels inside heterogeneous systems — rather than a replacement for von Neumann architectures.

## 9. Exercises

1. Compute the arithmetic intensity threshold for a GPU with 100 TFLOP/s FP16 and 2 TB/s memory bandwidth; determine whether a transformer layer is compute- or memory-bound.
2. Derive Kirchhoff's-law matrix multiplication for a crossbar: show $I_i = \sum_j G_{ij} V_j$ and estimate energy per MAC versus a digital 8-bit MAC.
3. Design a half-select scheme for a memristive crossbar that suppresses sneak-path currents; sketch the voltage patterns for read, write-0, and write-1.
4. Compare near-memory vs. in-memory placement for a database scan workload: list data items that must move in each case and estimate bandwidth savings.
5. Analyze why DRAM-PIM exploits the refresh idle window: derive the duty cycle of a bank that refreshes every 64 ms with a 350 ns refresh burst.

## 10. Summary

In-memory computing relocates computation toward data to overcome the memory wall, which has worsened as processor-memory performance ratios diverge. PIM adds programmable cores near or inside memory; CIM uses the physics of resistive arrays to perform matrix multiplication in a single analog step; 3D stacking (HBM-PIM, hybrid bonding, logic-in-memory) collapses the physical gap. Commercial products exist for AI inference, databases, and storage offload, but programming models, analog precision, and ecosystem maturity remain immature. IMC is a demonstrated, commercially emerging complement to von Neumann systems, strongest where bandwidth-bound kernels dominate.

## 11. Detailed PIM Architecture Case Studies

### 11.1 Samsung HBM-PIM (Aquabolt)

Samsung's HBM-PIM places a programmable RISC-V-based compute unit inside the logic die of each HBM3 stack, with direct access to the DRAM banks on the same package. Each bank group gets a PIM core that can execute vector operations — accumulation, ReLU, comparison — directly on bank data during idle windows. The critical trick: DRAM banks must periodically refresh (~every 64 ms), during which they are unavailable for ~350 ns; HBM-PIM schedules compute into these refresh gaps, making the "free" compute nearly invisible to the host. Programming is exposed as a C-like API where kernels specify bank-aligned buffers; the host issues PIM commands through an MMIO-like interface. Real deployments target recommendation models and embedding lookups where gather-heavy memory access dominates.

### 11.2 UPMEM PIM

UPMEM takes the DRAM-PIM approach to the DIMM level: each DRAM chip carries a small programmable core (a Tensilica-derived DSP core) with direct access to its own banks. A server can host hundreds of PIM-enabled DIMMs, each acting as an independent processing element with its own address space. The programming model is explicitly data-parallel — partition data so each DIMM owns a slice, run kernels locally, combine results over the host bus. UPMEM demonstrated orders-of-magnitude speedups for bandwidth-bound kernels (vector ops, histogram, search) but requires significant software restructuring: the programmer must think in "memory-partitioned" terms.

### 11.3 Analog CIM accelerators (research)

Companies and labs pursuing analog CIM (ReRAM, PCM, FeFET crossbars) target the extreme end: matrix-vector multiplication in a single analog step. Research chips have demonstrated ~100× energy advantage over digital for CNN inference, but face the precision wall (~4–8 bits), device variability requiring calibration, and the lack of a software ecosystem. The realistic near-term role is inference-only acceleration inside hybrid systems, not general-purpose compute.

## 12. The Memory Wall Quantified: A Worked Example

Consider GPT-class transformer inference: a 70B-parameter model in INT8 requires ~70 GB of weights. For each generated token, every weight must be read once — 70 GB of DRAM traffic per token. At HBM bandwidth of ~3 TB/s, the theoretical minimum time per token is ~23 ms → ~43 tokens/s ceiling *if* compute were free. Real systems achieve ~10–30 tokens/s because compute and memory contend.

Now imagine the weights resident in a memristive CIM array: the matrix-vector product happens in-place at ~pJ per MAC. The energy for one token's inference drops from ~700 J (70 GB × ~10 pJ/bit DRAM access) to ~1 J — a ~1000× improvement in the memory-bound regime. This is the pitch for CIM: not faster FLOPs, but *eliminating the data movement that dominates energy*.

The catch is precision and programmability: a 70B model doesn't fit in any current analog array, INT8 weights must be mapped to ~4–6-bit conductance states (losing accuracy unless retrained), and programming a new model takes hours. CIM wins where the workload is fixed, quantized, and inference-dominated — a narrow but valuable niche.

## 13. Programming Models: The Real Bottleneck

The deepest unsolved problem in IMC is not hardware but software. Compare:

- **GPU**: one ISA, one memory model, mature toolchain (CUDA, ROCm); a programmer writes once, runs everywhere.
- **PIM/CIM**: each vendor's units have different capabilities, precision, and access patterns; no standard ISA; the "right" partition depends on data layout and kernel structure.

Emerging approaches:

- **ISA extensions**: proposals to add PIM instructions to RISC-V or ARM (e.g., load/store-and-compute, reduction intrinsics) so existing compilers can target PIM.
- **Runtime offloading**: profile memory traffic, identify bandwidth-bound kernels, migrate them transparently; requires deep hardware introspection and is fragile across vendors.
- **Domain-specific languages**: frameworks that express computation in terms of "data placement" rather than threads — e.g., "this reduction runs where the data lives."
- **Standardization efforts**: SNIA's computational storage API, CXL-based memory pooling, and the UALink/CXL ecosystem are slowly creating the abstractions IMC needs.

Until a "CUDA for PIM" emerges, IMC deployment remains bespoke engineering — viable for hyperscalers with dedicated teams, impractical for general developers.

## 14. Energy and Performance Comparisons

| Workload | Von Neumann GPU | HBM-PIM | Analog CIM | Winner |
|---|---|---|---|---|
| Transformer inference (70B) | ~700 J/token | ~300–500 J | ~1 J (ideal) | CIM |
| Database scan/join | Memory-bound | ~5–10× faster | N/A | PIM |
| Graph traversal | Cache-thrashing | ~3–5× faster | N/A | PIM |
| Training (backward pass) | Compute-bound | Marginal | Poor precision | GPU |
| General-purpose code | Baseline | ~1× | N/A | GPU |

IMC wins where memory bandwidth is the bottleneck; it loses where compute flexibility or precision matters.

## 15. Future Directions

- **CXL-based memory pooling**: Compute Express Link enables memory devices to be shared and pooled across hosts; future CXL devices may include compute, blurring host/device boundaries.
- **Processing-in-storage at scale**: computational storage drives (SmartSSD, NGD) putting FPGAs inside SSD enclosures; emerging for database offload and AI preprocessing.
- **Analog CIM for edge AI**: ReRAM/FeFET crossbars targeting always-on inference in wearables and IoT where energy is paramount.
- **Hybrid digital-analog**: digital CIM (in-array logic) for precision-critical ops, analog for tolerant ops — the likely production compromise.
- **Standardization**: CXL, UALink, and SNIA APIs are slowly creating the interoperability layer IMC needs to escape bespoke deployments.

## 16. Additional Exercises

6. Model the refresh-idle duty cycle for HBM-PIM: if refresh occurs every 64 ms and takes 350 ns per bank, what fraction of bank time is available for PIM compute? How does this scale with bank count?
7. Estimate the energy for a 70B-parameter model inference: DRAM traffic vs. compute energy; determine the memory-bound fraction.
8. Design a PIM kernel for a database scan: specify which operations run in memory, which return to host, and estimate bandwidth savings.
9. Compare analog CIM vs. digital CIM for a CNN layer: precision requirements, energy per MAC, and accuracy impact.
10. Analyze the CXL memory-pooling model: how might future CXL devices integrate compute, and what programming abstractions are needed?
11. Evaluate the "free compute during refresh" claim for HBM-PIM: is the PIM compute truly free, or does it compete with refresh bandwidth?
12. Design a hybrid IMC system: specify which layers run on analog CIM, which on digital PIM, and which on GPU for a transformer inference workload.

## 17. PIM vs. CIM vs. NMP: Precise Terminology

The literature uses overlapping terms; precision matters:

- **Processing-in-memory (PIM)**: compute capability added *inside* or *immediately adjacent to* the memory array — includes both near-bank cores and in-array analog compute. Broadest term.
- **Compute-in-memory (CIM)**: specifically the *analog* paradigm where the memory device's physics (conductance, charge) performs the operation — ReRAM crossbars, DRAM charge-domain compute, flash analog accumulation. Narrower and more radical.
- **Near-memory processing (NMP)**: a programmable core placed between memory and its controller — sees all traffic but doesn't live inside the array. Examples: UPMEM's per-DIMM cores, HBM-PIM's bank-group units, computational storage FPGAs.
- **Processing-in-storage**: compute on or near the storage device (SSD, HDD) — targets cold data and bandwidth-bound scans, not latency-sensitive workloads.
- **In-storage / computational storage**: same as above; the SNIA API standardizes the host interface.

A useful mental model: CIM is the most aggressive (physics does the math), PIM is the umbrella (hardware near data computes), NMP is the pragmatic middle (programmable cores near banks), and processing-in-storage extends the idea to the slowest tier. Each trades flexibility for data-movement savings differently — CIM maximally eliminates movement but minimally programmable; NMP is fully programmable but still moves data to the compute core within the package.

## 18. Why the Memory Wall Persists Despite Caches

Caches mitigate but do not solve the memory wall:

- **Capacity**: a 70B model's weights (~70 GB) vastly exceed any cache; every token generation streams them from DRAM/HBM.
- **Bandwidth vs. latency**: caches fix latency for *reused* data; model weights are used once per token — streaming, not caching, is the bottleneck.
- **Energy asymmetry**: even when caches hit, the energy hierarchy is brutal — register access ~1 fJ, SRAM ~10 fJ, DRAM ~100–1000 pJ per bit. Moving data down the hierarchy costs exponentially more.

IMC attacks the wall by making the *slowest, highest-capacity* tier (DRAM, storage) do work in place, rather than trying to make data faster. It is a structural fix, not an incremental one — which is why it attracts serious investment despite programming difficulties.
