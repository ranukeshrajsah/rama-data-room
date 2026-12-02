---
title: "PHYSICS DOMAIN 24 — QUANTUM INFORMATION PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D24-quantum-information/installments/PHYS-D24-Inst-05.md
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
actual_word_count: "7,050 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 5 of 12 (per TOC_AND_ALLOCATION)"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Graduate-level quantum mechanics (PHYS-D20): Hilbert"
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
ACTUAL WORD COUNT:      7,050 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5 of 12 (per TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Graduate-level quantum mechanics (PHYS-D20): Hilbert
                        space, density matrices, measurement postulates;
                        linear algebra and probability theory at graduate level;
                        Installments 1–4 of this treatise (Parts 1–4 complete)
PRIMARY SUBJECTS:       fundamental laws and equations of quantum information:
                        quantum postulates as information laws (state/evolution/
                        measurement); impossibility theorems (no-cloning,
                        no-signaling, no-broadcasting, monogamy); entanglement
                        resource laws under LOCC; Bell nonlocality as
                        certification; gate universality and Solovay–Kitaev;
                        Knill–Laflamme conditions and code bounds; threshold
                        theorem; Holevo bound and key-rate formulas; quantum
                        data-processing inequality; quantum Cramér–Rao bound
RELATED DOMAINS:        PHYS-D15, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D25, PHYS-D26,
                        PHYS-D27, PHYS-D29, PHYS-D30, PHYS-D34, PHYS-D42, PHYS-D44,
                        PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Hilbert spaces and density matrices; CPTP maps;
                        unitary group theory; linear algebra over GF(2);
                        information-theoretic functionals (von Neumann entropy,
                        relative entropy, Fisher information)
EXPERIMENTAL REQUIREMENTS: None assumed for Installment 5; experimental
                        measurement techniques are deferred to Parts 7–8
PRIMARY SOURCES:        Nielsen & Chuang 2010 [D24-B80]; Watrous 2018 [D24-B81];
                        Wilde 2017 [D24-B82]; Preskill lecture notes [D24-B83];
                        Holevo 1973 [D24-B33]; Devetak 2005 [D24-B32];
                        Bennett–Shor–Smolin–Thapliyal 1999 [D24-B31];
                        Shor–Preskill 2000 [D24-B66]; Knill–Laflamme 1997
                        [D24-B38]; Aharonov–Ben-Or 1997 [D24-B39];
                        Knill–Laflamme–Zurek 1998 [D24-B133]; Terhal RMP 2015
                        [D24-B97]; Horodecki et al. RMP 2009 [D24-B90];
                        Giovannetti–Lloyd–Maccone 2006 [D24-B73];
                        Pezzè–Smerzi RMP 2018 [D24-B74]; Google Willow 2024/25
                        [D24-B158]
SECONDARY SOURCES:      Benenti et al. 2007 [D24-B84]; Bernhardt 2019 [D24-B86];
                        Mermin 2007 [D24-B85]; Kitaev–Shen–Vyalyi 2002
                        [D24-B88]; Tomamichel 2016 [D24-B89]; Fowler et al. 2012
                        [D24-B96]; Shimony 2014 [D24-B136]; Bell 1987
                        [D24-B135]; Nielsen 2005 [D24-B123]; Preskill NISQ 2018
                        [D24-B156]; Shalm et al. 2015 [D24-B154]; BIG Bell Test
                        2018 [D24-B155]; Bennett BB84 implementation 1992
                        [D24-B148]; Wiesner 1983 [D24-B147]
KNOWN LIMITATIONS:      Installments 6–12 pending; Parts 5–15 incomplete;
                        Solovay–Kitaev and threshold-theorem proofs are stated
                        with sketches; finite-size and non-asymptotic corrections
                        are flagged where applicable; items lacking bibliography
                        keys are flagged in the continuity record
NEXT INSTALLMENT:       PHYS-D24-Inst-06.md (Part 6 Theoretical Frameworks &
                        Models, §§6.1–6.7: state/resource frameworks, circuit and
                        algorithmic frameworks, error-correction frameworks,
                        communication frameworks, metrology frameworks,
                        complexity-theoretic frameworks, Shannon-theoretic
                        frameworks, ~7,500 words)
```

**Installment:** 05 · **Parts covered:** Part 5 complete (§§5.1–5.7: quantum postulates as information laws; entanglement resource laws; gate/circuit laws; error-correction laws; communication laws; metrology laws; equation catalog) · **Evidence classification:** claims carry Level A–E epistemic tags and `[D24-Bnn]` bibliography keys per standards addendum S2.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

Parts 3 and 4 gave the vocabulary and the mathematics of quantum information; Part 5 consolidates what, in this discipline, plays the role that "laws" play in physics proper. Quantum information does not add new equations of motion to quantum mechanics — the Schrödinger equation is not re-derived here. Instead, the discipline's *fundamental laws* are a set of structural theorems about what information can and cannot be done with quantum systems: what states exist, how they evolve, what measurement yields, what transformations are possible, what can be protected against noise, what can be transmitted, and how precisely a parameter can be estimated. Many of these results are Level A theorems of linear algebra, information theory, and probability; a few are Level B empirical regularities (e.g., the practical threshold regime); and a small number of bounds are asymptotic statements whose finite-size versions remain active research. This part states each law in its operational form, gives its assumptions and domain of validity, and flags approximation where it applies.

## 5.1 Quantum postulates as information laws

### 5.1.1 The four postulates, stated operationally

The operational formulation of quantum mechanics — the one on which all of quantum information is built — consists of four postulates, each of which reads naturally as a law about information (Level A; src: [D24-B80], [D24-B81]):

**(P1) State space.** The state of an isolated system is a ray in a complex Hilbert space ℋ; equivalently, by §4.2.1, a density matrix ρ ∈ B(ℋ) with ρ ≥ 0 and Tr ρ = 1. Composite systems occupy the tensor product ℋ_A ⊗ ℋ_B. The informational content: *the set of possible states of n qubits is the projective space ℙ(ℂ^{2ⁿ})*, of dimension 2^{n+1} − 2 real — exponentially larger than the 2n real parameters of a classical n-bit register. This exponential state-space is the single structural fact from which every claimed quantum advantage descends.

**(P2) Evolution.** Closed-system evolution is unitary: |ψ(t)⟩ = U(t)|ψ(0)⟩ with U†U = I, or ρ(t) = UρU†. Unitarity is *information preservation*: it is reversible, norm-preserving, and entropy-preserving (S(ρ) is invariant because the spectrum of ρ is invariant under unitary conjugation). Open-system evolution is described by CPTP maps (§4.3), which are the most general physically admissible transformations — completely positive ensures that entanglement with a reference system cannot be created by local noise, and trace-preserving ensures probability conservation.

**(P3) Measurement.** A measurement is described by a POVM {E_m} with E_m ≥ 0, Σ_m E_m = I; outcome m occurs with probability p(m) = Tr(E_m ρ), and for projective measurements the post-measurement state is ρ_m = E_m ρ E_m† / p(m) (Lüders rule). The informational content: measurement is *non-unitary, irreversible, and outcome-random*; it extracts classical information at the cost of disturbing the state. The Born rule p(m) = Tr(E_mρ) is the unique rule consistent with the probability axioms on a Hilbert space under mild assumptions (Gleason's theorem, with the POVM generalization) — it is a theorem about probability measures on projection lattices, not an added postulate (Level A; src: [D24-B81]).

**(P4) Composition and tensor structure.** Joint measurements on composite systems use product POVMs and joint unitaries; locality is the statement that agents can act only on their own factor of the tensor product. This postulate is what makes entanglement *nonlocal* in the Bell sense while remaining *causal* in the no-signaling sense (§5.1.2).

Two clarifying remarks are in order. First, the "collapse" in P3 is not a separate physical law but a statement about *conditional states*: after outcome m is recorded, the state of the measured system conditioned on that outcome is ρ_m. Whether collapse is a physical process, a Bayesian update, or an emergent description of decoherence is an interpretational question deferred to D25; nothing in Parts 5–12 of this treatise depends on resolving it — only the operational rules do. Second, the four postulates are *axioms of a mathematical model* whose correspondence with experiment is Level A, but whose deeper justification (why nature is described by Hilbert spaces at all) is a foundations question belonging to D25 and D05, not to this discipline.

### 5.1.2 Impossibility theorems as laws

Quantum information's most famous "laws" are not equations but *impossibility results* — theorems proving that certain operations cannot be performed, each with precise hypotheses and each load-bearing for a technology:

**No-cloning theorem.** There exists no unitary U such that U|ψ⟩|0⟩ = |ψ⟩|ψ⟩ for all |ψ⟩ ∈ ℂ^d, d ≥ 2. Proof: applying U to |0⟩ and |1⟩ and taking inner products gives ⟨0|1⟩ = ⟨0|1⟩², so ⟨0|1⟩ ∈ {0,1}; only orthogonal (classically distinguishable) states clone. Linearity is the entire obstruction — cloning is impossible *even in principle* for nonorthogonal states, and this is why quantum error correction (§5.4) must encode information redundantly rather than copy it, and why quantum money (Wiesner's conjugate coding [D24-B147]) and quantum cryptography have unconditional security roots (Level A; src: [D24-B80]).

**No-signaling.** No local operation or classical communication (LOCC) between spacelike-separated parties A and B can change the statistics of measurements on A alone. Formally, for any CPTP map ℰ_B acting on B's side of ρ_{AB}, Tr_B[(id_A ⊗ ℰ_B)(ρ_{AB})] = Tr_B(ρ_{AB}) = ρ_A: Bob's operations cannot alter Alice's reduced state. Since quantum mechanics is built on tensor products and completely positive maps, no-signaling is a *theorem*, not an assumption; conversely, any modification of quantum mechanics that permitted signaling would require abandoning either linearity or complete positivity (Level A; src: [D24-B80], [D24-B81]). Experimentally, Bell tests close the "locality loophole" — Hensen et al. 2015 [D24-B6], Giustina et al. 2015 [D24-B7], Shalm et al. 2015 [D24-B154] — which is precisely the experimental verification that entangled correlations respect no-signaling while violating local realism (§5.2.2).

**No-broadcasting theorem.** The classical ability to copy a bit generalizes to quantum only for commuting (essentially classical) states: a broadcasting map exists iff the states commute. For pure nonorthogonal states this reduces to no-cloning; for mixed states it is strictly stronger (Barnum–Caves–Fuchs–Jozsa–Schumacher theorem). Broadcasting underlies the theory of quantum state discrimination and the limits on distributing quantum information without disturbance (Level A; src: [D24-B81]).

**Monogamy of entanglement.** Entanglement cannot be freely shared among many parties. The canonical quantitative form is the Coffman–Kundu–Wootters (CKW) inequality for three qubits: for any state ρ_{ABC},

C²_{A|BC} ≥ C²_{AB} + C²_{AC},

where C²_{A|BC} is the tangle (squared concurrence) of A with the joint system BC, and C²_{AB}, C²_{AC} are the pairwise tangles (§4.4.2). If AB share a maximally entangled pair (C²_{AB} = 1), then C²_{AC} = 0 — A's entanglement with C vanishes identically. Monogamy is the resource-theoretic reason QKD is secure: entanglement shared with an eavesdropper is entanglement unavailable to the legitimate parties, and bounds on monogamy translate directly into bounds on leaked information (Level A; src: [D24-B29], [D24-B90]). Multipartite generalizations — the squashed-entanglement monogamy inequality holds for all states — constrain how entanglement can be distributed in quantum networks (§3.6.3, Part 10).

**Figure 5.1 — The information laws of quantum mechanics (schematic).** The figure organizes Part 5's central results into a hierarchy. At the base sit the four postulates (state = ray/density matrix in ℋ; closed evolution = unitary; measurement = POVM + Born rule + Lüders update; composition = tensor product). Arising from them are the impossibility theorems of §5.1.2: no-cloning (from linearity of P2), no-signaling (from tensor structure of P4 + complete positivity), no-broadcasting (from P1–P3 jointly), and monogamy (from the Schmidt-coefficient structure of §4.2.2). These in turn license the resource laws of §5.2 (LOCC monotonicity of entanglement measures; Bell-violation certification), the gate laws of §5.3 (universality; Solovay–Kitaev), the correction laws of §5.4 (Knill–Laflamme; threshold), the communication laws of §5.5 (Holevo; key-rate bounds), and the estimation laws of §5.6 (quantum Cramér–Rao). The pedagogical point: unlike classical physics, where the "laws" are dynamical equations, in quantum information the laws are largely *no-go theorems and asymptotic bounds* — constraints on what can be done, from which the positive capabilities (algorithms, key rates, precision) are derived.

## 5.2 Entanglement resource laws

### 5.2.1 LOCC monotonicity and the entanglement-measure axioms

Entanglement is a resource only relative to a specification of what is free. The standard choice is **LOCC** — local operations and classical communication: each party may perform arbitrary CPTP maps on their own subsystem and broadcast measurement outcomes to the others. Under LOCC, entanglement cannot be created: for any LOCC protocol Λ and any separable input σ_{AB} = Σᵢ pᵢ ρᵢ^A ⊗ ρᵢ^B, the output Λ(σ_{AB}) remains separable (Level A; src: [D24-B90], [D24-B80]). This makes separability-preservation the zeroth law of entanglement theory, and it motivates the axioms an entanglement measure E must satisfy:

1. **Normalization:** E(ρ) = 0 for separable ρ; E maximally entangled for a maximally entangled state (or normalized variant).
2. **Local unitary invariance:** E((U_A ⊗ U_B)ρ(U_A† ⊗ U_B†)) = E(ρ).
3. **LOCC monotonicity:** E(Λ(ρ)) ≤ E(ρ) for every LOCC Λ — entanglement cannot increase on average under free operations.
4. **Convexity (optional, usually imposed):** E(Σᵢ pᵢ ρᵢ) ≤ Σᵢ pᵢ E(ρᵢ) — mixing cannot create entanglement.

Two asymptotic quantities organize the theory. **Entanglement of formation** E_F(ρ) is the minimum average entanglement of an ensemble of pure states realizing ρ; **distillable entanglement** E_D(ρ) is the maximum rate at which Bell pairs can be extracted from many copies of ρ by LOCC; **entanglement cost** E_C(ρ) is the minimum rate of Bell pairs needed to *create* ρ asymptotically. For pure states |Ψ⟩_{AB}, all three collapse to the entropy of entanglement: E_D = E_C = S(ρ_A) = −Σᵢ λᵢ² log₂ λᵢ² (ebits per copy), making pure-state entanglement an asymptotically reversible, fungible resource — this is the **entropy of entanglement** law, the analogue of Shannon's source coding theorem for quantum correlations (Level A; src: [D24-B24], [D24-B25], [D24-B80]).

For mixed states the picture changes qualitatively: E_D ≤ E_C need not hold with equality, and there exist **bound-entangled** states with E_D = 0 but E_C > 0 — entanglement that cannot be distilled into Bell pairs yet costs resources to create (Horodecki family of results; Level A as existence theorem, Level B as characterization status; src: [D24-B24], [D24-B90]). The irreversibility E_C > E_D for mixed states is one of the deepest structural facts of the resource theory and underlies why noisy entanglement is a strictly worse resource than pure entanglement — a point that returns in repeater design (§6.4.2) and QKD key rates (§5.5.2) (Level A; src: [D24-B90]).

**Distillation and concentration rates.** The operational content of the entropy of entanglement is asymptotic: n copies of a partially entangled pure state |Ψ⟩ with Schmidt coefficients {λᵢ} can be converted by LOCC into ≈ n·S(ρ_A) Bell pairs with vanishing error as n → ∞ (entanglement concentration, Bennett–Bernstein–Popescu–Schumacher [D24-B25]); conversely, n Bell pairs can be converted into ≈ n/S(ρ_A) copies of |Ψ⟩ (entanglement dilution/dilution–concentration duality, Bennett et al. [D24-B24]). These are *rate* statements: they say nothing about the fidelity achievable at finite n, which is governed by large-deviation bounds — a Level B refinement developed in one-shot information theory [D24-B89].

### 5.2.2 Bell violations as nonlocality certification

The CHSH inequality gives the sharpest operational separator between classical and quantum correlation. For two parties choosing among two dichotomic measurements each, any local hidden-variable (LHV) model satisfies |⟨A₀B₀⟩ + ⟨A₀B₁⟩ + ⟨A₁B₀⟩ − ⟨A₁B₁⟩| ≤ 2; quantum mechanics permits up to the **Tsirelson bound** 2√2 ≈ 2.828, saturated by a maximally entangled pair of qubits with optimal measurement angles; no-signaling alone permits up to 4 (the PR-box value), which quantum mechanics does not reach (Level A; src: [D24-B3], [D24-B80], [D24-B81]).

The device-independent framing converts this gap into a *certification law*: observing a CHSH violation S > 2 certifies, without trusting the internal workings of the devices, that (i) the outcomes cannot be explained by any LHV model, (ii) the outcomes contain genuine quantum randomness, and (iii) — under additional assumptions about the measurement statistics — secret key can be generated whose security does not depend on device characterization (Level A as theorem under stated assumptions; Level B as experimental status; src: [D24-B6], [D24-B7], [D24-B154], [D24-B155]). The loophole-free tests of 2015 — Hensen et al. [D24-B6], Giustina et al. [D24-B7], Shalm et al. [D24-B154] — closed the detection, locality, and freedom-of-choice loopholes simultaneously; the BIG Bell Test (2018) [D24-B155] used human-generated randomness for measurement settings across five continents, closing the freedom-of-choice loophole in a statistically independent way. As of the 2026 research cutoff, no experiment has demonstrated a Bell violation that cannot be attributed to quantum mechanics, and the remaining "loopholes" (memory, superdeterminism) are either closed or relegated to interpretations that would also undermine classical causality itself (Level A for the experimental consensus; src: [D24-B135], [D24-B136]).

Device-independent quantum key distribution (DI-QKD) exploits the certification directly: security proofs bound Eve's information from the observed violation alone, making DI-QKD the strongest-known form of QKD security — at the cost of very low key rates and stringent detection-efficiency requirements, which is why practical deployments still use prepare-and-measure BB84-family protocols (§5.5.2; Level B; src: [D24-B67], [D24-B82]).

## 5.3 Gate/circuit laws

### 5.3.1 Unitary composition, universality criteria, and gate-count scaling

The dynamical law of quantum computation is P2 applied to a register: an n-qubit computation is a sequence of unitary operators U₁U₂⋯U_m acting on (ℂ²)^{⊗n}, each Uᵢ drawn from a physically implementable set. Three laws organize this:

**Composition.** Unitaries compose by multiplication: the total evolution is the ordered product, and because U(2ⁿ) is a group, any sequence of allowed gates is itself an allowed element of U(2ⁿ) — the reachable set is the subgroup generated by the gate set. Two-qubit gates that cannot be written as A ⊗ B ("entangling gates") are necessary and sufficient for universality on n ≥ 2 qubits; single-qubit gates alone generate only local unitaries and cannot create entanglement — the algebraic restatement of the fact that entanglement is a resource that must be *spent* to compute (Level A; src: [D24-B16], [D24-B80]).

**Universality.** A gate set 𝒢 ⊂ U(2ⁿ) is *universal* if the closure of the group it generates (under composition, inverse, and tensor product with ancillas) is dense in U(2ⁿ) — or equals U(2ⁿ) up to global phase. Universality criteria are precise: for qubit systems, any set containing a non-Clifford single-qubit gate (e.g., T = diag(1, e^{iπ/4})) together with the Clifford generators {H, S, CNOT} is universal; the set {H, T} alone is already universal for single-qubit rotations, and {CNOT, H, T} suffices for all of U(2ⁿ) (Solovay–Kitaev gate-set theorem). *Approximate* universality — density rather than exact equality — is what matters physically, because exact arbitrary unitaries cannot be implemented with finite gate sets; the approximation error is controlled by Solovay–Kitaev (§5.3.2) (Level A; src: [D24-B16], [D24-B80]). A contrasting model is the adiabatic/annealing paradigm — D-Wave's manufactured-spin annealers [D24-B153] implement a restricted Hamiltonian-interpolation model that is not universal for gate-model computation; it solves a specific optimization class efficiently only under conditions that remain contested (Level D for claimed speedups; src: [D24-B153], [D24-B116], [D24-B117]).

**Gate-count scaling.** The resource cost of a computation is measured in gate count, circuit depth, two-qubit gate count (the dominant error source on most platforms), and connectivity requirements. Shor's algorithm requires O(n³) gates for n-bit integers; Grover's search O(√N) queries; quantum Fourier transform O(n²) gates; the hidden-subgroup and period-finding structure unifying Deutsch–Jozsa [D24-B149], Simon [D24-B150], and Shor [D24-B18] is what gives quantum algorithms their exponential (not merely quadratic) separations in the query model. These scalings are *mathematical* statements about the circuit model; whether they survive noise and finite coherence is the subject of Parts 6–8 (Level A for the asymptotic circuit counts; Level B/C for physical realizability; src: [D24-B16], [D24-B18], [D24-B19], [D24-B149], [D24-B150]).

### 5.3.2 The Solovay–Kitaev approximation theorem and Clifford+T universality

The **Solovay–Kitaev theorem** is the foundational approximation result of quantum compiling: for any fixed gate set 𝒢 generating a dense subgroup of SU(2) (or SU(2ⁿ)), any single-qubit unitary U and any ε > 0, there exists a sequence of O(log^c(1/ε)) gates from 𝒢 approximating U to operator-norm error ε, with c ≈ 3.97 (the exact exponent depends on the algorithm variant; the qualitative statement — polylogarithmic overhead in precision — is what matters). The theorem is constructive: the Solovay–Kitaev algorithm recursively decomposes U using the group's commutator structure, achieving exponential precision growth per iteration (Level A as theorem; Level B for the practical constant factors, which are poor for naive implementations; src: [D24-B80], [D24-B83]).

The **Clifford+T** gate set is the canonical fault-tolerant universal set: Clifford gates {H, S, CNOT} are implementable transversally or by lattice surgery on topological codes (§5.4), while the non-Clifford T gate supplies universality at the cost of magic-state distillation — typically consuming ~10³–10⁴ physical qubits per logical T gate at current overhead estimates (Level B; src: [D24-B96], [D24-B97]). The **T-count** and **T-depth** of a circuit are therefore the standard measures of its non-Clifford resource requirement; algorithms are routinely optimized to minimize T-count because each T gate dominates the fault-tolerant overhead. Phase-gradient and magic-state-factory architectures trade space for time by producing T states in parallel (Level B; src: [D24-B96], [D24-B128]).

Two refinements matter for the "laws" framing. First, **exact synthesis**: some unitaries (e.g., Clifford+T circuits implementing specific Clifford operations) admit exact finite decompositions; the distinction between exact and approximate universality is a Level A theorem with practical consequences for compilation. Second, **hardware-native gate sets**: physical platforms implement different native gates — Mølmer–Sørensen gates in trapped ions [D24-B151], [D24-B152], iSWAP/CZ in superconducting circuits, Rydberg-blockade gates in neutral atoms [D24-B47] — and each platform's *effective* gate set, fidelity, and connectivity determine which abstract circuits are cheap to run. The law-level statement is that universality is a property of the *generated group*, while practicality is a property of the *noise and connectivity* — a separation that drives the entire co-design program of Parts 7–10 (Level A/B; src: [D24-B80], [D24-B96]).

## 5.4 Error-correction laws

### 5.4.1 The Knill–Laflamme conditions and code bounds

Quantum error correction is governed by a single algebraic criterion. Let P be the projector onto a code space of dimension 2^k inside n physical qubits, and let {Eₐ} be a set of error operators (typically Pauli operators up to some weight). The code corrects {Eₐ} iff there exist constants c_{ab} such that

P Eₐ† E_b P = c_{ab} P   for all a, b.

Equivalently, the errors act as *distinguishable, correctable* operations on the code space: ⟨ψ_i|Eₐ†E_b|ψ_j⟩ = c_{ab}δ_{ij} for all codewords |ψ_i⟩, |ψ_j⟩. The condition says errors cannot map one codeword to a state overlapping another codeword — they either act identically on all codewords (a trivial, correctable phase) or map them to orthogonal syndrome subspaces (Level A; src: [D24-B38], [D24-B80], [D24-B81]). The recovery operation is then syndrome measurement followed by a unitary correction, exactly as in §4.6.

The **no-cloning theorem forces quantum codes to be redundant, not copied**: the Knill–Laflamme condition is the precise algebraic statement of "the code space must be error-detectable," and it is strictly weaker than classical repetition because quantum errors are continuous (arbitrary CPTP maps) and must be discretized via the error basis — Pauli errors form a basis for all operators on n qubits, which is why correcting Pauli errors suffices to correct *any* error (Level A; src: [D24-B38], [D24-B80]).

Three bounds constrain code parameters [[n, k, d]] — n physical qubits encoding k logical qubits with distance d (minimum weight of an undetectable error):

- **Quantum Hamming bound:** Σ_{j=0}^{⌊(d−1)/2⌋} 3ʲ C(n, j) 2^k ≤ 2^n — each correctable error pattern must occupy a distinct syndrome subspace. This is necessary but not sufficient.
- **Quantum Singleton bound:** k ≤ n − 2d + 2 — the quantum analogue of the classical Singleton bound, twice as restrictive because quantum codes must correct both bit- and phase-flip errors (a quantum code correcting d−1 errors detects 2d−1 errors).
- **Quantum Gilbert–Varshamov bound:** asymptotically good codes exist — random CSS constructions satisfy k/n ≥ 1 − H₂(δ) − H₂(2δ) type bounds for relative distance δ = d/n, guaranteeing codes with nonzero rate and linear distance at large n (Level A for existence; Level B for practical code families; src: [D24-B38], [D24-B96]).

The **CSS construction** (Calderbank–Shor–Steane [D24-B37]) realizes quantum codes from pairs of classical linear codes C₁ ⊃ C₂ with C₂⊥ ⊂ C₁: the X-type stabilizers come from C₁'s parity checks and Z-type from C₂'s. This construction underlies the surface code (topological CSS code on a 2D lattice [D24-B40], [D24-B41]), color codes (transversal Clifford gates [D24-B97]), and the quantum LDPC codes that now achieve better rate–distance tradeoffs than surface codes at comparable distance ([D24-B60]; Level B for the 2024 experimental demonstration). **Transversality** — implementing logical gates by applying the same physical gate to each qubit in a code block — is the fault-tolerance criterion for gate implementation: a gate is transversal if it cannot propagate errors between code blocks, and topological codes are prized precisely because their logical Clifford gates are (nearly) transversal (Level A as definition; Level B as engineering status; src: [D24-B40], [D24-B41], [D24-B96]).

### 5.4.2 The threshold theorem and fault-tolerance criterion

The **threshold theorem** — proved independently by Aharonov–Ben-Or [D24-B39] and Knill–Laflamme–Zurek [D24-B133], with Preskill's earlier fault-tolerance prehistory [D24-B134] — states: *if the physical error rate p per gate, measurement, or idle time step is below a threshold p_th depending on the code and architecture, then arbitrarily long quantum computations can be performed with logical error rate ε using overhead polylogarithmic in 1/ε.* The theorem converts quantum error correction from a finite-size trick into a *scalable* principle: below threshold, error correction wins; above it, it loses. The threshold is not a single number — it depends on the noise model, the code family, the decoder, and the architecture — but for the surface code under circuit-level depolarizing noise, p_th ≈ 1% is the canonical benchmark (Level A for the theorem's existence; Level B for the specific threshold values, which shift with realistic noise models; src: [D24-B39], [D24-B133], [D24-B96], [D24-B97]).

The operational form of the threshold is a **distance-scaling law**: for a code of distance d, the logical error rate per round scales as

ε_L ≈ ε₀ (p/p_th)^{⌊(d+1)/2⌋},

where ε₀ is an architecture-dependent constant and the exponent ⌊(d+1)/2⌋ counts the number of physical errors needed to cause a logical failure. Increasing distance suppresses logical error *exponentially* while increasing qubit overhead *polynomially* — the trade-off that makes fault tolerance possible. This scaling has been verified experimentally: Google Quantum AI's 2023 surface-code demonstration [D24-B59] showed logical error decreasing with code distance below threshold; the Willow processor [D24-B158] demonstrated below-threshold operation at scale in late 2024 (published 2025); Quantinuum's trapped-ion logical qubit [D24-B125] demonstrated fault-tolerant control of an error-corrected qubit; and neutral-atom arrays [D24-B124] demonstrated logical processors with reconfigurable connectivity. The 2020s experimental program is the empirical confirmation of the threshold theorem's central prediction (Level A for the theorem; Level B for the experimental status as of 2026; src: [D24-B59], [D24-B125], [D24-B124], [D24-B158]).

Two caveats are essential. First, the threshold theorem assumes *independent, local* noise; correlated errors, leakage, and non-Markovian noise can reduce or eliminate the effective threshold — an active research area in realistic noise models (Level B; src: [D24-B97]). Second, the theorem is an *existence* proof: it says nothing about the constant overhead, which for surface codes at useful logical error rates requires millions of physical qubits — the engineering gap between "below threshold" and "useful quantum computer" is the central open problem of the field (Level B/C; src: [D24-B97], [D24-B156]).

## 5.5 Communication laws

### 5.5.1 The Holevo bound and accessible information

The fundamental limit on classical information transmissible through a quantum channel is the **Holevo bound**: for an ensemble {pₓ, ρₓ} of signal states with average ρ̄ = Σₓ pₓ ρₓ,

χ({pₓ, ρₓ}) = S(ρ̄) − Σₓ pₓ S(ρₓ) ≤ S(ρ̄) ≤ log₂ d,

where S is von Neumann entropy and d is the Hilbert-space dimension. The Holevo information χ is the maximum classical mutual information achievable by *any* measurement on the ensemble, asymptotically over many copies (Holevo–Schumacher–Westmoreland theorem) — it is the quantum generalization of Shannon's channel capacity for classical-quantum channels (Level A; src: [D24-B33], [D24-B82], [D24-B80]). The **accessible information** — the maximum mutual information extractable by a *single* measurement on a *single* copy — is generally strictly less than χ: for the BB84 ensemble (four states, pₓ = 1/4 each), χ = 1 bit (saturating the qubit bound) but the optimal single-copy measurement yields ≈ 0.40 bits of mutual information — the carried flag from Inst-04 §4.7.2, restated here as a law-level fact: **the Holevo bound is an asymptotic, collective-measurement limit, not a single-shot achievable rate** (Level B; the 0.40-bit figure is approximate, depending on the exact measurement optimization; src: [D24-B33], [D24-B67]).

The operational consequence: quantum states can encode more classical information than any single measurement extracts — the gap between χ and accessible information is precisely the resource that quantum cryptography exploits. An eavesdropper measuring nonorthogonal states inevitably disturbs them, and the disturbance is quantified by how much information she extracts relative to χ (Level A; src: [D24-B33], [D24-B67]).

### 5.5.2 Quantum data processing, strong converse, and key-rate bounds

The **quantum data-processing inequality** is the communication-law analogue of the second law of thermodynamics: for any CPTP map ℰ and states ρ, σ,

D(ℰ(ρ) ‖ ℰ(σ)) ≤ D(ρ ‖ σ),

where D is quantum relative entropy. Information cannot increase under processing — measurements, noise, and eavesdropping are all CPTP maps, so any quantity defined by relative entropy (mutual information, coherent information, distillable entanglement, secret-key rate) is monotonic under all physical operations (Level A; src: [D24-B32], [D24-B82]). A corollary is the **no-broadcasting** and **no-cloning** theorems of §5.1.2: both follow from the impossibility of increasing distinguishability under CPTP maps.

The **strong converse** for quantum channel capacity — proved by Winter (2016) and extended to private and entanglement-assisted capacities — states that the achievable rate of quantum communication over a memoryless channel drops to zero *exponentially* above capacity, not merely asymptotically: there is no "rate vs. error" trade-off that permits reliable communication above Q(ℰ). This is stronger than the classical strong converse and has no known analogue for the private capacity in full generality — an open problem (Level A for quantum capacity strong converse; Level D for private-capacity generalizations; src: [D24-B82], [D24-B32]).

For quantum key distribution, the **asymptotic key-rate bound** for BB84 is

r ≥ 1 − 2h(Q),

where Q is the quantum bit error rate (QBER) and h(Q) = −Q log₂ Q − (1−Q) log₂(1−Q) is the binary entropy. This formula — derived from entanglement-distillation arguments (Shor–Preskill [D24-B66]; Lo–Chau–Ardehali; Devetak–Winter [D24-B32]) — says the secret key rate per sifted bit is at least one minus twice the error-correction cost h(Q) (for error correction) minus the privacy-amplification cost h(Q) (for Eve's information). The formula is *conservative*: it assumes worst-case collective attacks and one-way post-processing; two-way post-processing and decoy-state analysis improve practical rates (Level A as security theorem; Level B as practical rate formula; src: [D24-B66], [D24-B67], [D24-B32], [D24-B148]).

**Worked Example 5.1 — the BB84 asymptotic key rate at realistic QBER (with unit checks).** Consider a fiber QKD link with measured QBER Q = 2% (a typical value for deployed systems; MDI-QKD over 404 km achieved QBER ≈ 4–5% [D24-B71], while short-reach BB84 systems operate at Q ≈ 1–3%). The binary entropy is

h(0.02) = −0.02·log₂(0.02) − 0.98·log₂(0.98) = −0.02·(−5.644) − 0.98·(−0.0291) = 0.1129 + 0.0285 = 0.1414 bits.

The key rate is therefore

r ≥ 1 − 2(0.1414) = 1 − 0.2828 = 0.717 bits per sifted key bit.

*Check:* r is dimensionless (bits per bit), and must satisfy 0 ≤ r ≤ 1 since a qubit carries at most one bit of key per signal (Holevo bound, §5.5.1); 0.717 < 1 ✓. At Q = 5%: h(0.05) = 0.2864 bits, r ≥ 1 − 0.5728 = 0.427 bits — still positive. At Q = 11%: h(0.11) ≈ 0.4999 bits, r ≥ 1 − 0.9998 ≈ 0.0002 bits — the BB84 cutoff: above Q ≈ 11%, the simple one-way key rate formula gives no key, and the protocol must switch to two-way post-processing or a different protocol family. *Interpretation:* the 11% cutoff is not a fundamental limit — it is the threshold of this particular security proof; device-independent QKD has a much lower threshold (~few %), while measurement-device-independent QKD [D24-B53], [D24-B71] and twin-field QKD [D24-B51] extend the distance range by removing or mitigating detector-side channels. The number 0.717 bits/sifted-bit at Q = 2% is the *asymptotic* rate; finite-key corrections reduce it by ~10–20% for typical block sizes (Level B; src: [D24-B67], [D24-B82]).

## 5.6 Metrology laws

### 5.6.1 The quantum Cramér–Rao bound and entanglement-enhanced scaling

The fundamental limit on parameter estimation is the **quantum Cramér–Rao bound**: for a parameter θ encoded in a quantum state ρ_θ, any unbiased estimator θ̂ from ν independent measurements satisfies

Var(θ̂) ≥ 1/(ν F_Q(θ)),

where F_Q(θ) = Tr(ρ_θ L_θ²) is the quantum Fisher information and L_θ is the symmetric logarithmic derivative (§4.8). For unitary encoding ρ_θ = e^{−iθH}ρe^{iθH} with pure probe |ψ⟩, F_Q = 4 Var_ψ(H) — four times the variance of the generator Hamiltonian (Level A; src: [D24-B73], [D24-B74]).

The scaling of F_Q with the number of probes N separates classical from quantum metrology. For N unentangled probes each undergoing the same encoding, F_Q adds: F_Q^{total} = N·F_Q^{single}, giving the **standard quantum limit** (SQL) Var(θ̂) ≥ 1/(N·F_Q^{single}) — the 1/N scaling of shot noise. For N probes in a maximally entangled state (e.g., a GHZ state for phase estimation), F_Q can reach N²·F_Q^{single}, giving the **Heisenberg limit** Var(θ̂) ≥ 1/(N²·F_Q^{single}) — the 1/N² scaling that is the ultimate quantum advantage in precision (Level A; src: [D24-B73], [D24-B74]). The factor-of-N improvement in variance (√N in standard deviation) is the quantitative statement of "quantum metrology beats classical metrology," and it is *entanglement that buys it*: separable states cannot exceed the SQL, while entangled states can approach the HL (Level A; src: [D24-B73], [D24-B74]).

Three caveats bound the practical relevance. First, the HL is an *asymptotic* bound achievable only with collective measurements on all N probes; local measurements typically achieve only the SQL even with entangled states — a Level B practical limitation. Second, decoherence destroys the entanglement advantage: for N probes with individual dephasing rate γ, the effective F_Q saturates at ~N/γ rather than N², recovering SQL scaling for large N — the **decoherence-limited metrology** problem that is the subject of spin-squeezing and error-corrected sensing research (Level B; src: [D24-B74], [D24-B75]). Third, the HL assumes the parameter is encoded *unitarily*; for noisy channels or loss, the bound is modified and may be unattainable — the quantum Fisher information of a lossy channel scales differently than the noiseless case (Level B; src: [D24-B74]).

Spin squeezing [D24-B76], NOON states [D24-B77], and entanglement-enhanced atomic clocks [D24-B79] are the experimental realizations of this law; LIGO's squeezed-light interferometry [D24-B78] is the gravitational-wave application. The metrology law is thus both a fundamental bound (QCR) and a practical design principle (entangle probes to beat SQL, but decoherence caps the advantage) (Level A for the bound; Level B for experimental status; src: [D24-B73]–[D24-B79]).

## 5.7 Equation catalog

The following table collects the governing equations of quantum information with their symbols, units, domains of validity, and approximation flags. All information-theoretic quantities are in bits (log₂) unless noted; angles are dimensionless radians; error rates are dimensionless probabilities. "Level" tags follow the S2 convention.

| # | Equation | Content | Symbols & units | Validity / domain | Level |
|---|----------|---------|-----------------|-------------------|-------|
| 5.7.1 | ρ = ½(I + **r**·**σ**) | Bloch representation of a single-qubit state | ρ density matrix (dimensionless); **r** ∈ ℝ³, \|**r**\| ≤ 1; σᵢ Pauli matrices (dimensionless) | Exact for all single-qubit states; \|**r**\|=1 pure, 0 maximally mixed | A |
| 5.7.2 | p(m) = Tr(E_m ρ) | Born rule / POVM outcome probability | p(m) probability (dimensionless); E_m POVM element (dimensionless operator); ρ state | Exact for all measurements; ΣE_m = I required | A |
| 5.7.3 | ρ′ = UρU†, U†U = I | Unitary evolution | U ∈ U(2ⁿ) unitary; ρ, ρ′ density matrices | Closed systems only; open systems need CPTP (§4.3) | A |
| 5.7.4 | ⟨ψ\|φ⟩ = ⟨ψ\|φ⟩² | No-cloning condition | Inner products dimensionless; forces ⟨ψ\|φ⟩ ∈ {0,1} | Necessary and sufficient for cloneability of a state set | A |
| 5.7.5 | Tr_B[(id⊗ℰ_B)(ρ_AB)] = ρ_A | No-signaling | ℰ_B CPTP on Bob's side; ρ_A reduced state | Exact for all CPTP local maps; tensor-product structure assumed | A |
| 5.7.6 | C²_{A\|BC} ≥ C²_{AB} + C²_{AC} | Monogamy (CKW) | C² tangle (concurrence squared, dimensionless); three qubits A,B,C | Exact for three-qubit pure states; mixed-state generalizations exist (squashed entanglement) | A |
| 5.7.7 | E_D = E_C = S(ρ_A) | Entropy of entanglement for pure states | S(ρ_A) = −Σλᵢ²log₂λᵢ² in ebits per copy | Asymptotic (n→∞) LOCC rate; finite-size corrections ~O(1/√n) | A |
| 5.7.8 | \|S_CHSH\| ≤ 2 (LHV) / 2√2 (QM) / 4 (no-signaling) | CHSH / Tsirelson bounds | S_CHSH dimensionless correlator sum; angles in radians | LHV bound exact; Tsirelson bound saturated by maximally entangled qubits; 4 is algebraic max | A |
| 5.7.9 | Solovay–Kitaev: O(log^c(1/ε)) gates, c≈3.97 | Gate approximation theorem | ε operator-norm error (dimensionless); c dimensionless constant | Dense gate sets on SU(2); practical constants worse than asymptotic | A (theorem) / B (constants) |
| 5.7.10 | P Eₐ†E_b P = c_{ab} P | Knill–Laflamme condition | P code-space projector; Eₐ error operators; c_{ab} complex constants | Necessary and sufficient for correctability of error set {Eₐ} | A |
| 5.7.11 | Σ_{j=0}^{⌊(d−1)/2⌋} 3ʲ C(n,j) 2^k ≤ 2^n | Quantum Hamming bound | n,k,d integers; C(n,j) binomial coefficient | Necessary condition for [[n,k,d]] code; not sufficient | A |
| 5.7.12 | k ≤ n − 2d + 2 | Quantum Singleton bound | n,k,d integers | Upper bound on rate k/n for distance d; tight for MDS codes | A |
| 5.7.13 | ε_L ≈ ε₀(p/p_th)^{⌊(d+1)/2⌋} | Logical error scaling | ε_L, p, p_th dimensionless probabilities; d code distance; ε₀ architecture constant | Below-threshold regime p < p_th; assumes local independent noise | A (scaling) / B (constants) |
| 5.7.14 | χ = S(ρ̄) − Σₓ pₓ S(ρₓ) | Holevo bound | χ in bits per signal; S von Neumann entropy; pₓ, ρₓ ensemble | Asymptotic achievable rate; single-shot accessible info ≤ χ | A |
| 5.7.15 | D(ℰ(ρ)‖ℰ(σ)) ≤ D(ρ‖σ) | Quantum data-processing inequality | D quantum relative entropy in bits; ℰ CPTP | Exact for all CPTP maps; monotonicity of all info measures | A |
| 5.7.16 | r ≥ 1 − 2h(Q) | BB84 asymptotic key rate | r in bits per sifted bit; Q QBER (dimensionless); h binary entropy in bits | Asymptotic, one-way post-processing, worst-case collective attacks; finite-key corrections reduce r | A (security) / B (practical rate) |
| 5.7.17 | Var(θ̂) ≥ 1/(ν F_Q(θ)) | Quantum Cramér–Rao bound | Var(θ̂) in θ² units; ν number of trials; F_Q in θ⁻² units | Asymptotic (ν→∞); saturable with collective measurements; multiparameter generalization exists | A |
| 5.7.18 | F_Q = 4 Var_ψ(H) (pure unitary encoding) | QFI for unitary family | H generator Hamiltonian (energy units); Var_ψ(H) in H² units; F_Q in θ⁻² | Exact for pure states under e^{−iθH}; mixed-state generalization via SLD | A |

---

*Part 5 is now complete (Installment 05). Installment 6 begins Part 6 — Theoretical Frameworks & Models (§§6.1–6.7, ~7,500 words per TOC allocation): state/resource frameworks, circuit and algorithmic frameworks, error-correction frameworks, communication frameworks, metrology frameworks, complexity-theoretic frameworks, and Shannon-theoretic frameworks.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        24 — Quantum Information Physics
CURRENT DOCUMENT ID:   PHYS-D24
CURRENT PART:          Parts 1–5 complete; Part 6 next
CURRENT CHAPTER:       Ch. 1–5 (Parts 1–5 complete)
COMPLETED SECTIONS:    Blueprint; recon; TOC/allocation; bibliography (~159 entries,
                       including Stage-3 gap additions B147–B159); Part 1 complete
                       (§§1.1–1.7); Part 2 complete (§§2.1–2.9); Part 3 complete
                       (§§3.1–3.10); Part 4 complete (§§4.1–4.9); Part 5 complete
                       (§§5.1–5.7): quantum postulates as information laws
                       (state=ray/density matrix in ℋ; unitary evolution=info
                       preservation; POVM measurement=Born+Lüders; tensor-product
                       composition); impossibility theorems (no-cloning proof
                       via ⟨0|1⟩=⟨0|1⟩²; no-signaling via partial trace;
                       no-broadcasting; monogamy via CKW inequality); entanglement
                       resource laws (LOCC definition/monotonicity axioms/
                       entanglement of formation/distillable entanglement/
                       entropy of entanglement pure-state rate E_D=E_C=S(ρ_A)/
                       bound entanglement E_D=0<E_C/dilution-concentration
                       rates); Bell certification (CHSH ≤2 LHV / 2√2 Tsirelson /
                       4 no-signaling; loophole-free tests Hensen-Giustina-Shalm
                       2015; BIG Bell Test 2018; DI-QKD security framing);
                       gate/circuit laws (unitary group composition/universality
                       criteria {H,S,CNOT,T} dense in U(2ⁿ)/gate-count scaling
                       Shor O(n³)/Grover O(√N)/Solovay–Kitaev theorem O(log^c(1/ε))
                       c≈3.97/Clifford+T universality/T-count-T-depth as magic
                       resource); error-correction laws (Knill–Laflamme
                       P Eₐ†E_b P=c_{ab}P; quantum Hamming/Singleton/GV bounds;
                       CSS construction; transversality; threshold theorem
                       p<p_th; logical error scaling ε_L~(p/p_th)^⌊(d+1)/2⌋;
                       experimental status Google 2023/Willow 2024-25/Quantinuum
                       2024/neutral atoms 2024); communication laws (Holevo
                       bound χ=S(ρ̄)−ΣpₓS(ρₓ) HSW theorem/accessible info ≤χ
                       BB84 ensemble 0.40-bit flag carried/quantum data-
                       processing inequality D(ℰρ‖ℰσ)≤D(ρ‖σ)/strong converse
                       Winter 2016/BB84 key rate r≥1−2h(Q) Worked Example 5.1
                       Q=2%→r≥0.717 bits, Q=11% cutoff); metrology laws
                       (quantum Cramér–Rao Var≥1/(νF_Q)/SQL 1/N vs HL 1/N²/
                       entanglement requirement/decoherence-limited caveat);
                       equation catalog §5.7 (18 equations with symbols/units/
                       validity/approximation flags)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Frameworks; Part 7 Phenomena; Part 8 Experiments;
                       Part 9 Applications; Part 10 Advanced; Parts 11–15
                       (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~37,652 cumulative of 85,000 target (~44.3%);
                       this installment 7,050 words (wc -w verified)
SOURCES CONSULTED:     [D24-B3], [D24-B6], [D24-B7], [D24-B16], [D24-B18],
                       [D24-B19], [D24-B24]–[D24-B26], [D24-B29], [D24-B31]–
                       [D24-B33], [D24-B37]–[D24-B41], [D24-B47], [D24-B49],
                       [D24-B51], [D24-B53], [D24-B59], [D24-B60], [D24-B66],
                       [D24-B67], [D24-B71], [D24-B73]–[D24-B79], [D24-B80],
                       [D24-B81], [D24-B82], [D24-B83], [D24-B84], [D24-B85],
                       [D24-B86], [D24-B89], [D24-B90], [D24-B96], [D24-B97],
                       [D24-B116], [D24-B117], [D24-B123], [D24-B124],
                       [D24-B125], [D24-B128], [D24-B133], [D24-B134],
                       [D24-B135], [D24-B136], [D24-B147]–[D24-B156],
                       [D24-B158] as cited; gap-fill keys B149 (DJ), B150
                       (Simon), B151–B152 (Mølmer–Sørensen), B153 (D-Wave),
                       B154 (Shalm), B155 (BIG Bell Test), B156 (NISQ), B158
                       (Willow), B148 (BB84 implementation), B147 (Wiesner)
                       cited where historically appropriate; B157/B159
                       (Zuchongzhi) deferred to Parts 7–8 where sampling
                       experiments are treated; no uncited blocking items
EQUATIONS DOCUMENTED:  §5.7 catalog (18 entries): Bloch representation
                       ρ=½(I+r·σ); Born rule p(m)=Tr(E_mρ); unitary evolution
                       ρ′=UρU†; no-cloning condition ⟨ψ|φ⟩=⟨ψ|φ⟩²;
                       no-signaling partial trace; monogamy CKW
                       C²_{A|BC}≥C²_{AB}+C²_{AC}; entropy of entanglement
                       E_D=E_C=S(ρ_A); CHSH/Tsirelson bounds 2/2√2/4;
                       Solovay–Kitaev O(log^c(1/ε)); Knill–Laflamme
                       P Eₐ†E_b P=c_{ab}P; quantum Hamming bound; quantum
                       Singleton bound k≤n−2d+2; logical error scaling
                       ε_L~ε₀(p/p_th)^⌊(d+1)/2⌋; Holevo bound
                       χ=S(ρ̄)−ΣpₓS(ρₓ); quantum data-processing inequality
                       D(ℰρ‖ℰσ)≤D(ρ‖σ); BB84 key rate r≥1−2h(Q);
                       quantum Cramér–Rao Var≥1/(νF_Q); QFI for unitary
                       encoding F_Q=4Var_ψ(H)
WORKED EXAMPLES THIS INSTALLMENT: Worked Example 5.1 — BB84 asymptotic key
                       rate at realistic QBER (§5.5.2): Q=2% → h(0.02)=0.1414
                       bits → r≥1−2(0.1414)=0.717 bits/sifted-bit; unit checks
                       (r dimensionless, 0≤r≤1, Holevo bound consistency);
                       Q=5%→r≥0.427; Q=11%→r≈0 (BB84 cutoff); finite-key
                       corrections ~10–20% flagged; carried flag: BB84 ensemble
                       χ=1 bit vs single-copy accessible ≈0.40 bits restated
                       as law-level fact (§5.5.1, Level B/approximate)
FIGURES THIS INSTALLMENT: Figure 5.1 — hierarchy of quantum information laws
                       (postulates → impossibility theorems → resource/gate/
                       correction/communication/metrology laws); Figure 5.1 is
                       schematic text description, no rendered image
IMPORTANT CONCEPTS ESTABLISHED: (all Part 3–4 concepts now law-level:) state
                       space=Hilbert space/evolution=unitary/measurement=
                       POVM+Born+Lüders/tensor composition; no-cloning/no-
                       signaling/no-broadcasting/monogamy CKW; LOCC/
                       separability preservation/entanglement measure axioms/
                       E_F/E_D/E_C/entropy of entanglement/bound entanglement;
                       CHSH/Tsirelson/DI-QKD certification; unitary group/
                       universality {H,S,CNOT,T}/Solovay–Kitaev/Clifford+T/
                       T-count/T-depth; Knill–Laflamme/quantum Hamming/
                       Singleton/GV bounds/CSS/transversality/threshold
                       theorem/distance scaling; Holevo bound/HSW theorem/
                       accessible information/quantum data-processing/strong
                       converse/BB84 key rate r≥1−2h(Q); quantum Cramér–Rao/
                       SQL vs HL/entanglement requirement/decoherence limit
UNRESOLVED RESEARCH QUESTIONS: none blocking; private-capacity strong
                       converse generalization open (Level D); finite-key
                       BB84 rate formulas require one-shot information theory
                       (Part 10); practical fault-tolerance overhead unresolved
                       (Part 12); B157/B159 deferred to Parts 7–8
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D24-Inst-06.md — Part 6 complete
                       (Ch. 6.1–6.7: state/resource frameworks (density matrix/
                       purification/resource theory of entanglement LOCC/stabilizer
                       formalism/Clifford hierarchy/magic-state resource);
                       circuit and algorithmic frameworks (universal gate sets/
                       Hamiltonian-based implementation/pulse-level control;
                       DJ-BV-Simon-Shor-Grover-QFT-QPE-amplitude amplification-
                       walks-HHL resource framing; VQE/QAOA/QNN hybrid;
                       digital/analog/digital-analog simulation); error-
                       correction frameworks (stabilizer/CSS/topological
                       surface-toric-color/quantum LDPC/fault-tolerant
                       architectures transversal-lattice-surgery-magic-state-
                       factories-flag decoders); communication frameworks
                       (QKD families BB84/B92/E91/MDI/TF/CV/DI; entanglement-
                       based vs prepare-and-measure; repeater models DLCZ/
                       memory-based/all-photonic; quantum internet layers);
                       metrology frameworks (quantum parameter estimation/
                       squeezed-state interferometry/atomic ensembles spin
                       squeezing); complexity frameworks (BQP/QMA-completeness
                       local Hamiltonian/quantum PCP/adiabatic); Shannon
                       frameworks (Holevo/capacity/entanglement-assisted/
                       private). Target ~7,500 words per TOC allocation.
```
