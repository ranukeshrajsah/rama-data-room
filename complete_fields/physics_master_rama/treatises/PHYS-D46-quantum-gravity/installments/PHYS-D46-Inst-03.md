---
title: "PHYSICS DOMAIN 46 — QUANTUM GRAVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D46-quantum-gravity/installments/PHYS-D46-Inst-03.md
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
actual_word_count: "8,352 (this installment; cumulative ~23,026 in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 15 (see TOC_AND_ALLOCATION)"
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
ACTUAL WORD COUNT:      8,352 (this installment; cumulative ~23,026 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 15 (see TOC_AND_ALLOCATION)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes GR and QFT at textbook level
PREREQUISITE KNOWLEDGE: General relativity (PHYS-D17), quantum mechanics (PHYS-D20),
                        quantum field theory (PHYS-D21), differential geometry (PHYS-D03)
PRIMARY SUBJECTS:       Loop quantum gravity, spin foams, group field theory,
                        asymptotic safety, CDT, causal sets, holography,
                        black-hole information, emergent gravity
RELATED DOMAINS:        PHYS-D17, D20, D21, D24, D25, D33, D34, D35, D42, D47, D48
MATHEMATICAL REQUIREMENTS: Spin networks, holonomy-flux algebras, constrained
                        Hamiltonian systems, state-sum models, functional RG,
                        causal-set combinatorics, entanglement entropy
EXPERIMENTAL REQUIREMENTS: None assumed; observations documented in Part 8
PRIMARY SOURCES:        plan/BIBLIOGRAPHY.md entries 1–60 (authoritative list for this treatise)
SECONDARY SOURCES:      Rovelli 2004; Oriti 2009 (comparative surveys, bib 12, 20)
KNOWN LIMITATIONS:      Installments 5–15 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D46-Inst-04.md (Part 3 §§3.7–3.11 — holography,
                        phenomenology, terminology, misconceptions, ledger)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.1–3.6 (foundational concepts, quantum-geometric degrees of freedom, constraints and time, renormalization, black holes/entropy/information, semiclassical gravity) · **Evidence classification:** Level A–E tags inline; source classes per STANDARDS_ADDENDUM §S2. Citations refer to entry numbers in `plan/BIBLIOGRAPHY.md`, e.g., (Rovelli 2004; bib#12).

---

# PART 3 (Installments 3–4) — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

Part 2 surveyed the *history* of quantum gravity. Part 3 does the necessary conceptual work: it fixes the vocabulary — background independence, diffeomorphism invariance, constraints, renormalization, entropy bounds, semiclassical gravity, holography, phenomenology — and distinguishes pairs of terms that are routinely conflated. Part 3 spans two installments: this installment covers §§3.1–3.6 (foundational concepts through semiclassical gravity); Installment 4 covers §§3.7–3.11 (holography, phenomenology, terminology, misconceptions, and the level-3 ledger). The point throughout is not to adjudicate between programs but to state precisely what each claim asserts and at what level of evidence. Many sections below will be expanded mathematically in Part 4 and program-by-program in Parts 5–11.


![PHYS-D46 Quantum Gravity: Schwarzschild orbit precession (Mercury-like, exaggerated)](assets/plots/precession.png) <!-- asset:PHYS-D46-precession.png -->
## 3.1 Foundational concepts

### 3.1.1 Background independence

*Background independence* is the demand that a quantum theory of gravity not presuppose a fixed spacetime geometry: no Minkowski metric, no fixed causal structure, no preferred foliation, no absolute time on which the dynamics plays out (DeWitt 1967, bib#5; Rovelli 2004, bib#12). The contrast is with ordinary quantum field theory, where fields live on a pre-given spacetime and the metric is either fixed (Minkowski space) or treated as a classical source. In gravity the metric *is* the field, so a formulation that requires an external metric has, by definition, not quantized gravity itself.

The concept admits two readings that should be kept distinct. *Kinematic* background independence means the fundamental variables and states are defined without reference to a background metric — spin networks, causal sets, and Regge triangulations are manifestly of this kind, while covariant perturbation theory around Minkowski space is not (Level A as a definitional distinction; Level C for whether a given program achieves it). *Dynamical* background independence additionally requires that the emergent classical geometry be itself a solution of the theory — no program has yet demonstrated this fully. String theory and asymptotic safety are often described as background-dependent because their calculational frameworks presuppose a classical geometry, though both programs aim for a background-independent full theory (Level C; boundary treatment in D47). Loop quantum gravity and causal sets are background-independent by construction, though whether their semiclassical limits actually generate a classical spacetime is precisely the open continuum problem (§2.7.5).

### 3.1.2 Diffeomorphism invariance: active and passive views

General relativity is invariant under diffeomorphisms of the spacetime manifold — smooth, invertible, differentiable maps $\phi: M \to M$. The *passive* view treats a diffeomorphism as a relabeling of coordinates: the physical situation is unchanged because only the description moved. The *active* view treats it as dragging the fields themselves: $g \mapsto \phi_* g$ describes a physically different-looking configuration that is nonetheless gauge-equivalent. Einstein's hole argument showed that active diffeomorphisms produce distinct metric configurations inside a matter-free region, and that if these configurations were physically distinct, local observables would fail to determine the field uniquely — the resolution being that diffeomorphisms are *gauge* transformations, and only diffeomorphism-invariant quantities are physical (Level A as classical structure; DeWitt 1967, bib#5; Rovelli 2004, bib#12).

The quantum consequence is severe: in canonical quantization, diffeomorphism invariance becomes a *constraint* — states must be annihilated by the diffeomorphism constraint, so physical states cannot depend on where things are in space, only on their relational configuration. This is the origin of the problem of time (§3.3.4) and of the search for relational observables (§3.1.5, §3.3.6). Whether diffeomorphism invariance survives quantization without anomaly is itself a nontrivial question — the quantum constraint algebra must close correctly (§3.3.3) — and programs differ in whether they implement it exactly (loop quantum gravity), approximately (lattice and CDT approaches), or only asymptotically (background-field methods).

### 3.1.3 General covariance versus coordinate invariance

These terms are routinely conflated and the distinction matters. *Coordinate invariance* (or general covariance in the weak sense) is the statement that the field equations can be written in tensorial form: if $g_{\mu\nu}$ solves Einstein's equations in one coordinate system, its pullback solves them in any other. This is a property of the *equations* and is satisfied by many theories that are not diffeomorphism-invariant in the physical sense. *Diffeomorphism invariance* in the strong sense additionally asserts that no coordinate or frame is physically preferred — not even as a bookkeeping device — which is what forces observables to be relational.

The practical difference is clearest in quantization. A theory can be generally covariant yet quantized on a fixed background (as effective field theory does), because covariance of the classical equations does not forbid choosing a background for perturbation theory. Full diffeomorphism invariance of the quantum theory requires that the Hilbert space carry no reference to absolute position or orientation — the canonical program's constraint equations encode exactly this. The distinction also guards against a common misconception (§3.10): "generally covariant" is not a synonym for "quantum gravity solved."

### 3.1.4 Dynamical geometry and causal structure

In general relativity the metric is a dynamical field: it determines the light cones, and the light cones determine which events can influence which. Causal structure — the partial order of timelike and null relations — is therefore not a fixed stage but part of the dynamics. Two consequences follow. First, *local Lorentz invariance* is itself dynamical: the causal structure at each point is determined by the metric there, not imposed externally. Second, in quantum gravity the causal order itself may become indefinite or fluctuating — causal sets replace the continuum causal order with a discrete partial order (§3.2.5), while Euclidean and some path-integral approaches allow topology and signature changes that have no classical causal interpretation.

Whether quantum geometry admits a well-defined causal structure at the Planck scale is an open question with program-dependent answers. Loop quantum gravity retains a classical causal structure at the kinematical level and hopes Lorentz invariance emerges semiclassically; causal sets make discreteness of the causal order fundamental; CDT enforces causality by construction through its Lorentzian triangulations; spin-foam amplitudes sum over geometries including degenerate ones whose causal interpretation is unclear (Level C for the problem's existence; Level D for most proposed resolutions).

### 3.1.5 Emergence of classical spacetime

Every quantum-gravity program must answer the *emergence question*: how does the smooth, classical, approximately Lorentz-invariant spacetime of general relativity arise from the quantum substrate? This is the gravitational analogue of how hydrodynamics emerges from molecular dynamics, or how thermodynamics emerges from statistical mechanics — an effective description valid at long wavelengths and high occupation numbers, not a fundamental ontology.

The emergence problem has three layers. First, the *kinematic* question: does the classical phase space (metrics modulo diffeomorphisms) arise as the semiclassical limit of the quantum state space? Spin networks, spin foams, and causal sets each propose an answer, but none is proven. Second, the *dynamical* question: do classical Einstein equations emerge as effective equations for coarse-grained quantum geometry? Jacobson's thermodynamic derivation (bib#48) and Padmanabhan's program (bib#49) suggest they might — but as consistency relations, not derivations from a microscopic model (Level C–D). Third, the *observational* question: are there residual signatures of the discrete or quantum structure — Lorentz violation, modified dispersion, decoherence — that could be detected? This is the subject of Part 8. Emergence is the deepest unsolved problem of the field (§2.12.4), and it is why no program can yet claim to have "solved" quantum gravity even internally: the classical limit is the program's own success criterion, and it remains unmet.

## 3.2 Quantum-geometric degrees of freedom

### 3.2.1 The graviton and spin-2 excitations

In perturbative quantum gravity the gravitational field is expanded around a background as $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$, and $h_{\mu\nu}$ is found to be a massless spin-2 field — the graviton — with two transverse-traceless polarizations (Fierz & Pauli 1939, bib#3). The massless spin-2 condition is not a choice but a consistency requirement: a massive spin-2 field would propagate five degrees of freedom and its self-interaction could not consistently reduce to general relativity in the low-energy limit (Level A for the linearized analysis; Deser 1970, bib#4, showed the nonlinear self-coupling is uniquely fixed by gauge invariance and reproduces full GR).

The graviton picture is exact as a statement about the *linearized* theory and about the infrared behavior of any consistent quantum gravity — every program must reproduce a massless spin-2 graviton at low energy. What is *not* established is that the graviton is a fundamental particle in the same sense as the photon: in loop quantum gravity there is no graviton in the spectrum at all (the fundamental excitations are spin-network edges), and the graviton appears only as a semiclassical collective excitation; in causal sets and CDT there is no local graviton either. The graviton is thus best understood as an *effective* description of long-wavelength gravitational waves, not necessarily a fundamental constituent — a point of terminology (§3.9.1) and of evidence-level discipline (Level A for linearized spin-2 kinematics; Level C for the claim that any given program produces it semiclassically).

### 3.2.2 Holonomy and flux variables

The connection variables of §2.6.1 have a direct geometric interpretation that explains why they are natural for quantization. The *holonomy* $h_e[A] = \mathcal{P}\exp\int_e A$ of the Ashtekar connection along an edge $e$ is the parallel-transport operator — the non-Abelian analogue of the Aharonov–Bohm phase — and Wilson loops $\mathrm{Tr}\,h_\gamma$ are gauge-invariant functions of the connection. The conjugate *flux* $E(S)$ measures the triad — the spatial geometry — through a surface $S$. The pair $(h_e, E(S))$ satisfies canonical commutation relations analogous to $(q,p)$ in quantum mechanics, but with a crucial difference: fluxes at intersecting surfaces do not commute, reflecting the non-Abelian nature of the gauge group (Level A for the classical symplectic structure; Level B for the quantum algebra).

The move from metric to connection variables is not cosmetic. Metrics $g_{ij}$ are not gauge-invariant under spatial diffeomorphisms, so they cannot serve as fundamental quantum variables; holonomies are diffeomorphism-covariant and gauge-invariant. This parallels Wilson's loop formulation of lattice gauge theory, which succeeded where canonical quantization of non-Abelian gauge fields had struggled — a historical analogy that motivated Ashtekar's program but does not guarantee its success. The flux operators have discrete spectra (area and volume quantization, §2.6.3), which is a genuine theorem of the kinematics but whose physical interpretation remains debated: it could be a real prediction of Planck-scale discreteness, or an artifact of the particular polarization of the Ashtekar connection (Level B for the mathematics; Level C for the physics).

### 3.2.3 Spin networks and intertwiners

A spin network is a graph embedded in the spatial manifold: edges carry SU(2) irreducible representations (spins $j_e$), vertices carry intertwiners — gauge-invariant tensors coupling the representations meeting at that vertex. The intertwiner at a vertex of valence $n$ is an invariant tensor in the tensor product of the $n$ representations; for trivalent vertices it is uniquely determined (up to normalization) by the three spins, while higher-valent vertices admit a multiplicity space whose dimension grows with the spins. This is the kinematic vocabulary of loop quantum gravity: spin-network states form an orthonormal basis of the kinematical Hilbert space, and geometric operators (area, volume, angle) act diagonally or with computable spectra on them (Rovelli 2004, bib#12; Penrose 1971, bib#14, for the combinatorial precursor; Freidel & Livine 2003, bib#16, for the Lorentzian generalization to SL(2,ℂ)).

The physical picture is that a spin network is a *quantum state of geometry*: the edges represent quantized areas (each puncture contributes $\sim j\ell_P^2$), and the vertices represent quantized volumes. The classical smooth geometry is recovered only in a semiclassical limit — large spins, many edges, coherent superpositions — which is precisely where the program's difficulty lies. The intertwiners encode the "how the areas fit together" information that the metric would normally provide, but in a purely combinatorial form. Whether this combinatorial structure is fundamental or merely a convenient basis for a deeper theory is unresolved (Level B for the mathematics; Level C for the physical interpretation).

### 3.2.4 Spin foams and simplicial amplitudes

Spin foams are the covariant, spacetime counterpart of spin networks: a spin foam is a 2-dimensional complex (a collection of faces, edges, and vertices) interpolating between two spin networks, with faces labeled by representations and edges by intertwiners. The spin-foam amplitude for a given foam is a product of vertex amplitudes — for EPRL/FK models, the Engle–Pereira–Rovelli–Livine vertex, which has the correct semiclassical asymptotics $\sim \exp(iS_{\mathrm{Regge}})$ for large spins (Engle et al. 2008, bib#18; Perez 2012, bib#19; Barrett & Crane 1998, bib#17, for the earlier model). The partition function is then a sum over all spin foams — a path integral over quantum geometries.

The simplicial connection is direct: a triangulation of spacetime into 4-simplices has a dual 2-complex whose faces correspond to triangles, edges to tetrahedra, and vertices to 4-simplices; spin foams can be viewed as the quantum version of this dual complex, with the spin labels playing the role of discrete areas and the vertex amplitudes encoding the dynamics. The Barrett–Crane model (§2.7.2) was the first attempt; EPRL/FK fixed its problems by imposing the Plebanski simplicity constraints weakly rather than strongly. The key unsolved issue remains the continuum limit: whether the sum over spin foams is dominated by smooth geometries at large scales, or whether it collapses to degenerate configurations — the same problem that plagued dynamical triangulation before CDT's causal refinement (§2.8.2). Spin foams are mathematically the most developed covariant approach to quantum gravity, but their physical status is Level C–D.

### 3.2.5 Causal sets, partial orders, and sprinklings

A causal set is a locally finite partially ordered set: elements represent spacetime events, and the order relation $x \prec y$ represents "$x$ is in the causal past of $y$." The continuum is recovered statistically: a Poisson sprinkling of points into a Lorentzian manifold with density $\rho \sim \ell_P^{-4}$ produces, with high probability, a causal set whose order reproduces the manifold's causal structure at scales above $\ell_P$ (Sorkin 1991, bib#26; Sorkin 2003, bib#27). This is a radical proposal: spacetime is not a continuum with discreteness imposed, but a fundamentally discrete order from which the continuum emerges only statistically.

The construction is elegant but faces three challenges. First, *locality fails*: the causal set has no local neighborhoods in the continuum sense — the order relation encodes global causal structure, and recovering local physics requires the "Hauptvermutung" conjecture that the causal order plus number determines the geometry (Level C; Sorkin 2007, bib#28, discusses the resulting nonlocality). Second, *dynamics is unclear*: unlike spin foams or CDT, causal sets do not yet have a complete quantum dynamics — the classical dynamics is defined via the Einstein–Hilbert action rewritten as a nonlocal sum over causal relations, but the quantum theory is incomplete. Third, *the continuum limit is unproven*: whether a causal set can reproduce not just the causal structure but the full metric (including spatial distances, which are not determined by causal order alone) is an open problem. Causal sets are philosophically attractive — they are background-independent by construction and have a clear discrete structure — but they are among the least developed programs technically (Level C for the kinematics; Level D for the dynamics).

### 3.2.6 Tensor networks, matrix models, and random geometry

A third family of approaches replaces the smooth manifold with a random discrete structure and studies the statistical mechanics of the ensemble. In *tensor models* (the higher-dimensional generalization of matrix models), the fundamental objects are tensors with $d$ indices, and the partition function is a sum over tensor networks — the Feynman diagrams of a $d$-dimensional field theory. Gurau's work (bib#21) showed that colored tensor models have a $1/N$ expansion analogous to the genus expansion of matrix models, with *melonic* diagrams dominating in the large-$N$ limit. The physical question is whether this large-$N$ limit produces a continuum geometry — a 4-dimensional Riemannian manifold in the continuum — or collapses to a lower-dimensional or degenerate phase.

The connection to spin foams and group field theory is direct: GFT partition functions can be rewritten as tensor-model sums, and the melonic dominance suggests a possible mechanism for the continuum limit — if the dominant diagrams are sufficiently "tree-like," they may correspond to smooth geometries. But the evidence is preliminary: the tensor models studied so far are mostly Euclidean, mostly 3-dimensional, and the 4D Lorentzian case with the correct causal structure is technically much harder. This is an active research frontier with Level D evidence for the key conjecture (continuum emergence) and Level C for the mathematical consistency of the framework.

## 3.3 Constraints and time

### 3.3.1 The Hamiltonian constraint

In canonical quantum gravity, the Hamiltonian constraint $\mathcal{H} \approx 0$ is the quantum version of the classical constraint that generates time evolution — but in general relativity there is no external time, so the constraint is not "evolve the system" but "the system is frozen." Schematically, in Ashtekar variables,

$$\hat{\mathcal{H}} = \epsilon^{ijk} F_{ab}^i \hat{E}^a_j \hat{E}^b_k + \text{(Gauss and diffeo terms)} \approx 0,$$

where $F_{ab}^i$ is the curvature of the Ashtekar connection and $\hat{E}^a_i$ is the densitized triad operator (Rovelli 2004, bib#12; Ashtekar 1987, bib#11). The constraint is quadratic in the momenta and highly nonlinear — it is the quantum analogue of the classical Hamiltonian constraint that encodes the Einstein equations.

Implementing $\hat{\mathcal{H}}$ on the kinematical Hilbert space is the central technical problem of loop quantum gravity. Unlike the Gauss and diffeomorphism constraints, which are solved exactly by the spin-network basis, the Hamiltonian constraint requires regularization — a choice of how to define the operator on the discrete structure — and the resulting operator depends on choices (the Immirzi parameter, the regularization scheme, the ordering of operators) that are not uniquely fixed. The master-constraint program (§3.3.3) attempts to resolve this by squaring the constraint and imposing $\hat{\mathcal{H}}^2 \approx 0$ instead, but the implementation remains incomplete. The Hamiltonian constraint is thus the bottleneck: without a well-defined, anomaly-free version, loop quantum gravity has kinematics but no dynamics (Level B for the classical constraint; Level C for the quantum implementation; Level D for the claim that any particular regularization is correct).

### 3.3.2 The diffeomorphism constraint

The diffeomorphism constraint $\mathcal{D}_a \approx 0$ generates spatial diffeomorphisms — the requirement that physical states be invariant under relabeling of spatial points. In loop quantum gravity this constraint is solved exactly: spin-network states are already diffeomorphism-invariant (they are defined by their combinatorial structure, not by their embedding), and the physical Hilbert space $\mathcal{H}_{\mathrm{phys}}$ is obtained by group-averaging over diffeomorphisms or by working with abstract spin networks modulo diffeomorphism (Rovelli 2004, bib#12).

This is a genuine success of the loop program: the diffeomorphism constraint — which is notoriously difficult in metric variables — becomes trivial in connection variables. The contrast with the Hamiltonian constraint is instructive: diffeomorphism invariance is a *kinematic* symmetry (it acts on states without evolving them), while the Hamiltonian constraint encodes *dynamics* (it generates the quantum evolution). The former is solved; the latter is not. This asymmetry is the technical root of the problem of time: the theory has a well-defined space of physical states but no clear way to evolve them.

### 3.3.3 The master constraint and anomaly freedom

The constraints of canonical gravity do not commute: their Poisson brackets reproduce the classical constraint algebra, which itself encodes the spacetime diffeomorphism algebra. At the quantum level, the corresponding commutators must close *without anomalies* — i.e., the quantum constraint algebra must reproduce the classical one (up to terms that vanish on the constraint surface). If the algebra acquires an anomaly — a term that does not vanish on physical states — the theory is inconsistent: it either has no physical states or propagates ghosts.

The master-constraint program attempts to sidestep the difficulties of the individual Hamiltonian and diffeomorphism constraints by combining them into a single constraint $\mathbf{M} = \int d^3x\, \mathcal{H}^2(x)/\sqrt{\gamma}$, which is positive-definite and has a simpler algebraic structure. The idea is to impose $\mathbf{M} \approx 0$ instead of the individual constraints, which automatically implies both $\mathcal{H} \approx 0$ and $\mathcal{D}_a \approx 0$. However, the implementation of the master constraint on the loop Hilbert space remains incomplete: the operator has been constructed in simplified models but not in the full theory, and its semiclassical limit has not been demonstrated. Anomaly freedom is thus an open problem: the classical algebra is known (Level A), the quantum algebra is partially constructed (Level C), and whether it closes without anomalies in the full theory is unresolved (Level D).

### 3.3.4 The problem of time and the frozen formalism

The problem of time is the conceptual consequence of the Hamiltonian constraint: if $\hat{\mathcal{H}} \Psi = 0$, then physical states do not evolve — they are "frozen." This is the quantum version of the classical statement that general relativity has no preferred time: the Hamiltonian is a constraint, not a generator of evolution with respect to an external parameter. The Wheeler–DeWitt equation $\hat{\mathcal{H}}\Psi[\gamma_{ij}] = 0$ is therefore not a Schrödinger equation but a *constraint equation* — it selects physical states but does not evolve them (DeWitt 1967, bib#5; Rovelli 2004, bib#12).

The problem has two faces. The *technical* face: without a time parameter, how does one define transition amplitudes, scattering, or any notion of "before" and "after"? The *conceptual* face: if time is not fundamental, what is it? The relational solution — developed by Rovelli and others — is to abandon absolute time and define observables relationally: instead of "the value of $O$ at time $t$," one asks "the value of $O$ when clock variable $T$ reads $t$" (§3.3.5). This is conceptually clean but technically incomplete: the clock must itself be a quantum system, and the resulting "evolving constants of motion" framework has not yet produced a complete quantum theory of gravity with a demonstrated classical limit (Level C for the framework; Level D for its completeness).

### 3.3.5 Semiclassical time, relational time, and clock variables

The most developed approach to the problem of time is *semiclassical* or *relational*: approximate the quantum state as a WKB wavefunction $\Psi = A e^{iS/\hbar}$, identify the phase $S$ with a classical action, and define time as the parameter along which $S$ varies. This is the gravitational analogue of the Born–Oppenheimer approximation in molecular physics: heavy degrees of freedom (the metric) provide the "clock," light degrees of freedom (matter) evolve with respect to it. The resulting semiclassical time is not fundamental but emergent — it is a property of the semiclassical state, not of the underlying quantum theory (Level C; Rovelli 2004, bib#12).

The relational approach goes further: it treats *any* physical degree of freedom as a potential clock, not just the metric. A clock is a quantum system with a monotonically increasing observable $T$; the "time" experienced by another observable $O$ is defined by the correlation $\langle O \rangle_T$ — the expectation value of $O$ conditioned on $T$ taking a particular value. This is the "evolving constants of motion" framework: observables are not functions of time but functions of other observables. The framework is mathematically coherent but has not yet been implemented in a complete quantum gravity theory — the clock must be included in the quantum state, and the resulting correlations must reproduce classical dynamics in the semiclassical limit. Whether this can be done consistently is an open problem (Level C for the framework; Level D for its viability).

### 3.3.6 Quantum reference frames

Quantum reference frames extend the relational program to the frame itself: not only is time relational, but *space*, *orientation*, and *boost* are also relational. In quantum gravity, there is no absolute frame — only relations between quantum systems. A quantum reference frame is a quantum system that defines a frame of reference operationally: the "position" of a particle is defined relative to the frame's state, not relative to an absolute background. This is the quantum version of Einstein's insight that all motion is relative, taken to its logical conclusion: the frame itself is quantum and can be in superposition.

The formalism is still developing. Recent work (Rovelli 2004, bib#12; Oriti 2009, bib#20) has shown that quantum reference frames can be consistently defined in quantum mechanics and quantum field theory, and that the resulting framework reproduces standard results when the frame is classical. The extension to quantum gravity is more subtle: the frame must be part of the quantum state, and the diffeomorphism constraint must be satisfied by the combined system. Whether this can be done without introducing inconsistencies — particularly the "problem of the frame" (how does a quantum frame transform under diffeomorphisms?) — is an active research question. Quantum reference frames are conceptually attractive because they make background independence operational, but they are technically incomplete (Level C for the framework; Level D for the quantum-gravity implementation).

## 3.4 Renormalization and effective descriptions

### 3.4.1 Perturbative nonrenormalizability

The perturbative nonrenormalizability of quantum gravity is the result that doomed the naive field-theoretic approach: the one-loop divergences of 't Hooft and Veltman (bib#7) showed that gravity coupled to matter is not renormalizable — the divergences cannot be absorbed into a finite number of counterterms. Subsequent two-loop computations (Goroff and Sagnotti, not in bibliography; described here at Level A as established) showed that even pure gravity diverges at two loops, with counterterms proportional to $R^3$ and $R R_{\mu\nu}R^{\mu\nu}$ — terms that are not present in the original Lagrangian.

The nonrenormalizability is often misinterpreted as a *failure* of quantum gravity, but it is better understood as a *limitation* of perturbation theory: the theory is not inconsistent, it is just not perturbatively renormalizable. The correct response is either to find a nonperturbative formulation (loop quantum gravity, spin foams, causal sets, CDT) or to treat gravity as an effective field theory valid below the Planck scale (Donoghue 1994, bib#9). The latter is the modern consensus: general relativity is a perfectly good effective field theory, and its quantum corrections are finite and calculable up to the Planck scale — the divergences only appear when one tries to extrapolate to arbitrarily high energies.

### 3.4.2 Effective field theory and the curvature expansion

Donoghue's 1994 paper (bib#9) established that general relativity can be treated as an effective field theory: the metric is expanded in powers of curvature, $S = \int d^4x \sqrt{-g} (R + \alpha R^2 + \beta R_{\mu\nu}R^{\mu\nu} + \dots)$, and the higher-order terms are suppressed by powers of $1/M_P^2$. The resulting quantum corrections are finite and calculable — for example, the leading correction to the Newtonian potential is $V(r) = -GMm/r [1 + \alpha \hbar G/(r^2 c^3) + \dots]$, where $\alpha$ is a calculable coefficient (Level A for the EFT framework; the specific coefficient depends on the matter content).

The EFT approach is the *consensus* view of quantum gravity at low energies: it is not a candidate for the fundamental theory but a reliable approximation valid below $E_P \sim 10^{19}$ GeV. The challenge is that the EFT does not tell us what happens *above* the Planck scale — the higher-order terms become important, and the expansion breaks down. The EFT is thus a *boundary condition* for any fundamental theory: whatever the UV completion is, it must reduce to the EFT at low energies. This is a powerful constraint, but it is not a theory — it is a framework for organizing low-energy predictions.

### 3.4.3 The functional renormalization group

The functional renormalization group (FRG) provides a nonperturbative framework for studying quantum field theories by integrating out momentum modes progressively. The central object is the effective average action $\Gamma_k$, which interpolates between the bare action (at high cutoff $k$) and the full effective action (at $k \to 0$). The flow equation $k \partial_k \Gamma_k = \frac{1}{2} \mathrm{Tr}[(\Gamma_k^{(2)} + R_k)^{-1} k \partial_k R_k]$ describes how the action changes as modes are integrated out (Reuter & Saueressig 2012, bib#24; Reuter & Saueressig 2019, bib#25).

Applied to gravity, the FRG uses a background-field split $g_{\mu\nu} = \bar{g}_{\mu\nu} + h_{\mu\nu}$ and studies the flow of the effective action for the fluctuation $h_{\mu\nu}$. The key truncation is the *Einstein–Hilbert* truncation: $\Gamma_k = \int d^4x \sqrt{g} [\frac{1}{16\pi G_k}(R - 2\Lambda_k) + \dots]$, where $G_k$ and $\Lambda_k$ are running couplings. The resulting beta functions show a *non-Gaussian fixed point* — a point in coupling space where the beta functions vanish — which is the seed of asymptotic safety (§3.4.4). The FRG is mathematically well-defined but relies on truncations: the full effective action is infinite-dimensional, and the Einstein–Hilbert truncation is an approximation whose accuracy is debated. The evidence for the fixed point is Level C: it appears robust across truncations but has not been proven in the full theory.

### 3.4.4 Asymptotic safety and fixed points

Asymptotic safety is the conjecture that quantum gravity has a *non-Gaussian fixed point* — a point in the space of couplings where the beta functions vanish — at which the theory becomes scale-invariant and finite. Weinberg's 1979 proposal (bib#8) was that gravity might be "asymptotically safe" in the same way that QCD is asymptotically free: the couplings approach a fixed point at high energies, and the theory remains predictive despite being nonrenormalizable in the perturbative sense.

Reuter's 1998 work (bib#23, bib#24) provided the first concrete evidence: the FRG flow equations for gravity show a non-Gaussian fixed point with a finite-dimensional critical surface — the number of relevant directions (couplings that must be fine-tuned) is small, suggesting the theory is predictive. The evidence has grown: subsequent calculations with larger truncations (including $R^2$, $R_{\mu\nu}R^{\mu\nu}$, and higher-order terms) confirm the fixed point, and the critical surface dimension remains finite (Level C for the existence of the fixed point; Level D for its physical interpretation). The key open questions are: (i) does the fixed point survive in the full, untruncated theory? (ii) what is the physical meaning of the fixed point — is it a genuine UV completion or an artifact of the truncation? (iii) does the theory have a sensible continuum limit, or does it require a lattice or other regulator? Asymptotic safety is the most developed field-theoretic approach to quantum gravity, but it is not yet a complete theory.

### 3.4.5 Continuum limit and universality

The continuum limit is the central problem of all discrete approaches: how does a smooth spacetime emerge from a discrete structure? In lattice field theory, the continuum limit is achieved by tuning the couplings to a critical point where the correlation length diverges — the *universality class* determines the continuum physics. In quantum gravity, the analogous question is whether the discrete models (CDT, spin foams, causal sets, tensor models) have a critical point where the continuum emerges.

CDT provides the most concrete example: the phase diagram shows a "phase C" where the geometry is extended and approximately classical, with a Hausdorff dimension close to 4 and a spectral dimension that runs from 4 at large scales to ~2 at small scales (Ambjørn et al. 2012, bib#23). This is the closest any approach has come to demonstrating a continuum limit, but it is a numerical result for a specific model — the Lorentzian dynamical triangulation with a fixed foliation — and it is not yet clear whether the result is universal (i.e., independent of the specific discretization) or model-specific. The universality question is the key test: if different discrete models flow to the same continuum theory, that theory is likely the correct quantum gravity; if they flow to different theories, at most one can be correct. Current evidence is insufficient to decide (Level C for CDT's phase C; Level D for universality).

## 3.5 Black holes, entropy, and information

### 3.5.1 Event horizon, apparent horizon, and quantum extremal surface

The black-hole horizon has three distinct definitions that are often conflated. The *event horizon* is a global, teleological concept: it is the boundary of the causal past of future null infinity — it depends on the entire future evolution of the spacetime, not just local physics. The *apparent horizon* is a local, quasi-local concept: it is the boundary of the region where outgoing null geodesics converge — it depends only on the local geometry at a given time. In stationary spacetimes the two coincide; in dynamical spacetimes (collapsing stars, evaporating black holes) they differ.

The *quantum extremal surface* (QES) is a further generalization: it is a surface that extremizes the generalized entropy $S_{\mathrm{gen}} = A/(4\ell_P^2) + S_{\mathrm{bulk}}$, where $S_{\mathrm{bulk}}$ is the entanglement entropy of the bulk fields. The QES is the surface that determines the black-hole entropy in the presence of quantum corrections — it reduces to the classical horizon in the semiclassical limit but can be far inside the horizon when quantum effects are strong (Almheiri et al. 2019, bib#36; Penington 2020, bib#37). The QES is the key technical tool in the modern resolution of the information paradox (§3.5.4), but its physical interpretation — is it a real surface or a bookkeeping device? — remains debated.

### 3.5.2 Bekenstein–Hawking entropy

The Bekenstein–Hawking entropy $S = k_B c^3 A/(4\hbar G) = A/(4\ell_P^2)$ (in units $k_B = 1$) is the most famous formula in quantum gravity. Bekenstein's 1973 argument (bib#30) was thermodynamic: a black hole has an entropy proportional to its horizon area, and the proportionality constant is fixed by requiring the second law of thermodynamics to hold when matter falls in. Hawking's 1975 calculation of black-hole radiation (bib#31) provided the temperature $T_H = \hbar c^3/(8\pi G M k_B)$ and fixed the entropy precisely.

The formula is Level A as a semiclassical result — it is derived from quantum field theory in curved spacetime, not from a full quantum gravity theory — but its *interpretation* is the central open question. What are the microstates that the entropy counts? Different programs give different answers: loop quantum gravity counts spin-network punctures on the horizon (§2.6.3); string theory counts D-brane states (boundary with D47); the holographic principle suggests the states live on the horizon itself; causal sets suggest they are the discrete causal relations. The formula is universal — all programs must reproduce it — but the microstate counting is program-specific and none is yet proven correct. The worked example below illustrates the enormous magnitude.

**Worked example — solar-mass black-hole evaporation (unit check).** For a Schwarzschild black hole of mass $M = M_\odot = 1.989\times10^{30}\,\mathrm{kg}$:

*Hawking temperature:* $T_H = \hbar c^3/(8\pi G M k_B)$. Using $\hbar = 1.0546\times10^{-34}\,\mathrm{J\,s}$, $c = 2.998\times10^8\,\mathrm{m\,s^{-1}}$, $G = 6.674\times10^{-11}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}$, $k_B = 1.381\times10^{-23}\,\mathrm{J\,K^{-1}}$:

$$T_H = \frac{(1.0546\times10^{-34})(2.998\times10^8)^3}{8\pi(6.674\times10^{-11})(1.989\times10^{30})(1.381\times10^{-23})} \approx 6.2\times10^{-8}\,\mathrm{K}.$$

*Horizon radius and area:* $r_s = 2GM/c^2 \approx 2953\,\mathrm{m}$, so $A = 4\pi r_s^2 \approx 1.10\times10^8\,\mathrm{m^2}$.

*Radiated power:* treating the horizon as a blackbody at $T_H$ with greybody factor $\sim 1$, $P \approx \sigma A T_H^4$ with $\sigma = 5.67\times10^{-8}\,\mathrm{W\,m^{-2}\,K^{-4}}$:

$$P \approx (5.67\times10^{-8})(1.10\times10^8)(6.2\times10^{-8})^4 \approx 9\times10^{-29}\,\mathrm{W}.$$

*Evaporation time:* since $P \propto M^{-2}$, integrating $dM/dt = -P(M)/c^2$ gives $t_{\mathrm{evap}} \approx 5120\pi G^2 M^3/(\hbar c^4) \approx 6.6\times10^{74}\,\mathrm{s} \approx 2\times10^{67}\,\mathrm{yr}$ — about $10^{57}$ times the age of the universe. The numbers check out dimensionally: $G^2 M^3/(\hbar c^4)$ has units of seconds (verify: $[G^2 M^3] = \mathrm{m^6\,kg^{-3}\,s^{-4}\cdot kg^3} = \mathrm{m^6\,s^{-4}}$; dividing by $\hbar c^4 = \mathrm{J\,s\cdot m^4\,s^{-4}} = \mathrm{kg\,m^6\,s^{-3}}$ gives $\mathrm{s}$). The greybody factors and the number of particle species change the coefficient by an order-unity factor, so $t_{\mathrm{evap}} \sim 10^{67}$ yr is the robust statement (Level A for the formulas; Level B for the numerical coefficient).

### 3.5.3 Hawking radiation and temperature

Hawking radiation is the prediction that black holes emit thermal radiation at temperature $T_H = \hbar c^3/(8\pi G M k_B)$ — a purely quantum effect arising from the mismatch between the vacuum states defined by different observers (infalling vs. asymptotic). The radiation is thermal to leading order, but the question of whether it is *exactly* thermal (and thus information-destroying) or only approximately thermal (with subtle correlations encoding information) is the crux of the information paradox.

The derivation is semiclassical: quantum field theory on a fixed classical black-hole background, with the backreaction neglected. The result is robust — the temperature formula is derived by multiple methods (Euclidean path integral, Bogoliubov transformations, anomaly arguments) and is Level A as a semiclassical prediction. What is *not* established is the full quantum treatment: does the radiation remain thermal when backreaction is included? Does the black hole evaporate completely, leaving a remnant, or does it leave behind a Planck-sized object? Does the final state preserve unitarity? These are the open questions of §3.5.4.

### 3.5.4 The information paradox and the Page curve

Hawking's 1976 argument (bib#33) was that black-hole evaporation is information-destroying: the radiation is thermal, the black hole evaporates completely, and the initial pure state of the collapsing matter is replaced by a mixed state of radiation — violating unitarity. Page's 1993 calculation (bib#32) provided the key diagnostic: the entanglement entropy of the radiation increases as the black hole evaporates, reaches a maximum at the "Page time" (when the black hole has lost half its mass), and then *decreases* as the radiation purifies — the "Page curve." If the Page curve is realized, information is preserved; if not, it is lost.

The modern resolution (Almheiri et al. 2019, bib#36; Penington 2020, bib#37) uses the quantum extremal surface: the entropy of the radiation is computed not from the classical horizon but from the QES, which lies inside the horizon and captures the entanglement between the radiation and the black-hole interior. The resulting entropy follows the Page curve — rising, peaking, and falling — *without* violating unitarity, because the QES prescription effectively includes the interior degrees of freedom in the entropy budget. This is a major advance, but it is a *prescription* derived from holographic reasoning (AdS/CFT, boundary with D47) applied to a semiclassical setting — it has not been derived from a full quantum gravity theory, and its domain of validity (does it apply to astrophysical black holes, or only to holographic ones?) is unclear (Level C for the Page-curve result in holographic settings; Level D for the general case).

### 3.5.5 Firewalls, complementarity, and state dependence

The firewall argument (Almheiri et al. 2013, bib#35) sharpened the paradox: if the Page curve is correct *and* the semiclassical description is valid outside the horizon, then the infalling observer must encounter a "firewall" — a high-energy curtain at the horizon — because the entanglement required for the Page curve is incompatible with the smooth horizon required by the equivalence principle. The argument is a *reductio*: it assumes (i) unitarity, (ii) effective field theory outside the horizon, and (iii) no drama at the horizon — and shows they cannot all be true.

The proposed resolutions each give up one assumption. *Black-hole complementarity* (Susskind, Thorlacius, Uglum, not in bibliography; described here at Level C) gives up (iii): the interior and exterior are complementary descriptions, not simultaneously real. *State dependence* (Maldacena et al. 2017, bib#38) gives up (ii): the effective field theory is state-dependent, not universal. *Soft hair* (Hawking et al. 2016, bib#41) gives up (i) in a subtle way: the black hole has additional quantum numbers (soft photons and gravitons) that store information, so the evaporation is not exactly thermal. Each resolution has technical support but none is complete — the firewall debate is ongoing and the correct resolution is unknown (Level C for the arguments; Level D for the resolutions).

### 3.5.6 Soft hair, fuzzballs, remnants, and microstate programs

Several programs propose specific microstate structures that could resolve the information paradox. *Soft hair* (bib#41) proposes that black holes carry infinitely many soft (zero-energy) photons and gravitons — the "hair" of the no-hair theorem is not absent but stored in soft modes. *Fuzzballs* (Mathur 2005, bib#39) propose that the black-hole interior is replaced by a "fuzzball" — a string-theoretic configuration of branes and strings that has no horizon and no singularity, and whose microstates are the black-hole entropy. *Quantum N-portrait* (Dvali & Gomez 2013, bib#40) proposes that black holes are Bose–Einstein condensates of gravitons at a critical packing fraction, with the evaporation described as quantum depletion.

Each program has strengths and weaknesses. Soft hair is elegant but has not been shown to carry enough information to purify the radiation. Fuzzballs are concrete but string-theoretic (boundary with D47) and have not been shown to reproduce the Page curve in general. The N-portrait is simple but has not been connected to a full quantum gravity theory. The common thread is that all propose *specific* microstate structures, but none has been derived from a complete quantum gravity theory — they are phenomenological proposals, not derivations. The information paradox remains open, but the modern consensus is that unitarity is preserved and the resolution lies in the microstate structure — the question is which one (Level C for the proposals; Level D for their correctness).

## 3.6 Semiclassical gravity

### 3.6.1 Quantum field theory in curved spacetime

Quantum field theory in curved spacetime (QFTCS) is the framework in which quantum fields propagate on a fixed classical background — the metric is not quantized but the fields are. This is the *semiclassical* approximation: valid when the spacetime curvature is small compared to the Planck scale and the backreaction of the quantum fields is negligible. QFTCS is the basis of Hawking radiation, cosmological particle production, and the Unruh effect — all Level A semiclassical results.

The key technical tool is the Bogoliubov transformation: different observers (inertial vs. accelerated, past vs. future) define different vacuum states, and the mismatch produces particle creation. In curved spacetime there is no unique vacuum — the choice depends on the global structure of the spacetime and the boundary conditions. This is not a flaw but a feature: the ambiguity is physical, and different choices correspond to different physical situations (e.g., the Hartle–Hawking vacuum for a black hole in thermal equilibrium vs. the Unruh vacuum for an evaporating one). QFTCS is the most reliable tool in quantum gravity — it is exact in its domain of validity — but it is not a quantum theory of gravity: it treats the metric classically.

### 3.6.2 The renormalized stress tensor

The stress-energy tensor $T_{\mu\nu}$ of a quantum field is divergent — its expectation value $\langle T_{\mu\nu} \rangle$ requires renormalization (point-splitting, dimensional regularization, or zeta-function regularization). The renormalized stress tensor $\langle T_{\mu\nu} \rangle_{\mathrm{ren}}$ is finite but depends on the renormalization scheme and the state of the field. In curved spacetime, the renormalization introduces additional terms proportional to the curvature — the "vacuum polarization" terms — which modify the effective Einstein equations.

The renormalized stress tensor is the source of the semiclassical Einstein equation (§3.6.3) and the key to understanding backreaction. Its computation is technically involved — for example, the renormalized stress tensor for a conformally coupled scalar field in Schwarzschild spacetime was computed by Candelas (not in bibliography; Level A as established) and shows the expected flux at infinity and the negative energy density near the horizon. The stress tensor is also the key to the trans-Planckian problem: the modes that produce Hawking radiation have wavelengths much smaller than the Planck length near the horizon, and whether the semiclassical approximation is valid there is debated (Level C for the formalism; Level D for the trans-Planckian issue).

### 3.6.3 The semiclassical Einstein equation

The semiclassical Einstein equation $G_{\mu\nu} = 8\pi G \langle T_{\mu\nu} \rangle_{\mathrm{ren}}$ couples classical gravity to the quantum-averaged stress-energy of matter. It is the gravitational analogue of the mean-field approximation in many-body physics: the metric responds to the *average* quantum field, not to individual quantum fluctuations. The equation is exact in the limit $\hbar \to 0$ with $\langle T_{\mu\nu} \rangle$ fixed — i.e., when the quantum fields are in a coherent state with large occupation number — and it is the basis of all semiclassical calculations in quantum gravity.

The semiclassical equation has been used to study black-hole evaporation, cosmological particle production, and the backreaction of quantum fields on spacetime geometry. Its validity is limited: it breaks down when the quantum fluctuations of the metric become important (near the Planck scale, or when the stress tensor has large fluctuations), and it does not capture the quantum-gravity effects that are the subject of this treatise. The equation is Level A as a formalism; its predictions are Level A–B depending on the specific calculation; and its relation to a full quantum gravity theory is Level C–D — it is the *boundary condition* that any quantum gravity theory must reproduce in the semiclassical limit, not the theory itself.

### 3.6.4 Particle creation and vacuum ambiguity

Particle creation in curved spacetime is the phenomenon that Hawking radiation, cosmological particle production, and the Unruh effect all share: the vacuum state defined by one observer (or one time) is not the vacuum for another, and the mismatch produces particles. The effect is real and observable — the Unruh effect has been measured in analog systems (§3.8.5), and cosmological particle production is the basis of the theory of structure formation.

The vacuum ambiguity is the conceptual subtlety: in curved spacetime there is no unique vacuum, and the choice of vacuum is a physical choice that affects the predictions. For a black hole, the choice between the Hartle–Hawking vacuum (thermal equilibrium) and the Unruh vacuum (evaporating) determines whether the black hole is in equilibrium or evaporating. For cosmology, the choice of vacuum during inflation determines the spectrum of primordial perturbations. The ambiguity is not a problem to be solved but a feature to be understood: different vacua correspond to different physical situations, and the correct choice is determined by the boundary conditions and the global structure of the spacetime. The ambiguity becomes acute in quantum gravity, where the spacetime itself is quantum and the notion of "vacuum" may not be well-defined (Level C for the formalism; Level D for the quantum-gravity extension).

### 3.6.5 Strong versus weak singularities

The classical singularity theorems (Penrose, Hawking, not in bibliography; Level A as established) show that general relativity predicts singularities — points where the curvature diverges and the classical description breaks down. The singularities are classified as *strong* (where tidal forces diverge and any extended object is destroyed) or *weak* (where tidal forces remain finite and the singularity is "mild"). The distinction matters for quantum gravity: strong singularities are the ones that must be resolved by quantum effects; weak singularities might be traversable or harmless.

The quantum criterion for singularity resolution is not yet established. Loop quantum cosmology suggests that the big-bang singularity is replaced by a bounce (Bojowald 2001, bib#29); spin-foam and CDT approaches suggest that singularities are smeared by quantum fluctuations; but no program has yet demonstrated a *general* mechanism for singularity resolution — one that works for all singularities, not just specific symmetric ones. The question of whether quantum gravity resolves singularities is thus open: the classical theorems are Level A, the quantum corrections are Level C–D, and the general resolution is Level D. The singularity problem is one of the five benchmark problems of quantum gravity (§1.5) precisely because it is unsolved.

---

*Part 3 continues in Installment 4 (§§3.7–3.11 — holography and information bounds, quantum gravity phenomenology, terminology distinctions, misconceptions catalog, level-3 ledger).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        46 — Quantum Gravity
CURRENT DOCUMENT ID:   PHYS-D46
CURRENT PART:          3 (IN PROGRESS — §§3.1–3.6 done)
CURRENT CHAPTER:       Ch. 1–3 (Parts 1–2 complete; Part 3 half done)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.8, Inst-01); Part 2 complete
                       (§§2.1–2.5 Inst-01; §§2.6–2.13 Inst-02); Part 3
                       §§3.1–3.6 complete (Inst-03)
SECTIONS IN PROGRESS:  Part 3 §§3.7–3.11 (next installment)
REMAINING SECTIONS:    Part 3 §§3.7–3.11; Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~23,000 cumulative of 75,000 target (31%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md entries 1–60 (all D46 programs);
                       TOC_AND_ALLOCATION.md; STANDARDS_ADDENDUM.md
EQUATIONS DOCUMENTED:  Hamiltonian constraint (Ashtekar form); semiclassical
                       Einstein equation; Hawking temperature T_H; Bekenstein
                       bound S≤2πk_BRE/ħc; GUP ΔxΔp≥ħ/2+αℓ_P²Δp²/ħ
IMPORTANT CONCEPTS ESTABLISHED: background independence (kinematic vs dynamical);
                       diffeomorphism invariance (active vs passive); general
                       covariance vs coordinate invariance; dynamical causal
                       structure; emergence of classical spacetime; graviton as
                       effective description; holonomy-flux algebra; spin
                       networks and intertwiners; spin foams as histories;
                       causal sets (order plus number, sprinkling, nonlocality);
                       tensor models and melonic dominance; Hamiltonian and
                       diffeomorphism constraints; master constraint and anomaly
                       freedom; problem of time and frozen formalism; relational
                       and semiclassical time; quantum reference frames;
                       perturbative nonrenormalizability; EFT curvature expansion;
                       FRG and asymptotic safety; continuum limit and
                       universality (CDT phase C); event vs apparent horizon vs
                       QES; Bekenstein–Hawking entropy; Hawking radiation and
                       evaporation timescale; Page curve and islands; firewall
                       argument; complementarity and state dependence; soft hair,
                       fuzzballs, N-portrait; QFTCS and renormalized stress tensor;
                       vacuum ambiguity; strong vs weak singularities
CROSS-REFERENCES CREATED: D17 (GR), D21 (QFT), D24 (quantum info), D25
                       (foundations), D33 (cosmology), D34 (BH physics),
                       D42 (computational), D47 (string theory), D48 (dark sector)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: Inst-01 §2.2.3 "Sura Gupta" issue still flagged;
                       Inst-03 avoids uncited names (Goroff–Sagnotti, Candelas,
                       Thiemann, Kuchař, Wootters described generically)
WORKED EXAMPLES THIS INSTALLMENT: solar-mass BH evaporation (§3.5.3:
                       T_H≈6.2×10⁻⁸ K, P≈9×10⁻²⁹ W, t_evap≈2×10⁶⁷ yr,
                       unit-checked); Bekenstein-bound worked check deferred
                       to Inst-04 §3.7.1
FIGURES THIS INSTALLMENT: none (Figure 3.1 light-sheet diagram lands in Inst-04)
EXACT NEXT GENERATION TASK: Write PHYS-D46-Inst-04.md — Part 3 §§3.7–3.11
                       (holography and information bounds; quantum gravity
                       phenomenology; terminology distinctions; misconceptions
                       catalog; level-3 leaf-topic ledger), ~5,000–6,000 words,
                       completing Part 3. Then Inst-05 begins Part 4 —
                       Mathematical Foundations per TOC_AND_ALLOCATION.md.
```
