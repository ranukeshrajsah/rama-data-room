---
id: em-002
title: "Analog and In-Memory Computing"
domain: "Emerging Computation"
subdomain: "Physics-Based Computing"
abstract: "Analog computing and in-memory computing: computing with physical quantities, resistive RAM crossbar arrays for matrix multiplication, and the potential for orders-of-magnitude energy efficiency gains."
keywords: ["analog computing", "in-memory computing", "PIM", "processing-in-memory", "crossbar array", "memristor", "ReRAM", "matrix multiplication"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.2"
sources:
  - "Mead, 'Analog VLSI and Neural Systems' (1989)."
  - "Ielmini & Wong, 'In-memory computing with resistive switching devices' (2018)."
  - "Sebastian et al., 'Memory devices and applications for in-memory computing' (2020)."
  - "Chakraborty et al., 'A survey on analog computing: Past, present and future' (2020)."
verification_status: "unverified_draft"
evidence_class: "experimentally_demonstrated"
related: ["em-006", "em-010", "em-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/42_EMERGING_COMPUTATION/02_analog_computing.md
document_type: document
last_reviewed: 2026-11-24
---

# Analog and In-Memory Computing

## 1. The Case for Computing with Physics

Digital computing rests on a peculiar abstraction: all information is quantized into bits, and every operation is a sequence of Boolean logic gates evaluated at discrete clock ticks. This abstraction bought us programmability, noise immunity, and a manufacturing ecosystem, but it exacts a price that has grown with every technology node: the energy cost of *moving* data vastly exceeds the energy cost of *transforming* it.

Analog and in-memory computing attack this cost from two directions:

- **Analog computing** exploits the fact that physical quantities — voltage, current, charge, resistance — obey the same mathematical laws as the problems we want to solve. A capacitor integrates current exactly as an integrator solves $dx/dt = u$. A resistor network solves Kirchhoff's equations, which are linear systems. The computation happens *continuously and in parallel* in the physics itself, with no clock, no instruction fetch, and no data movement.
- **In-memory computing** keeps the digital paradigm but relocates computation into or adjacent to memory arrays, so that data never crosses the expensive memory bus. When combined with analog device physics (resistive RAM crossbars), in-memory computing achieves matrix multiplication in a single physical step.

The two are complementary: analog computing is the older, broader idea; in-memory computing is the modern, manufacturable instantiation, currently dominated by resistive-memory crossbar arrays for neural-network inference.

## 2. Analog Computing: History and Revival

### 2.1 The analog era

Analog computers were the precision instruments of the early twentieth century. Vannevar Bush's differential analyzer (1931) solved ordinary differential equations by mechanically integrating with rotating disks and torque amplifiers — it predicted artillery trajectories and guided dam design. Electronic analog computers using op-amps followed: integrators (capacitor feedback), summers (resistive networks), and function generators solved coupled ODEs in real time, orders of magnitude faster than early digital machines for continuous problems.

The slide rule was analog computing distilled to wood and celluloid: logarithms turn multiplication into addition by exploiting the linear geometry of the log scale. Every carpenter's rule and every engineer's nomograph was analog computation.

Digital computers won because they were *programmable* and *reconfigurable* — the same hardware could do anything — while analog computers were wired for a specific problem. Digital also won on precision: analog noise accumulates, temperature drifts, component tolerances limit accuracy to ~0.1–1% at best.

### 2.2 Why analog is back

Three forces revived analog computation:

1. **Energy**: a digital MAC at 7nm costs ~0.5–5 pJ; an analog multiply performed by a memristor crossbar costs ~femtojoules per operation — three to four orders of magnitude less.
2. **Parallelism**: analog operations are continuous and simultaneous; a crossbar array computes an entire matrix-vector product in one step rather than $N$ sequential MACs.
3. **Physics matching**: many scientific and ML workloads are inherently analog — differential equations, optimization landscapes, probabilistic inference — and map naturally onto physical dynamics.

### 2.3 Modern analog computing modalities

- **Memristive crossbars** (the dominant approach): see §4.
- **Oscillator-based computing**: coupled oscillators synchronize to solve optimization problems (Ising machines, MAX-CUT). See `em-013` for physical and unconventional computing.
- **Quantum and quantum-inspired analog**: continuous-variable quantum computing is analog in spirit; quantum annealers solve optimization by physical ground-state search.
- **Photonic analog**: optical interference computes matrix multiplication at light speed; see `em-003`.
- **Mechanical / fluid analog**: microfluidic logic, mechanical computing — niche but physically real.

## 3. The Physics of Analog Computation

Understanding why analog computing is efficient requires understanding what digital computation wastes.

### 3.1 Where digital energy goes

A digital multiply-accumulate unit at advanced nodes spends energy in:

- **Switching transistors**: charging and discharging gate capacitances (~50% of dynamic power).
- **Clock distribution**: the clock tree toggles every flip-flop every cycle whether or not data changes.
- **Data movement**: reading operands from registers/SRAM, writing results back; at the memory wall this dominates (~60–90% of system energy).
- **Control logic**: instruction decode, pipeline management, branch prediction.

An analog computation replaces all of this with a physical process governed by device equations. In a memristor crossbar, the "instruction" is a voltage pattern applied to input wires; the "computation" is Ohm's law $I = GV$ and Kirchhoff's current law $\sum I_{in} = \sum I_{out}$ at each node; the "result" is the current measured at output wires. There is no clock, no instruction fetch, no data movement — the physics *is* the algorithm.

### 3.2 The energy argument quantified

For a matrix-vector product $y = Wx$ with $W \in \mathbb{R}^{M \times N}$:

- **Digital**: $2MN$ memory accesses (read $W$, read/write $x$, read/write $y$) plus $MN$ MACs. At 8-bit precision, ~2 pJ per MAC and ~20 pJ per 64-byte cache line transfer, total energy ~$MN(2 + 40)$ pJ.
- **Analog crossbar**: $N$ input voltages, $M$ output current measurements, and $MN$ physical devices that consume only leakage and charging energy. Reported energies are ~10–100 fJ per MAC equivalent — 10–1000× less.

The catch: analog results have noise and limited precision, so analog wins are real for error-tolerant workloads (neural networks) but not for exact arithmetic.

### 3.3 Noise, precision, and the fundamental trade-off

Analog computation trades precision for energy and speed. Sources of error:

- **Thermal noise**: Johnson-Nyquist noise sets a fundamental floor on any resistive computation at temperature $T$: voltage noise spectral density $4kTR$.
- **Device variation**: each memristor's conductance differs from nominal by process variation and programming noise — typically 1–10%.
- **Sneak paths**: in crossbar arrays, current leaks through unselected cells, corrupting measurements.
- **ADC/DAC overhead**: converting between analog and digital domains costs energy and adds quantization noise; peripheral circuitry can dominate total energy for small arrays.

The resolution of this trade-off is workload-dependent. Neural networks tolerate ~8-bit weights and activations and are robust to random noise; scientific computing requiring double precision cannot use analog cores directly.

## 4. In-Memory Computing: The Crossbar Architecture

### 4.1 The memristor device

A memristor is a two-terminal device whose resistance depends on the history of applied voltage — a "memory resistor." The canonical model (Strukov et al., 2008) describes a TiO₂ thin film with an oxygen-vacancy-drift mechanism:

$$\frac{dw}{dt} = \mu_v \frac{R_{ON}}{D} I(t), \qquad R(w) = R_{ON}\frac{w}{D} + R_{OFF}\left(1 - \frac{w}{D}\right)$$

where $w$ is the boundary position between the high-resistance and low-resistance regions, $D$ is the device length, and $R_{ON}/R_{OFF}$ are the endpoint resistances. Programming a memristor means applying voltage pulses to move $w$; reading means measuring conductance at low voltage. Other memristive technologies include phase-change memory (PCM), conductive-bridge RAM (CBRAM), and ferroelectric RAM (FeRAM).

### 4.2 The crossbar as a matrix

An $M \times N$ crossbar has memristors at every row-column intersection. Applying input voltages $V_j$ to columns produces row currents:

$$I_i = \sum_{j=1}^{N} G_{ij} V_j$$

By Ohm's law at each column node and Kirchhoff's current law at each row node, this is exactly a matrix-vector product. A single analog "read" cycle computes $MN$ multiplications and $M(N-1)$ additions simultaneously — the entire operation is one physical event.

To compute a full matrix-matrix product $Y = WX$, one applies each column of $X$ as a voltage vector in sequence and measures the corresponding column of $Y$; the array performs $M$ dot products per input vector, $N$ vectors total.

### 4.3 Peripheral circuitry and the real cost

The crossbar is only part of the system. Each input needs a DAC (or direct voltage drive), each output needs a current measurement (transimpedance amplifier + ADC). For small arrays, peripheral circuitry dominates energy and area; for large arrays, the crossbar dominates. Practical designs tile many small crossbars with shared peripherals, or use time-multiplexing to amortize ADC cost.

### 4.4 Programming the weights

Writing $MN$ analog conductances precisely is the manufacturing bottleneck. Approaches:

- **Iterative write-verify**: apply pulses, measure, correct — slow but accurate.
- **Closed-loop programming**: on-chip feedback during write.
- **Variation-aware training**: train the neural network with simulated device noise so the final weights are robust to programming error.
- **Fixed conductance + digital scaling**: store weights at fixed conductance levels and do scaling digitally.

## 5. Computing Paradigms in Memory

In-memory computing spans three abstraction levels:

### 5.1 Boolean / logic-in-memory

Compute Boolean functions inside the memory array using the physics of the storage cells themselves. Content-addressable memories (CAMs) match patterns in parallel; DRAM-based compute uses row-buffer operations for bitwise logic. This is digital, deterministic, and compatible with existing memory technologies but offers limited speedup — the array still does one operation per cycle, just without data movement.

### 5.2 Analog CIM

The memristor crossbar approach of §4. Operations are matrix-vector multiplication, convolution (via im2col or dedicated crossbar layouts), and simple nonlinear functions (sigmoid via device I-V characteristics). Precision is ~4–8 bits effective.

### 5.3 Mixed-signal CIM

Hybrid approaches: analog crossbar for the linear layer, digital periphery for activation functions, pooling, and control. Most practical systems are mixed-signal.

### 5.4 Architectures taxonomy

| Architecture | Placement | Compute type | Energy saving | Maturity |
|---|---|---|---|---|
| Compute-in-memory (CIM) | Inside array | Analog/digital | Highest | Research |
| Near-memory | Beside array | Digital | High | Early commercial |
| Near-data | Near storage | Digital | Medium | Commercial |
| Processing-in-storage | Inside SSD | Digital | Medium | Commercial |

## 6. Applications

### 6.1 Neural network inference

The killer application. Matrix multiplication dominates CNN and transformer inference; crossbar arrays perform it at femtojoule-per-MAC energies. Companies like Mythic (analog flash-based compute-in-memory) and TetraMem pursue this; academic prototypes demonstrate ResNet and transformer layers on crossbar arrays.

### 6.2 Signal processing

FFTs, convolutions, and filtering are linear operations that map onto crossbar or analog filter banks. Analog computing historically excelled at real-time signal processing; modern mixed-signal CIM extends this to learned filters.

### 6.3 Scientific computing

Iterative solvers (conjugate gradient, Jacobi) for PDEs and linear systems are memory-bandwidth-bound; in-memory accumulation of sparse matrix-vector products could accelerate them. However, double-precision requirements limit current analog CIM.

### 6.4 Databases and analytics

Scans, joins, and aggregations are memory-bound; near-memory processing filters and reduces rows before they cross the bus. Samsung HBM-PIM and UPMEM target this; see `em-010` for the broader PIM landscape.

## 7. State-of-the-Art and Commercial Efforts

- **Mythic**: analog compute-in-memory using flash cells; claims ~25 TOPS/W for CNN inference.
- **TetraMem**: analog in-memory computing for edge AI.
- **IBM**: analog AI research chips (e.g., the 64-core analog AI chip demonstrated in 2023).
- **Samsung HBM-PIM**: near-bank PIM in HBM3 for AI training/inference.
- **SK Hynix AiM**: accelerator-in-memory.
- **UPMEM**: commercial DRAM-PIM DIMMs.

## 8. Challenges and Open Problems

1. **Device variability and yield**: memristor conductance distributions are wide; large arrays suffer bad devices that corrupt computation.
2. **Endurance**: memristors have finite write cycles (~10^6–10^9); frequent weight updates degrade them.
3. **Precision**: analog noise limits effective precision to ~4–8 bits; high-precision workloads need hybrid schemes.
4. **Programming models**: no standard API; each vendor's CIM has different capabilities.
5. **Thermal management**: dense analog arrays dissipate heat; accuracy degrades with temperature.
6. **Testing and verification**: analog results are statistical, not deterministic; validation frameworks are immature.
7. **Standardization**: no industry standard for CIM programming interfaces; each vendor's approach differs, fragmenting the ecosystem.
8. **Thermal coupling**: analog computation is temperature-sensitive; self-heating in dense arrays causes drift and accuracy loss.

## 9. Detailed Worked Example: Crossbar Energy Budget

Consider a 256×256 memristor crossbar computing a matrix-vector product for a neural-network layer. The array has 65,536 memristors; each read applies a voltage $V_j$ to input column $j$ and measures current $I_i$ at output row $i$. The total charge moved is dominated by charging the column wires: each column has ~256 memristors with average conductance $G \approx 10$ µS, so the column presents ~2.5 mS to the driver. Applying $V = 0.5$ V for $t = 10$ ns charges the line capacitance (~100 fF) and drives current through the array.

Energy per read ≈ (driver energy) + (wire charging) + (device dissipation). For the whole matrix-vector product, the analog energy is roughly $10^4$ fJ = 10 pJ for 65,536 MACs → ~0.15 fJ per MAC equivalent. A digital 8-bit MAC at the same node costs ~500 fJ. The ratio is ~3000× in favor of analog. However, the ADCs that digitize the 256 output currents cost ~1 pJ each = 256 pJ total — 25× the array energy. This illustrates a critical lesson: **peripheral circuitry dominates small arrays**. Large arrays amortize ADC cost; small arrays need multiplexed or approximate readout.

## 10. Research Frontiers

- **Analog in-memory training**: performing backpropagation in-memory using the same crossbar physics, avoiding weight transfer to a host.
- **Multi-bit precision**: multi-level cell (MLC) memristors storing 2–4 bits per device to increase density.
- **3D stacked CIM**: vertical integration of memristor layers for higher density.
- **Hybrid analog-digital**: analog for the dominant matrix operations, digital for control and precision-critical paths.
- **Approximate computing**: deliberately accepting noise for error-tolerant workloads (neural networks, signal processing).
- **Spintronic CIM**: magnetic tunnel junctions as memory elements with inherent nonlinearity for both storage and computation.
- **Carbon nanotube and 2D material crossbars**: emerging device technologies offering better uniformity and lower power than oxide memristors.

## 11. Detailed Worked Example: Sneak-Path Analysis

In a crossbar array, when reading row $i$, current can leak through unselected cells in the same columns via alternative paths. Consider a 3×3 array where we apply $V$ to all columns and measure current at row 1. The intended current is $I_1 = \sum_j G_{1j} V_j$. However, current can flow from column $j$ through cell $(2,j)$, across row 2 (which is at near-zero potential if not driven), and up through cell $(1,j')$ — a sneak path that adds error.

The error current depends on the conductance of the sneak path: $G_{sneak} \approx G_{2j} \cdot G_{1j'} / (G_{2j} + G_{1j'})$ for a two-cell path. For $G \approx 10$ µS, $G_{sneak} \approx 5$ µS — 50% of a single cell's conductance. With 256 columns, the total sneak current can be ~100× the intended signal for sparse patterns. Mitigations include: (a) **half-select** — apply half-voltage to unselected rows/columns so sneak paths see ~0 net voltage; (b) **nonlinear selector devices** — a threshold device in series with each memristor that conducts only above a critical voltage; (c) **complementary encoding** — store weights as differential pairs so common-mode sneak currents cancel.

## 12. Honest Maturity Assessment

Analog and in-memory computing are **experimentally demonstrated and in early commercialization** for neural-network inference. The physics is proven; crossbar arrays compute correctly; energy savings are real and large. However, the technology is not yet a general-purpose computing paradigm:

- It is workload-specific: neural networks and signal processing benefit; exact arithmetic does not.
- Peripheral circuitry and device variability erode theoretical gains.
- Manufacturing integration (BEOL-compatible memristors, 3D stacking) is still maturing.
- Programming and software ecosystems are primitive.

The realistic near-term role is as **domain-specific accelerators** — co-processors for matrix-heavy, noise-tolerant workloads — not as replacements for CPUs or GPUs.

## 13. Exercises

1. Derive the matrix-vector product of a crossbar: apply Kirchhoff's laws to show $I_i = \sum_j G_{ij} V_j$ and estimate energy per MAC versus digital.
2. Implement a memristor conductance model in Python: simulate programming pulses and measure conductance drift over 10^6 cycles.
3. Design a variation-aware training scheme: add Gaussian noise to weights during training and measure inference accuracy degradation on MNIST.
4. Compare analog crossbar vs. digital systolic array for a transformer layer: estimate energy, latency, and precision for each.
5. Analyze sneak-path currents in a crossbar: derive the error current for a worst-case pattern and propose a mitigation (e.g., half-select, nonlinear selector).
6. Derive the memristor I-V characteristic: model the device as a nonlinear resistor and compute the current for a given applied voltage using the Strukov model.
7. Estimate the effective precision of an analog crossbar: model Gaussian conductance noise with σ = 5% and compute the signal-to-noise ratio for a dot product of 256 terms.
8. Design a mixed-signal CIM accelerator for a CNN layer: specify the crossbar size, ADC resolution, and activation function implementation.
9. Compare analog CIM vs. digital systolic array for a transformer layer: estimate energy, latency, and precision for each approach.
10. Analyze the impact of device variability on neural network accuracy: simulate weight noise of 5% and measure accuracy degradation on MNIST.

## 13. Summary

Analog and in-memory computing exploit physical laws to perform computation with orders-of-magnitude lower energy than digital systems. Analog computing uses continuous physical quantities — voltage, current, resistance — as computational substrates; in-memory computing relocates operations into or adjacent to memory arrays. Memristor crossbars implement matrix-vector multiplication via Ohm's and Kirchhoff's laws, enabling femtojoule-per-MAC neural-network inference. The approach is experimentally demonstrated and commercially emerging for AI workloads, but device variability, precision limits, programming models, and workload specificity constrain it to domain-specific acceleration rather than general-purpose replacement. The field's central tension is between the elegance of physics-based computation and the engineering reality of noise, variation, and peripheral overhead — resolution will come from hybrid architectures that use analog for the dominant matrix operations and digital for everything else, and from manufacturing maturity that reduces device variability to acceptable levels for the target workloads.
