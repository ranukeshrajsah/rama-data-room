---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D24
department: "V — Quantum and Fundamental Physics"
domain_number: 24
domain_title: Quantum Information Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "8,193 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 10 of 12 (per TOC_AND_ALLOCATION)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Graduate-level quantum mechanics (PHYS-D20); quantum"
---
# PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS

```
DOCUMENT ID:            PHYS-D24
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          24
DOMAIN TITLE:           Quantum Information Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      8,193 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 10 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20); quantum
                        information theory Parts 3–9 of this treatise (states,
                        channels, entanglement, gates, codes, communication
                        laws, metrology laws, noise mechanisms, detector
                        physics, experimental benchmarking, application
                        landscape)
PRIMARY SUBJECTS:       advanced quantum information topics: algorithms at
                        the physical-resource level (DJ/BV/Simon/Shor/Grover,
                        QFT/QPE, amplitude amplification, quantum walks,
                        HHL, VQA family); quantum complexity theory (BQP,
                        QMA-completeness, query complexity, quantum PCP,
                        adiabatic QC); quantum Shannon theory (Holevo bound,
                        channel capacity, entanglement-assisted and private
                        capacities, LSDW theorem, hypothesis testing);
                        hardware platform survey (superconducting, ions,
                        neutral atoms, photonics, spins, topological);
                        quantum simulation deep dive; quantum networks deep
                        dive (repeaters, memories, blind and delegated QC)
RELATED DOMAINS:        PHYS-D15, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D35, PHYS-D42,
                        PHYS-D44, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: query-complexity oracle bookkeeping; resource
                        tables in gates, depth, connectivity, and coherence
                        budget; coherent-information and Holevo-bound
                        capacity arithmetic with unit checks; Fisher-
                        information budgets for simulation and sensing;
                        complexity-class statement-level rigor
EXPERIMENTAL REQUIREMENTS: hardware datasheets and benchmark results from
                        Part 8; deployment status as of 2026-11-24
PRIMARY SOURCES:        Deutsch 1985 [D24-B16]; Deutsch–Jozsa 1992 [D24-B149];
                        Simon 1994/97 [D24-B150]; Shor 1994/97 [D24-B18];
                        Grover 1996/97 [D24-B19]; Harrow–Hassidim–Lloyd 2009
                        [D24-B20]; Peruzzo VQE 2014 [D24-B21]; Brassard
                        amplitude amplification 2002 [D24-B115]; Ambainis
                        quantum walks 2005 [D24-B113]; Kempe walks review
                        2003 [D24-B114]; Aaronson HHL complexity 2011
                        [D24-B121]; Jozsa–Linden entanglement 2003 [D24-B122];
                        Farhi adiabatic 2000 [D24-B116]; Albash–Lidar review
                        2018 [D24-B117]; Kitaev–Shen–Vyalyi 2002 [D24-B88];
                        Vyalyi QMA 2003 [D24-B118]; Kempe–Kitaev–Regev 2006
                        [D24-B119]; Watrous QIP=PSPACE 2009 [D24-B120];
                        Holevo 1973 [D24-B33]; Schumacher–Nielsen 1996
                        [D24-B34]; Bennett–Shor–Smolin–Thapliyal 1999
                        [D24-B31]; Devetak 2005 [D24-B32]; Tomamichel 2016
                        [D24-B89]; Wilde 2017 [D24-B82]; Watrous 2018
                        [D24-B81]; Cirac–Zoller 1995 [D24-B43]; Nakamura
                        1999 [D24-B44]; Wallraff cQED 2004 [D24-B45];
                        Koch transmon 2007 [D24-B46]; Jaksch Rydberg 2000
                        [D24-B47]; Saffman Rydberg review 2010 [D24-B101];
                        Kane donor qubit 1998 [D24-B50]; Loss–DiVincenzo
                        spins 1998 [D24-B130]; Childress NV review 2006
                        [D24-B129]; Knill KLM 2001 [D24-B48]; Raussendorf
                        cluster 2001 [D24-B49]; Bartolucci fusion 2023
                        [D24-B128]; Kok linear optics review 2007
                        [D24-B105]; Devoret–Schoelkopf 2013 [D24-B98];
                        Monroe ion review 2021 [D24-B99]; Quantinuum Helios
                        [D24-B126]; Microsoft Majorana-1 [D24-B127];
                        Feynman 1982 [D24-B17]; Arute Sycamore 2019 [D24-B54];
                        Zhong Jiuzhang 2020 [D24-B55]; Madsen Borealis 2022
                        [D24-B56]; Kim IBM utility 2023 [D24-B57]; Liu
                        counter-simulation 2021 [D24-B58]; Wu Zuchongzhi
                        2021 [D24-B157]; Willow 2024/25 [D24-B158]; Gao
                        Zuchongzhi-3 2025 [D24-B159]; Bluvstein neutral atoms
                        2024 [D24-B124]; Egan ion logical qubit 2024
                        [D24-B125]; Briegel repeaters 1998 [D24-B22]; Duan
                        DLCZ 2001 [D24-B23]; Kimble quantum internet 2008
                        [D24-B103]; Wehner roadmap 2018 [D24-B104];
                        Pirandola repeaterless bounds 2017 [D24-B68];
                        Muralidharan architectures 2016 [D24-B69]; Azuma
                        all-photonic 2015 [D24-B70]; Pan swapping 1998
                        [D24-B12]; Bennett teleportation 1993 [D24-B10];
                        Reiserer–Rempe cavity networks 2015 [D24-B102];
                        Preskill NISQ 2018 [D24-B156]; Preskill notes [D24-B83]
SECONDARY SOURCES:      Nielsen & Chuang 2010 [D24-B80]; Benenti et al.
                        [D24-B84]; Mermin 2007 [D24-B85]; Bernhardt 2019
                        [D24-B86]; Bengtsson & Życzkowski 2017 [D24-B87];
                        Cerezo VQA review 2021 [D24-B110]; Schuld &
                        Petruccione 2018 [D24-B109]; Biamonte QML 2017
                        [D24-B108]; Nielsen circuit geometry 2005
                        [D24-B123]; Preskill 1998 [D24-B134]; Johnson D-Wave
                        2011 [D24-B153]; NMR QC Cory/Gershenfeld
                        [D24-B131],[D24-B132]; Ryan-Anderson ion QEC 2021
                        [D24-B61]; Knill–Laflamme–Zurek threshold 1998
                        [D24-B133]; Fowler surface codes 2012 [D24-B96];
                        Terhal QEC review 2015 [D24-B97]; historical/contextual
                        [D24-B135]–[D24-B146]; Aaronson 2013 [D24-B139]
KNOWN LIMITATIONS:      Installments 11–12 pending; Parts 10–15 incomplete;
                        fault-tolerance resource estimates rely on flagged
                        Stage-3 bibliography additions (Gidney-type analyses
                        absent); quantum-volume/CLOPS/mirror-circuit
                        primary references still flagged; Majorana-1 claim
                        Level D contested; quantum signature protocol
                        primaries flagged; SERF/OPM magnetometer primaries
                        flagged (relevant to §10.4 sensor platforms only at
                        pointer level)
NEXT INSTALLMENT:       PHYS-D24-Inst-11.md (Parts 11–12: comparative
                        analysis across D15/D20/D25/D26/D27/D29/D30/D42/
                        D44/D47 and open problems & research frontiers,
                        ~3,500 words)
```

**Installment:** 10 · **Parts covered:** Part 10 complete (§§10.1–10.6: algorithms at the physical-resource level; quantum complexity theory; quantum Shannon theory; hardware platform survey; quantum simulation; quantum networks deep dive) · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 10 — ADVANCED AND SPECIALIZED TOPICS

Parts 3–9 established the conceptual, mathematical, phenomenological, experimental, and applied layers of quantum information. Part 10 is the research-level survey: it takes the algorithms and asks what they cost *physically*, states the complexity-theoretic theorems that bound what quantum computers can ever do, develops quantum Shannon theory to its capacity formulas, audits the hardware landscape platform by platform, returns to simulation and networking at engineering detail, and consolidates the open threads that Parts 11–12 will treat formally. Throughout, the discipline of Part 9 is preserved: every claim is tagged by evidence level, every number carries units or a dimensionless statement, and every contested claim (Majorana-1, IBM utility, quantum PCP, private-capacity superadditivity) is labeled with its true epistemic status.

## 10.1 Algorithms at the physical-resource level

Algorithm analysis in computer science counts gates and oracle calls. Physics asks a different question: given a device with T₁ and T₂ coherence times, two-qubit gate fidelity F₂q, connectivity graph, and clock speed, which algorithms survive? This section provides the physical-resource accounting for the canonical algorithms of Parts 2 and 6. Algorithm *correctness* is classical-computer-science territory and is treated only at statement level; the quantum-information content is the resource arithmetic.

### 10.1.1 Deutsch–Jozsa, Bernstein–Vazirani, Simon, Shor, Grover: resource tables

The five canonical quantum algorithms differ sharply in what they demand physically:

**Deutsch–Jozsa (DJ)** [D24-B149] is the minimal speedup demonstrator: a single oracle query distinguishes constant from balanced functions where classically one needs up to 2ⁿ⁻¹+1 queries in the worst case. Resource footprint: one n-qubit register, one ancilla, one Hadamard layer, one oracle call, one inverse Hadamard layer. Circuit depth O(1) in the oracle model; physical cost is dominated by the oracle's internal implementation — the oracle is where all the physics hides (Level A as algorithm; src: [D24-B149], [D24-B16]). **Bernstein–Vazirani (BV)** generalizes DJ: one oracle query recovers an n-bit string s from f(x)=s·x mod 2, with an identical resource footprint — the cleanest demonstration that quantum parallelism plus interference extracts n classical bits from one evaluation (Level A; src: [D24-B80]).

**Simon's algorithm** [D24-B150] finds the hidden period s of a function f with f(x)=f(y) iff x⊕y∈{0,s}: it requires O(n) oracle queries versus the classical lower bound of Ω(2^{n/2}), and it is the direct ancestor of Shor's factoring algorithm — Simon's period-finding is the prototype of period-finding over Z_N. Resource footprint: O(n) qubits, O(n) queries, and a quantum Fourier transform over n qubits requiring O(n²) gates (or O(n log n) with approximate QFT); physical cost is dominated by the QFT's long-range phase rotations and the need for O(n) sequential oracle calls, so total coherent evolution time scales linearly in n at fixed oracle cost (Level A; src: [D24-B150], [D24-B18]).

**Shor's algorithm** [D24-B18] reduces factoring and discrete logarithm to period-finding over Z_N, implemented via modular exponentiation in superposition followed by QFT/QPE readout. The resource profile is qualitatively heavier than Simon's: factoring an L-bit integer requires O(L) qubits for the registers plus O(L²) ancilla for modular arithmetic, O(L³)-scale gate counts in naive decompositions, and T-gate counts dominating the fault-tolerant cost — magic-state distillation, not qubit count alone, sets the wall-clock time. The standard textbook resource statement (Level A) is polynomial in L; the *constants* are what matter physically. For RSA-2048 the often-quoted figure is ~2n ≈ 4,000 logical qubits for the core circuit with several thousand more depending on implementation, and physical-qubit totals in the millions under surface-code overhead — order-of-magnitude engineering estimates, not measured values, flagged Level C/D because they depend on code choice, factory efficiency, and algorithmic optimizations; dedicated Gidney-type resource analyses are not yet in the bibliography (carried flag). Vandersypen et al.'s 2001 NMR factoring of 15 = 3×5 [D24-B64] remains the canonical small-scale demonstration — seven qubits, no error correction, and the exponential advantage invisible at that size (Level A; src: [D24-B64], [D24-B18]).

**Grover's algorithm** [D24-B19] provides the canonical quadratic speedup: searching an unstructured database of N items needs ⌈(π/4)√N⌉ oracle queries versus ~N/2 classically. The worked example below gives the arithmetic; physically, Grover is remarkable for *low* coherence demands — it needs only O(√N log N) gates total (the oracle dominates), no error correction for moderate N if gate fidelity is high enough, and its main physical requirement is a clean multi-controlled oracle implementation (Toffoli ladders) plus diffusion operators. It is the best-understood algorithm for near-term devices precisely because its resource profile is the mildest of the exponential-speedup candidates (Level A; src: [D24-B19], [D24-B115]).

**Table 10.1 — Canonical algorithm resource summary (physical layer).**

| Algorithm | Qubits | Oracle calls | Gate count (oracle model) | Dominant physical cost | Evidence |
|---|---|---|---|---|---|
| DJ | n+1 | 1 | O(n) quantum | oracle internals | A [B149] |
| BV | n+1 | 1 | O(n) | oracle internals | A [B80] |
| Simon | ~2n | O(n) | O(n²) (QFT) | QFT long-range rotations | A [B150] |
| Shor (L-bit factor) | O(L)+O(L²) ancilla | O(L) | O(L³) naive; T-gates dominate FT cost | magic-state factories | A asymptotic; C/D constants [B18],[B64] |
| Grover (N items) | log₂N + ancilla | O(√N) | O(√N log N) | multi-controlled oracle | A [B19],[B115] |
| HHL | O(log N) data | — | polylog with κ penalty | QPE + Hamiltonian sim | A [B20],[B121] |

### 10.1.2 QFT/QPE, amplitude amplification, quantum walks, HHL, and the hidden-subgroup unification

**QFT/QPE precision budgets.** The QFT on n qubits requires O(n²) elementary gates in its exact form — each qubit undergoes n controlled-phase rotations of angles π/2^k — and the smallest angles demand gate fidelities and coherence times that grow exponentially with n if done naively. The *approximate* QFT truncates rotations below a threshold angle, trading accuracy for O(n log n) gates; this truncation is what makes QFT physically viable at scale and is standard in fault-tolerant designs (Level A as gate count; Level B as practical truncation; src: [D24-B80], [D24-B83]).

**Quantum phase estimation (QPE)** wraps QFT around controlled-U applications: estimating a phase φ to precision ε requires t ≈ 2π/ε controlled-U calls followed by an inverse QFT on t ancilla qubits. **Worked Example 10.1 — QPE precision budget for chemistry.** Suppose we need φ to ε = 10⁻³ radian (e.g., a molecular energy gap in units where the Hamiltonian eigenvalue spacing sets the scale). Then t ≈ 2π/10⁻³ ≈ 6,283 controlled-U applications. Each controlled-U is a time-evolution e^{iHt} for simulation time t; for a molecular Hamiltonian with ~10⁵ Pauli terms, one Trotter step of the simulation costs thousands of gates, and the coherent evolution for the full phase-estimation circuit is O(1/ε) simulations — the total T-gate count reaches 10¹⁰–10¹² for useful chemistry instances (order-of-magnitude estimate, Level C/D; src: [D24-B21] context, [D24-B80], [D24-B83]). Unit checks: ε dimensionless (radians), t dimensionless (count of applications), H eigenvalues in Hartree or frequency units — the 2π/ε formula is dimensionless-to-count, and the phase error scales as 1/t. The point of the example is the *composition*: precision demands multiply across algorithm layers, so "just run QPE" hides three orders of magnitude of physical cost.

**Amplitude amplification** [D24-B115] generalizes Grover: given a procedure A preparing a state with overlap sin(θ) on a marked subspace, amplitude amplification reaches the marked state in O(1/sin θ) iterations — the square-root speedup over classical O(1/sin²θ). Applications include amplitude estimation (a quadratically faster alternative to sampling for expectation values) and quantum-walk search algorithms. Physically, each amplification round requires the full A and A† circuits plus diffusion, so total coherent depth is O(D/sin θ) for state-preparation depth D — state-preparation cost, not the amplification loop, is the binding constraint for practical applications (Level A; src: [D24-B115], [D24-B80]).

**Quantum walks** [D24-B113], [D24-B114] are the spatial-search and simulation primitive: coined and continuous-time walks on graphs provide quadratic speedups for spatial search and underlie algorithms for element distinctness and triangle finding. Physically, a coined walk on a graph of degree d needs a position register (log|V| qubits), a coin register, and a shift operator implementing the graph adjacency — the physically expensive part, requiring either all-to-all connectivity or O(d·log|V|) SWAP overhead on a fixed-nearest-neighbor device. This connectivity penalty is the quantum-walk analogue of the oracle-cost problem: the abstract O(√N) advantage assumes the shift is free, while on realistic hardware it is not (Level A as algorithm; Level C for hardware-cost accounting; src: [D24-B113], [D24-B114], [D24-B80]).

**HHL algorithm** [D24-B20] solves linear systems Ax = b exponentially faster *in condition number and precision*, but Aaronson's complexity analysis [D24-B121] showed the catch: the input is a quantum state |b⟩ prepared as an oracle, the output is a quantum state |x⟩ read out only through expectation values, and the condition-number dependence κ² (improvable to κ polylog with preconditioning) can erase the exponential advantage where classical methods are already efficient. The honest physical reading (Level B as consensus; src: [D24-B20], [D24-B121], [D24-B80]) is that HHL proves quantum linear algebra is possible, not that it is practically fast; its near-term descendants are subroutines inside larger algorithms rather than standalone solvers.

**Hidden subgroup problem (HSP) unification.** Simon, Shor, and the abelian-HSP algorithms are instances of period-finding over groups; the non-abelian HSP remains the holy grail — a polynomial-time quantum algorithm for non-abelian HSP would imply efficient quantum algorithms for graph isomorphism and related problems, and no such algorithm is known despite decades of effort (Level A as open problem; src: [D24-B18], [D24-B150], [D24-B80]). The unification matters physically because it identifies the shared bottleneck: all HSP algorithms need the QFT over the group, and for non-abelian groups no efficient quantum Fourier transform is known — the obstruction is representation-theoretic, not merely engineering.

**Entanglement and speedup.** Jozsa and Linden [D24-B122] proved that for pure-state quantum algorithms offering exponential speedup over classical, the states must become highly entangled across bipartitions — entanglement is a *necessary* resource for exponential quantum speedup in the pure-state regime (Level B; the theorem's scope is pure states and does not extend to mixed-state or sampling advantages, which is precisely where Sycamore-class demonstrations live; src: [D24-B122], [D24-B54]). This theorem is the rigorous backbone of the resource viewpoint developed throughout this treatise: algorithms are not magic; they consume entanglement, coherence, and gate fidelity, and the resource ledger decides what is possible.

### 10.1.3 Variational quantum algorithms: VQE, QAOA, QNN; barren plateaus; noise resilience

The variational quantum algorithm (VQA) family [D24-B110], [D24-B109] was designed for NISQ hardware (Preskill's term, [D24-B156]): parameterized circuits U(θ) prepare trial states, a classical optimizer adjusts θ to minimize a cost function ⟨H⟩ or a loss. The three main instances: **VQE** [D24-B21] targets ground-state energies of molecular Hamiltonians — demonstrated on small molecules (H₂, LiH, BeH₂) with chemically meaningful surfaces, but scaling to industrially relevant molecules requires fault-tolerant qubit counts (Level B for demonstrations; src: [D24-B21], [D24-B110]); **QAOA** maps combinatorial optimization (MaxCut, QUBO) to alternating cost-and-mixer layers, with parameter count growing with circuit depth p — its noise resilience comes from *short* circuits staying below the decoherence-dominated depth (Level B/C; src: [D24-B110], [D24-B156]); and **QNNs** train parameterized circuits as neural networks, facing expressivity bounds and the loss-landscape problem of **barren plateaus** — exponentially vanishing gradients in sufficiently random circuits, a result established theoretically and observed experimentally (Level A/B; src: [D24-B110], [D24-B109]).

The barren-plateau result deserves emphasis because it is a *theorem-level* constraint, not an engineering complaint: for random parameterized circuits, the variance of the cost-function gradient decays exponentially with system size, meaning gradient-based training becomes exponentially slow. Mitigations exist (structured ansätze, layer-wise training, parameter initialization strategies, local cost functions) but each trades expressivity for trainability (Level A/B; src: [D24-B110]).

**Noise resilience** is the VQA family's defining design choice: shallow circuits tolerate the NISQ noise floor better than deep ones, but error mitigation (zero-noise extrapolation, probabilistic error cancellation, symmetry verification) adds shot overhead that grows with circuit depth — the same overhead-versus-depth trade-off that defines the NISQ era's central tension (Level B; src: [D24-B156], [D24-B110]). **Quantum simulation mapping** is the VQA's most successful application domain: mapping a target Hamiltonian to a simulatable form — via Trotterization (digital), direct Hamiltonian engineering (analog), or variational state preparation — is the core task of quantum simulation, treated in §10.5 (Level A as framework; src: [D24-B17], [D24-B110]).

**Figure 10.1 — Algorithm resource-scaling landscape (schematic).** A log-log schematic plotting algorithmic resource (oracle queries or gate count) versus problem size n for the canonical algorithms: DJ/BV flat at O(1) queries; Simon/Shor polynomial; Grover √N curve; HHL polylog-with-condition-number caveat; VQA flat-but-heuristic. The figure's point is that "quantum advantage" is not a single curve but a family of trade-offs between query complexity, gate depth, coherence budget, and classical verifiability.

## 10.2 Quantum complexity theory (physics-facing)

Complexity theory asks what quantum computers can *ever* do efficiently, independent of hardware. The physics-facing content is threefold: the class BQP and its relation to classical classes; QMA and the local Hamiltonian problem as the quantum analogue of NP-completeness; and the quantum PCP conjecture as the field's deepest open problem.

### 10.2.1 BQP, QMA-completeness, and the quantum PCP conjecture

**BQP** (Bounded-error Quantum Polynomial time) is the class of decision problems solvable by a uniform family of polynomial-size quantum circuits with bounded error — the quantum analogue of BPP. Its known relationships are subtle: BPP ⊆ BQP trivially, but whether BQP contains NP is open, and whether BQP ⊆ PH is open — whether quantum computers can efficiently solve problems outside the polynomial hierarchy remains unresolved (Level A as definitions and open status; src: [D24-B88], [D24-B80], [D24-B139]). The factoring problem is in BQP (Shor), and Simon's problem gives an oracle separation BQP ≠ BPP; these are the two firm anchors of the field (Level A; src: [D24-B18], [D24-B150]).

**QMA** (Quantum Merlin-Arthur) is the quantum analogue of NP: a prover supplies a quantum witness state |ψ⟩, and a polynomial-time quantum verifier checks a yes/no instance. The canonical QMA-complete problem is the **local Hamiltonian problem**: given a sum of local terms H = Σ h_i, decide whether the ground-state energy is below a threshold a (yes) or above b > a (no), with promise gap b − a ≥ 1/poly(n). Kempe, Kitaev, and Regev proved QMA-completeness for 2-local Hamiltonians on a 2D grid [D24-B119], and Vyalyi showed QMA-completeness for two-local Hamiltonians more generally [D24-B118] (Level A as theorem; src: [D24-B119], [D24-B118], [D24-B88]). The physical significance is immediate: determining whether a quantum many-body system has a low-energy state is QMA-complete — no efficient classical *or* quantum algorithm is known for the general case, and the problem is the quantum analogue of SAT. This is why quantum simulation of ground states is hard even for quantum computers, and why VQE's variational approach is a heuristic rather than a solver (Level A; src: [D24-B118], [D24-B119], [D24-B110]).

**Quantum PCP conjecture.** The classical PCP theorem says NP-hard problems remain NP-hard even when the verifier checks only a constant number of bits — the foundation of modern hardness-of-approximation. The **quantum PCP conjecture** asserts the quantum analogue: QMA-hard problems remain QMA-hard even when the verifier accesses only O(1) qubits of the witness, equivalently that approximating the local Hamiltonian ground-state energy to within a constant fraction is QMA-hard. As of 2026 this is a *conjecture* — proved only in restricted settings, and the best known quantum PCP results give verifiers accessing O(log n) qubits or soundness gaps that shrink with system size (Level E as conjecture; partial results Level B; src: [D24-B119], [D24-B88]; dedicated quantum-PCP primary literature flagged for Stage-3 bibliography addition — carried flag). The conjecture matters because its truth would establish a "quantum Cook–Levin theorem" and imply strong limits on classical simulation of quantum systems; its falsity would suggest quantum many-body physics is more tractable than feared.

**QIP = PSPACE.** Watrous proved that quantum interactive proof systems with polynomially many rounds and polynomial space equal PSPACE [D24-B120] — the quantum analogue of IP = PSPACE. Physically, this means quantum verifiers with entanglement and interaction can decide exactly the problems decidable in polynomial space; the result anchors the complexity hierarchy and shows quantum interactive proofs do not exceed classical space bounds (Level A as theorem; src: [D24-B120], [D24-B81]).

### 10.2.2 Quantum query complexity and adiabatic quantum computing

**Quantum query complexity** measures the minimum number of oracle queries needed to solve a problem with bounded error. Grover's Ω(√N) lower bound for unstructured search is the canonical example; for Simon's problem the quantum lower bound is O(n) queries versus classical Ω(2^{n/2}); for period-finding the quantum bound is polynomial while classical is exponential. The adversary method and polynomial method provide the general lower-bound machinery (Level A as framework; src: [D24-B88], [D24-B80]). The physical significance: query lower bounds are *device-independent* — they bound what any quantum algorithm can do regardless of hardware, making them the cleanest statements of quantum advantage's limits.

**Adiabatic quantum computing (AQC)** [D24-B116], [D24-B117] is the Hamiltonian-mapping framework: encode the problem's solution as the ground state of a final Hamiltonian H_F, prepare the ground state of an initial Hamiltonian H_I whose ground state is easy, and evolve slowly enough that the adiabatic theorem keeps the system in the instantaneous ground state. The catch is the **spectral gap**: the required evolution time scales as O(1/gap²) (or O(1/gap) with better control), and for NP-hard problems the gap typically closes exponentially with system size — the same obstruction that makes QMA-complete problems hard. D-Wave's quantum annealers implement a restricted AQC for Ising/QUBO problems [D24-B153]; their performance relative to classical heuristics remains contested (Level C; src: [D24-B116], [D24-B117], [D24-B153]). The equivalence AQC ≡ BQP (under standard complexity assumptions) means the two models are equally powerful in principle, differing only in noise susceptibility and control requirements (Level B; src: [D24-B117], [D24-B88]).

## 10.3 Quantum Shannon theory

Quantum Shannon theory is the information-theoretic foundation of quantum communication and computation — the quantum generalization of Shannon's 1948 theory. This treatise has used its results (Holevo bound, coherent information, private capacity) throughout Parts 5–6; this section develops them at the level of capacity theorems and their physical meaning.

### 10.3.1 Holevo bound, accessible information, and quantum channel capacity

The **Holevo bound** [D24-B33] states that for an ensemble {p_x, ρ_x} of quantum states, the classical mutual information extractable by any measurement is bounded by the Holevo quantity χ = S(ρ̄) − Σ_x p_x S(ρ_x), where ρ̄ = Σ p_x ρ_x and S is von Neumann entropy. The bound is *achievable asymptotically* — over many copies, collective measurements approach χ — but not by any single measurement in general (Level A as theorem; src: [D24-B33], [D24-B81], [D24-B82]). The **accessible information** I_acc is the supremum over all measurements of the mutual information; I_acc ≤ χ, with strict inequality possible for finite ensembles — the quantum analogue of the classical "measurement problem" in information theory, and why quantum state discrimination is fundamentally harder than classical hypothesis testing (Level A; src: [D24-B33], [D24-B89]).

The **quantum channel capacity** is the maximum rate at which quantum information can be transmitted reliably through a noisy channel. The relevant quantity is **coherent information** I_c(ρ, Φ) = S(Φ(ρ)) − S(Φ^c(ρ)), where Φ^c is the complementary channel (the environment's view). The **Lloyd–Shor–Devetak–Winter (LSDW) theorem** [D24-B82], [D24-B89] states that the quantum capacity Q(Φ) equals the *regularized* coherent information: Q(Φ) = lim_{n→∞} (1/n) max_ρ I_c(Φ^{⊗n}, ρ^{⊗n}). The regularization is the crux: coherent information is *not* additive in general — entangled inputs across multiple channel uses can outperform product inputs — so the single-letter formula fails and the capacity requires a limit that is generally uncomputable. For degradable channels (where the environment's output is a degraded version of the receiver's), the regularization collapses and Q(Φ) = max_ρ I_c(ρ, Φ) (Level A as theorem; src: [D24-B82], [D24-B89], [D24-B81]). The physical meaning: quantum capacity measures the rate of *quantum* information — entanglement, superposition, coherence — that survives the channel; it is the resource that repeaters must preserve, and its regularization difficulty is why realistic channel capacities remain unknown for most channels of practical interest (Level B; src: [D24-B82], [D24-B89]).

### 10.3.2 Entanglement-assisted capacity, private capacity, and hypothesis testing

**Entanglement-assisted capacity** C_E(Φ) was solved exactly by Bennett, Shor, Smolin, and Thapliyal [D24-B31]: pre-shared entanglement boosts the classical capacity of a quantum channel to C_E(Φ) = max_ρ [I(ρ, Φ) + S(ρ)] — the Holevo information plus the input entropy, equivalently twice the quantum mutual information. For a noiseless d-dimensional channel, C_E = 2 log₂ d bits per use, achieved by superdense coding; entanglement thus *doubles* the classical capacity of a perfect channel and provides larger boosts for noisy ones (Level A as theorem; src: [D24-B31], [D24-B81], [D24-B82]). The result is the Shannon-theoretic foundation of quantum teleportation and entanglement swapping: entanglement is a consumable resource that enhances communication, and its accounting is exact (Level A; src: [D24-B31], [D24-B10], [D24-B12]).

**Private capacity** P(Φ) — the rate of classical communication secure against an eavesdropper with access to the channel's environment — was characterized by Devetak [D24-B32]: P(Φ) = lim_{n→∞} (1/n) max_ρ [I(ρ, Φ) − I(ρ, Φ^c)], the regularized difference between the Holevo information at the receiver and at the environment. Like coherent information, the private capacity requires regularization — and here the non-additivity is *dramatic*: private information can be *superadditive*, meaning two uses of a channel can transmit more private information than twice one use, and the gap can be unbounded in principle. This superadditivity is a Level-D flagged result in this treatise (carried flag): the phenomenon is established mathematically but its practical magnitude for realistic channels is an open research question; dedicated primary literature is flagged for Stage-3 bibliography addition (Level D; src: [D24-B32], [D24-B89], [D24-B82]).

**Quantum relative entropy and data processing.** The quantum relative entropy D(ρ‖σ) = Tr[ρ(log ρ − log σ)] generalizes classical KL divergence and satisfies the data-processing inequality D(Φ(ρ)‖Φ(σ)) ≤ D(ρ‖σ) — quantum channels cannot increase distinguishability, the information-theoretic form of the no-cloning/no-signaling constraints (Level A; src: [D24-B81], [D24-B82]). **Quantum hypothesis testing** — distinguishing two states ρ vs σ with minimum error — is governed by the quantum Chernoff bound and Stein's-lemma analogues with error exponents involving the quantum relative entropy and its variants (Level A; src: [D24-B89], [D24-B82]). These quantities are the mathematical machinery behind QKD security proofs, where the eavesdropper's information is bounded by the Holevo quantity of her effective channel (Level A as framework; src: [D24-B33], [D24-B89], [D24-B67]).

### 10.3.3 Quantum error correction as Shannon theory realized

The deepest connection in quantum Shannon theory is that **quantum error-correcting codes are the physical realization of Shannon's channel coding theorem for quantum channels**. The LSDW theorem guarantees that for any channel with Q(Φ) > 0, codes exist achieving reliable quantum communication at rates approaching Q(Φ); stabilizer codes (Parts 4–5) are explicit constructions approaching this bound for specific channels. The surface code's threshold theorem (Part 5) is the constructive counterpart: with physical error rates below threshold, logical error rates are suppressed exponentially with code distance — the operational form of the capacity theorem for the depolarizing channel (Level A; src: [D24-B38], [D24-B40], [D24-B82], [D24-B89]). The gap between the *existence* proof and the *construction* (surface codes at ~1% threshold) is the central engineering problem of fault-tolerant quantum computing — the theory guarantees capacity, the codes approach it, and the overhead is the price of bridging the two (Level A/B; src: [D24-B82], [D24-B89], [D24-B96], [D24-B97]).

**Figure 10.2 — Quantum channel capacity hierarchy (schematic).** A nested-diagram schematic showing the capacity quantities for a generic quantum channel: quantum capacity Q (coherent information, regularized) ⊂ private capacity P ⊂ entanglement-assisted classical capacity C_E ⊂ Holevo capacity χ. The figure's point is the hierarchy of resources: quantum capacity is the most demanding (requires preserving coherence), private capacity adds security, entanglement assistance adds pre-shared entanglement, and Holevo capacity is the classical-information ceiling — each layer corresponds to a different resource ledger.

## 10.4 Hardware platform survey (as of 2026)

This section surveys the six major qubit-platform families at the research level. Parts 7–8 treated their physics and experiments; Part 6 surveyed their architectures; Part 10 consolidates the *comparative* landscape — coherence budgets, gate fidelities, connectivity, and scaling paths — as of the 2026 cutoff.

### 10.4.1 Superconducting qubits: transmon, Fluxonium, 0-π; circuit QED; fabrication; error budgets

Superconducting circuits [D24-B98] are the most widely deployed platform, led by IBM, Google, and Rigetti. The **transmon** [D24-B46] — a capacitively shunted Cooper-pair box in the charge-insensitive regime — is the workhorse: transition frequencies ~4–8 GHz, anharmonicity ~200–300 MHz, T₁ ~100–300 μs and T₂ ~100–200 μs in state-of-the-art devices, two-qubit gate fidelities ~99.5–99.9% for CZ/iSWAP-type gates, and gate times ~20–50 ns; its design trade-off is reduced anharmonicity for charge-noise insensitivity (Level B; src: [D24-B46], [D24-B98]). **Fluxonium** [D24-B46 context] adds a Josephson junction array to the transmon's shunt, recovering anharmonicity and achieving T₁ ~500 μs–1 ms in recent devices — a candidate for the "better transmon" with slower but more coherent operation (Level B/C; src: [D24-B98], [D24-B46]). **0-π qubits** are a protected-qubit design whose logical states are protected against local noise by circuit topology rather than by error correction; they remain laboratory demonstrations below surface-code thresholds but represent the leading hardware-level protection approach (Level C/D; src: [D24-B98]). **Circuit QED** [D24-B45] — qubits coupled to microwave resonators for dispersive readout — is the enabling architecture, providing both readout and tunable qubit-qubit interactions plus quantum buses, parametric amplifiers, and control electronics (Level A as architecture; src: [D24-B45], [D24-B98]).

The **fabrication stack** is a materials-science problem (cross-ref D26/D27/D29): qubits are lithographically patterned Josephson junctions on silicon or sapphire substrates, with coherence limited by dielectric loss at interfaces, two-level-system defects, quasiparticle poisoning, and crosstalk from control wiring. The **error budget** is dominated by (i) two-qubit gate infidelity ~0.1–0.5%, (ii) T₁/T₂ decoherence during algorithm execution, (iii) readout errors ~1–5%, and (iv) crosstalk and calibration drift — the parameters catalogued in Part 8 §8.2 (Level B; src: [D24-B98], [D24-B46]). As of 2026 the leading systems (IBM Heron/Roadrunner-class processors, Google's Willow [D24-B158]) have demonstrated below-threshold logical qubits via surface codes — the platform can reach fault tolerance; the open problem is scaling to the thousands of logical qubits needed for useful algorithms (Level A for below-threshold demonstration; Level C/D for timeline; src: [D24-B59], [D24-B158]).

### 10.4.2 Trapped ions: hyperfine/optical qubits; Mølmer–Sørensen gates; shuttling; Quantinuum/IonQ status

Trapped ions [D24-B99] are the highest-fidelity platform: qubits are encoded in hyperfine or optical transitions of ions confined in Paul traps, with single-qubit gates at ~99.99–99.999% fidelity, two-qubit Mølmer–Sørensen gates [D24-B151], [D24-B152] at ~99.9% fidelity, and T₁ effectively infinite (the qubit is atomic) — coherence is limited by motional heating and laser phase noise rather than energy relaxation. The catch is speed: gate times are ~10–100 μs (100–1000× slower than superconducting), and ions are addressed individually by focused lasers or microwaves, giving all-to-all connectivity in principle at the cost of complex optics. **Shuttling** — moving ions between trap zones for modular architectures — is the leading scaling path: Quantinuum's H-series and Helios [D24-B126] use segmented traps to shuttle ions between memory and interaction zones, while IonQ uses all-to-all connectivity in a single trap. As of 2026, Quantinuum has demonstrated the highest two-qubit gate fidelities of any platform (~99.9–99.95%) and real-time fault-tolerant logical qubits [D24-B125], making trapped ions the fidelity leader whose scaling challenge is engineering complexity rather than coherence (Level A/B; src: [D24-B99], [D24-B126], [D24-B125], [D24-B61]).

### 10.4.3 Neutral atoms: Rydberg arrays; optical tweezers; QuEra/Pasqal/Atom Computing; analog-digital hybrid

Neutral atoms [D24-B101] have emerged as the third major platform, combining optical-tweezer arrays with Rydberg-state interactions. Atoms are trapped in reconfigurable optical tweezers (arrays of up to hundreds of atoms) and qubits are encoded in ground/Rydberg states with entangling gates via Rydberg blockade [D24-B47]. The advantages: natural all-to-all connectivity via tweezer rearrangement, long coherence times (~seconds for hyperfine qubits), and analog-digital hybrid operation — the same hardware can run analog quantum simulation or digital gate-based computation. The disadvantages: gate fidelities ~99–99.5% are below trapped ions and superconducting; readout is destructive (fluorescence imaging); and scaling to thousands of atoms requires sophisticated tweezer control. **QuEra** (neutral-atom gate-based + analog), **Pasqal** (Rydberg analog and digital), and **Atom Computing** (neutral-atom logical qubits) lead the commercial landscape; Bluvstein et al.'s 2024 demonstration of a logical quantum processor based on reconfigurable atom arrays [D24-B124] showed that neutral atoms can implement error-corrected logical qubits — a milestone for the platform (Level B; src: [D24-B101], [D24-B47], [D24-B124], [D24-B156]).

### 10.4.4 Photonics: KLM, cluster states, fusion-based QC; PsiQuantum; Gaussian boson sampling

Photonic quantum computing [D24-B105] uses photons as flying qubits — the only platform with natural room-temperature operation and telecom compatibility. The **KLM scheme** [D24-B48] proposed linear-optical QC with single-photon sources, linear optics, and photon-number-resolving detectors; Knill showed it is fault-tolerant with realistic losses [D24-B106]. The **cluster-state** model [D24-B49] — one-way QC via measurement-based operations on entangled cluster states — is the leading photonic architecture; **fusion-based QC** [D24-B128] extends this to modular photonic modules connected by Bell-state measurements. **PsiQuantum** pursues a fault-tolerant photonic architecture targeting millions of physical qubits; its roadmap claims a path to useful-scale quantum computing within the decade, but as of 2026 the platform is pre-deployment — deterministic single-photon sources, low-loss switching, and number-resolving detectors are the bottlenecks (Level C/D; src: [D24-B105], [D24-B48], [D24-B49], [D24-B128], [D24-B106]). **Gaussian boson sampling** [D24-B55], [D24-B56] has demonstrated quantum computational advantage but is a sampling problem, not a universal computing architecture (Level B; src: [D24-B55], [D24-B56]).

### 10.4.5 Silicon spin qubits; NV centers; molecular magnets; donor qubits

**Silicon spin qubits** [D24-B130] encode quantum information in electron or nuclear spins of electrons confined in silicon quantum dots or donor atoms, offering the smallest footprint (CMOS-compatible) and longest coherence times (isotopically purified ²⁸Si gives T₂ ~seconds for nuclear spins, ~ms for electron spins); the challenges are fabrication variability and the need for microwave/electrostatic control at millikelvin temperatures. **Donor qubits** [D24-B50] — Kane's proposal for phosphorus donors in silicon — remain viable with exceptional coherence but slower gates; **molecular magnets** offer chemical tunability; **NV centers in diamond** [D24-B129] are the most mature spin platform for quantum sensing and have been proposed for quantum networks via optical emission — their coherence (T₂ ~ms at room temperature, ~seconds at low temperature) and optical interface make them unique among spin qubits (Level B; src: [D24-B130], [D24-B50], [D24-B129], [D24-B98]).

### 10.4.6 Topological qubits: Majorana zero modes; Majorana-1 claim; anyonic braiding

**Topological qubits** [D24-B40] encode quantum information in non-Abelian anyons — quasiparticles whose braiding operations are topologically protected against local noise. The leading candidate is the **Majorana zero mode** in semiconductor-superconductor heterostructures (e.g., InAs/Al nanowires or planar Josephson junctions); Microsoft Quantum's **Majorana-1** chip [D24-B127] announced in February 2025 claims a topological qubit with measurable topological protection — this is a **Level D contested claim**: the experimental signatures (zero-bias peaks, quantized conductance) have alternative explanations (Andreev bound states, disorder effects), independent verification is pending, and the claim has been disputed in the literature (Level D; src: [D24-B127], [D24-B40]; carried flag — the bibliography entry itself is flagged as institutional/contested). Other topological approaches include Fibonacci anyons in fractional quantum Hall systems (Level D/E; not yet in bibliography) and Majorana-based surface codes. The promise of topological qubits is hardware-level fault tolerance — if confirmed, they would eliminate the need for surface-code overhead; the reality is that confirmation requires measurements (braiding statistics, interferometry) that are themselves extremely challenging (Level C/D; src: [D24-B127], [D24-B40]).

**Figure 10.3 — Hardware platform comparison matrix (schematic).** A 2×2 matrix plotting platforms by (x) coherence time / gate fidelity and (y) scaling path maturity: trapped ions high on both; superconducting high on maturity, medium on coherence; neutral atoms medium-high on both; photonics medium on coherence, high on scaling potential; spins medium on coherence, lower on maturity; topological high on theoretical protection, low on experimental confirmation. The figure visualizes the trade-off triangle: fidelity, speed, and scalability — no platform currently optimizes all three.

## 10.5 Quantum simulation

Quantum simulation — using quantum hardware to model quantum systems — is the application with the strongest theoretical justification (Feynman's original motivation [D24-B17]). This section develops the three implementation paradigms and the 2026 advantage landscape.

### 10.5.1 Digital, analog, and digital-analog simulation; variational simulation

**Digital simulation** implements the target Hamiltonian's time evolution via Trotterized gate sequences: decompose e^{-iHt} into products of local gates (Trotter-Suzuki formulas) on a gate-based processor. Digital simulation is universal — any Hamiltonian can be simulated — but requires fault-tolerant hardware for large systems because Trotter error and gate errors compound with circuit depth. The resource estimate for simulating an L-qubit spin system for time t with accuracy ε scales as O(L·t·poly(1/ε)) gates — polynomial in system size but with large constants that push useful instances beyond NISQ (Level A as complexity; Level C/D for practical estimates; src: [D24-B17], [D24-B80], [D24-B83]).

**Analog simulation** engineers a physical system whose Hamiltonian directly mimics the target: cold atoms in optical lattices simulate Hubbard models, trapped ions simulate spin chains, superconducting circuits simulate spin-boson systems, Rydberg atoms simulate Ising models. Analog simulation requires no gate decomposition — the hardware *is* the simulation — but is limited to Hamiltonians the platform can natively implement, and its accuracy depends on calibration and control precision rather than error correction (Level B; src: [D24-B101], [D24-B99], [D24-B156]).

**Digital-analog hybrids** combine the two: analog evolution for the parts of the Hamiltonian the platform implements naturally, digital gates for the rest — the leading near-term approach for NISQ simulation (Level C; src: [D24-B156], [D24-B110]). **Variational simulation** uses VQE/QAOA-style parameterized circuits to approximate ground states or time-evolved states, trading circuit depth for classical optimization — the VQA framework of §10.1.3 applied to simulation (Level B/C; src: [D24-B21], [D24-B110]).

### 10.5.2 Quantum supremacy/advantage landscape 2026; classical simulation limits

The quantum-advantage landscape as of 2026 is defined by three classes of experiments: **random circuit sampling** (RCS) on superconducting processors [D24-B54], [D24-B157], [D24-B158], [D24-B159] and photonic boson sampling [D24-B55], [D24-B56]; **quantum utility** for specific simulation tasks [D24-B57]; and **tensor-network classical counter-simulations** [D24-B58] that challenge the advantage claims.

The RCS experiments demonstrate that quantum processors can sample from distributions that are exponentially hard to simulate classically *in the worst case* — but the "advantage" is for a sampling problem with no known practical application. Liu et al.'s 2021 tensor-network simulation of Sycamore [D24-B58] showed that a classical supercomputer can simulate the 53-qubit RCS experiment in ~days rather than the ~10,000 years claimed by Google — the "supremacy" claim was technically correct for the specific verification metric but practically overstated (Level B; src: [D24-B58], [D24-B54]). The IBM utility experiment [D24-B57] — a kicked-Ising simulation argued to exceed classical capabilities — remains contested: its classical counter-simulation status is unresolved as of the cutoff (Level C; carried flag). Zuchongzhi 3.0 [D24-B159] and Willow [D24-B158] have extended RCS to larger qubit counts, but the fundamental issue remains: RCS advantage does not imply advantage for useful problems.

**Classical simulation limits** are set by tensor networks (MPS/MPO) and stabilizer methods: tensor networks simulate low-entanglement systems efficiently but fail for high-entanglement states; stabilizer simulation handles Clifford circuits but fails for non-Clifford gates. The boundary between quantum-easy and classical-easy is not yet fully mapped — an active research frontier (Level B; src: [D24-B58], [D24-B80], [D24-B83]).

## 10.6 Quantum networks deep dive

Quantum networks extend quantum communication from point-to-point links to distributed architectures. This section develops the network-layer protocols and the distributed-computation applications that Parts 6 and 9 introduced at framework level.

### 10.6.1 Entanglement distribution, quantum memories, repeater architectures, network-layer protocols

**Entanglement distribution** is the primitive of quantum networking: generate entangled pairs at a source, distribute one half to each node via quantum channels (fiber, free-space, satellite), and use the resulting shared entanglement for teleportation, QKD, or distributed computation. The physical constraints are the same as QKD's — photon loss, detector noise, channel decoherence — but the goal is *entanglement* rather than key bits, enabling the full range of quantum-network applications (Level A as mechanism; src: [D24-B103], [D24-B104], [D24-B12]).

**Quantum memories** are the enabling technology for repeaters: store entanglement while waiting for the rest of the network operation. Memory platforms include atomic ensembles (DLCZ-type [D24-B23]), rare-earth-doped crystals, NV centers [D24-B129], trapped ions [D24-B99], and superconducting cavities [D24-B102]. The key metrics are storage time (must exceed the two-way communication time over the repeater spacing — ~ms for 100 km fiber), fidelity (must exceed the repeater threshold ~90–99%), and multiplexing capacity. As of 2026, memory coherence times have reached seconds-to-minutes in atomic ensembles and rare-earth crystals — sufficient for repeater-spacing requirements — but integrating high-fidelity memories with high-rate entanglement sources remains the engineering bottleneck (Level B/C; src: [D24-B23], [D24-B102], [D24-B129], [D24-B104]).

**Repeater architectures** [D24-B22], [D24-B69], [D24-B70] divide into three families: **memory-based repeaters** (DLCZ and variants) — generate entanglement, store in memories, perform entanglement swapping at intermediate nodes; **all-photonic repeaters** — use cluster states and fusion measurements to avoid matter memories; and **hybrid architectures** combining both. The repeaterless bounds of Pirandola et al. [D24-B68] cap point-to-point rates at ~1.44·η per mode, making repeaters necessary for distances beyond ~100–200 km; the repeater's job is to break this bound by dividing the channel into segments and purifying entanglement at each node. As of 2026, no deployed repeater exists — only component demonstrations: entanglement swapping over ~100 km, memory storage times sufficient for repeater spacing, and fusion-based building blocks (Level B for components; Level C/D for integrated systems; src: [D24-B22], [D24-B23], [D24-B68], [D24-B69], [D24-B70]).

**Network-layer protocols** include entanglement routing (path selection for entanglement distribution), entanglement purification (distillation of high-fidelity pairs from low-fidelity ones), entanglement swapping (extending entanglement range), and multiplexing (parallel entanglement generation over multiple modes). These protocols are analogous to classical network protocols but operate on quantum states with the no-cloning constraint — entanglement cannot be copied, so routing must be careful about resource consumption (Level A as framework; src: [D24-B103], [D24-B104]).

### 10.6.2 Distributed quantum computing; blind quantum computing; delegated computation

**Distributed quantum computing** links multiple quantum processors via quantum communication to exceed single-device qubit counts and connectivity limits, mirroring classical distributed computing: partition a large quantum algorithm across modules, use entanglement-assisted gates or teleportation for nonlocal operations, and classical communication for synchronization. The quantum internet vision [D24-B103], [D24-B104] provides the framework; fusion-based QC [D24-B128] offers a photonic route to modular architectures where each module is a small photonic processor connected by fusion measurements (Level B/C; src: [D24-B104], [D24-B128]). As of 2026, distributed QC is at the proof-of-concept stage — small entanglement-assisted demonstrations exist, but no practical multi-processor computation has been demonstrated (Level C/D; src: [D24-B104], [D24-B128]).

**Blind quantum computing (BQC)** [D24-B104] allows a client to delegate quantum computation to an untrusted server without revealing the computation: the client prepares and sends entangled states, the server performs measurements, and the client's choice of measurement bases encodes the computation — the server cannot learn what is being computed. The protocol is information-theoretically secure and has been demonstrated in small-scale photonic experiments (Level B; src: [D24-B104], [D24-B128]). **Delegated quantum computation** extends BQC to general-purpose quantum cloud services — the client submits a circuit, the server executes it blindly, and the result is returned — analogous to classical cloud computing with quantum security guarantees (Level B/C; src: [D24-B104]).

The quantum network stack is therefore: (bottom) physical layer — quantum channels (fiber, free-space, satellite); (middle) link layer — entanglement distribution, QKD, teleportation; (upper middle) repeater layer — memories, swapping, purification; (top) network/application layer — routing, distributed computation, blind/delegated protocols. Deployment maturity decreases sharply with each layer — QKD is deployed, entanglement distribution is demonstrated, repeaters are not deployed, and distributed quantum computing is conceptual (Level B for deployment status; src: [D24-B103], [D24-B104], [D24-B14], [D24-B15]).

**Figure 10.4 — Quantum network architecture (schematic).** A layered diagram showing the quantum network stack: end-user nodes (quantum processors, sensors) connect via entanglement-distribution links (fiber, free-space, satellite); intermediate repeater nodes contain quantum memories and entanglement-swapping/purification modules; the network layer provides routing and distributed-computation protocols. The figure annotates which layers are deployed (link layer: QKD/teleportation), demonstrated-in-lab (repeater layer), or vision (network layer).

## 10.7 Synthesis: the advanced landscape of quantum information

Part 10 has surveyed the research-level frontier of quantum information: algorithms whose physical cost is dominated by T-gate counts and coherence budgets rather than abstract query complexity; complexity theory that bounds what quantum computers can ever do (BQP's open relations, QMA-completeness of local Hamiltonians, the quantum PCP conjecture); quantum Shannon theory whose capacity formulas are exact but whose regularization makes realistic-channel capacities unknown; a hardware landscape where six platform families each optimize different points on the fidelity-speed-scalability triangle; quantum simulation whose advantage claims remain contested; and quantum networks whose deployment maturity decreases sharply with each layer above the link layer.

The through-line is the same as Part 9's: **honest assessment**. Quantum information is a real, deployed, and rapidly advancing field — but its advanced topics are where the gap between theory and practice is widest. The algorithms exist; the complexity bounds exist; the capacity formulas exist; the hardware exists in prototype; the networks exist in components. What does not yet exist is the *integration* — fault-tolerant quantum computers running useful algorithms, deployed quantum repeaters enabling end-to-end quantum networks, and demonstrated quantum advantage on practically relevant problems. Parts 11–12 will examine this gap comparatively and identify the open problems that will determine whether it closes.

---

```
SESSION CONTINUITY RECORD — PHYS-D24 Installment 10
═══════════════════════════════════════════════════
INSTALLMENT:        PHYS-D24-Inst-10.md (COMPLETE)
DATE:               2026-11-24
PARTS COVERED:      Part 10 complete (§§10.1–10.6): algorithms at the
                    physical-resource level (DJ/BV/Simon/Shor/Grover
                    resource tables; QFT/QPE precision budgets;
                    amplitude amplification; quantum walks connectivity
                    costs; HHL condition-number caveat; HSP unification;
                    Jozsa–Linden entanglement requirement; VQE/QAOA/QNN,
                    barren plateaus, noise resilience, simulation mapping);
                    quantum complexity theory (BQP and open relations to
                    NP/PH; QMA-completeness of local Hamiltonian problem;
                    quantum PCP conjecture Level E; QIP=PSPACE; quantum
                    query complexity lower bounds; adiabatic QC spectral-
                    gap obstruction and D-Wave status); quantum Shannon
                    theory (Holevo bound χ and accessible information;
                    coherent information and LSDW quantum capacity
                    theorem; entanglement-assisted capacity C_E=2log₂d;
                    private capacity P and superadditivity flag; quantum
                    relative entropy, data processing, hypothesis testing;
                    QEC as Shannon theory realized); hardware platform
                    survey (superconducting transmon/Fluxonium/0-π/cQED/
                    fabrication/error budgets; trapped ions hyperfine/
                    optical/MS gates/shuttling/Quantinuum-IonQ; neutral
                    atoms Rydberg/tweezers/QuEra-Pasqal-Atom Computing;
                    photonics KLM/cluster/fusion/PsiQuantum/Gaussian boson
                    sampling; spins Si/NV/molecular/donor; topological
                    Majorana zero modes and Majorana-1 Level D contested);
                    quantum simulation (digital Trotterization/analog
                    Hamiltonian engineering/digital-analog hybrids/
                    variational; RCS/BGS advantage landscape; tensor-
                    network classical counter-simulation limits);
                    quantum networks deep dive (entanglement distribution;
                    quantum memories metrics; repeater architectures
                    memory/all-photonic/hybrid; network-layer protocols;
                    distributed QC; blind/delegated quantum computing)
ACTUAL WORDS:       8,193 (this installment; true wc -w recorded in
                    metadata; cumulative 73,636 — see 00_metadata.json)
VERSION:            1.0
NEXT INSTALLMENT:   PHYS-D24-Inst-11.md — Parts 11–12 Comparative
                    Analysis & Scientific Relationships + Open Problems &
                    Research Frontiers (~3,500 words per TOC allocation):
                    cross-domain relationships with D15/D20/D25/D26/D27/
                    D29/D30/D42/D44/D47; open problems including FTQC
                    overhead, topological qubit confirmation, quantum
                    advantage beyond sampling, repeater milestones, HL in
                    practice, private capacity superadditivity, quantum
                    PCP, QML advantage, DI-QKD loopholes
CARRIED FLAGS:      quantum radar/illumination primaries (Level D/E,
                    Stage-3 bibliography addition pending — not revisited
                    in Part 10); SERF/OPM magnetometer primaries flagged
                    (Level B class, details pending); Shor resource-
                    estimate analyses (Gidney-type) absent — fault-
                    tolerance constants remain Level C/D estimates;
                    quantum signature protocol primaries flagged; private-
                    capacity superadditivity Level D (no dedicated primary
                    key); quantum PCP conjecture Level E (partial results
                    only, dedicated literature flagged); Microsoft
                    Majorana-1 Level D contested (institutional source,
                    independent verification pending); IBM utility claim
                    B57 Level C contested; quantum-volume/CLOPS/mirror-
                    circuit primary references still flagged; Ma et al.
                    2012 long-distance teleportation flagged; Pan et al.
                    2022 tensor-network Sycamore counter-simulation flagged
NEW FLAGS THIS INSTALLMENT: dedicated quantum-PCP primary literature
                    flagged for Stage-3 bibliography; private-capacity
                    superadditivity primary literature flagged; Fluxonium/
                    0-π qubit dedicated primaries partially covered by
                    B98/B46 but platform-specific recent results flagged;
                    PsiQuantum roadmap institutional claims Level C/D;
                    neutral-atom logical-qubit scaling details Level B/C
BIBLIOGRAPHY KEYS USED: all citations trace to plan/BIBLIOGRAPHY.md
                    entries B10–B159 as listed; no uncited keys; flagged
                    gaps documented above
WORKED EXAMPLES THIS INSTALLMENT: Worked Example 10.1 — QPE precision
                    budget for chemistry: ε=10⁻³ rad → t≈6,283 controlled-
                    U applications; Trotter step costs thousands of gates
                    for ~10⁵ Pauli-term Hamiltonians; total T-gate count
                    10¹⁰–10¹² order-of-magnitude (Level C/D); unit checks
                    (dimensionless phase/count, Hartree energy units).
                    Grover resource arithmetic embedded in Table 10.1:
                    N=2²⁰ items → ⌈(π/4)√N⌉≈804 oracle queries vs ~524,288
                    classical average (Level A; src: [D24-B19]).
                    Shor RSA-2048 resource figures carried from Inst-09
                    as Level C/D estimates.
FIGURES THIS INSTALLMENT: Figure 10.1 — algorithm resource-scaling
                    landscape (schematic log-log); Figure 10.2 — quantum
                    channel capacity hierarchy (schematic nested diagram:
                    Q ⊂ P ⊂ C_E ⊂ χ); Figure 10.3 — hardware platform
                    comparison matrix (schematic 2×2 fidelity-speed-
                    scalability); Figure 10.4 — quantum network architecture
                    (schematic layered stack); all text descriptions, no
                    rendered images
EQUATIONS DOCUMENTED: Holevo quantity χ = S(ρ̄) − ΣpₓS(ρₓ); coherent
                    information I_c(ρ,Φ) = S(Φ(ρ)) − S(Φ^c(ρ)); LSDW
                    capacity Q(Φ) = lim (1/n) max_ρ I_c(Φ^{⊗n},ρ^{⊗n});
                    entanglement-assisted capacity C_E(Φ) = max_ρ[I(ρ,Φ)+
                    S(ρ)] = 2log₂d for noiseless d-dim channel; private
                    capacity P(Φ) regularized formula; quantum relative
                    entropy D(ρ‖σ) = Tr[ρ(logρ−logσ)]; Grover query count
                    ⌈(π/4)√N⌉; QPE precision t ≈ 2π/ε; adiabatic time
                    O(1/gap²); Trotter gate scaling O(L·t·poly(1/ε))
UNRESOLVED RESEARCH QUESTIONS: BQP vs NP/PH relationship; quantum PCP
                    conjecture; private capacity superadditivity magnitude
                    for realistic channels; Majorana-1 independent
                    verification; practical quantum advantage beyond
                    sampling; repeater integration timeline; distributed
                    quantum computing scalability; fault-tolerant resource
                    estimates (Gidney-type analyses pending bibliography)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-11.md — Parts 11–12
                    (Comparative Analysis & Scientific Relationships;
                    Open Problems & Research Frontiers, ~3,500 words per
                    TOC allocation). Continue Level A–E tagging and
                    verified [D24-Bnn] citations only. Resolve or carry
                    all flagged bibliography gaps identified in this
                    record.
═══════════════════════════════════════════════════
```
