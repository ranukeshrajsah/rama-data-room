---
title: "PHYSICS DOMAIN 46 — QUANTUM GRAVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D46-quantum-gravity/installments/PHYS-D46-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D46
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 46
domain_title: Quantum Gravity
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "(this installment)"
completion_status: "IN PROGRESS — Installment 7 of 15 (see TOC_AND_ALLOCATION)"
academic_level: "Postgraduate / research monograph; assumes GR and QFT at textbook level"
prerequisite_knowledge: "General relativity (PHYS-D17), quantum mechanics (PHYS-D20),"
---
# PHYSICS DOMAIN 46 — QUANTUM GRAVITY

```
DOCUMENT ID:            PHYS-D46
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          46
DOMAIN TITLE:           Quantum Gravity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      (this installment)
COMPLETION STATUS:      IN PROGRESS — Installment 7 of 15 (see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes GR and QFT at textbook level
PREREQUISITE KNOWLEDGE: General relativity (PHYS-D17), quantum mechanics (PHYS-D20),
                        quantum field theory (PHYS-D21), differential geometry (PHYS-D03)
PRIMARY SUBJECTS:       Quantum-gravity theoretical frameworks: perturbative/EFT,
                        canonical, loop, spin-foam/GFT, discrete, RG, holographic,
                        twistor/noncommutative, emergent, phenomenological
RELATED DOMAINS:        PHYS-D17, D20, D21, D24, D25, D33, D34, D35, D42, D47, D48
MATHEMATICAL REQUIREMENTS: Constrained Hamiltonian systems, spin networks,
                        spin foams, GFT, functional RG, causal sets, spectral
                        triples, tensor networks
EXPERIMENTAL REQUIREMENTS: None assumed; observational constraints documented in Part 8
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md entries 1–68 (authoritative list for this treatise)
SECONDARY SOURCES:      Rovelli 2004; Reuter & Saueressig 2019; Oriti 2009 (bib 12, 25, 20)
KNOWN LIMITATIONS:      Installments 8–15 pending; Parts 7–15 incomplete
NEXT INSTALLMENT:       PHYS-D46-Inst-08.md (Part 7 — Physical Phenomena and Mechanisms,
                        ~7,000 words)
```

**Installment:** 07 · **Parts covered:** Part 6 — Theoretical Frameworks and Models (§§6.1–6.12) · **Evidence classification:** Level A–E tags inline; source classes per STANDARDS_ADDENDUM §S2. Citations refer to entry numbers in `plan/BIBLIOGRAPHY.md`, e.g., (Rovelli 2004; bib#12). Signature convention throughout: $(−,+,+,+)$, matching Installments 1–6.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Part 5 collected the equations; Part 6 organizes them into *frameworks* — coherent theoretical programs that specify a set of fundamental variables, a dynamics (constraint algebra or path integral), a Hilbert space or state space, and a semiclassical limit. The purpose is comparative: each framework is presented with its assumptions, its mathematical structure, its successes, and its unresolved problems, so that the reader can see precisely where the programs agree, where they diverge, and what evidence would discriminate between them. The organizing principle is the *status taxonomy* of §6.11: established semiclassical framework (perturbative EFT), strong candidate programs (LQG, asymptotic safety, CDT, causal sets, holography), speculative but active programs (twistor gravity, noncommutative geometry, emergent gravity, phenomenological models), and dead ends or abandoned models. Sections 6.1–6.5 cover the "traditional" quantum-gravity programs (perturbative, canonical, loop, covariant, discrete); §§6.6–6.8 cover the "modern" programs (RG, holographic, twistor/noncommutative); §§6.9–6.10 cover the "emergent" and "phenomenological" programs; §6.11 is the comparative status map; §6.12 is the level-3 ledger.

## 6.1 Perturbative and effective frameworks

### 6.1.1 Graviton perturbation theory

The perturbative approach treats gravity as a quantum field theory of a spin-2 field $h_{\mu\nu}$ on a fixed Minkowski background, with interactions derived from the Einstein–Hilbert action expanded to all orders in $h_{\mu\nu}$ (§5.2). The framework is mathematically complete — Feynman rules can be written down, amplitudes can be computed, and the theory makes unambiguous predictions at low energy — but it is *nonrenormalizable*: each loop order generates new counterterms of higher dimension, requiring infinitely many bare parameters to absorb the divergences (§5.2.3). The perturbative framework is therefore not a candidate fundamental theory but an *effective field theory* valid below a cutoff scale $\Lambda \ll M_{\mathrm{Pl}}$ (Level A for the EFT interpretation; bib#9, bib#6).

### 6.1.2 General relativity as effective field theory

The modern interpretation, due to Donoghue (1994; bib#9), is that general relativity is the *leading term* in a low-energy effective field theory expansion (§5.2.4). The framework is predictive: it gives exact formulas for the leading quantum corrections to classical processes — the correction to the Newtonian potential (5.9), the correction to the bending of light, the correction to the perihelion precession — all suppressed by powers of $(E/M_{\mathrm{Pl}})^2$ or $(\ell_P/r)^2$. The framework is *not* predictive about the UV completion: the coefficients of the higher-derivative counterterms $R^2$, $R_{\mu\nu}R^{\mu\nu}$, etc., are not determined by the low-energy theory and must be either measured or fixed by the UV completion (Level A for the EFT framework; Level C for the numerical coefficients, which depend on the matter content and UV physics).

### 6.1.3 Heat-kernel and background-field methods

The technical tools of the EFT approach are the *heat-kernel expansion* and the *background-field method*. The heat-kernel expansion computes the one-loop effective action as an asymptotic series in proper time, generating the curvature-squared counterterms of (5.8) automatically. The background-field method splits the metric into a classical background $g_{\mu\nu}$ and a quantum fluctuation $h_{\mu\nu}$, computes the effective action $\Gamma[g_{\mu\nu}]$ as a functional of the background, and derives the semiclassical Einstein equation (5.31) by varying with respect to $g_{\mu\nu}$. These methods are standard in QFT and have been adapted to gravity with considerable success (Level A for the methods; bib#9, bib#25).

### 6.1.4 Limitations and UV completion problem

The perturbative/EFT framework has three fundamental limitations. First, it cannot answer questions about Planck-scale physics — black-hole microstates, singularity resolution, the information paradox — because these are precisely the regimes where the EFT expansion breaks down. Second, it cannot explain the *value* of the low-energy constants ($G$, $\Lambda$, the coefficients $c_i$) — these are inputs, not outputs. Third, it cannot resolve the *conceptual* problems of quantum gravity — the problem of time, the nature of spacetime at the Planck scale, the emergence of classical geometry — because these require a nonperturbative framework that goes beyond the EFT paradigm. The UV completion problem — finding a theory that reduces to GR as an EFT at low energy but is finite and predictive at the Planck scale — is the central challenge of quantum gravity (Level A for the limitations; bib#9, bib#12).

## 6.2 Canonical quantum gravity

### 6.2.1 ADM variables and constraints

Canonical quantum gravity starts from the ADM decomposition (§4.1.2) and attempts to quantize the constrained Hamiltonian system directly. The phase space is $(\gamma_{ij}, \pi^{ij})$ — the spatial metric and its conjugate momentum — subject to the Hamiltonian constraint $\mathcal{H} \approx 0$ and the diffeomorphism constraint $\mathcal{H}_i \approx 0$ (§5.3). The quantization program follows Dirac's prescription: promote the constraints to operators, impose them on physical states, and construct the physical Hilbert space as the kernel of the constraint operators (§4.2.3). The framework is mathematically rigorous — the constraint algebra is well-defined, the Dirac quantization procedure is precise — but it faces two fundamental obstacles: the *problem of time* (§3.3.4) and the *anomaly problem* (§5.3.3) (Level A for the classical framework; Level C for the quantum implementation).

### 6.2.2 Dirac quantization

Dirac quantization (Dirac 1950; boundary D21) provides the systematic procedure for quantizing constrained systems. For GR, the steps are: (i) promote the phase-space variables to operators; (ii) impose the constraints as operator equations $\hat{\mathcal{H}}\Psi = 0$, $\hat{\mathcal{H}}_i\Psi = 0$ on physical states $\Psi$; (iii) construct the physical inner product on the space of solutions; (iv) identify the physical observables as operators commuting with the constraints. The procedure is conceptually clear but technically formidable: the constraints are nonlinear functionals of the fields, their operator ordering is ambiguous, and the physical inner product is difficult to define (Level A for the procedure; Level C for its application to GR).

### 6.2.3 Master constraint program

The master constraint program (§5.4.4) is an alternative to the Dirac quantization of the individual constraints. Instead of imposing $\hat{\mathcal{H}} \approx 0$ and $\hat{\mathcal{H}}_i \approx 0$ separately, one defines a single master constraint $\hat{\mathcal{M}} = \int d^3x\,(\hat{\mathcal{H}}^2 + \hat{\mathcal{H}}_i\hat{\mathcal{H}}^i)/\sqrt{\det\hat E}$ whose kernel is the physical Hilbert space. The advantage is that the master constraint is a single positive operator whose spectral analysis might be more tractable than the constraint algebra; the disadvantage is that it is even more complicated than the original constraints and its physical interpretation is less clear. The master constraint program has been developed primarily in the context of LQG (Thiemann 2006; bib#63), where it is used to define the physical Hilbert space and the dynamics (Level C for the LQG implementation; Level D for the general claim).

### 6.2.4 Problem of time and relational dynamics

The problem of time (§3.3.4) is the deepest conceptual obstacle of canonical quantum gravity. Because the Hamiltonian is a constraint, there is no external time parameter generating evolution — the Wheeler–DeWitt equation $\hat{\mathcal{H}}\Psi = 0$ is *timeless*. The proposed resolutions fall into several categories: (i) *relational time* — use a physical degree of freedom (e.g., a scalar field, the volume of the universe) as a clock and define evolution relative to it (§5.3.4); (ii) *semiclassical time* — recover time as an approximate concept in the WKB limit; (iii) *quantum reference frames* — treat the clock as a quantum system and define relational observables (§3.3.6); (iv) *deparametrization* — choose a time variable before quantization and solve the constraints classically. None of these is a complete solution; all face technical and conceptual difficulties (Level D for the general claim; Level C for specific implementations in symmetry-reduced models).

## 6.3 Loop quantum gravity

### 6.3.1 Ashtekar–Barbero variables

Loop quantum gravity (LQG) is the canonical quantization program based on the Ashtekar–Barbero variables $(A_a^i, E^a_i)$ (§4.2.5), which replace the metric and its conjugate momentum with a connection and a triad. The variables are related to the ADM variables by a canonical transformation that is polynomial in the Ashtekar variables — the price is the introduction of the Barbero–Immirzi parameter $\beta$ and the reality conditions needed to recover the real Lorentzian theory from the complex Ashtekar variables (Level A for the classical transformation; bib#10, bib#11, bib#12).

### 6.3.2 Spin-network kinematics

The kinematical Hilbert space of LQG is spanned by spin-network states (§5.4.2) — gauge-invariant functionals of the connection labeled by graphs, spins, and intertwiners. The kinematics is *exact* — the area and volume operators have discrete spectra (§5.4.3), the diffeomorphism constraint is solved exactly (spin-network states are diffeomorphism-invariant), and the holonomy-flux algebra has a unique representation (the Ashtekar–Lewandowski representation). This is the great success of LQG: it provides a *discrete* quantum geometry that is background-independent by construction (Level A for the kinematics; bib#12).

### 6.3.3 Hamiltonian constraint and spin foams

The dynamics of LQG is encoded in the Hamiltonian constraint (§5.4.4) and its covariant counterpart, the spin-foam amplitudes (§5.4.5). The Hamiltonian constraint operator is graph-changing — it adds edges and vertices to the spin network — and its anomaly-freedom is not yet proven in full generality. The spin-foam program provides a covariant formulation where the transition amplitudes are sums over two-complexes (§5.5.3), but the semiclassical limit — whether the amplitudes reproduce classical GR — is the central open problem (Level C for the dynamics; Level D for the semiclassical claim; bib#17, bib#18, bib#19).

### 6.3.4 Semiclassical states and recovery of GR

The recovery of classical GR from LQG requires constructing *semiclassical states* — quantum states that approximate classical geometries — and showing that their dynamics reproduces the Einstein equations. Candidate semiclassical states include coherent states (Thiemann's complexifier coherent states), weave states (Rovelli–Smolin), and spin-network states with large spins. The semiclassical limit has been studied in symmetry-reduced models (loop quantum cosmology) where the bounce and the effective Friedmann equations are well-understood (§7.3.3), but the full 4D recovery remains open (Level C for LQC; Level D for the full theory; bib#12, bib#29).

### 6.3.5 Status, successes, and unresolved issues

The status of LQG is best summarized as follows: (i) *kinematics* is exact and well-understood — the discrete area and volume spectra are rigorous results; (ii) *dynamics* is incomplete — the Hamiltonian constraint is defined only on a habitat of states, anomaly-freedom is unproven, and the spin-foam semiclassical limit is open; (iii) *phenomenology* is limited — the discreteness of area and volume has no confirmed observational signature, and the Immirzi parameter must be fixed by an independent argument; (iv) *black-hole entropy* is reproduced by spin-network counting, but the agreement requires fixing $\beta \approx 0.274$, which is a prediction of the theory rather than an input (Level C for the overall status; bib#12, bib#29).

## 6.4 Covariant spin-foam and GFT frameworks

### 6.4.1 Plebanski formulation

The covariant approach to quantum gravity starts from the Plebanski formulation (§4.5.1), which rewrites GR as a topological BF theory plus *simplicity constraints* that reduce the $B$-field to the wedge product of tetrads. The advantage is that BF theory is exactly solvable (its path integral is a state sum over representations), and the simplicity constraints can be imposed at the quantum level — this is the foundation of spin-foam models (Level A for the classical formulation; bib#12, bib#17).

### 6.4.2 Barrett–Crane model

The Barrett–Crane model (1998; bib#17) was the first relativistic spin-foam model for 4D Lorentzian gravity. It assigns $SL(2,\mathbb{C})$ representations to faces of the two-complex and intertwiners to edges, with simplicity constraints imposed to reduce BF theory to gravity. The model has the correct classical limit (it reproduces the Regge action for large spins) but suffers from several defects: the simplicity constraints are imposed too strongly (they restrict the kinematical states too much), the edge amplitudes are not correctly normalized, and the model does not reduce to LQG in the canonical limit (Level C for the model; bib#17).

### 6.4.3 EPRL/FK models

The EPRL (Engle–Pereira–Rovelli) and FK (Freidel–Krasnov) models (bib#18, bib#19) are the modern successors of Barrett–Crane. They impose the simplicity constraints *weakly* — as operator equations that are satisfied on physical states rather than as restrictions on the kinematical Hilbert space — and they correctly reduce to LQG in the canonical limit. The EPRL/FK models are the current state of the art in spin-foam quantum gravity, but their semiclassical limit and continuum limit remain open problems (Level C for the models; Level D for the semiclassical claim; bib#18, bib#19).

### 6.4.4 Group field theory and tensor models

Group field theory (GFT; §5.5.4) reformulates spin foams as the Feynman diagrams of a quantum field theory on a group manifold. The GFT framework provides a field-theoretic language for studying the continuum limit — the analogue of the renormalization group for spin foams — and it connects to tensor models (bib#21), which provide a combinatorial framework for random geometries. The GFT/tensor-model approach is one of the most active areas of current research, with recent progress on the renormalization of GFTs and the emergence of continuum geometries from melonic diagrams (Level C for the framework; bib#20, bib#21).

### 6.4.5 Continuum limit and semiclassical limit

The central open problem of the covariant approach is the *continuum limit*: whether the sum over spin foams (or GFT Feynman diagrams) reproduces smooth classical geometries in the limit of large spins and many simplices. The semiclassical limit has been studied via the *large-spin asymptotics* of the vertex amplitudes (§4.9.4), which show that the EPRL/FK vertex amplitude is dominated by configurations that satisfy the Regge equations — a strong indication that the models have the correct classical limit. The full continuum limit — including the recovery of the Einstein equations and the quantum corrections — remains open (Level C for the large-spin asymptotics; Level D for the full continuum limit; bib#18, bib#19).

## 6.5 Lattice, simplicial, and discrete frameworks

### 6.5.1 Regge calculus

Regge calculus (§5.5.1) is the simplest discrete approach to quantum gravity: it replaces the smooth manifold by a simplicial complex and the Einstein–Hilbert action by the Regge action (5.23). The classical theory is well-understood — Regge calculus converges to smooth GR in the continuum limit — but the quantum theory (the path integral over edge lengths) is not: the measure on the space of edge lengths is ill-defined, the sum over triangulations is not controlled, and the connection to the continuum theory is unclear. Regge calculus is best viewed as a *computational tool* for classical and semiclassical gravity rather than a fundamental quantum theory (Level A for the classical framework; Level D for the quantum interpretation; bib#12, bib#23).

### 6.5.2 Dynamical triangulation and CDT

Dynamical triangulation (DT) and its causal variant (CDT; §5.5.2) define the quantum-gravity path integral as a sum over triangulations with fixed topology and volume. The DT program (Ambjørn–Jurkiewicz–Loll; bib#22, bib#23) has produced a rich phase diagram with at least three phases, of which phase C is the physically interesting one — a de Sitter-like phase with the correct Hausdorff and spectral dimensions. The CDT program is the most developed numerical approach to quantum gravity: it provides explicit, Monte-Carlo-sampled quantum geometries rather than formal amplitudes. Whether phase C corresponds to a genuine continuum limit — whether the lattice spacing can be taken to zero while keeping the physics fixed — is the central open question (Level C for the phase structure; Level D for the continuum-limit claim; bib#22, bib#23).

### 6.5.3 Quantum cellular automata and discrete gravity

Quantum cellular automata (QCA) and related discrete approaches (e.g., causal sets, §5.5.5) replace the continuum spacetime by a discrete structure with local update rules. The QCA approach is motivated by the idea that spacetime may be fundamentally discrete at the Planck scale, with the continuum emerging as a coarse-grained approximation. The framework is highly speculative — no complete QCA model of quantum gravity exists — but it is mathematically interesting and connects to quantum information theory (Level D for the QCA approach to quantum gravity).

### 6.5.4 Causal sets

Causal set theory (§5.5.5) is a discrete approach that replaces the manifold by a locally finite poset — a set of elements with a partial order representing causality. The theory is background-independent and discrete by construction, and it makes specific predictions (e.g., the cosmological constant is predicted to be small and positive, the dimensionality of spacetime is predicted to be 4 at large scales). The central open problem is whether the causal-set dynamics reproduces GR in the continuum limit — specifically, whether the Einstein equations emerge from the growth rules (Level D for the emergence claim; bib#26, bib#27, bib#28).

### 6.5.5 Emergent geometry from random structures

A more radical approach is to derive spacetime geometry from *random structures* — random graphs, tensor networks, or other combinatorial objects — in the same way that thermodynamic quantities emerge from molecular dynamics. The idea is that spacetime is not fundamental but emergent, arising from the collective behavior of underlying degrees of freedom that have nothing to do with geometry. This approach is highly speculative but connects to several active research areas: tensor networks and holographic error correction (§6.7.4), group field theory and melonic diagrams (§6.4.4), and the "it from bit" program of Wheeler and others (Level D for the emergent-geometry claim; bib#20, bib#21).

## 6.6 Renormalization-group frameworks

### 6.6.1 Functional RG and asymptotic safety

The functional renormalization group (FRG; §5.6) provides a nonperturbative framework for studying the scale dependence of the effective action. The exact flow equation (5.28) is a functional differential equation that encodes the full Wilsonian renormalization group flow; in practice, one must truncate the space of actions and solve the resulting finite-dimensional system of beta functions. The key result is the existence of a *non-Gaussian fixed point* — a point in coupling space where the beta functions vanish and the dimensionful Newton constant scales as $G_k \propto k^{-2}$ — which would make gravity *asymptotically safe*: finite in the UV without requiring new degrees of freedom (Level C for the EH truncation result; bib#24, bib#25).

### 6.6.2 Einstein–Hilbert truncation

The simplest truncation of the FRG is the Einstein–Hilbert truncation (§5.6.2), keeping only the cosmological constant and Newton constant. The beta functions for the dimensionless couplings $g_k = k^2 G_k$ and $\lambda_k = \Lambda_k/k^2$ have a non-Gaussian fixed point at $(g_*, \lambda_*) \approx (0.7, 0.3)$ (the exact values depend on the regulator choice), with two relevant directions corresponding to $G$ and $\Lambda$ (Level C for the EH truncation; bib#24, bib#25).

### 6.6.3 Matter-coupled fixed points

The EH truncation ignores matter fields, but a realistic theory must include them. Adding a scalar field, fermions, or gauge fields modifies the beta functions and can shift the fixed point or destroy it entirely. The current evidence is mixed: some truncations with matter find fixed points that persist for a range of matter content, while others find that too much matter destroys asymptotic safety. The swampland conjectures of string theory (§12.8) suggest that not all effective field theories can be consistently coupled to quantum gravity — a constraint that asymptotic safety must also satisfy (Level D for the matter-coupled fixed point; bib#24, bib#25).

### 6.6.4 Predictivity and universality

The predictivity of asymptotic safety depends on the number of relevant directions at the fixed point. If the fixed point has finitely many relevant directions (as in the EH truncation, which has two), the theory makes predictions for all other couplings — they are irrelevant and flow to zero in the IR. If the fixed point has infinitely many relevant directions, the theory is not predictive — it has infinitely many free parameters. The current evidence suggests that the fixed point has a small number of relevant directions, but this is not proven (Level C for the predictivity claim in the EH truncation; Level D for the full theory; bib#24, bib#25).

### 6.6.5 Evidence and open problems

The evidence for asymptotic safety comes from FRG calculations in various truncations, lattice simulations, and analogy with other asymptotically safe theories (e.g., the 2D nonlinear sigma model). The open problems are: (i) whether the fixed point survives the inclusion of the full Standard Model matter content; (ii) whether the fixed point is a genuine UV fixed point or an artifact of the truncation; (iii) whether the theory makes unique predictions that can be tested; (iv) whether the fixed point is compatible with the swampland conjectures (Level C for the evidence; Level D for the open problems; bib#24, bib#25).

## 6.7 Holographic and information frameworks

### 6.7.1 Holographic principle

The holographic principle (§3.7.3) states that the maximum entropy of a region of space is proportional to its boundary area, not its volume: $S \le A/(4\ell_P^2)$ (the Bekenstein–Hawking formula generalized). The principle was motivated by black-hole thermodynamics and the observation that the entropy of a black hole scales with its area rather than its volume — a striking departure from the usual thermodynamic intuition that entropy scales with volume (Level A for the principle as a conjecture; bib#42, bib#43, bib#44).

### 6.7.2 AdS/CFT boundary reference

The AdS/CFT correspondence (Maldacena 1998; bib#45) is the most concrete realization of the holographic principle: a gravitational theory in asymptotically AdS space is exactly equivalent to a conformal field theory on the boundary. The correspondence provides a nonperturbative definition of quantum gravity in AdS space — the bulk theory is defined by the boundary CFT — and it has been used to compute black-hole entropy, entanglement entropy, and other observables exactly. The correspondence is specific to AdS space (with negative cosmological constant) and does not directly apply to our universe (which is approximately de Sitter); extending it to de Sitter space or flat space is an open problem (Level A for the AdS/CFT correspondence; boundary D47; bib#45).

### 6.7.3 Ryu–Takayanagi and islands

The Ryu–Takayanagi formula (§5.9.3) and its quantum generalization — the island formula (§5.8.4) — provide a holographic computation of entanglement entropy in terms of bulk geometry. The island formula resolves the black-hole information paradox in AdS/CFT by showing that the Page curve is reproduced when one includes entanglement wedges that extend into the black-hole interior (Level B for the AdS/CFT derivation; bib#36, bib#37, bib#46).

### 6.7.4 Error correction and spacetime

The connection between quantum error correction and holography — the observation that the bulk-boundary map in AdS/CFT is a quantum error-correcting code — provides a new perspective on the emergence of spacetime. The idea is that the bulk spacetime is encoded redundantly in the boundary theory, and the "bulk locality" is an emergent property of the error-correcting structure (Level C for the error-correction interpretation; bib#47).

### 6.7.5 ER=EPR and complexity conjectures

The ER=EPR conjecture (Maldacena–Susskind) proposes that entangled particles are connected by wormholes — Einstein–Rosen bridges — and that the entanglement structure of quantum states is encoded in the connectivity of spacetime. The complexity conjectures (§5.9.4) relate the computational complexity of quantum states to bulk geometric quantities. Both are highly speculative but provide a rich framework for thinking about the emergence of spacetime from quantum information (Level D for ER=EPR; Level C for the complexity conjectures; bib#47).

## 6.8 Twistor, noncommutative, and geometric frameworks

### 6.8.1 Twistor gravity and MHV amplitudes

Twistor theory (Penrose 1967; bib#59) reformulates spacetime geometry in terms of twistors — objects that encode light rays and incidence relations. The twistor approach to quantum gravity is motivated by the observation that gravitational scattering amplitudes have a much simpler form in twistor space than in spacetime — the MHV (maximally helicity violating) amplitudes discovered by Witten and others are strikingly compact in twistor variables. The twistor-string theory (Witten 2003) provides a candidate quantum theory of gravity in twistor space, but its relation to the physical spacetime theory is unclear (Level C for the twistor formalism; Level D for the twistor-gravity claim; bib#59).

### 6.8.2 Noncommutative geometry

Noncommutative geometry (Connes) replaces the commutative algebra of functions on spacetime with a noncommutative algebra — typically the algebra of operators on a Hilbert space. The spectral triple $(\mathcal{A}, \mathcal{H}, D)$ — an algebra, a Hilbert space, and a Dirac operator — encodes the geometric data of spacetime in a way that naturally incorporates quantum mechanics. The spectral action (§4.8.4) provides a candidate action for gravity-plus-matter that is finite at the Planck scale, but the physical interpretation and the connection to standard quantum gravity are unclear (Level C for the mathematical framework; Level D for the physical claim; bib#60).

### 6.8.3 Spectral action

The spectral action $S = \mathrm{Tr}\,f(D/\Lambda)$ — the trace of a function of the Dirac operator — provides a unified description of gravity and matter in noncommutative geometry. For a suitable choice of $f$, the spectral action reproduces the Einstein–Hilbert action plus the Standard Model Lagrangian, with the Higgs field and the gauge couplings emerging from the same geometric data. The spectral action is a beautiful mathematical construction, but its physical status is unclear: it is not clear whether it provides a genuine quantum theory of gravity or merely a reformulation of the classical theory (Level C for the mathematical framework; Level D for the physical claim; bib#60).

### 6.8.4 Quantum reference frames

Quantum reference frames (QRFs) are a relatively new approach that treats the reference frame itself as a quantum system. The idea is that the usual notion of a classical reference frame is an approximation, and that the fundamental description should be relational — all observables are defined relative to quantum reference frames. QRFs provide a framework for addressing the problem of time and the interpretation of quantum mechanics in a way that is compatible with background independence (Level C for the framework; bib#65).

## 6.9 Emergent and thermodynamic frameworks

### 6.9.1 Jacobson thermodynamic gravity

Jacobson (1995; bib#48) showed that the Einstein equations can be derived from thermodynamic principles: for a local Rindler horizon with temperature $T = \hbar a/(2\pi c k_B)$ and entropy $S = A/(4\ell_P^2)$, the Clausius relation $\delta Q = T\,dS$ applied to the heat flow across the horizon gives $G_{\mu\nu} = 8\pi G T_{\mu\nu}$ — the Einstein equation as an *equation of state*, not a fundamental law. The derivation is elegant and suggestive, but it assumes the area-entropy relation and the local equilibrium of the horizon — it does not derive these from first principles (Level C for the derivation; bib#48).

### 6.9.2 Padmanabhan emergent gravity

Padmanabhan (2005; bib#49) extended Jacobson's approach to a more general thermodynamic interpretation of gravity. The key idea is that the gravitational field equations can be written as thermodynamic identities — the Einstein equations are the thermodynamic limit of an underlying microscopic theory, just as the Navier–Stokes equations are the hydrodynamic limit of molecular dynamics. Padmanabhan's program is more ambitious than Jacobson's — it aims to derive not just the Einstein equations but the full gravitational action from thermodynamic principles — but it remains incomplete (Level C for the framework; bib#49).

### 6.9.3 Verlinde entropic gravity

Verlinde (2011; bib#50) proposed *entropic gravity*: gravity is not a fundamental force but an entropic force arising from the tendency of a system to maximize entropy. The idea is that a particle near a massive body experiences an entropic force because the number of available microstates (holographic degrees of freedom on a screen) increases as the particle moves toward the mass. Verlinde's proposal is elegant and has attracted considerable attention, but it remains unverified and controversial — it does not reproduce all the predictions of GR (e.g., it has difficulty with gravitational lensing and the perihelion precession), and its connection to a fundamental quantum theory is unclear (Level D for entropic gravity; bib#50, bib#51).

### 6.9.4 Gravity as elasticity or fluid

A related approach is to view gravity as an *elastic* or *fluid* phenomenon — the gravitational field as a medium with elastic or hydrodynamic properties. The analogy is suggestive (gravitational waves are analogous to elastic waves, black holes are analogous to fluid vortices) but it is not clear whether the analogy is more than metaphorical. The "emergent gravity" program of Padmanabhan and others can be viewed as a sophisticated version of this idea, but it remains incomplete (Level D for the elastic/fluid analogy; bib#49).

### 6.9.5 Relation to holography and information

The emergent/thermodynamic approaches are closely related to holography and quantum information. The area-entropy relation $S = A/(4\ell_P^2)$ is the key input to both Jacobson's and Verlinde's derivations, and the holographic principle provides a natural framework for thinking about the emergence of spacetime from quantum information. The connection is suggestive but not yet precise — it is not clear whether the thermodynamic approaches are a consequence of holography or a separate line of thought (Level C for the connection; bib#42, bib#43, bib#44, bib#48, bib#49, bib#50).

## 6.10 Phenomenological and analog frameworks

### 6.10.1 DSR and rainbow gravity

Doubly special relativity (DSR; Amelino-Camelia 2002; bib#54) proposes that the Planck scale is an observer-independent length scale, alongside the speed of light. The theory modifies the Lorentz transformations to preserve both $c$ and $	ilde\ell_P$ (a Planck-length parameter), leading to a modified energy–momentum relation and a minimum length. Rainbow gravity (§5.10.4) is a related framework in which the metric depends on the energy of the probe. Both are phenomenological frameworks — they make specific predictions for Lorentz-violating effects that can be tested, but they lack a derivation from a fundamental quantum-gravity theory (Level C for the phenomenological framework; bib#54, bib#55).

### 6.10.2 Minimal length and GUP

The generalized uncertainty principle (§5.10.2) and the minimal length it implies are among the most studied phenomenological consequences of quantum gravity. The GUP modifies the Heisenberg uncertainty relation to include a term quadratic in momentum, leading to a minimum length $\Delta x_{\min} \sim \ell_P$. The GUP has been used to derive modified black-hole entropy, modified cosmological perturbations, and modified particle-physics cross-sections — all testable in principle, but none yet confirmed (Level C for the GUP framework; bib#56, bib#57).

### 6.10.3 Spacetime foam

Spacetime foam (Wheeler 1955; developed by Hawking, and more recently by Hogan) is the idea that spacetime is not smooth at the Planck scale but has a foam-like structure of quantum fluctuations. The foam is expected to produce observable effects — e.g., fluctuations in the arrival times of photons from distant sources, or noise in interferometric measurements — but the magnitude of the effect is model-dependent and no confirmed detection exists (Level D for spacetime foam as a fundamental framework; Level C for the phenomenological predictions; bib#58).

### 6.10.4 Analog gravity systems

Analog gravity systems (§5.10.5) reproduce the *kinematics* of quantum fields in curved spacetime — including Hawking-like radiation — but they do not reproduce the *dynamics* of gravity itself. The analog systems are useful for testing the *formalism* of quantum field theory in curved spacetime (e.g., the Bogoliubov transformation, the renormalized stress tensor) but they do not provide evidence for quantum gravity per se (Level B for the analog framework; bib#52, bib#53).

### 6.10.5 Experimental model discrimination

The phenomenological frameworks make specific predictions that can be tested — Lorentz-violating dispersion relations, GUP-modified spectra, spacetime-foam noise, analog-gravity radiation. The current experimental status is that no confirmed detection exists, but the bounds are improving rapidly — gamma-ray burst timing, cosmic-ray threshold anomalies, atom-interferometric tests, and gravitational-wave dispersion all provide constraints on the parameter space of quantum-gravity models (Level B for the experimental status; Part 8 for details; bib#54, bib#55, bib#56, bib#57, bib#58).

## 6.11 Comparative status map

The theoretical frameworks of quantum gravity can be organized into four status categories:

**Established semiclassical framework (Level A–B).**
- *Perturbative EFT* (§6.1): mathematically complete, predictive at low energy, but not a fundamental theory. The only framework that makes unambiguous, testable predictions — all of which have been confirmed (e.g., the correction to the Newtonian potential is too small to measure, but the framework is consistent).

**Strong candidate programs (Level C).**
- *Loop quantum gravity* (§6.3): exact kinematics, discrete geometry, but incomplete dynamics and unproven semiclassical limit.
- *Asymptotic safety* (§6.6): non-Gaussian fixed point in FRG truncations, but full theory and matter couplings are open.
- *Causal dynamical triangulation* (§6.5.2): phase C with correct dimensions, but continuum limit unproven.
- *Causal sets* (§6.5.4): background-independent and discrete, but emergence of GR unproven.
- *Holography/AdS/CFT* (§6.7): exact in AdS space, but extension to realistic spacetimes is open.

**Speculative but active programs (Level D).**
- *Twistor gravity* (§6.8.1): elegant mathematical structure, but physical interpretation unclear.
- *Noncommutative geometry* (§6.8.2–6.8.3): beautiful spectral action, but physical status unclear.
- *Emergent/thermodynamic gravity* (§6.9): Jacobson/Padmanabhan/Verlinde — suggestive but incomplete.
- *Phenomenological models* (§6.10): DSR, GUP, rainbow gravity, spacetime foam — testable but unconfirmed.

**Dead ends and abandoned models (Level E).**
- *Supergravity* (as a fundamental theory): finite at one loop but diverges at higher loops; not a complete theory of quantum gravity.
- *String theory* (as a theory of everything): a candidate UV completion, but not a theory of quantum gravity per se — it is a theory of all forces, with gravity emerging as one of the string modes.
- *Euclidean quantum gravity* (as a fundamental theory): the Euclidean path integral is ill-defined (the conformal factor problem), and the analytic continuation to Lorentzian signature is not understood.

The comparative map reveals a striking feature: *no program has achieved all three goals* — a consistent UV completion, a derivation of the Einstein equations in the IR, and a resolution of the black-hole information paradox. Each program has strengths and weaknesses, and the relationships between them are still being explored (Level C for the comparative assessment; bib#12, bib#20, bib#23, bib#25).

## 6.12 Level-3 leaf topics — frameworks ledger

The following leaf topics (TOC_AND_ALLOCATION §6.12) provide a compact index of the theoretical frameworks of Part 6. Each entry names the key framework or concept and points to the section carrying the detailed treatment.

- **6.12.1 Perturbative framework.** 6.12.1.1 — Graviton EFT and its limits; §6.1.1–6.1.4.
- **6.12.2 Canonical framework.** 6.12.2.1 — Constraints, observables, and time; §6.2.1–6.2.4.
- **6.12.3 LQG framework.** 6.12.3.1 — Spin networks and quantum geometry; §6.3.1–6.3.5.
- **6.12.4 Spin-foam framework.** 6.12.4.1 — Covariant amplitudes and semiclassical limit; §6.4.1–6.4.5.
- **6.12.5 GFT framework.** 6.12.5.1 — Third quantization and continuum limit; §6.4.4, §6.5.4.
- **6.12.6 CDT framework.** 6.12.6.1 — Causal triangulations and emergent de Sitter phase; §6.5.2.
- **6.12.7 Asymptotic safety.** 6.12.7.1 — Fixed point, truncations, and predictivity; §6.6.1–6.6.5.
- **6.12.8 Causal sets.** 6.12.8.1 — Order, discreteness, and nonlocal dynamics; §6.5.4.
- **6.12.9 Holographic framework.** 6.12.9.1 — Bounds, islands, and emergent bulk; §6.7.1–6.7.5.
- **6.12.10 Emergent gravity.** 6.12.10.1 — Thermodynamic and entropic derivations; §6.9.1–6.9.5.
- **6.12.11 Twistor framework.** 6.12.11.1 — Amplitude geometry and quantum twistor gravity; §6.8.1.
- **6.12.12 Noncommutative framework.** 6.12.12.1 — Spectral triples and spectral action; §6.8.2–6.8.3.
- **6.12.13 Phenomenological framework.** 6.12.13.1 — DSR, GUP, foam, and analog tests; §6.10.1–6.10.5.
- **6.12.14 Status taxonomy.** 6.12.14.1 — Established, candidate, conjectural, speculative; §6.11.
- **6.12.15 Comparative criteria.** 6.12.15.1 — Background independence, UV, time, information; §6.11.
- **6.12.16 Failure modes.** 6.12.16.1 — Anomalies, wrong limits, and measure problems; §6.2.3, §6.3.3, §6.4.5.
- **6.12.17 Cross-approach links.** 6.12.17.1 — LQG/GFT/CDT/AS convergence points; §6.11.
- **6.12.18 Evidence review.** 6.12.18.1 — Numerical, analytic, and observational status; §6.11, Part 8.
- **6.12.19 Open questions per framework.** 6.12.19.1 — Continuum limit, unitarity, and time; §6.3.5, §6.4.5, §6.5.2, §6.6.5.
- **6.12.20 Framework index plan.** 6.12.20.1 — Assumptions, predictions, and citations; Part 6 sections.

---

*Part 6 is now complete (§§6.1–6.12). Installment 8 begins Part 7 — Physical Phenomena and Mechanisms (~7,000 words).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        46 — Quantum Gravity
CURRENT DOCUMENT ID:   PHYS-D46
CURRENT PART:          6 (COMPLETE)
CURRENT CHAPTER:       Ch. 1–6 (Parts 1–6 complete)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.8, Inst-01); Part 2 complete
                       (§§2.1–2.5 Inst-01; §§2.6–2.13 Inst-02); Part 3 complete
                       (§§3.1–3.6 Inst-03; §§3.7–3.11 Inst-04); Part 4 complete
                       (§§4.1–4.11, Inst-05); Part 5 complete (§§5.1–5.12,
                       Inst-06); Part 6 complete (§§6.1–6.12, Inst-07)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~60,000 cumulative of 75,000 target (~80%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md entries 1–68 (all D46 programs);
                       TOC_AND_ALLOCATION.md; STANDARDS_ADDENDUM.md
EQUATIONS DOCUMENTED:  (carried over from Part 5); framework-specific equations
                       referenced by section
IMPORTANT CONCEPTS ESTABLISHED: perturbative EFT framework; canonical quantum
                       gravity; Dirac quantization; master constraint; problem
                       of time; LQG kinematics/dynamics; spin-network states;
                       spin foams; GFT; tensor models; CDT; causal sets;
                       Regge calculus; FRG and asymptotic safety; EH
                       truncation; matter-coupled fixed points; holographic
                       principle; AdS/CFT; Ryu–Takayanagi; islands; error
                       correction; ER=EPR; complexity conjectures; twistor
                       gravity; noncommutative geometry; spectral action;
                       quantum reference frames; Jacobson/Padmanabhan/Verlinde
                       thermodynamic gravity; DSR; rainbow gravity; GUP;
                       minimal length; spacetime foam; analog gravity;
                       comparative status map
CROSS-REFERENCES CREATED: D17 (GR), D20 (QM), D21 (QFT), D24 (quantum info),
                       D25 (foundations), D33 (cosmology), D34 (BH physics),
                       D35 (GWs), D42 (computational), D47 (string theory),
                       D48 (dark sector)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Inst-01 §2.2.3 "Sura Gupta" issue still flagged
                       (bibliography entry 68 confirms Suraj N. Gupta — name
                       correction pending errata or audit disposition);
                       Inst-05 avoids uncited names beyond bibliography (uses
                       generic attributions: Rovelli–Smolin 1995 spin networks,
                       Thiemann complexifier, Penrose transform, Witten 2003
                       twistor string, Pastawski–Yoshida–Harlow–Preskill haPPY —
                       these are described generically without bib# since not in
                       bibliography; flag for bibliography gap review at audit);
                       Inst-06 uses generic attributions for Magueijo–Smolin
                       rainbow gravity, Horowitz–Marolf quantum singularity
                       criterion, and Wetterich equation (described generically
                       without bib# since not in bibliography; flag for
                       bibliography gap review at audit);
                       Inst-07 uses generic attributions for Dirac quantization,
                       Wheeler 1955 spacetime foam, Connes noncommutative
                       geometry, Maldacena–Susskind ER=EPR, and Witten 2003
                       twistor string (described generically without bib# since
                       not in bibliography; flag for bibliography gap review at
                       audit)
WORKED EXAMPLES: (carried over from Inst-06; Part 6 is comparative/survey)
FIGURES THIS INSTALLMENT SERIES: Figure 1.1 (candidate microscopic structures,
                       Inst-01); Figure 2.1 (historical branching, Inst-02);
                       Figure 3.1 (light sheet / covariant entropy bound,
                       Inst-04 §3.7.2); Figure 5.1 (map of equations,
                       Inst-06 §5.3.4); Part 6 uses inline descriptions rather
                       than numbered figures
EXACT NEXT GENERATION TASK: Write PHYS-D46-Inst-08.md — Part 7: Physical
                       Phenomena and Mechanisms (~7,000 words), covering §7.1
                       quantization of geometry, §7.2 black-hole quantum
                       phenomena, §7.3 singularity resolution, §7.4 problem of
                       time and relational dynamics, §7.5 emergence of
                       classical gravity, §7.6 holographic and entanglement
                       phenomena, §7.7 quantum gravity phenomenology, §7.8
                       cosmological quantum-gravity phenomena, §7.9
                       gravitational-wave and strong-field probes, §7.10
                       entanglement and gravity experiments, §7.11 cross-scale
                       phenomena per TOC_AND_ALLOCATION.md.
```


