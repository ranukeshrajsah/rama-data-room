---
id: em-013
title: "Physical and Unconventional Computing Paradigms"
domain: "Emerging Computation"
subdomain: "Physics-Based Computing"
abstract: "Physical and unconventional computing: computation via physical processes, quantum annealing, simulated annealing, optical computing, chemical computing, and the exploration of alternative computational substrates."
keywords: ["physical computing", "unconventional computing", "quantum annealing", "simulated annealing", "optical computing", "chemical computing", "physics-based computation"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Adamatzky, 'Unconventional Computing' (2005)."
  - "Nielsen & Chuang, 'Quantum Computation and Quantum Information' (2010)."
  - "Johnson et al., 'Quantum annealing with manufactured spins' (2011)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["em-002", "em-003", "em-004", "em-007"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/42_EMERGING_COMPUTATION/13_physical_unconventional_computing.md
document_type: document
last_reviewed: 2026-11-25
---

# Physical and Unconventional Computing Paradigms

## 1. Physical Computing

### 1.1 Definition

Physical computing uses natural physical processes for computation:

- **Quantum**: Quantum mechanical processes.
- **Optical**: Light propagation.
- **Chemical**: Chemical reactions.
- **Biological**: Living systems.
- **Mechanical**: Mechanical systems.

### 1.2 Motivation

- **Energy efficiency**: Natural processes are efficient.
- **Parallelism**: Physical processes are parallel.
- **Speed**: Physical processes are fast.
- **Novelty**: New computational paradigms.

## 2. Quantum Annealing

### 2.1 Principle

Quantum annealing uses quantum fluctuations to find ground states:

- **Hamiltonian**: H = H_problem + H_driver.
- **Annealing**: Slowly reduce driver term.
- **Ground state**: Final state encodes solution.

### 2.2 Applications

- **Optimization**: Combinatorial optimization.
- **Sampling**: Boltzmann sampling.
- **Machine learning**: Training Ising models.

### 2.3 Implementations

- **D-Wave**: Superconducting qubits.
- **IonQ**: Trapped ion annealing.
- **Academic**: Various implementations.

## 3. Simulated Annealing

### 3.1 Classical Annealing

- **Temperature**: Control acceptance probability.
- **Cooling**: Slowly reduce temperature.
- **Optimization**: Escape local minima.

### 3.2 Applications

- **Combinatorial optimization**: TSP, scheduling.
- **Machine learning**: Training neural networks.

## 4. Optical Computing

### 4.1 Principles

- **Interference**: Optical interference.
- **Fourier optics**: Optical Fourier transform.
- **Holography**: Optical memory.

### 4.2 Applications

- **Signal processing**: Optical FFT.
- **Pattern recognition**: Optical correlation.
- **Communications**: Optical interconnects.

## 5. Chemical Computing

### 5.1 Reaction Networks

- **Chemical logic**: Reaction-based computation.
- **Oscillating reactions**: Chemical oscillators.
- **Pattern formation**: Turing patterns.

### 5.2 Applications

- **Biosensing**: Chemical detection.
- **Drug delivery**: Targeted therapy.

## 6. Other Paradigms

- **Mechanical computing**: Mechanical logic.
- **Fluidic computing**: Fluid-based logic.
- **Spintronic**: Spin-based computation.
- **Superconducting**: Superconducting circuits.

## 7. Challenges

- **Scalability**: Scaling physical systems.
- **Control**: Controlling physical processes.
- **Interface**: Connecting to digital systems.
- **Theory**: Understanding computation.
- **Practicality**: Real-world constraints.

## 8. Future Directions

- **Hybrid systems**: Physical-digital interfaces.
- **New materials**: Novel computational substrates.
- **Integration**: Multi-physics computing.
- **Theory**: Computational complexity of physical systems.

## 9. Quantum Annealing: Formal Treatment

### 9.1 The annealing Hamiltonian

Quantum annealing begins with a problem Hamiltonian H_P whose ground state encodes the optimal solution, and a driver Hamiltonian H_D whose ground state is trivial (typically a uniform superposition over all configurations, realized by a transverse field). The time-dependent Hamiltonian is:

H(t) = A(t)·H_D + B(t)·H_P

with A(t) decreasing from a large value to ~0 and B(t) increasing from ~0 to dominate. If the evolution is slow enough relative to the minimum gap between the ground state and first excited state, the adiabatic theorem guarantees the system remains near the instantaneous ground state, ending in the ground state of H_P.

For an Ising-type optimization problem, H_P takes the form:

H_P = Σᵢ hᵢ σᵢᶻ + Σᵢ<ⱼ Jᵢⱼ σᵢᶻ σⱼᶻ

where σᵢᶻ = ±1 are Ising spins, hᵢ are local fields, and Jᵢⱼ are couplings. Minimizing this energy is equivalent to solving a quadratic unconstrained binary optimization (QUBO) problem: any QUBO can be converted to Ising form by substituting s ∈ {0,1} with σ = 2s − 1.

### 9.2 The gap problem and practical limits

The runtime of quantum annealing scales inversely with the minimum spectral gap Δ_min encountered during the anneal: typical worst-case bounds give exponential dependence on system size for problems with first-order phase transitions or small gaps. For many practical problem classes (spin glasses, some scheduling instances) the gap closes polynomially or stays manageable, and quantum annealers find good solutions — but rigorous quantum speedup over optimized classical heuristics (e.g., parallel tempering, simulated bifurcation) has not been demonstrated for practical instances. This is an honest and important caveat: quantum annealing is a physical heuristic optimizer, not a proven exponential speedup machine.

### 9.3 Worked example: two-spin problem

Consider H_P = −J σ₁ᶻσ₂ᶻ with J > 0 and H_D = −(σ₁ˣ + σ₂ˣ) (transverse field). At t=0 the system is in the ground state of H_D, an equal superposition of all four spin configurations. As A(t)→0 and B(t) grows, the state evolves toward the ground state of H_P, which is the ferromagnetic pair (↑↑ or ↓↓, degenerate). A measurement in the computational basis returns one of the two aligned configurations with near-certainty if the anneal is slow compared to the inverse gap. The minimum gap for this two-spin problem occurs mid-anneal and scales as O(1/n) in problem size for similar chains — illustrating why gap engineering (problem embedding, minor-embedding onto hardware graphs like the Pegasus topology) is a major practical concern: the hardware's connectivity graph constrains which Jᵢⱼ couplings can be implemented directly, and chains of physical qubits must be "frozen" together to represent one logical spin.

## 10. Simulated and Related Classical Annealing

### 10.1 The Metropolis algorithm

Simulated annealing (Kirkpatrick, Gelatt & Vecchi, 1983) samples configurations x with probability proportional to exp(−E(x)/T), where E is the objective energy and T a temperature parameter. Each step proposes a neighbor x′; the move is accepted with probability min(1, exp(−(E′−E)/T)). At high T almost all moves are accepted (random walk); at low T only improving moves are accepted (greedy descent). The cooling schedule — typically geometric, Tₖ = αTₖ₋₁ — controls the trade-off between exploration and exploitation.

Pseudocode:

```
S ← random initial state; T ← T₀
while T > T_min:
    for i = 1 to N_steps(T):
        S′ ← neighbor(S)
        ΔE ← E(S′) − E(S)
        if ΔE < 0 or rand() < exp(−ΔE / T):
            S ← S′
    T ← α · T          # geometric cooling
return S
```

### 10.2 Why annealing escapes local minima

At temperature T, a barrier of height ΔE is crossed with probability ~exp(−ΔE/T) per attempt. As long as T remains comparable to barrier heights, the walker can tunnel (thermally hop) out of local minima; as T drops below the smallest relevant barrier, the system freezes into a minimum. The theoretical guarantee — convergence to the global optimum — requires infinitely slow cooling (the Geman–Geman result for logarithmic schedules), which is unachievable in practice; the art is in choosing schedules matched to the problem's barrier structure. Practical variants include parallel tempering (running replicas at a ladder of temperatures with swap moves) and population annealing.

### 10.3 Quantum vs. classical annealing comparison

| Property | Simulated annealing | Quantum annealing |
|---|---|---|
| Escape mechanism | Thermal activation over barriers | Quantum tunneling through barriers |
| Scaling | Exponential in barrier height/T | Exponential in inverse gap |
| Parallelism | Sequential (per chain) | Fully parallel superposition |
| Hardware | Any CPU/GPU | Specialized quantum annealer |
| Maturity | 40+ years, ubiquitous | Commercial but niche |
| Best use | General optimization | Sparse Ising/QUBO problems |

Quantum tunneling is most advantageous when barriers are thin and tall — the quantum amplitude can pass through classically forbidden regions; it offers little advantage for wide, shallow barriers, which is one reason empirical speedups are problem-dependent.

## 11. Optical and Photonic Computing

### 11.1 Fourier-optical computing

A thin lens performs an optical Fourier transform of its input field: the field at the focal plane is (up to quadratic phase factors) the Fourier transform of the input amplitude. This single physical operation — propagation at the speed of light — computes in parallel over the entire spatial extent of the beam. Classic demonstrations include optical correlation (matched filtering for pattern recognition), convolution via 4f systems, and matrix–vector multiplication using diffractive optics or Mach–Zehnder interferometer meshes.

A modern formulation is the programmable nanophotonic mesh: an N×N unitary matrix can be implemented by a triangular mesh of MZMs (each MZM is a tunable beamsplitter). Programming the phase shifters reconfigures the linear transform, enabling optical neural-network layers at propagation speed with energy cost dominated by laser power and tuning electronics rather than multiply-accumulate operations. The fundamental trade-off: optical systems are superb at linear algebra but require optical–electrical–optical conversion for nonlinearities (e.g., saturable absorbers, electro-optic modulators), which is currently the bottleneck for deep optical networks.

### 11.2 Reservoir computing in optics

Delay-line and spatial light modulator reservoirs use light propagation itself as the recurrent dynamical system: input is injected into a high-dimensional optical state that evolves according to Maxwell's equations, and only a linear readout layer is trained. This is arguably the most mature unconventional-computing paradigm commercially (photonic reservoir computers have demonstrated speech recognition and chaotic time-series prediction benchmarks), because it sidesteps the need to program deep optical networks — only the readout is learned.

## 12. Chemical and Reaction-Diffusion Computing

### 12.1 Chemical reaction networks as computers

A chemical reaction network is a formal object: species X₁…Xₙ, reactions with stoichiometry, and rate laws (mass action or Michaelis–Menten). Computation arises because reaction networks can implement logic: an AND gate can be built from a reaction that fires only when two input species are simultaneously present above threshold; oscillators (e.g., the Belousov–Zhabotinsky reaction) provide clocks; and Turing-pattern-forming reaction–diffusion systems provide spatial memory and routing.

The same universality result applies here: with sufficiently rich reaction sets (including catalytic and fuel species), chemical reaction networks are Turing complete — they can simulate arbitrary computations, though again at chemical time scales (seconds to hours) rather than nanoseconds.

### 12.2 Practical chemical computing

- **Biosensing**: cells or cell-free extracts respond to analytes by producing a measurable output (fluorescence, color change) — a chemical "comparator" that operates in the sample's own chemistry.
- **DNA strand-displacement circuits**: see the biological-computing companion note; these are chemical computing with digital-like programmability and have been demonstrated for square-root circuits, neural-network classifiers, and logic evaluation.
- **Microfluidic reaction-diffusion computers**: patterned reactors implementing Turing patterns for image processing and path planning have been demonstrated in the lab.

## 13. Thermodynamic and Reversible Computing

A frontier of physical computing concerns the thermodynamic cost of computation itself. Landauer's principle states that logically irreversible operations (e.g., AND, OR — operations that erase information) must dissipate at least kT ln 2 per bit erased, while logically reversible operations (e.g., NOT, controlled-NOT, Toffoli) can in principle be performed with arbitrarily small energy dissipation. Bennett showed that any computation can be made reversible with modest overhead, and experimental demonstrations (e.g., single-electron logic, adiabatic CMOS) have verified sub-kT operation regimes in specific devices.

Practical adiabatic/reversible computing remains niche because of overhead, but the framework is conceptually important: it redefines the "physical" in physical computing — not just using physics as substrate, but asking what physics *permits* at the thermodynamic limit.

## 14. Comparison of Physical Paradigms

| Paradigm | Substrate | Speed | Precision | Maturity | Killer app |
|---|---|---|---|---|---|
| Quantum annealing | Superconducting qubits | μs per anneal | Analog, noisy | Commercial (D-Wave) | Sparse Ising/QUBO |
| Optical | Photons | Speed of light | Analog, phase-sensitive | Lab/prototype | Linear algebra, reservoir computing |
| Chemical | Molecules | s–h | Digital via thresholds | Lab | Biosensing, molecular logic |
| Reaction–diffusion | Chemicals + diffusion | min–h | Spatial patterns | Lab | Morphogenesis models, image processing |
| Mechanical | Linkages/gears | s | Exact | Historical + niche | Education, harsh environments |
| Biological | Cells/organisms | min–days | Adaptive | Research | Adaptive networks, interfaces |

The recurring pattern: physical substrates excel where the computation maps naturally onto the physics (energy minimization → annealing; propagation → Fourier optics; reaction kinetics → chemical logic) and struggle wherever the mapping requires expensive transduction. Identifying that mapping is the core research skill of the field.

## 15. Exercises

1. **QUBO conversion**. Convert the binary quadratic program min 3x₁ − 2x₁x₂ + x₂² (xᵢ ∈ {0,1}) into Ising form using σᵢ = 2xᵢ − 1. Identify the resulting hᵢ and Jᵢⱼ and verify the ground states correspond.

2. **Annealing schedule**. For a two-level system with gap Δ, derive the Landau–Zener transition probability P = exp(−πΔ²/(2ℏv)) for a linear sweep and explain why annealing schedules should spend more time where the gap is smallest.

3. **Metropolis implementation**. Implement SA for the 8-city TSP with random-restart 2-opt moves, geometric cooling α = 0.995, and compare solution quality vs. a greedy heuristic on 20 random instances.

4. **Photonic mesh counting**. Count the number of tunable phase shifters needed to implement an arbitrary N×N unitary matrix with a rectangular MZM mesh, and discuss the control-bandwidth bottleneck.

5. **Thermodynamic bound**. Estimate the minimum energy to erase 1 GB of information at 300 K using Landauer's principle, and compare to the energy a modern SSD dissipates performing the same logical erasure.

## 16. Additional Paradigms in Depth

### 16.1 Fluidic and soft computing

Microfluidic logic uses fluid flow itself as the computational medium: channels, valves, and chambers implement AND/OR/NOT operations on fluid "bits" (presence or absence of a fluid packet). The landmark demonstrations came from the Whitesides and Stone groups: pressure-driven valve networks can implement flip-flops, oscillators, and finite-state machines entirely without electronics. Advantages include biocompatibility (the computer is made of the same stuff as the sample — ideal for lab-on-a-chip diagnostics), chemical specificity (different reagents = different operations), and the absence of fouling-prone electronic components in wet environments. Limitations are severe: operations take seconds to minutes, integration density is low, and programmability is essentially fixed at fabrication time. Fluidic computing's realistic niche is embedded diagnostic cartridges, not general computation.

Soft robotics extends this to mechanical computing: elastomer bodies with embedded channels can implement peristaltic pumps, variable-stiffness joints, and even logic via jamming transitions (granular materials that stiffen under vacuum). These are more accurately "physical intelligence" than computation, but the boundary is blurry — a jamming-based gripper "computes" grasp stability through material physics.

### 16.2 Spintronics and beyond-CMOS devices

Spintronics exploits the electron's spin degree of freedom in addition to its charge. Magnetic tunnel junctions (MTJs) store bits as the relative orientation of two ferromagnetic layers — parallel = low resistance, antiparallel = high resistance — and serve as both memory (MRAM) and logic elements. Their appeal is nonvolatility with CMOS-compatible read/write energies; their limitation is that magnetic switching requires currents or spin-orbit torques that dissipate more than ideal. Beyond charge and spin, research explores excitonic, polaritonic, and topological devices, but none has displaced CMOS at scale. The honest summary: post-CMOS device research is a pipeline of candidates, each solving one problem (energy, nonvolatility, speed) while introducing another (endurance, variability, integration cost).

### 16.3 Mechanical and historical computing

Mechanical computation deserves mention as the ancestor of all physical computing: Babbage's difference engine, Jacquard's punched-card loom (the first programmable machine), and the Antikythera mechanism (a geared astronomical computer from ~100 BCE) all computed by encoding information in physical configuration and letting mechanics transform it. These systems achieved remarkable precision with purely mechanical means — the difference engine's gears were machined to tolerances of ~0.001 inch. Modern mechanical computing survives in niche applications: mechanical counters in harsh environments, MEMS devices (micrometer-scale mechanical logic), and the broader lesson that computation is substrate-independent — any system that can be driven through distinguishable states and transformed by reliable operations can compute.

### 16.4 The landscape principle

Surveying all these paradigms reveals a unifying design principle: every unconventional computer is a trade — you exchange programmability, precision, or speed for a property silicon lacks (efficiency, parallelism, operating environment, or self-organization). The fields that survive are those where the exchange is favorable *for a specific application class*. Quantum annealing survives for sparse optimization; optical computing for linear algebra; fluidics for wet diagnostics; biological computing for adaptive interfaces. There is no universal winner — only problem-substrate matches.

## 17. Further Reading

- Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). "Optimization by simulated annealing." *Science* 220: 671–680.
- Johnson, M. W., et al. (2011). "Quantum annealing with manufactured spins." *Nature* 473: 194–198.
- Nielsen, M. A., & Chuang, I. L. (2010). *Quantum Computation and Quantum Information*. Cambridge University Press.
- Shen, Y., et al. (2017). "Deep learning with coherent nanophotonic circuits." *Nature Photonics* 11: 441–446.
- Zauner, K. P., & others. (2019). "Photonic reservoir computing." *Journal of Applied Physics*.
- Adamatzky, A. (Ed.). (2005). *Unconventional Computing*. Springer.
- Bennett, C. H. (1973). "Logical reversibility of computation." *IBM Journal of Research and Development* 17: 525–532.

## 18. Open Research Questions

Several questions define the current frontier of physical computing research:

- **Verification**: how do you certify that a physical computer produced the correct answer when the computation is analog and noisy? Error-correction for quantum annealers and photonic systems is an active area — classical redundancy (running multiple anneals and majority-voting) is the current pragmatic answer.
- **Co-design**: the deepest gains come not from swapping substrates but from co-designing algorithm and hardware together. Quantum annealers require minor-embedding; optical neural networks require weight quantization tolerant of analog noise; chemical computers require algorithms expressible as reaction networks. The research skill is knowing which algorithmic reformulations a given substrate rewards.
- **Complexity-theoretic status**: it remains unproven whether any physical process can efficiently solve problems outside classical complexity classes — the extended Church–Turing thesis debate. Quantum computing provably escapes it for specific problems; analog and unconventional computers sit in a murkier zone where "efficiency" is defined by physical resource accounting rather than Turing-machine steps.
- **Hybrid architectures**: the most credible near-term path is hybrid — classical digital logic for control and precision, physical substrates for the specific operations they do best (annealing for optimization subroutines, optics for convolutions, reservoir dynamics for temporal signals). Several commercial systems already embody this pattern.

## 19. Summary

Physical and unconventional computing uses physical processes for computation, including quantum annealing, optical computing, chemical computing, and mechanical computing. Quantum annealing uses quantum fluctuations for optimization, while simulated annealing uses thermal fluctuations. Optical computing exploits light propagation, and chemical computing uses reaction networks. Challenges include scalability, control, interface, theory, and practicality. Physical computing represents a frontier of unconventional computation paradigms.
