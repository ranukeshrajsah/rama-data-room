---
id: rf-022
title: "Physical Limits of Computation: Energy, Landauer, and the End of Scaling"
domain: research_frontiers
subdomain: physical_limits
abstract: "All computation is physical; ultimate limits come from thermodynamics, quantum mechanics, and device physics. This dossier covers Landauer's principle, the von Neumann bottleneck, Dennard scaling's end, Moore's Law slowing, reversible computing, thermodynamic computing, quantum limits, and what physical bounds imply for AI scaling and future architectures."
keywords: [Landauer's principle, physical limits, reversible computing, Moore's law, Dennard scaling, thermodynamic computing, von Neumann bottleneck, quantum limits]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Landauer (1961) 'Irreversibility and heat generation'", "Moore (1965/1975)", "Horowitz, 'Computing's energy problem' (2014)", "Bennett, 'Logical reversibility of computation' (1973)", "IEEE IRDS roadmap"]
evidence_class: mathematically_proven
related: [rf-009, rf-021, rf-007]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-022_physical_limits.md
document_type: document
last_reviewed: 2026-11-25
---

# Physical Limits of Computation: Energy, Landauer, and the End of Scaling







## Problem statement

Computation consumes energy and is bounded by physics. What are the fundamental limits, and how close are we?

## Formal formulation

- **Landauer limit**: erasing one bit dissipates ≥ kT ln 2 ≈ 3×10⁻²¹ J at 300K (~3 zeptojoules). Today's transistors dissipate ~10⁻¹⁰–10⁻¹² J per operation—~10 orders of magnitude above.
- **Shannon capacity**: communication bounded by bandwidth×log(1+SNR).
- **Quantum limits**: measurement back-action, tunneling below ~1nm gate lengths.
- **Speed of light**: limits on-chip and chip-to-chip signaling (~mm/ps scale).

## History

- **1948**: Shannon information theory.
- **1961**: Landauer—information erasure is thermodynamically irreversible.
- **1965/1975**: Moore's Law; Dennard scaling (1974) predicted power density constant as transistors shrank—ended ~2006.
- **2005–2010**: Dennard scaling ends; clock speeds plateau ~3–5 GHz; multicore era begins.
- **2010s**: dark silicon—can't power all transistors simultaneously; specialization emerges.
- **2020s**: transistor scaling slows (TSMC 3nm→2nm delays, High-NA EUV costs); chiplets, 3D stacking continue density gains; energy per FLOP improves ~3×/year historically but slowing.

## Current knowledge

### Where we are vs. limits

- **Energy**: GPUs ~10⁻¹⁰ J/FLOP-class vs. Landauer ~10⁻²¹ J—enormous headroom in principle, but practical limits (leakage, interconnect, memory) dominate long before Landauer.
- **Memory wall**: DRAM access ~100× slower than compute; HBM/3D stacking mitigate but don't solve.
- **Interconnect wall**: chip-to-chip and off-chip bandwidth limits (NVLink, UCIe evolving).
- **Device physics**: below ~2nm, quantum tunneling, power density, and manufacturing cost become severe; gate-all-around (GAA) and CFETs extend roadmap.

![LRU cache simulation: hit rate 0.3%](assets/cache_sim.png) <!-- asset:cs_main-cache_sim.png -->

### Approaches to push limits

- **Reversible computing**: Bennett 1973—reversible gates avoid erasure energy; requires near-zero dissipation engineering; theoretical, no practical large-scale demonstration.
- **Thermodynamic computing**: probabilistic bits (p-bits) in Ising machines, coherent Ising machines—specialized optimization; not general computing.
- **Neuromorphic**: event-driven spiking—10–1000× energy advantage for sparse workloads; limited programmability.
- **Analog/compute-in-memory**: resistive crossbars do MAC in place—10–100× energy for NN inference; precision/noise limits.
- **Optical interconnects**: replace copper for chip-to-chip; scaling in progress.
- **3D integration**: hybrid bonding, chiplets—continues Moore's Law economically.
- **Cryogenic computing**: superconducting logic at 4K—ultra-low power but cooling overhead dominates.

## Implications

- **AI scaling**: training compute grows ~4–5×/year historically; energy costs push toward efficiency (rf-009) and possibly architectural change.
- **End of Dennard**: performance gains now come from specialization and parallelism, not clock scaling.
- **Landauer is not the binding constraint yet**: engineering limits (memory, interconnect, leakage) bind first; reversible computing is a long-term research bet.
- **Ultimate limits**: even at Landauer, zettaFLOP-scale AI would dissipate ~watts—energy infrastructure, not physics, becomes the limit first.

## Open questions

- Can reversible/adiabatic computing become practical? (Bennett's limits suggest possible in principle.)
- Will specialized analog/neuromorphic hardware capture enough AI workload to matter economically?
- Does post-silicon (carbon nanotube, 2D materials, spintronics) extend CMOS scaling?
- Will quantum computing bypass classical thermodynamic limits for specific problems? (Only for quantum-suited problems.)

## Confidence level

**High confidence silicon scaling slows and energy efficiency dominates design; high confidence Landauer limit is far away; low-moderate confidence on any paradigm that fundamentally changes the energy picture this decade.** Physical limits are real but distant; engineering limits bind first.

## Derivations: where the numbers come from

### Landauer's principle from statistical mechanics

Landauer's limit follows from the second law of thermodynamics. Consider a bit in a memory cell: two states (0/1) in a system at temperature $T$. Erasing the bit means compressing the phase space — the system goes from two possible microstates to one. The entropy change is:

$$\Delta S = k_B \ln 2$$

where $k_B \approx 1.38 \times 10^{-23}$ J/K is Boltzmann's constant. By Landauer's principle, this entropy must be dumped into the environment as heat:

$$E_{\min} = k_B T \ln 2$$

At $T = 300$ K (room temperature):

$$E_{\min} = 1.38 \times 10^{-23} \times 300 \times 0.693 \approx 2.87 \times 10^{-21} \text{ J}$$

This is the *minimum* energy per bit erasure — a fundamental limit, not an engineering target. Real transistors dissipate $10^{-10}$ to $10^{-12}$ J per switching event, roughly $10^9$ to $10^{11}$ times above Landauer. The gap is enormous but misleading: the binding constraints are leakage, interconnect, and memory access, not Landauer.

### Shannon capacity and the bandwidth limit

Shannon's theorem bounds information rate over a noisy channel:

$$C = B \log_2(1 + \text{SNR})$$

For a typical chip interconnect: $B = 10$ GHz bandwidth, SNR = 20 dB (100×). Then:

$$C = 10^{10} \times \log_2(101) \approx 10^{10} \times 6.66 \approx 66.6 \text{ Gbps}$$

This is why chip-to-chip links struggle: even with advanced signaling, the Shannon limit constrains bandwidth. Optical interconnects offer higher bandwidth but same Shannon limit — the advantage is in SNR (less noise) and parallelism (wavelength-division multiplexing).

### Dennard scaling breakdown

Dennard scaling (1974) observed that as transistors shrink by factor $\alpha$:
- Area decreases by $\alpha^2$
- Capacitance decreases by $\alpha$
- Voltage decreases by $\alpha$
- Frequency increases by $\alpha$
- **Power density stays constant**

This held until ~2006 when voltage couldn't scale further (threshold voltage limits, leakage). After that:
- Clock frequency plateaued at ~3–5 GHz
- Power density grew with transistor count
- Solution: multicore (more cores at same clock) → dark silicon (can't power all cores simultaneously)

The breakdown wasn't a physics limit but an engineering one — voltage scaling hit practical limits before fundamental ones. This distinction matters: "end of Moore's Law" is often overstated; what's ending is *easy* scaling, not all scaling.

## Worked example: GPU energy per FLOP

Consider an NVIDIA H100:
- TDP: 700 W
- FP16 tensor core throughput: ~989 TFLOPS (dense)
- Energy per FLOP: $700 / 989 \times 10^{12} \approx 7 \times 10^{-10}$ J/FLOP

Compare to Landauer: $2.87 \times 10^{-21}$ J/bit-erasure. If we (incorrectly) equated FLOPs with bit erasures:

$$\frac{7 \times 10^{-10}}{2.87 \times 10^{-21}} \approx 2.4 \times 10^{11}$$

The GPU is $\sim 240$ billion times above Landauer. This sounds catastrophic but is misleading: most energy goes to data movement (memory access, interconnect), not computation. A rough breakdown for transformer inference:

- Compute (MACs): ~20% of energy
- Memory access (weights, activations): ~60%
- Control/other: ~20%

This is why quantization, sparsity, and memory hierarchy optimization yield more gains than faster arithmetic — the bottleneck is data movement, not FLOPs.

## Worked example: memory wall quantification

For a transformer layer with $d = 4096$:
- Weight matrix size: $d^2 = 16.7$M parameters $\approx 67$ MB (FP32) or 33 MB (FP16)
- DRAM bandwidth: ~3 TB/s (HBM3)
- Time to load weights: $67 \times 10^6 / 3 \times 10^{12} \approx 22$ μs
- Compute time for $T = 4096$ tokens: $2 \times T \times d^2 / (\text{FLOPS})$ — for H100 at 989 TFLOPS: $2 \times 4096 \times 16.7M / 989T \approx 138$ μs

The compute is ~6× faster than memory load — the system is memory-bound. This is the "memory wall": arithmetic is cheap, data movement is expensive. Solutions: larger on-chip memory (SRAM), 3D stacking (HBM), weight compression (quantization), and algorithmic changes (fewer memory accesses per FLOP).

## Comparison: hardware energy efficiency

| Hardware | Energy/inference | Precision | Maturity | Best for |
|---|---|---|---|---|
| GPU (H100) | ~700 W TDP | FP16/FP8 | Production | Training, inference |
| TPU v5 | ~350 W TDP | BF16/INT8 | Production | Training, large-scale inference |
| NPU (edge) | ~1–10 W | INT8 | Production | Mobile, IoT |
| Neuromorphic (Loihi) | ~mW range | Spiking | Research | Ultra-low power sensing |
| Photonic | ~mW–W | Analog | Research | Inference acceleration |
| Analog CIM | ~μW–mW | 4–8 bit | Research | Edge AI |
| DNA storage | N/A (storage) | N/A | Niche | Archival |

## Reversible computing deep dive

Bennett (1973) showed that computation can be made thermodynamically reversible — no entropy increase, no heat dissipation — if:

1. **All gates are reversible** (Toffoli, Fredkin gates instead of AND/OR/NOT)
2. **No information is erased** (garbage bits are uncomputed rather than discarded)
3. **Operations are quasi-static** (slow enough to remain near equilibrium)

The energy savings are theoretical: reversible gates can operate arbitrarily close to Landauer limit (or below, with adiabatic switching). But practical implementation faces:

- **Speed penalty**: adiabatic/reversible gates must operate slowly to stay near equilibrium — the speed-energy trade-off.
- **Error correction**: reversible computing doesn't eliminate errors; it makes them harder to correct without breaking reversibility.
- **Memory overhead**: garbage bits must be stored until uncomputed — significant memory cost.
- **Manufacturing**: no known way to build large-scale reversible circuits with current technology.

![Richardson convergence — trapezoid error vs h](assets/convergence.png) <!-- asset:cs_main-convergence.png -->

Bennett's later work (1989) showed that *any* computation can be made reversible with only polynomial overhead — but the constant factors are prohibitive. Reversible computing remains a theoretical possibility, not a practical near-term technology.

## Thermodynamic computing

A related but distinct approach: instead of fighting thermodynamics, *use* it.

- **Probabilistic bits (p-bits)**: magnetic tunnel junctions that naturally fluctuate between states — used as stochastic neurons in Ising machines.
- **Coherent Ising machines**: optical systems that find low-energy states of Ising models — good for optimization problems (MaxCut, scheduling).
- **Advantage**: natural parallelism, low power for specific problems. **Disadvantage**: narrow problem class, precision issues, not general-purpose.

## Quantum limits

Quantum mechanics imposes fundamental limits:

- **Tunneling**: below ~1nm gate lengths, electrons tunnel through barriers — can't make smaller transistors without quantum effects.
- **Measurement back-action**: measuring a quantum system disturbs it — limits on precision of analog computing.
- **Landauer is classical**: quantum systems can erase information below Landauer limit in principle, but error correction overhead negates this for practical computing.
- **Speed of light**: limits on-chip signaling (~mm/ps) and chip-to-chip latency (~ns for cm distances).

## Implications for AI scaling

The physical limits analysis has direct implications:

1. **Training compute growth**: historical ~4–5×/year growth in training FLOPs. At current efficiency trends (~3×/year improvement in energy/FLOP), energy costs grow ~1.3–1.7×/year — sustainable for now but approaching limits.
2. **Inference is the new bottleneck**: as models deploy at scale, inference energy exceeds training energy. Efficiency (quantization, distillation, sparse inference) matters more than raw capability.
3. **Data movement dominates**: the memory wall means algorithmic improvements (fewer memory accesses) yield more than hardware improvements (faster FLOPs).
4. **Specialization wins**: domain-specific accelerators (NPUs, optical, analog) capture workloads where general-purpose GPUs are inefficient.
5. **Physical limits are distant**: Landauer is $10^{11}$× away; engineering limits (memory, interconnect, manufacturing) bind first. The "end of scaling" is economic, not physical.

## Exercises

1. Calculate the Landauer limit at 77K (liquid nitrogen temperature). How does it compare to 300K? What practical advantages would cryogenic computing offer?
2. A GPU achieves 500 TFLOPS at 400W. What is its energy per FLOP? If a new architecture achieves 10× better energy efficiency, what FLOPS/W does it need?
3. Estimate the memory bandwidth needed to keep an H100 compute-bound for a transformer with $d=8192$, $L=80$, batch size 1, sequence length 4096. Show your work.
4. Explain why reversible computing's energy advantage doesn't translate to practical speed. What's the fundamental trade-off?
5. A company claims their optical chip is "1000× more energy efficient" for inference. What benchmarks would you need to verify this?

## Further reading

- Landauer (1961), "Irreversibility and heat generation" — foundational paper.
- Bennett (1973), "Logical reversibility of computation" — reversible computing theory.
- Bennett (1989), "Time/space trade-offs for reversible computation" — practical bounds.
- Moore (1965), "Cramming more components onto integrated circuits" — original Moore's Law.
- Dennard et al. (1974), "Design of ion-implanted MOSFETs" — Dennard scaling.
- Horowitz (2014), "Computing's energy problem" — energy analysis.
- Esmaeilzadeh et al. (2011), "Dark silicon" — power density limits.
- Waldrop (2016), "More Than Moore" — post-CMOS computing.
- Meindl et al. (2017), "The clock is ticking" — energy-efficient computing roadmap.
- Shalf (2020), "The future of computing beyond Moore's Law" — comprehensive survey.
- IEEE IRDS (2023), "International Roadmap for Devices and Systems" — official roadmap.

## The von Neumann bottleneck in detail

The von Neumann architecture separates memory and processing, connected by a bus. Every computation requires data movement: fetch instruction, fetch operand, compute, store result. For modern workloads, data movement dominates:

- **Arithmetic intensity**: FLOPs per byte moved. GPUs need >100 FLOPs/byte to be compute-bound; many ML workloads achieve 10–50.
- **Cache hierarchy**: L1 (~1ns, ~32KB), L2 (~10ns, ~1MB), L3 (~40ns, ~30MB), DRAM (~100ns, ~GBs). Each level is ~10× slower and ~10× larger.
- **HBM stacking**: 3D-stacked DRAM (HBM2e/HBM3) provides ~1–3 TB/s bandwidth vs. ~50 GB/s for DDR5 — a 20–60× improvement that keeps GPUs fed.
- **Near-memory computing**: processing elements inside memory banks reduce data movement — the principle behind compute-in-memory and PIM (processing-in-memory) architectures.

The bottleneck isn't FLOPs — it's getting data to the FLOPs. This is why:
- Quantization helps (fewer bytes to move)
- Sparsity helps (fewer non-zero values to move)
- On-chip SRAM helps (faster access)
- 3D stacking helps (more bandwidth)
- New architectures (analog CIM, optical) help (compute where data lives)

## Post-silicon device candidates

**Carbon nanotube transistors (CNTFETs)**: theoretically superior to silicon (higher mobility, better electrostatics at nanoscale) but manufacturing yield and contact resistance remain unsolved. IBM and others have demonstrated lab-scale devices; no production roadmap.

**2D materials (MoS2, WS2)**: atomically thin semiconductors enabling ultimate gate control. Stanford/MIT have demonstrated transistors at sub-1nm gate lengths. Manufacturing at scale is years away.

**Spintronics**: using electron spin instead of charge — potentially lower power, non-volatile. MRAM is commercial but niche; spin-based logic remains research.

**Superconducting logic**: zero resistance, ultra-fast switching, ultra-low power — but requires cryogenic cooling (4K) and complex fabrication. D-Wave uses superconducting qubits for quantum annealing; digital superconducting logic (SFQ) is research-stage.

**Molecular electronics**: single-molecule switches/transistors — ultimate density but stability and reproducibility issues. Still laboratory curiosity.

## Cryogenic computing economics

Running at 4K (liquid helium) offers:
- **Zero resistance** in superconductors → no Joule heating
- **Higher electron mobility** → faster switching
- **Lower thermal noise** → better signal-to-noise

But the cooling cost is enormous: a typical cryostat consumes ~1 kW to maintain 4K. For the energy savings to matter, the compute must be extremely dense (millions of operations per joule of cooling overhead). Current superconducting logic is ~100× more energy-efficient than CMOS but requires ~10,000× more cooling power — net loss unless the workload is extremely dense.

The niche: quantum computing control electronics, where cryogenic operation is already required. Using the same cooling infrastructure for classical control logic makes sense; using it for general computing doesn't.

## Optical interconnects

Copper interconnects face fundamental limits:
- **RC delay**: resistance × capacitance limits speed over distance
- **Power**: driving signals over meters requires significant power
- **Bandwidth**: limited by crosstalk and attenuation

Optical interconnects offer:
- **Speed of light propagation** (~200,000 km/s in fiber vs. ~200,000 km/s in copper — similar, but optical has less distortion)
- **Wavelength division multiplexing**: hundreds of channels per fiber
- **Lower power**: photons don't dissipate energy like electrons

Current status: optical interconnects are used in datacenter networking (between racks) but not yet on-chip or chip-to-chip. The integration challenge: converting electrical ↔ optical signals requires energy and adds latency. Silicon photonics (integrating optics on CMOS) is the most promising path — Intel, Ayar Labs, and others are developing optical I/O for chips.

## Exercises

6. Calculate the arithmetic intensity needed for a transformer layer to be compute-bound on an H100. Show your assumptions.
7. Compare the energy cost of DRAM access vs. SRAM access vs. register access. How many orders of magnitude differ?
8. A chiplet design uses 4 chiplets connected by UCIe. If each chiplet has 100 GB/s off-chip bandwidth, what's the total bandwidth? What are the bottlenecks?
9. Explain why quantum computing doesn't violate Landauer's principle. What role does error correction play?
10. Design a hybrid CPU+optical accelerator for a specific workload (e.g., large matrix multiplication). Where would optical help most?

## Synthesis: the hierarchy of limits

Physical limits on computation form a hierarchy:

1. **Ultimate limits** (physics): Landauer ($10^{-21}$ J/bit), Shannon capacity, speed of light, quantum uncertainty. These are absolute — no technology can exceed them.
2. **Device limits** (engineering): tunneling below 1nm, power density, interconnect bandwidth, memory latency. These constrain specific technologies but can be circumvented by new devices or architectures.
3. **System limits** (architecture): memory wall, von Neumann bottleneck, Amdahl's law. These constrain how we organize computation, not what's physically possible.
4. **Economic limits** (practical): cost per FLOP, energy per inference, time-to-solution. These determine what gets deployed, not what's theoretically possible.

The current state: we're far from ultimate limits but hitting system and economic limits hard. The path forward isn't breaking physics — it's better engineering: 3D integration, chiplets, specialized accelerators, algorithmic improvements that reduce data movement. The "end of scaling" is less about physics and more about diminishing returns on engineering investment — a much more tractable problem.

## What this means for AI specifically

For AI practitioners, the physical limits analysis yields concrete guidance:

1. **Inference efficiency is the new frontier**: as models deploy at scale, inference energy exceeds training energy. Quantization (INT8/INT4), distillation, and sparse inference yield real energy savings.
2. **Algorithmic improvements beat hardware improvements**: reducing memory accesses (FlashAttention, sparse attention, linear attention) often yields more than faster chips.
3. **Specialization captures workloads**: domain-specific accelerators (NPUs for edge, optical for datacenter, analog for specific kernels) are economically viable where general-purpose GPUs are inefficient.
4. **Physical limits are not the near-term constraint**: engineering limits (memory wall, interconnect, manufacturing) bind first. Don't let Landauer-limit pessimism obscure the practical opportunities.
5. **Long-term bets**: reversible computing, thermodynamic computing, and post-silicon devices are research-stage but could matter if silicon scaling stalls completely. Worth tracking, not worth betting on.
