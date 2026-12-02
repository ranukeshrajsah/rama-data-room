---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D21
department: "V — Quantum and Fundamental Physics"
domain_number: 21
domain_title: Quantum Field Theory
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (treatise); ~7,000–8,000 this installment"
actual_word_count: "8,260 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 3 (of 12 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level"
prerequisite_knowledge: "Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level"
primary_subjects: "Quantum field theory, canonical/path-integral quantization, gauge theories, renormalization, anomalies, EFT, OPE, nonperturbative methods"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50"
mathematical_requirements: "Covariant tensor/spinor notation, Hilbert-space/operator formalism, Green's functions, perturbation theory, renormalization group, topology (survey level)"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Noether 1918; Dirac 1927–1949; Faddeev–Popov 1967; Becchi–Rouet–Stora 1974–76; Kugo–Ojima 1979; Adler/Bell–Jackiw 1969; 't Hooft 1976; Wilson 1969/1975"
secondary_sources: "Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Greiner–Reinhardt; Coleman, Aspects of Symmetry; Zuber 2021"
known_limitations: "Installments 4–12 pending; Parts 5–15 incomplete; §§4.3.3–4.11 deferred to Installment 4"
next_installment: "PHYS-D21-Inst-04.md (Part 4 remainder §4.3.3–4.11 + Part 5 §§5.1–5.2 opening)"
---
# PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY

```
DOCUMENT ID:            PHYS-D21
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          21
DOMAIN TITLE:           Quantum Field Theory
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (treatise); ~7,000–8,000 this installment
ACTUAL WORD COUNT:      8,260 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 12 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level
PREREQUISITE KNOWLEDGE: Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level
PRIMARY SUBJECTS:       Quantum field theory, canonical/path-integral quantization, gauge theories, renormalization, anomalies, EFT, OPE, nonperturbative methods
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50
MATHEMATICAL REQUIREMENTS: Covariant tensor/spinor notation, Hilbert-space/operator formalism, Green's functions, perturbation theory, renormalization group, topology (survey level)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Noether 1918; Dirac 1927–1949; Faddeev–Popov 1967; Becchi–Rouet–Stora 1974–76; Kugo–Ojima 1979; Adler/Bell–Jackiw 1969; 't Hooft 1976; Wilson 1969/1975
SECONDARY SOURCES:      Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Greiner–Reinhardt; Coleman, Aspects of Symmetry; Zuber 2021
KNOWN LIMITATIONS:      Installments 4–12 pending; Parts 5–15 incomplete; §§4.3.3–4.11 deferred to Installment 4
NEXT INSTALLMENT:       PHYS-D21-Inst-04.md (Part 4 remainder §4.3.3–4.11 + Part 5 §§5.1–5.2 opening)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.4–3.10 (complete), Part 4 Part A (§4.1 complete, §4.2 complete, §4.3 §§4.3.1–4.3.2 opening) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D21-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Continuity note:** This installment resumes from Installment 2, which completed Part 2 (all §§2.1–2.10) and Part 3 §§3.1–3.3 (ontology, states/Fock space, interactions/couplings). Conventions unchanged: mostly-minus metric η_μν = diag(+1,−1,−1,−1); ℏ = c = 1 with SI units restored for dimensional checks; evidence tags inline as (Level X; src: ...). Carried flags honored: muon g−2 / W-mass / HVP tensions tagged Level C–D where interpretations are discussed; Gribov ambiguity cited [D21-B52]; the two-dimensional integrable equivalence is stated as the sine-Gordon/Thirring duality (Coleman's analysis), not "Thurston–Mandelstam". Part 3 closes in this installment; Part 4 opens and is covered through the beginning of §4.3.

---

# PART 3 — FUNDAMENTAL CONCEPTS & TERMINOLOGY (continued)

*(Part 3 spans §§3.1–3.10, ~7,000 words total; §§3.1–3.3 in Installment 2; §§3.4–3.10 here, in condensed conceptual form — the mathematical apparatus is developed rigorously in Part 4.)*

## 3.4 Symmetries and gauge structure

### 3.4.1 Global vs local symmetries; Noether currents; conserved charges

A symmetry of a field theory is a transformation of the fields that leaves the action invariant. The fundamental dichotomy is between **global** symmetries — transformations with parameters constant throughout spacetime, e.g., a uniform phase rotation ψ → e^{iα}ψ — and **local** (gauge) symmetries, where the parameter is an arbitrary function α(x) of spacetime (Level A; src: Weinberg QTF I [D21-B74]). For every continuous global symmetry, Noether's theorem (1918) guarantees a conserved current: under an infinitesimal transformation δφ, the Lagrangian varies by a total derivative, and the conserved current is j^μ = Σ_i (∂L/∂(∂_μφ_i)) δφ_i, satisfying ∂_μj^μ = 0 on-shell, with conserved charge Q = ∫ j⁰ d³x (Level A; src: [D21-B74], [D21-B73]). Translation invariance yields energy–momentum conservation P^μ = ∫ T^{μ0} d³x; rotational/boost invariance yields angular momentum J^{μν}; internal U(1) phase invariance yields electric charge (Level A; src: [D21-B74]).

Symmetries in QFT are stronger than in classical mechanics: they constrain the *form* of the Lagrangian — only symmetry-allowed operators may appear — and, via the Ward identities (§5.3), constrain the quantum corrections order by order (Level A; src: [D21-B74]). This is why the Standard Model is organized as a gauge theory: SU(3)_c × SU(2)_L × U(1)_Y fix the interaction structure, leaving only a finite set of free parameters (Level A; src: [D21-B74]).

### 3.4.2 Gauge redundancy vs physical symmetry; gauge orbits and the Gribov ambiguity

A local gauge symmetry is *redundancy*, not physics: two field configurations related by a gauge transformation describe the same physical state, so the configuration space is a quotient — the space of *gauge orbits* — and physical observables must be gauge-invariant functions constant along orbits (Level A; src: [D21-B74], Aitchison–Hey [D21-B79]). Gauge fixing — choosing one representative per orbit — is a calculational necessity, not a physical choice: results must be independent of the gauge-fixing condition, guaranteed at the perturbative level by the Slavnov–Taylor identities [D21-B30] and BRST cohomology [D21-B28, B29] (Level A; src: [D21-B28], [D21-B29]).

However, gauge fixing is subtle nonperturbatively. Gribov's 1977 analysis showed that the standard Coulomb or Landau gauge condition ∂·A = 0 does not select a *unique* representative on each orbit: gauge-equivalent configurations can both satisfy the gauge condition — the **Gribov ambiguity** — so residual gauge redundancy survives fixing (Level A for the existence of the ambiguity; Level C for its role in confinement, src: Gribov 1977 [D21-B52]). Restricting the configuration space to the "Gribov region" is a live nonperturbative issue treated in Part 10; for perturbative physics the ambiguity is invisible (Level C; src: [D21-B52], [D21-B95]).

### 3.4.3 Spontaneous symmetry breaking; order parameters; Goldstone modes

A symmetry can be a symmetry of the *Lagrangian* but not of the *ground state*: the vacuum may fail to be invariant, and the symmetry is then **spontaneously broken** (Level A; src: Goldstone–Salam–Weinberg 1962 [D21-B21]). The diagnostic is an **order parameter** — a field expectation value ⟨φ⟩ ≠ 0 that is not invariant under the symmetry; the canonical example is the Mexican-hat potential of the Higgs doublet, where the origin is unstable and the vacuum selects a point on the degenerate circle of minima (Level A; src: [D21-B22], [D21-B74]).

The Goldstone theorem states that spontaneous breaking of a continuous global symmetry produces one massless Nambu–Goldstone boson per broken generator — the long-wavelength fluctuations along the degenerate vacuum manifold (Level A; src: Goldstone–Salam–Weinberg 1962 [D21-B21]). For a *local* symmetry the would-be Goldstone modes become the longitudinal polarizations of the gauge bosons, which thereby acquire mass — the Anderson–Higgs mechanism of §2.5.2 (Level A; src: [D21-B19], [D21-B22]). The contrast — exact symmetry → massless gauge boson; broken gauge symmetry → massive gauge boson — organizes the electroweak sector (Level A; src: [D21-B74]).

### 3.4.4 Discrete symmetries: C, P, T, CP, CPT; anomalies as quantum symmetry breaking

Discrete symmetries are transformations that cannot be reached continuously from the identity: **parity** P (spatial inversion), **charge conjugation** C (particle↔antiparticle), and **time reversal** T (t → −t, antiunitary). The combination **CPT** — charge conjugation composed with parity and time reversal — is an *exact* symmetry of every local, Lorentz-invariant quantum field theory, a theorem proved from the structure of the S-matrix and spin-statistics (Level A; src: [D21-B74]). Individual C, P, and T are violated maximally by the weak interaction (V−A structure); CP violation was discovered in kaon decays in 1964 and is small in the quark sector (CKM phase) but possibly large in the neutrino sector — phenomenology deferred to D22 (Level A for the facts; src: [D21-B67]).

A distinct mechanism — the **anomaly** — breaks a classical symmetry at the quantum level without any symmetry-breaking term in the Lagrangian: the symmetry is present in the classical action but absent from the quantum theory because the functional-integral measure or operator products fail to respect it (Level A; src: Adler 1969 [D21-B32], Bell–Jackiw 1969 [D21-B32]). The chiral (axial) anomaly is the canonical case; the full taxonomy and the anomaly-cancellation requirement for gauge theories are developed in §3.7 (Level A; src: [D21-B32], [D21-B74]).

### 3.4.5 Internal symmetries: U(1), SU(2), SU(3), flavor, chiral

The internal symmetry structure of the Standard Model organizes the entire particle content. **U(1)_Y** is weak hypercharge — the Abelian gauge symmetry whose spontaneous breaking with SU(2)_L produces electromagnetism; **SU(2)_L** is weak isospin acting on left-handed doublets; **SU(3)_c** is color, the non-Abelian gauge symmetry of the strong interaction (Level A; src: [D21-B74]). **Flavor symmetries** — SU(3)_f rotating up/down/strange quarks — are *approximate*, broken explicitly by quark mass differences; isospin SU(2) (up/down) is a good approximate symmetry because m_u ≈ m_d (Level A; src: [D21-B67]).

**Chiral symmetry** is invariance under independent rotations of left- and right-handed fermions. In the massless limit the QCD Lagrangian has SU(N_f)_L × SU(N_f)_R chiral symmetry; quark masses break it explicitly, but for light quarks the breaking is small, so chiral symmetry is *approximate* — spontaneously broken to the vector subgroup SU(N_f)_V, producing the pions as approximate Goldstone bosons (Level A; src: [D21-B74]). It is the organizing principle of low-energy QCD and of chiral effective field theory (§3.8) (Level A; src: [D21-B42], [D21-B74]).

## 3.5 Quantization frameworks

### 3.5.1 Canonical quantization; equal-time commutation and anticommutation relations

Canonical quantization is the direct descendant of Heisenberg–Pauli field theory: promote the classical field and its conjugate momentum to operators and impose commutation relations at equal times. For a real scalar field, [φ(x), π(y)]_{t=x⁰=y⁰} = iδ³(**x**−**y**), with π = ∂L/∂φ̇; for fermions, the canonical anticommutation relation {ψ_a(x), π_b(y)} = iδ_abδ³(**x**−**y**) with π_ψ = iψ̄γ⁰, equivalently {ψ_a(x), ψ̄_b(y)} = i(γ^μ∂_μ + m)_{ab}δ³(x−y) (Level A; src: Greiner–Reinhardt [D21-B72], Peskin–Schroeder [D21-B73]). These relations encode both the uncertainty principle and — through the spin-statistics theorem (§4.2.4) — the correct particle statistics: integer-spin fields must commute, half-integer-spin fields must anticommute, for the theory to be causal (Level A; src: [D21-B74]).

Canonical quantization proceeds by expanding the field in creation/annihilation operators (§3.2.1), obtaining the free-field Fock space, and treating interactions in the interaction picture through the Dyson series (§4.2.2) — the historical route through which renormalized QED was built (Level A; src: [D21-B12–B15], [D21-B73]).

### 3.5.2 Light-front quantization; Dirac's front form

In 1949 Dirac classified relativistic dynamics into three forms — instant form (equal-time surfaces), point form (hyperboloids), and front form (light-front surfaces x⁺ = x⁰ + x³ = const). **Light-front quantization** uses the front form: the independent variables are x⁺ (light-front time) and x^⊥, with x⁻ = x⁰ − x³ and p⁺ = p⁰ + p³ as the conjugate spatial coordinates and momenta (Level A; src: [D21-B71], [D21-B74]).

Its advantages are structural: the vacuum is dramatically simpler — many vacuum fluctuations of equal-time quantization are absent because they correspond to p⁺ = 0 modes that cannot be created from the vacuum — so bound states can be studied without the full interacting vacuum; and the Poincaré generators split into kinematic (interaction-independent) and dynamical (interaction-dependent) sets (Level A; src: [D21-B74]; detailed treatment in §4.2.3). Its costs are equally structural: the p⁺ = 0 zero modes carry the subtleties (they encode the vacuum condensates that light-front quantization appears to miss), and the formulation is less familiar (Level A for the statements; Level C for comparative efficacy claims, src: [D21-B74], [D21-B95]).

### 3.5.3 Path-integral quantization; generating functionals; coherent states; Grassmann variables

The path-integral formulation replaces operator manipulations with a functional integral over field histories: Z = ∫𝒟φ exp(iS[φ]/ℏ), with S the classical action; adding sources J(x) gives the generating functional Z[J] whose functional derivatives produce all time-ordered Green functions — the objects from which S-matrix elements are extracted by LSZ (§3.2.2) (Level A; src: Feynman 1949 [D21-B14], Feynman–Hibbs [D21-B69], Peskin–Schroeder [D21-B73]). For fermions the integral is over **Grassmann variables** — anticommuting c-numbers θ, θ̄ with θ² = 0 — whose Gaussian integration reproduces the fermion determinant; coherent states provide the bosonic analogue, eigenstates of the annihilation operator labeled by eigenvalue α ∈ ℂ (Level A; src: [D21-B69], [D21-B73]).

The path integral makes symmetries manifest: local gauge invariance of S translates into invariance of the measure (up to anomalies, §3.7), and the Faddeev–Popov procedure for gauge fixing emerges naturally as the insertion of a gauge-fixing delta function with its Jacobian [D21-B27] (Level A; src: [D21-B27]). The formalism is developed in Part 4 (§4.3).

### 3.5.4 Axiomatic and algebraic foundations at survey level

The operator and path-integral formulations are not the only foundations. The **Wightman axioms** (and the closely related Osterwalder–Schrader axioms for the Euclidean formulation) define a QFT by its vacuum expectation values of field products — the Wightman functions — satisfying positivity, covariance, and spectral conditions; the LSZ formula then reconstructs the S-matrix (Level A for the framework; survey level, src: [D21-B74], Zuber [D21-B77]). The **Haag–Kastler algebraic approach** is more radical: it takes the algebra of local observables as primary — each bounded spacetime region carries a von Neumann algebra, and the theory is the net of these algebras satisfying locality — dispensing with pointlike fields entirely, which exist only as idealized limits (Level A for the framework; survey level, src: [D21-B74], [D21-B77]).

Two facts from this literature matter practically. First, **Haag's theorem** states that the interaction picture — the foundation of canonical perturbation theory — does not exist as a rigorous unitary equivalence between interacting and free theories in 4D; perturbation theory is thus an asymptotic, not convergent, framework whose systematic control comes from renormalization and EFT power counting (Level A for the theorem; Level B for its implications, src: [D21-B74], [D21-B77]). Second, the axiomatic programs have produced no rigorous interacting 4D model satisfying all axioms — the existence problem for interacting QFTs is itself a frontier question (Level A for the statement; Level C for status of constructions, src: [D21-B95]).

## 3.6 Renormalization and renormalization group

### 3.6.1 UV divergences; regularization; counterterms; renormalized parameters

Quantum corrections to Green functions are generically divergent in the ultraviolet: loop integrals over internal momenta diverge at large k. The divergences are not physical — they signal that the theory is being extrapolated beyond its domain of validity — but they must be controlled before predictions can be extracted (Level A; src: [D21-B70], [D21-B74]). **Regularization** makes the divergences finite by modifying the theory at short distances or high momenta: a hard momentum cutoff Λ, Pauli–Villars regulator fields [D21-B11], proper-time cutoff, or dimensional regularization continuing loop integrals to d = 4 − ε dimensions [D21-B33] (Level A; src: [D21-B11], [D21-B33]).

**Renormalization** absorbs the regulator-dependent divergences into redefinitions of the parameters: the bare Lagrangian is rewritten in terms of renormalized fields and parameters plus **counterterms** δL chosen to cancel the divergences order by order (Level A; src: [D21-B33], [D21-B73]). A theory is **renormalizable** if only finitely many counterterms — corresponding to operators already present in the Lagrangian — suffice to all orders; nonrenormalizable theories require infinitely many counterterms and lose predictive power unless organized as EFTs (§3.8) (Level A; src: [D21-B74]).

### 3.6.2 Renormalization conditions; on-shell vs minimal subtraction; MSbar

The renormalized parameters are fixed by **renormalization conditions** relating them to measurable quantities. In the **on-shell scheme** parameters are defined at physical kinematic points (the electron pole mass, the Thomson-limit charge); in **minimal subtraction (MS)** [D21-B34] only the 1/ε poles are subtracted; **MSbar** [D21-B35] subtracts the poles together with the constants γ_E − ln(4π) and is the standard for perturbative QCD and electroweak precision calculations (Level A; src: [D21-B34], [D21-B35]). The scheme choice is a convention — physical quantities are scheme-independent — but must be stated whenever a renormalized parameter is quoted (Level A; src: [D21-B74]).

### 3.6.3 Beta functions; anomalous dimensions; fixed points; RG flow

Renormalized couplings depend on the renormalization scale μ: g = g(μ), governed by the beta function β(g) = μ dg/dμ (§3.3.4). Field operators acquire **anomalous dimensions** — their scaling differs from the classical (engineering) dimension because quantum corrections dress the propagator — and composite operators mix under renormalization (Level A; src: [D21-B39], [D21-B40]). The beta function's zeros are **fixed points**: at a fixed point the theory is scale-invariant (classically conformal), and the flow near it organizes the physics — infrared fixed points govern low-energy behavior, ultraviolet fixed points govern high-energy behavior (Level A; src: [D21-B39], [D21-B74]).

The RG flow in coupling space is the modern organizing principle: asymptotic freedom (§2.6.2) is a UV-unstable fixed point at g = 0; triviality of φ⁴ theory is the statement that the only consistent UV fixed point is the Gaussian one, forcing the cutoff to be finite (Level A for the formal statements; Level C for phenomenological bounds, src: [D21-B74], [D21-B95]).

### 3.6.4 Wilsonian RG; effective actions; matching; power counting

The Wilsonian viewpoint inverts the logic of renormalized perturbation theory: rather than removing divergences from a UV-complete Lagrangian, one defines the theory directly at a finite cutoff Λ by the action of the *low-energy* degrees of freedom, and **integrates out** modes above a sliding scale μ, generating a flow of effective couplings (Level A; src: Wilson 1975 [D21-B39], Wilson–Kogut 1974 [D21-B40]). Fixed points of this exact RG flow organize all possible infrared behaviors; near a fixed point, physics is controlled by a finite number of relevant operators — the modern derivation of universality in critical phenomena (Level A; src: [D21-B38], [D21-B40], Cardy [D21-B81]).

Two practical consequences recur throughout this treatise. **Matching**: when a heavy degree of freedom is integrated out, the effective theory's couplings are fixed by requiring agreement with the full theory at the matching scale — the EFT is "the same physics" below the heavy scale with fewer degrees of freedom (Level A; src: Weinberg 1979 [D21-B42]). **Power counting**: the operator dimension controls the size of quantum corrections — relevant operators (positive mass dimension) grow in the infrared, marginal operators (dimensionless) run logarithmically, irrelevant operators (negative mass dimension) decouple — providing an a priori estimate of which terms matter (Level A; src: [D21-B42], [D21-B74]).

### 3.6.5 The Callan–Symanzik equation; RG invariance of physical quantities

Physical observables cannot depend on the arbitrary renormalization scale μ: the **Callan–Symanzik equation** [D21-B41] expresses this as a differential equation for Green functions — μ dG/dμ = (β(g)∂/∂g + anomalous-dimension terms)G — whose solutions resum the large logarithms ln(Q/μ) that would otherwise spoil fixed-order perturbation theory (Level A; src: Callan–Symanzik 1970 [D21-B41]). The equation is the field-theoretic expression of RG invariance: a change of μ is compensated by a change of the renormalized couplings, leaving physical amplitudes fixed (Level A; src: [D21-B41], [D21-B74]). Its modern descendant is the renormalization-group-improved perturbation theory and the resummation of logarithmically enhanced terms in QCD predictions (Level A; src: [D21-B74]).

**Figure 3.2 (schematic, described):** A renormalization-group flow diagram in a two-dimensional coupling space (g₁ horizontal, g₂ vertical), with arrows showing flow toward the infrared (left) and ultraviolet (right). Marked fixed points: the Gaussian fixed point at the origin (free theory), an infrared-stable Wilson–Fisher-like fixed point governing a second-order phase transition, and a Banks–Zaks-type fixed point representing an interacting conformal theory. Trajectories are labeled by the relevant operators parametrizing deviations from each fixed point. The figure's purpose is to display how RG flow organizes the space of all quantum field theories: fixed points are the "universality classes" and the flow between them is the renormalization group.

## 3.7 Anomalies and topology

### 3.7.1 The anomaly as breakdown of classical symmetry; ABJ anomaly; anomaly cancellation

An anomaly is the failure of a classical symmetry to survive quantization. The mechanism is precise: the classical action is invariant, but the quantum theory defined by the functional integral is not, because the *measure* of the path integral fails to be invariant — fermionic integration variables transform with a nontrivial Jacobian under chiral rotations (Level A; src: Adler 1969 [D21-B32], Bell–Jackiw 1969 [D21-B32]). The **ABJ (chiral) anomaly** is the canonical instance: the axial current j^μ_5 = ψ̄γ^μγ⁵ψ is classically conserved in massless QED, but quantum mechanically ∂_μj^μ_5 = (e²/16π²)ε^{μνρσ}F_μνF_ρσ — the divergence is proportional to the Pontryagin density of the gauge field (Level A; src: [D21-B32], [D21-B74]).

Anomalies are one-loop exact (Adler–Bardeen theorem [D21-B44]) and therefore robust predictions. For *global* symmetries an anomaly is a physical effect — it explains π⁰ → γγ decay (worked example below) and forbids certain decays; for *gauge* symmetries an anomaly is fatal — it would render the theory inconsistent — so gauge anomalies must cancel. In the Standard Model the cancellation of the SU(2)²U(1) and U(1)³ anomalies across the fermion content is a nontrivial consistency check on the quark–lepton structure (Level A for the requirement; Level A for the SM cancellation, src: [D21-B32], [D21-B74]).

**Worked example 3.1 — π⁰ → γγ decay width from the anomaly.** The axial anomaly fixes the π⁰ → γγ amplitude completely: the decay width is Γ(π⁰→γγ) = α² m_π³/(64π³ f_π²), where f_π ≈ 92.2 MeV is the pion decay constant (Level A; src: Adler/Bell–Jackiw [D21-B32], PDG [D21-B67]). Inserting m_π = 134.98 MeV = 0.13498 GeV and α⁻¹ = 137.036: numerator α²m_π³ = (1/137.036)² × (0.13498)³ GeV³ = 5.327×10⁻⁵ × 2.458×10⁻³ = 1.309×10⁻⁷ GeV³; denominator 64π³f_π² = 64π³ × (0.0922)² GeV² = 1984.4 × 8.501×10⁻³ = 16.87 GeV²; so Γ = 1.309×10⁻⁷/16.87 GeV = 7.76×10⁻⁹ GeV = 7.76 eV (Level A; arithmetic check). The PDG value is Γ ≈ 7.74 ± 0.55 eV (Level A; src: [D21-B67]), corresponding to lifetime τ = ℏ/Γ ≈ 6.582×10⁻¹⁶ eV·s / 7.74 eV ≈ 8.5×10⁻¹⁷ s — matching the measured π⁰ lifetime ~8.4×10⁻¹⁷ s. **Unit check:** α dimensionless, m_π³ has GeV³, f_π² has GeV², so Γ has GeV — an energy, hence a decay rate via ℏ. The point: the decay rate is *fixed by the anomaly* — no free parameter beyond f_π — so the agreement between the anomaly prediction and the measured width is a direct experimental confirmation that the quantum breaking of chiral symmetry is real (Level A; src: [D21-B32], [D21-B67]).

### 3.7.2 Instanton number; topological charge; theta vacuum; tunneling interpretation

Yang–Mills configurations are classified by a topological invariant: the instanton number (Pontryagin index) ν = (1/32π²) ∫ d⁴x ε^{μνρσ} Tr(F_μνF_ρσ), an integer labeling the homotopy class of the gauge field at Euclidean infinity (Level A; src: Belavin–Polyakov–Schwartz–Tyupkin 1975 [D21-B47]). Configurations with different ν cannot be continuously deformed into one another — they are separated by an infinite-action barrier — so the true vacuum is a superposition over all topological sectors, the **θ-vacuum** |θ⟩ = Σ_ν e^{inνθ}|ν⟩, and the θ-term (θ/32π²)∫F F̃ is a total derivative that nonetheless affects physics through tunneling amplitudes between sectors (Level A; src: 't Hooft 1976 [D21-B45], Callan–Dash–Harish-Chandra 1977 [D21-B46]).

Instantons — the self-dual Euclidean solutions of BPST [D21-B47] — are the tunneling events: they interpolate between vacua of different winding number, carry finite action S = 8π²|ν|/g², and generate effective vertices violating the axial U(1) symmetry — resolving the U(1) problem by giving the η′ its mass through instanton-induced interactions (Level A; src: [D21-B45], [D21-B46]). The θ parameter violates CP unless θ = 0; the empirical bound θ ≲ 10⁻¹⁰ — the strong-CP problem — remains open (Level A for the bound; Level C for proposed solutions, src: [D21-B46], [D21-B67]).

### 3.7.3 Solitons vs instantons; kinks, vortices, monopoles, Skyrmions; BPS bounds

Topology produces two distinct classes of solutions. **Solitons** are static, finite-energy solutions of the classical field equations stabilized by topology — they cannot decay because unwinding them would require infinite energy: the kink in 1+1D φ⁴ theory, the Nielsen–Olesen vortex [D21-B51] in the Abelian Higgs model, the 't Hooft–Polyakov monopole [D21-B48] and Julia–Zee dyon [D21-B49] in spontaneously broken gauge theories, and the Skyrmion of the nonlinear sigma model (Level A; src: [D21-B48]–[D21-B51], [D21-B73]). **Instantons** are the Euclidean-time analogues: finite-action solutions of the Euclidean equations that mediate tunneling but are not static states of the Minkowski theory (Level A; src: [D21-B47]).

The **BPS bound** [D21-B50] organizes both: a topological charge bounds the energy (or Euclidean action) from below, and configurations saturating the bound — self-dual solutions — obey first-order equations and are stable against decay (Level A; src: Bogomolny 1976 [D21-B50]). Skyrmions, vortices, and monopoles all admit BPS-saturated limits; the distinction between solitons (topological charge in space) and instantons (topological charge in Euclidean time) is a recurring source of terminological confusion treated in §3.10 (Level A; src: [D21-B50], [D21-B74]).

### 3.7.4 Index theorem; zero modes; Atiyah–Singer connection (survey)

The deep mathematical fact underlying the anomaly is the **Atiyah–Singer index theorem**: for a Dirac operator in a background gauge field, the difference between right- and left-handed zero modes equals the topological charge of the background — ind(D̸) = ν (Level A; src: [D21-B70], [D21-B74]). In physics language: an instanton background supports fermion zero modes, and the anomalous nonconservation of chiral charge in an instanton transition — ΔQ₅ = 2ν — is precisely the index theorem; the Callan–Harish-Chandra analysis of the U(1) problem [D21-B46] is the direct application (Level A; src: [D21-B45], [D21-B74], [D21-B46]).

**Figure 3.3 (schematic, described):** A two-panel topology diagram. Left panel: a "vacuum landscape" showing infinitely many degenerate vacua |n⟩ labeled by integer winding number n, separated by potential barriers of height ~1/g², with instantons drawn as tunneling paths connecting adjacent vacua and the θ-vacuum |θ⟩ as a Bloch-wave superposition. Right panel: a soliton vs instanton comparison — a static kink/vortex/monopole drawn as a localized energy density in Minkowski spacetime (persistent, particle-like) versus a BPST instanton drawn as a localized action density in Euclidean time (a tunneling event, not a state). The figure's purpose is to display the two faces of topology: solitons are particles, instantons are processes.

## 3.8 Effective field theory and OPE

### 3.8.1 EFT philosophy; separation of scales; matching; power counting

An effective field theory is what remains when degrees of freedom above a scale Λ are *integrated out*: the low-energy physics is described by a Lagrangian containing only the light fields, with all possible operators consistent with the symmetries, organized by dimension and suppressed by powers of Λ (Level A; src: Weinberg 1979 [D21-B42]). The organizing principle is **scale separation**: if the physics of interest involves energies E ≪ Λ, the heavy degrees of freedom cannot be produced on-shell and enter only through virtual effects, absorbed into the coefficients (Wilson coefficients) of the effective operators (Level A; src: [D21-B42], [D21-B74]).

**Matching** fixes the coefficients by requiring the EFT reproduce the full theory's predictions at the matching scale; **power counting** — the dimension of each operator controls its importance — tells you which operators contribute at a given order in E/Λ (Level A; src: [D21-B42]). This is why EFT is the default framework of precision physics: chiral perturbation theory for low-energy QCD, HQET/NRQCD for heavy quarks, and the Standard Model EFT for beyond-Standard-Model searches are all instances (Level A; src: [D21-B42], [D21-B74]).

### 3.8.2 Operator product expansion; Wilson coefficients; operator mixing

The **operator product expansion** (OPE), introduced by Wilson in 1969, states that the product of two local operators at nearly coincident points expands as a sum over local operators with c-number coefficients singular in the separation: φ(x)φ(0) ~ Σ_n C_n(x) O_n(0) (Level A; src: Wilson 1969 [D21-B43]). The coefficients C_n(x) are computable in perturbation theory and encode short-distance physics; the operators O_n are the long-distance degrees of freedom. Under renormalization the operators **mix** — a renormalized operator is a linear combination of bare operators with the same quantum numbers, governed by the anomalous dimensions of §3.6.3 (Level A; src: [D21-B43], [D21-B40]).

The OPE is the field-theoretic foundation of current algebra, deep-inelastic scattering, and QCD factorization: it separates calculable short-distance coefficient functions from universal long-distance operator matrix elements (Level A; src: [D21-B43], [D21-B74]).

### 3.8.3 Factorization theorems; universal parton distributions; process-dependent hard parts

**Factorization theorems** separate a cross section into a universal long-distance piece and a process-dependent short-distance piece: σ = Σ_i f_i(x, μ²) ⊗ H_i(x, Q²/μ², α_s(μ)) ⊗ D_i(z, μ²), where f_i are parton distribution functions, H_i are hard coefficients, and D_i are fragmentation functions (Level A; src: [D21-B74], Collins review [D21-B93]). The parton distributions are universal — the same f_i appear in DIS, Drell–Yan, and jet production — while the hard parts are process-specific and perturbatively calculable (Level A; src: [D21-B93]). Factorization isolates all nonperturbative input into a finite set of universal functions measurable in one process and used in another — this is what makes perturbative QCD predictive (Level A; src: [D21-B74], [D21-B93]).

### 3.8.4 Light-cone expansion; deep-inelastic structure functions; sum rules

In the deep-inelastic limit (Q² → ∞ at fixed Bjorken x), the OPE becomes the **light-cone expansion**: the product of two currents separated along the light cone expands in operators of definite twist, and the coefficient functions become the moments of the structure functions F₁(x, Q²) and F₂(x, Q²) (Level A; src: [D21-B43], [D21-B74]). The moments ∫ x^{n−1} F_i(x) dx are related to matrix elements of local operators, and their Q²-dependence is governed by the anomalous dimensions — the field-theoretic origin of scaling violations (§2.6.1) (Level A; src: [D21-B37], [D21-B74]).

**Sum rules** are integral constraints on structure functions derived from the OPE or from dispersion relations: the Adler sum rule, the Gross–Llewellyn-Smith sum rule, and the polarized Bjorken sum rule relate integrals of structure functions to charges and axial couplings, providing precision tests of QCD and of the parton model (Level A; src: [D21-B74], [D21-B93]).

### 3.8.5 Dispersion relations; analyticity; crossing; unitarity; optical theorem

Scattering amplitudes are analytic functions of the Mandelstam variables s, t, u, with singularities on the real axis corresponding to physical thresholds and bound states. **Dispersion relations** express an amplitude as an integral over its imaginary part (spectral function) along the cut — a consequence of analyticity and causality — and are the basis of sum rules and of the hadronic vacuum polarization contribution to (g−2)_μ (Level A; src: [D21-B74], [D21-B93]). **Crossing symmetry** relates amplitudes with particles and antiparticles (s ↔ u channel); **unitarity** of the S-matrix gives the optical theorem Im M = Σ_f |M_f|²/2, connecting the forward amplitude to the total cross section (§3.2.4) (Level A; src: [D21-B74]).
## 3.9 Finite temperature and nonperturbative QFT

### 3.9.1 Imaginary-time formalism; Matsubara frequencies; thermal Green functions

At finite temperature T, the partition function Z = Tr e^{−βH} (β = 1/k_BT) can be written as a Euclidean path integral over fields periodic (bosons) or antiperiodic (fermions) in imaginary time τ ∈ [0, βℏ] (Level A; src: [D21-B74], Zinn-Justin [D21-B76]). Fourier transforming in τ gives discrete **Matsubara frequencies** ω_n = 2πn/βℏ for bosons and (2n+1)π/βℏ for fermions — the thermal analogue of the continuum of frequencies at T = 0 (Level A; src: [D21-B74], [D21-B76]).

Thermal Green functions encode both quantum and statistical fluctuations; the formalism underlies finite-temperature QCD (the quark–gluon plasma, T_c ≈ 150–160 MeV), finite-temperature electroweak physics (baryogenesis), and the connection between QFT and statistical mechanics (Level A for the framework; Level C for detailed phase-structure claims, src: [D21-B91], [D21-B95]).

### 3.9.2 Lattice gauge theory as nonperturbative definition; strong-coupling expansion

Lattice gauge theory — Wilson's 1974 formulation — provides a nonperturbative *definition* of gauge theories: discretize Euclidean spacetime on a hypercubic lattice, replace the gauge field by link variables U_μ(x) = exp(igaA_μ(x)) taking values in the gauge group, and define the theory by the lattice path integral (Level A; src: Wilson 1974, surveyed in [D21-B39], [D21-B91]). Confinement is demonstrated in the strong-coupling limit by an **area law** for Wilson loops — ⟨W(C)⟩ ~ e^{−σ·Area(C)} — and the continuum limit is recovered by tuning a → 0 at a critical point (Level A for the framework; Level A for confinement evidence, src: [D21-B91]).

The lattice is both a computational tool (spectra, decay constants, finite-temperature results at percent-level precision — §2.6.4, §2.9) and a conceptual one: it shows that QFT can be defined without perturbation theory, and it provides the only known nonperturbative definition of QCD (Level A; src: [D21-B91], [D21-B95]).

### 3.9.3 Semiclassical methods; instanton calculus; resurgence/transseries (survey)

Nonperturbative physics is often accessed through **semiclassical methods**: expand around classical solutions (instantons, solitons, saddle points) and quantize the fluctuations — the instanton calculus of 't Hooft [D21-B45] computes tunneling amplitudes as e^{−S_inst/ℏ} times a fluctuation determinant (Level A; src: [D21-B45]). In two dimensions, integrable field theories — the sine-Gordon/Thirring equivalence (Coleman's analysis [D21-B78]), the Gross–Neveu model, the Nambu–Jona-Lasinio model — admit exact S-matrices and serve as laboratories for nonperturbative concepts (Level A for the models; survey level for their methods, src: [D21-B78], [D21-B83]). **Resurgence and transseries** — the systematic reconstruction of nonperturbative physics from the asymptotic structure of perturbation theory — connect the large-order behavior of perturbative expansions to instanton sectors and renormalons; this is an active frontier whose status is Level C/D (src: Laporta 2000 [D21-B55], [D21-B95]).

## 3.10 Terminology distinctions and misconceptions

### 3.10.1 Field vs particle; bare vs renormalized; UV vs IR divergences; gauge vs symmetry breaking

Four distinctions recur constantly and are frequently conflated. **Field vs particle:** the field is the fundamental degree of freedom; the particle is an asymptotic excitation (§3.1). **Bare vs renormalized:** bare parameters are the formal coefficients in the unrenormalized Lagrangian; renormalized parameters are the finite, measurable quantities after counterterm subtraction — only the latter are physical (Level A; src: [D21-B73], [D21-B74]). **UV vs IR divergences:** ultraviolet divergences arise from high-energy modes and are handled by renormalization; infrared divergences arise from low-energy modes (soft/collinear emissions) and are handled by inclusive observables or the mass gap/confinement — physically distinct, not to be conflated (Level A; src: [D21-B74]). **Gauge vs symmetry breaking:** a gauge symmetry is a redundancy of description; spontaneous breaking applies to the *global* part of the symmetry — the physical symmetry of the states — while the gauge redundancy persists (Level A; src: [D21-B74], [D21-B22]).

### 3.10.2 Perturbative vs nonperturbative; renormalizable vs finite; anomaly vs explicit breaking

**Perturbative vs nonperturbative:** perturbation theory expands in a small coupling; nonperturbative effects (instantons, confinement, bound states) are invisible to any finite order of perturbation theory and require other methods (lattice, semiclassical, integrability) (Level A; src: [D21-B74]). **Renormalizable vs finite:** a renormalizable theory has finitely many counterterms but is still divergent before renormalization — "renormalizable" does not mean "finite" (Level A; src: [D21-B74]). **Anomaly vs explicit breaking:** explicit breaking is a symmetry-violating term in the Lagrangian (e.g., quark masses breaking chiral symmetry); an anomaly is a symmetry of the Lagrangian that fails at the quantum level (e.g., the axial anomaly) — the mechanisms are distinct and the consequences differ (Level A; src: [D21-B32], [D21-B74]).

### 3.10.3 Misconception catalog

The following misconceptions recur in the literature and popular accounts and are corrected here: (i) *"Renormalization sweeps infinities under the rug"* — it is a precise, finite redefinition of parameters fixed by experiment; the divergences are artifacts of extrapolating a low-energy theory to arbitrarily high momenta (Level A; src: [D21-B70], [D21-B74]). (ii) *"The Higgs mechanism gives mass from nothing"* — it converts the vacuum's symmetry-breaking structure into gauge-boson and fermion masses through gauge-invariant couplings to the condensate (Level A; src: [D21-B22], [D21-B74]). (iii) *"Asymptotic freedom is QED-like"* — it is the opposite sign of running, a direct consequence of non-Abelian gauge-boson self-interaction (Level A; src: [D21-B36]). (iv) *"Lattice QFT is just numerics"* — it is a nonperturbative *definition* of the theory, not merely an approximation scheme (Level A; src: [D21-B91]). (v) *"Virtual particles are real particles"* — virtual particles are internal propagator lines, calculational devices rather than asymptotic states (Level A for the formal statement; Level C for interpretive debates, src: [D21-B73], [D21-B95]). (vi) *"The vacuum is empty"* — the interacting vacuum contains condensates, fluctuating fields, and a nonzero energy density (§3.1.2) (Level A; src: [D21-B74]).

*(End of Part 3. Part 4 opens below.)*

---

# PART 4 — MATHEMATICAL FOUNDATIONS (Part A)

*(Part 4 spans §§4.1–4.11, ~7,000 words total. This installment covers §4.1 (classical field theory and Hamiltonian formulation) and §4.2 (canonical quantization) in full, plus the opening of §4.3 (path-integral generating functionals and coherent states); §§4.3.3–4.11 continue in Installment 4.)*

## 4.1 Classical field theory and Hamiltonian formulation

### 4.1.1 Lagrangian field theory; action principle; Euler–Lagrange equations

A classical field theory is specified by a Lagrangian density L(φ_i, ∂_μφ_i, x) — a function of the fields and their first derivatives — and the action S = ∫ d⁴x L. The dynamics follow from the action principle δS = 0 for arbitrary field variations vanishing at the boundary, giving the Euler–Lagrange equations ∂L/∂φ_i − ∂_μ(∂L/∂(∂_μφ_i)) = 0 (Level A; src: [D21-B73], [D21-B74]).

The canonical examples: L = ½(∂_μφ)(∂^μφ) − ½m²φ² gives the Klein–Gordon equation (∂² + m²)φ = 0; L = iψ̄γ^μ∂_μψ − mψ̄ψ gives the Dirac equation (iγ^μ∂_μ − m)ψ = 0; L = −¼F_μνF^{μν} gives Maxwell's equations ∂_μF^{μν} = j^ν; and the non-Abelian generalization L = −¼F^a_μνF^{aμν} gives the Yang–Mills equations D_μF^{aμν} = j^{aν} (Level A; src: [D21-B73], [D21-B74]). These equations determine the field's evolution, their solutions are the classical field configurations around which quantum fluctuations are organized, and their symmetries (via Noether's theorem) determine the conserved quantities and the form of the quantum theory (Level A; src: [D21-B74]).

### 4.1.2 Noether's theorem for fields; conserved currents and charges

For a continuous symmetry transformation δφ_i = ε·δφ_i(x) leaving the action invariant, Noether's theorem gives the conserved current j^μ = Σ_i (∂L/∂(∂_μφ_i))δφ_i − T^{μν}δx_ν (with T^{μν} the canonical energy–momentum tensor), satisfying ∂_μj^μ = 0 on-shell and yielding the conserved charge Q = ∫ j⁰ d³x (Level A; src: [D21-B74]).

The applications are the foundation of the theory's structure: spacetime translations give energy–momentum conservation P^μ; Lorentz transformations give angular momentum conservation J^{μν}; internal U(1) phase invariance gives charge conservation; and the non-Abelian generalization gives the Ward identities that constrain the quantum theory (§5.3) (Level A; src: [D21-B74]). In gauge theories the Noether current is gauge-dependent — the gauge-invariant charge is subtle — a point that foreshadows the BRST formulation (§4.3.4, deferred) (Level A; src: [D21-B74]).

### 4.1.3 Hamiltonian field theory; conjugate momenta; Poisson brackets; constraints and Dirac brackets (survey)

The Hamiltonian formulation introduces the conjugate momentum π_i = ∂L/∂φ̇_i and the Hamiltonian density ℋ = Σ_i π_iφ̇_i − L, with equal-time Poisson brackets {φ_i(x), π_j(y)}_PB = δ_ijδ³(x−y) and {φ_i(x), φ_j(y)}_PB = {π_i(x), π_j(y)}_PB = 0 (Level A; src: [D21-B72], [D21-B74]). The Hamiltonian generates time evolution through Hamilton's equations, and the Poisson-bracket structure is what canonical quantization promotes to commutators (§4.2.1) (Level A; src: [D21-B72]).

**Constraints** arise when the Lagrangian is singular — the Hessian ∂²L/∂φ̇² is degenerate — so that not all momenta are independent: gauge theories are the canonical example, where gauge symmetry generates first-class constraints that generate gauge transformations (Level A; src: [D21-B74]). Dirac's constrained-Hamiltonian formalism distinguishes first-class constraints (generating gauge symmetries) from second-class constraints (reducing the phase space) and introduces Dirac brackets for the latter; BRST quantization (§4.3.4, deferred) is the modern resolution of the first-class case (Level A for the formalism; survey level here, src: [D21-B74], [D21-B79]).

### 4.1.4 Relativistic covariance; four-vectors, tensors, spinors, gamma matrices; Lorentz representations

Relativistic covariance requires fields to transform under finite-dimensional representations of the Lorentz group SO(1,3) ≅ SL(2,ℂ)/ℤ₂. The building blocks: **four-vectors** x^μ = (x⁰, **x**) with x'^μ = Λ^μ_νx^ν; **tensors** built from tensor products of four-vectors; **spinors** transforming under the double cover SL(2,ℂ) — Weyl (chiral) spinors ψ_L, ψ_R and Dirac spinors ψ = (ψ_L, ψ_R) — and the **gamma matrices** γ^μ satisfying the Clifford algebra {γ^μ, γ^ν} = 2η^{μν}, with γ⁵ = iγ⁰γ¹γ²γ³ (Level A; src: [D21-B72], [D21-B74]).

The Dirac equation (iγ^μ∂_μ − m)ψ = 0 is the relativistic wave equation for spin-½ particles; its covariance follows from the spinor transformation law, and its solutions give particles and antiparticles with two spin states each (§3.2.3) (Level A; src: [D21-B72], [D21-B74]). Lorentz representations are labeled by two half-integers (j₁, j₂): scalars (0,0), Weyl spinors (½,0)/(0,½), Dirac spinors (½,0)⊕(0,½), vectors (½,½) — this representation theory is the mathematical origin of the spin-statistics connection and of the classification of all possible relativistic fields (Level A; src: [D21-B74]).

## 4.2 Canonical quantization

### 4.2.1 Equal-time commutation relations for bosons/fermions; canonical momentum

Canonical quantization promotes the classical Poisson brackets to commutators (bosons) or anticommutators (fermions): for a real scalar field, [φ(x), π(y)]_{t=x⁰=y⁰} = iδ³(**x**−**y**), [φ(x), φ(y)] = [π(x), π(y)] = 0; for a Dirac field, {ψ_a(x), π_b(y)} = iδ_abδ³(**x**−**y**) with π_ψ = iψ̄γ⁰, equivalently {ψ_a(x), ψ̄_b(y)} = i(γ^μ∂_μ + m)_{ab}δ³(x−y) (Level A; src: [D21-B72], [D21-B73]).

These relations are the quantum implementation of the classical phase-space structure: they encode the uncertainty principle, generate the equations of motion through Heisenberg's equation i∂_tO = [O, H], and — through the spin-statistics theorem — enforce the correct particle statistics for causality (Level A; src: [D21-B74]). The field is then expanded in creation/annihilation operators (§3.2.1) to obtain the Fock-space representation (Level A; src: [D21-B72], [D21-B73]).

### 4.2.2 Interaction picture; time evolution; Dyson series; S-matrix

The **interaction picture** splits the Hamiltonian H = H₀ + H_I: fields evolve with H₀ (giving the Fock-space modes of §3.2.1) while states evolve with H_I through U_I(t) = T exp(−i∫H_I dt'); the S-matrix is the t → ∞ limit S = T exp(−i∫_{−∞}^{∞} H_I dt), and its expansion in powers of H_I is the **Dyson series** — the perturbative expansion generating Feynman diagrams order by order (Level A; src: Dyson 1949 [D21-B15], [D21-B73]).

The interaction picture is the practical route to perturbation theory, but it is not a rigorous equivalence between interacting and free theories — Haag's theorem (§3.5.4) shows it does not exist as a unitary equivalence in 4D, so the Dyson series is an asymptotic expansion whose success is empirical (Level A for the theorem; Level B for practical implications, src: [D21-B74], [D21-B77]).

### 4.2.3 Light-front quantization; Dirac front form; kinematic vs dynamical generators; advantages for bound states

Light-front quantization (§3.5.2) is developed here in more detail. The front form uses light-front coordinates x^± = x⁰ ± x³ and transverse coordinates x^⊥ = (x¹, x²); the independent "time" is x⁺ and the conjugate momentum is p⁻ = p⁰ − p³, with the mass-shell relation 2p⁺p⁻ − p_⊥² = m² (Level A; src: [D21-B74]). The Poincaré generators split into **kinematic** generators — those that leave the light-front surface invariant and are interaction-independent (P⁺, P^⊥, J⁺, J^⊥) — and **dynamical** generators — those that move the surface and contain interactions (P⁻, J⁻, K⁻) — a split that is impossible in the instant form where all boosts are dynamical (Level A; src: [D21-B74]).

The advantages for bound states are concrete: the vacuum is trivial (no condensates, no pair creation) because the p⁺ = 0 modes that would carry vacuum structure cannot be reached by the kinematics; the Fock space is built on a kinematic vacuum; and the boost generators are kinematic, so bound-state wavefunctions can be computed at any momentum without Wigner-rotation complications (Level A for the structure; Level B for comparative computational claims, src: [D21-B74], [D21-B95]). The costs: zero modes (p⁺ = 0) carry the vacuum condensates the trivial vacuum misses — they must be treated separately — and the formulation is less developed for gauge theories (Level A; src: [D21-B74]).

### 4.2.4 Spin-statistics theorem; discrete symmetries C/P/T/CP/CPT

The **spin-statistics theorem** states that in a relativistic quantum field theory, fields with integer spin must obey commutation relations (bosons) and fields with half-integer spin must obey anticommutation relations (fermions); the connection is enforced by microcausality — observables at spacelike separation must commute — and is a theorem of the full QFT apparatus, not an independent postulate (Level A; src: [D21-B74], [D21-B72]).

The discrete symmetries are defined as follows: **C** (charge conjugation) exchanges particles and antiparticles; **P** (parity) inverts spatial coordinates; **T** (time reversal) inverts time and is antiunitary; **CP** and **CPT** are the compositions. The **CPT theorem** states that CPT is an exact symmetry of every local, Lorentz-invariant quantum field theory — a consequence of the spin-statistics connection and the structure of the S-matrix — and any violation of CPT would signal physics beyond local QFT (Level A; src: [D21-B74]). Individual C, P, T, and CP are violated by the weak interaction and by the strong interaction (through the θ-term, §3.7.2); these violations are phenomenological inputs to D22 (Level A; src: [D21-B67]).

## 4.3 Path-integral quantization (opening)

### 4.3.1 Generating functionals; sources; functional derivatives; Schwinger–Dyson equations

The path-integral formulation quantizes the field by integrating over all field histories with weight e^{iS[φ]/ℏ}: the **generating functional** Z[J] = ∫𝒟φ exp(i(S[φ] + ∫Jφ)/ℏ) produces all time-ordered Green functions by functional differentiation: ⟨0|T φ(x₁)...φ(xₙ)|0⟩ = (1/Z[0])(−iδ/δJ(x₁))...(−iδ/δJ(xₙ))Z[J]|_{J=0} (Level A; src: [D21-B14], [D21-B69], [D21-B73]).

The **connected generating functional** W[J] = −iℏ ln Z[J] generates only connected diagrams; the **effective action** Γ[φ_cl] = W[J] − ∫Jφ_cl (with φ_cl = δW/δJ) generates the one-particle-irreducible (1PI) vertices — the quantum-corrected vertices of the theory (§4.3.3) (Level A; src: [D21-B73], [D21-B74]). The **Schwinger–Dyson equations** follow from the functional identity δ/δJ(x) ∫𝒟φ e^{i(S+Jφ)} = 0 and encode the quantum equations of motion as an infinite tower of relations among Green functions — the field-theoretic analogue of the classical equations of motion (Level A; src: [D21-B69], [D21-B73]).

### 4.3.2 Coherent states; Grassmann variables; fermionic path integrals (opening)

For bosons, **coherent states** |α⟩ = e^{−|α|²/2} e^{αa†}|0⟩ are eigenstates of the annihilation operator a|α⟩ = α|α⟩ with α ∈ ℂ; they provide an overcomplete basis that makes the bosonic path integral a Gaussian integral over complex variables (Level A; src: [D21-B69], [D21-B73]).

For fermions, the path integral is over **Grassmann variables** θ, θ̄ — anticommuting c-numbers satisfying θ² = θ̄² = 0 and θθ̄ = −θ̄θ — which are the fermionic analogue of classical phase-space variables. Gaussian integrals over Grassmann variables give ∫dθdθ̄ e^{−θ̄Aθ} = A (the determinant, not its inverse), which is why fermion loops carry a minus sign and why the Pauli exclusion principle emerges naturally (Level A; src: [D21-B69], [D21-B73]). The Grassmann formulation is developed fully in §4.3.2 (continued in Installment 4).

*(§§4.3.3–4.11 continue in Installment 4: effective action and 1PI vertices, gauge fixing and BRST, propagators and Green functions, gauge theory mathematics, perturbation theory and Feynman rules, renormalization mathematics, RG and EFT mathematics, topology and nonperturbative mathematics, statistical and finite-temperature field theory, and numerical/computational QFT.)*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        21 — Quantum Field Theory
CURRENT DOCUMENT ID:   PHYS-D21
CURRENT PART:          4 (mathematical foundations, Part A through §4.3.2)
CURRENT CHAPTER:       Ch. 1–4 (Parts 1–4 Part A)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.7, Inst-01); Part 2 complete
                       (§§2.1–2.10, Inst-01/02); Part 3 complete
                       (§§3.1–3.3 Inst-02; §§3.4–3.10 Inst-03);
                       Part 4 §4.1 (classical field theory and Hamiltonian
                       formulation) and §4.2 (canonical quantization) complete;
                       §4.3 §§4.3.1–4.3.2 (path-integral generating functionals,
                       coherent states, Grassmann variables) complete
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.3.3–4.11; Parts 5–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 8,260 this installment; cumulative 22,867 of 80,000
                       target (~28.6%)
SOURCES CONSULTED:     Noether (via [B74]); Dirac 1927/1930/1933 [B5–B7];
                       Tomonaga [B12]; Schwinger [B13]; Feynman [B14];
                       Dyson [B15]; Ward/Takahashi [B16,B31];
                       Gell-Mann–Low [B17]; Yang–Mills [B26];
                       Faddeev–Popov [B27]; BRST [B28]; Kugo–Ojima [B29];
                       Slavnov–Taylor [B30]; Adler/Bell–Jackiw [B32];
                       't Hooft–Veltman [B33]; 't Hooft MS [B34];
                       MSbar [B35]; Gross–Wilczek/Politzer [B36];
                       Bjorken/Callan–Gross [B37]; Kadanoff [B38];
                       Wilson RG [B39]; Wilson–Kogut [B40];
                       Callan–Symanzik/Coleman–Weinberg [B41];
                       Weinberg EFT [B42]; Wilson OPE [B43];
                       Adler–Bardeen [B44]; 't Hooft instantons [B45];
                       Callan–Dash–Harish-Chandra [B46]; BPST [B47];
                       't Hooft–Polyakov [B48]; Julia–Zee [B49];
                       Bogomolny [B50]; Nielsen–Olesen [B51]; Gribov [B52];
                       Dirac monopole [B53]; Laporta [B55]; BPZ [B56];
                       WZW [B57]; c-theorem [B58]; Witten TQFT [B59];
                       Kitaev [B60]; Wen [B61]; Lamb–Retherford [B62];
                       Kusch–Foley [B63]; Breidenbach [B64]; Higgs [B65];
                       muon g-2 [B66]; PDG [B67];
                       textbooks: Bjorken–Drell [B68], Feynman–Hibbs [B69],
                       Itzykson–Zuber [B70], Ramond [B71],
                       Greiner–Reinhardt [B72], Peskin–Schroeder [B73],
                       Weinberg QTF I–III [B74], Srednicki [B75],
                       Zinn-Justin [B76], Zuber [B77], Coleman [B78],
                       Aitchison–Hey [B79], Kleinert [B80], Cardy [B81],
                       Cardy CFT [B82], Di Francesco [B83], Ginsparg [B84],
                       Wen [B85]; histories: Kragh [B86], Schweber [B87];
                       reviews/institutional: HEPData [B88], INSPIRE [B89],
                       PDG online [B90], lattice collaborations [B91],
                       arXiv [B92], Collins/ Sterman [B93], RMP reviews [B94],
                       contemporary reviews [B95]
EQUATIONS DOCUMENTED:  Noether current j^μ = Σ(∂L/∂(∂_μφ))δφ − T^{μν}δx_ν;
                       Euler–Lagrange ∂L/∂φ − ∂_μ(∂L/∂(∂_μφ)) = 0;
                       Hamiltonian density ℋ = πφ̇ − L; Poisson brackets
                       {φ,π}_PB = δ³; canonical CCR [φ(x),π(y)]=iδ³;
                       fermion anticommutator {ψ,ψ̄}=i(γ^μ∂_μ+m)δ³;
                       interaction-picture S = T exp(−i∫H_I dt); Dyson series;
                       light-front coordinates x^±, p^±, mass shell
                       2p^+p^- − p_⊥² = m²; generating functional
                       Z[J] = ∫𝒟φ e^{i(S+Jφ)/ℏ}; connected W[J] = −iℏ ln Z[J];
                       effective action Γ = W − ∫Jφ_cl; Schwinger–Dyson
                       equations; coherent states |α⟩ = e^{−|α|²/2}e^{αa†}|0⟩;
                       Grassmann Gaussian ∫dθdθ̄ e^{−θ̄Aθ} = A;
                       instanton number ν = (1/32π²)∫εFF̃ (integer);
                       theta-vacuum |θ⟩ = Σ e^{inνθ}|ν⟩; BPS bound;
                       anomaly ∂_μj^μ_5 = (e²/16π²)εFF̃;
                       π⁰→γγ width Γ = α²m_π³/(64π³f_π²) ≈ 7.76 eV;
                       Matsubara frequencies ω_n = 2πn/βℏ (bosons),
                       (2n+1)π/βℏ (fermions); Clifford algebra
                       {γ^μ,γ^ν} = 2η^{μν}; Lorentz reps (j₁,j₂)
IMPORTANT CONCEPTS ESTABLISHED: global vs local symmetries; Noether currents;
                       gauge orbits and Gribov ambiguity [B52];
                       spontaneous symmetry breaking and order parameters;
                       Goldstone modes; discrete symmetries C/P/T/CP/CPT;
                       CPT theorem; internal symmetry groups U(1)_Y, SU(2)_L,
                       SU(3)_c, flavor SU(3)_f, chiral SU(N_f)_L×SU(N_f)_R;
                       canonical quantization and equal-time CCR/anticommutators;
                       light-front quantization and kinematic/dynamical
                       generators; path-integral quantization; generating
                       functionals; coherent states; Grassmann variables;
                       Schwinger–Dyson equations; effective action and 1PI;
                       axiomatic Wightman/OS and Haag–Kastler approaches;
                       Haag's theorem; UV divergences and regularization;
                       renormalization conditions; on-shell vs MS/MSbar;
                       beta functions and anomalous dimensions; fixed points;
                       Wilsonian RG; matching and power counting;
                       Callan–Symanzik equation; anomalies and anomaly
                       cancellation; instanton number and theta vacuum;
                       solitons vs instantons; BPS bounds; index theorem;
                       EFT philosophy; OPE and Wilson coefficients;
                       operator mixing; factorization theorems; parton
                       distributions; light-cone expansion; DIS structure
                       functions; sum rules; dispersion relations; crossing;
                       unitarity; optical theorem; imaginary-time/Matsubara
                       formalism; lattice gauge theory; strong-coupling
                       expansion; semiclassical methods; resurgence/
                       transseries; terminology and misconception catalog
FIGURES DOCUMENTED:    Figure 3.2 — RG flow diagram in coupling space
                       (described); Figure 3.3 — vacuum landscape and
                       soliton-vs-instanton comparison (described);
                       (carried: Figure 2.2, 2.3, 3.1 from prior installments)
WORKED EXAMPLES:       π⁰→γγ decay width Γ = α²m_π³/(64π³f_π²) ≈ 7.76 eV
                       with unit check (GeV→eV) and lifetime τ ≈ 8.5e-17 s
                       matching PDG; (carried: Schwinger term, QCD beta
                       function, running α from Inst-02)
CROSS-REFERENCES CREATED: D20 (QM), D16 (relativity), D07 (stat mech/critical
                       phenomena), D22 (phenomenology), D25 (foundations),
                       D26–D30 (condensed matter), D33 (cosmology),
                       D42 (computation), D46/D47 (frontiers), D03 (math)
UNRESOLVED RESEARCH QUESTIONS: muon g−2 tension (Level C/D); W mass (Level C/D);
                       lattice-vs-dispersive HVP (Level C/D); strong-CP
                       problem; Yang-Mills mass gap (deferred to Parts 11–13);
                       Gribov ambiguity implications (deferred to Part 10);
                       resurgence/transseries frontier status (Level C/D);
                       axiomatic existence of interacting 4D QFTs
KNOWN ERRORS REQUIRING REVIEW: none identified; bibliographic keys B68–B95 used
                       per plan/BIBLIOGRAPHY.md numbering
EXACT NEXT GENERATION TASK: Write PHYS-D21-Inst-04.md — complete Part 4
                       (§§4.3.3–4.11: effective action/1PI vertices, gauge
                       fixing/Faddeev–Popov ghosts/BRST/Kugo–Ojima, propagators
                       and Green functions, gauge theory mathematics,
                       perturbation theory and Feynman rules, renormalization
                       mathematics, RG and EFT mathematics, topology and
                       nonperturbative mathematics, statistical/finite-T field
                       theory, numerical QFT at concept level) then begin
                       Part 5 Part A (§§5.1–5.2 opening: field equations and
                       classical Lagrangians; quantization equations) per
                       TOC allocation (~7,000 words planned for Inst-04).
```
