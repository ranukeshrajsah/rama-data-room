---
title: "PHYSICS DOMAIN 16 — SPECIAL RELATIVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D16-special-relativity/installments/PHYS-D16-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D16
department: "IV — Modern Physics and Relativity"
domain_number: 16
domain_title: Special Relativity
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~7,000 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 (of 9 planned; see continuity record)"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Algebra, trigonometry, vectors and matrices, differential"
---
# PHYSICS DOMAIN 16 — SPECIAL RELATIVITY

```
DOCUMENT ID:            PHYS-D16
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          16
DOMAIN TITLE:           Special Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~7,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 9 planned; see continuity record)
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Algebra, trigonometry, vectors and matrices, differential
                        calculus, basic ODEs, elementary hyperbolic functions
PRIMARY SUBJECTS:       Minkowski spacetime, Lorentz transformations, relativistic
                        kinematics and dynamics, relativistic electrodynamics,
                        Lorentz/Poincaré group, experimental tests, causality
RELATED DOMAINS:        PHYS-D01 (Newtonian limit), PHYS-D03 (tensor/GF machinery),
                        PHYS-D07 (statistical mechanics), PHYS-D08 (relativistic
                        fluids), PHYS-D11/D12 (electrodynamics), PHYS-D17 (GR),
                        PHYS-D20/D21 (relativistic QM/QFT), PHYS-D22 (particle physics),
                        PHYS-D23 (mass–energy), PHYS-D33 (cosmology), PHYS-D34/D35
                        (jets, GWs), PHYS-D36 (relativistic plasma), PHYS-D46 (QG)
MATHEMATICAL REQUIREMENTS: Hyperbolic functions, tensor index notation, Lorentz
                        group basics, ODEs for accelerated motion
EXPERIMENTAL REQUIREMENTS: None assumed; SR-specific experiments documented in Part 8
PRIMARY SOURCES:        Einstein 1905 (Ann. Phys. 17, 891); Einstein 1905 (Ann. Phys.
                        18, 639); Poincaré 1905/1906; Minkowski 1908; Lorentz
                        (Theory of Electrons 1916; Electromagnetic phenomena…
                        1904); Voigt 1887; FitzGerald 1889; Michelson–Morley 1887
SECONDARY SOURCES:      Rindler; Taylor & Wheeler; Resnick; French; Misner–Thorne–Wheeler;
                        Landau–Lifshitz CMF; Schutz; Miller; Pais; Stachel; Darrigol;
                        Whittaker; Norton; Galison; Janssen–Renn; PDG; CODATA 2022;
                        BIPM SI 9th ed.
KNOWN LIMITATIONS:      Installments 4–9 pending; Parts 6–15 incomplete (Parts 4
                        and 5 complete)
NEXT INSTALLMENT:       PHYS-D16-Inst-04.md (Part 6 Theoretical Frameworks: postulate,
                        Lorentz–Poincaré, Minkowski geometric, tensor, k-calculus,
                        pedagogical formulations)
```

**Installment:** 03 · **Parts covered:** Part 4 §§4.1–4.7 (Mathematical Foundations — §4.8 numerical methods deferred to D42 per plan) and Part 5 §§5.1–5.6 (Fundamental Laws, Principles & Equations, complete including equation catalog) · **Evidence classification:** Level A where applicable.

*Continuity note: Part 3 introduced the vocabulary (events, β/γ/rapidity, interval, four-vectors, invariant mass) at the definition level. Part 4 now builds the working machinery — index calculus, explicit matrices, group structure, light-cone coordinates, invariant-mass kinematics, tensor calculus for EM, and the hyperbolic-motion ODE. Part 5 then states the operative laws and catalogs equations with validity and evidence tags. No content repeats Inst-02 except where a definition is needed in situ; all formulas use signature (+ − − −) as fixed in §3.5.1.*

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Prerequisite: Parts 1–3 vocabulary; multivariable calculus; matrix algebra. The goal is operational fluency: by the end of Part 4 the reader can transform any Lorentz-covariant quantity between inertial frames and construct every invariant of the theory.)*


![PHYS-D16 Special Relativity: Relativistic γ and contraction vs β=v/c](assets/plots/lorentz.png) <!-- asset:PHYS-D16-lorentz.png -->
## 4.1 4-vector notation and the Minkowski metric

### 4.1.1 Index notation; raising and lowering; Einstein summation

**Definition.** Greek indices μ, ν, ρ, σ ∈ {0,1,2,3} label spacetime components; Latin indices i, j, k ∈ {1,2,3} label purely spatial components. A *contravariant* vector A^μ has components transforming as coordinates do under Lorentz transformations: A′^μ = Λ^μ_{\ ν} A^ν. The *covariant* vector A_μ = η_{μν} A^ν is obtained by *lowering* the index with the metric; conversely A^μ = η^{μν} A_ν with η^{μν} = η_{μν} = diag(1, −1, −1, −1) (the metric is its own inverse in flat spacetime). **Einstein summation convention:** a repeated index appearing once upper and once lower is summed automatically — A^μ B_μ ≡ Σ_μ A^μ B_μ. Repeated upper–upper or lower–lower pairs are *not* summed and are a notational error. **Meaning.** Index position encodes transformation character; the inner product A·B = A^μ B_μ = η_{μν} A^μ B^ν is the unique scalar built from two vectors and is Lorentz-invariant. **Validity.** All of SR and, with η → g_{μν}, all of GR (D17; conventions in Wald B43, Schutz B33). **Illustration.** The spacetime interval of a finite separation is Δs² = η_{μν} Δx^μ Δx^ν = c²Δt² − Δ**x**²; the four-momentum norm is p² = p^μ p_μ = (E/c)² − **p**². **Misconception.** "You can contract any two indices." Only one upper and one lower may be summed; A^μ A^μ is meaningless. (See Inst-02 §3.7, items 8, 14.)

### 4.1.2 Metric signature (+ − − −) and conversion from (− + + +)

**Definition.** This corpus fixes η_{μν} = diag(+1, −1, −1, −1). Many standard texts — notably Misner–Thorne–Wheeler [D16-B31] and Landau–Lifshitz [D16-B32] — use η_{μν} = diag(−1, +1, +1, +1); the conventions differ by multiplying the time component by i, so all norms flip sign: p² = +m²c² here, −m²c² there. **Meaning.** Signature is conventional; what matters is invariance under Lorentz transformations and the fixed (−) on all three spatial directions. **Validity.** Purely notational; every equation here assumes (+ − − −). **Illustration.** A timelike vector has A·A > 0 in this convention, < 0 in MTW's; a null vector has A·A = 0 in both. **Misconception.** "The signature choice changes the physics." It cannot — physical observables are signature-independent.

### 4.1.3 Inner products and invariants

**Definition.** For any two four-vectors, A·B = η_{μν}A^μB^ν = A⁰B⁰ − **A**·**B** is a Lorentz scalar. The self-inner-product A² = A·A classifies vectors: timelike (A² > 0), null (A² = 0), spacelike (A² < 0) — the direct generalization of the event-separation classification in §3.2.2 to arbitrary vectors. **Meaning.** Invariants are the frame-independent content of SR; every conservation law and particle property is ultimately an inner product. **Validity.** Flat spacetime; extends to curved spacetime with η → g_{μν}. **Illustration.** For the four-momentum, p² = m²c² is the invariant that defines rest mass; for a photon k² = 0; for the four-velocity u² = c² (§4.5.1). **Misconception.** "An invariant must be a single number." A·B for fixed reference vectors is invariant; even components like (E, **p**) transform, but combinations built from inner products do not.

## 4.2 Lorentz transformations

### 4.2.1 Boost matrices Λ^μ_{\ ν}(β)

**Definition.** A boost along x with rapidity φ (β = tanh φ, γ = cosh φ) is the matrix

Λ(φ) = [[γ, −γβ, 0, 0], [−γβ, γ, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]

with ct the 0-component; for a general boost velocity **v** the matrix generalizes with γ on the diagonal blocks, −γ**v**/c off-diagonal, and (γ−1)**v**_i**v**_j/v² in the spatial block (plus an identity term). The inverse is Λ(−φ) = Λ(φ)ᵀ = Λ(φ)⁻¹. Composition of two collinear boosts adds rapidities: Λ(φ₁)Λ(φ₂) = Λ(φ₁+φ₂). **Meaning.** The boost is the workhorse transformation; its hyperbolic form is why rapidity linearizes velocity composition. **Validity.** Inertial frames related by constant **v**; |β| < 1 for physical frames (a frame moving at c would require infinite γ). **Illustration.** Two successive boosts β₁ = 0.6 (φ₁ ≈ 0.693), β₂ = 0.8 (φ₂ ≈ 1.099): Λ(φ₁)Λ(φ₂) = Λ(1.792), giving β_tot = tanh(1.792) ≈ 0.946 — identical to the velocity-addition result of Inst-02 §3.8. The matrix product, not the velocities, is the correct composition law. **Misconception.** "Boosts in different directions commute." Only collinear boosts do; non-collinear boosts differ by a rotation — the Wigner rotation (§4.3.2, Part 10 §10.2.1).

### 4.2.2 General Lorentz transformation; rotations; parity; time reversal

**Definition.** The general proper orthochronous Λ ∈ SO⁺(1,3) decomposes (non-uniquely) as Λ = R₂ B R₁ with R_i ∈ SO(3) and B a boost. Beyond SO⁺(1,3) sit the discrete components of O(1,3): spatial inversion P: (t, **x**) → (t, −**x**) and time reversal T: (t, **x**) → (−t, **x**), both with det Λ = −1; PT is proper orthochronous. **Meaning.** SO⁺(1,3) is the physical symmetry of SR proper; P and T are symmetries of classical electrodynamics but are violated individually by the weak interaction (→ D22), while PT remains exact in local QFT. **Validity.** Group statements Level A; physical status of P/T depends on the interaction sector. **Illustration.** The boost law E′_⊥ = γ(E_⊥ + **v** × **B**) is a tensor transformation (§4.6.2), not a rotation in any ordinary sense. **Misconception.** "Every Lorentz transformation is a boost." Rotations, P, T, and their products are all Lorentz transformations.

### 4.2.3 Rapidity: additive composition; the rapidity plane

**Definition.** Rapidity φ = artanh β = ½ ln[(1+β)/(1−β)] satisfies tanh φ = β, cosh φ = γ, sinh φ = γβ, and 1 − β² = sech²φ. Rapidity is additive under collinear boost composition (φ₁ ⊕ φ₂ = φ₁ + φ₂), whereas velocities obey the non-linear u = (u′+v)/(1+u′v/c²). **Meaning.** Rapidity is the *angle* of hyperbolic rotation in the (ct, x) plane — the exact analogue of the rotation angle in Euclidean geometry. This is not a metaphor: the Lorentz boost is literally a hyperbolic rotation preserving the Minkowski metric exactly as SO(2) rotations preserve the Euclidean metric. **Validity.** All inertial boosts; for general **v**, use rapidity vector **φ** = φ **v**/v with |φ| = artanh|β|. **Illustration.** In the (ct, x) plane, lines of constant rapidity are hyperbolas ct² − x² = const; a boost rotates a vector along its hyperbola. The rapidity of a particle accelerated uniformly from rest is φ(τ) = aτ/c — the proper-time derivative of rapidity is the proper acceleration divided by c (§4.7.2). **Misconception.** "Rapidity is just a clever velocity variable." It is the Lie-algebra coordinate of the boost — it makes the group composition law trivial and exposes c as the boundary φ → ∞.

## 4.3 Group theory of the Lorentz group

### 4.3.1 O(1,3) structure; connected components; SO⁺(1,3)

**Definition.** The Lorentz group O(1,3) = {Λ : ΛᵀηΛ = η} has four connected components distinguished by det Λ = ±1 and the sign of Λ⁰₀: (++) proper orthochronous SO⁺(1,3); (−+) proper non-orthochronous (T); (+−) improper orthochronous (P); (−−) improper non-orthochronous (PT). SO⁺(1,3) is the identity component — the only one continuously connected to the identity and the only one generated by boosts and rotations alone. **Meaning.** Only SO⁺(1,3) is a candidate symmetry of *all* physics; the discrete sectors enter through parity and time-reversal questions. In QFT, unitary irreducible representations of the *double cover* SL(2,ℂ) ≅ Spin⁺(1,3) classify particles (mass, spin, helicity → D21/D22). **Validity.** Pure group theory — Level A; physical consequences depend on the dynamics. **Illustration.** Any proper orthochronous Λ can be reached from I by a continuous path Λ(s); no path connects I to P or T within O(1,3) — they are discrete jumps. **Misconception.** "The Lorentz group is connected like SO(3)." It is not; the identity component SO⁺(1,3) is, but the full O(1,3) has four pieces.

### 4.3.2 Lie algebra so(1,3); boost and rotation generators

**Definition.** The Lie algebra so(1,3) consists of 4×4 real matrices M with Mᵀη + ηM = 0, spanned by six generators: three rotation generators J_i (spatial rotations about axes i, ordinary antisymmetric matrices) and three boost generators K_i (hyperbolic "rotations" mixing ct with x_i). A general element is ω^{μν} J_{μν} with J_{μν} = −J_{νμ}; explicitly J_i corresponds to ε_{ijk}J_{jk}/2-type entries and K_i to the (0,i) blocks. The commutation relations are

[J_i, J_j] = ε_{ijk} J_k,   [J_i, K_j] = ε_{ijk} K_k,   [K_i, K_j] = −ε_{ijk} J_k.

The minus sign in the last relation — boosts generate rotations — is the algebraic origin of the Wigner rotation / Thomas precession (Part 10 §10.2.1). **Meaning.** The Lie algebra is the local, infinitesimal version of the group; its Casimir invariants (next subsection) label representations. **Validity.** Exact; the exponentiation exp(ω^{μν}J_{μν}) produces finite transformations. **Illustration.** A finite boost is exp(φ K_x); expanding, cosh φ and sinh φ appear as the even and odd powers — this is *why* hyperbolic functions, not circular ones, govern boosts. **Misconception.** "Boosts commute like rotations about different axes." [K_i, K_j] ≠ 0 — non-collinear boosts do not commute; this is why the order of non-collinear boosts matters.

### 4.3.3 Casimir invariants; relation to mass and spin

**Definition.** The Casimir operators of so(1,3) commute with all generators; the quadratic Casimir, built from rotation and boost generators, takes on an irreducible representation the value related to m² — for the translation part of the Poincaré algebra, P_μP^μ = m²c². The full Poincaré algebra has a second Casimir, W_μW^μ built from the Pauli–Lubanski pseudovector, giving spin s(s+1)ℏ². **Meaning.** Casimirs label particles: every elementary particle in QFT is an irreducible Poincaré representation fixed by (m, s); SR's invariant p² = m²c² is the kinematic shadow of the first Casimir. **Validity.** Exact mathematics (Rindler B37; Ungar B40); the spin interpretation requires quantum theory (D21/D22). **Illustration.** The electron is the (m_e, s = ½) representation; the photon is (m = 0, s = 1, helicity ±1). **Misconception.** "p² = m²c² is just a kinematic identity." In the Poincaré-algebra context it is a Casimir eigenvalue — the deepest reason mass is frame-invariant.

## 4.4 Spacetime diagrams as mathematical objects

### 4.4.1 Light-cone coordinates (u, v)

**Definition.** In the (ct, x) plane define u = ct − x and v = ct + x — coordinates constant along light rays moving in the ∓x directions. Then ds² = c²dt² − dx² = du dv. **Meaning.** Light-cone coordinates make the causal structure manifest: the light cone is the coordinate cross u = 0 or v = 0, the timelike interior has uv > 0, the spacelike exterior uv < 0. **Validity.** Exact linear change of coordinates; standard tool for radiation problems (→ D12; Taylor–Wheeler B28). **Illustration.** A photon emitted at the origin traveling +x has u = 0 identically — its worldline is a coordinate line. **Misconception.** "u and v are just rotated axes." They are *null* coordinates — the metric in (u,v) is off-diagonal du dv; boosts act multiplicatively (§4.4.2).

### 4.4.2 Lorentz transformations as hyperbolic rotations in (u, v)

**Definition.** Under a boost of rapidity φ, light-cone coordinates transform as u′ = e^{−φ} u, v′ = e^{φ} v — a *scale* transformation, not a rotation. Equivalently, in (ct, x) the boost is the hyperbolic rotation x′ = x cosh φ − ct sinh φ, ct′ = ct cosh φ − x sinh φ. **Meaning.** This dual description is the cleanest statement of SR geometry: in Cartesian spacetime boosts are hyperbolic rotations preserving ct² − x²; in light-cone coordinates the same boost is a rescaling preserving uv. The invariant hyperbola ct² − x² = const is the orbit of a boost — the analogue of a circle under rotation. **Validity.** Exact for all finite φ (|β| < 1). **Illustration.** An event on the hyperbola ct² − x² = (1 s)² stays on it under any boost; only its coordinates change. This is why proper time is the hyperbolic arc length. **Misconception.** "A boost 'rotates' spacetime like a spatial rotation." It preserves the *Minkowski* length, not the Euclidean one — circles become hyperbolas.

### 4.4.3 Worldline geometry; rapidity as hyperbolic angle

**Definition.** A timelike worldline has tangent vector u^μ = dx^μ/dτ normalized u² = c². The *proper velocity* is the spatial part of u^μ/c; for inertial motion u^μ = (γc, γ**v**) with |**v**| < c. The rapidity of a particle is the hyperbolic angle between its worldline and the ct-axis: tanh φ = |**v**|/c. For a uniformly accelerated particle, the worldline is a hyperbola ct² − x² = (c²/a)² and rapidity grows linearly with proper time: φ = aτ/c. **Meaning.** The worldline's geometric invariants — its length (proper time), its tangent's norm, its hyperbolic angle — *are* the physics. There is no separate "dynamics" hidden behind the geometry for free particles; dynamics enters through the mass and forces. **Validity.** Flat spacetime, classical particles; extended bodies require the stress-energy tensor (§4.5, §10.3). **Illustration.** A particle at rest has worldline along ct (φ = 0); after accelerating at proper acceleration a for proper time τ it has rapidity aτ/c and coordinate speed c tanh(aτ/c) — approaching but never reaching c. **Misconception.** "Proper velocity γ**v** can exceed c." It can — the spatial part of u^μ is γ**v** = c sinh φ, unbounded — but the *coordinate* velocity **v** = c tanh φ is always < c. The distinction is coordinate vs. proper velocity (§3.2.1).

**Figure 4.1 — A boost as a hyperbolic rotation; light-cone coordinates.** Two panels. *Left:* the (ct, x) plane with axes ct (vertical) and x (horizontal). Draw the light cone of the origin (45° lines ct = ±x), the invariant hyperbola ct² − x² = (1 s)² through a point P on the +ct axis, and show P moving along its hyperbola under boosts of increasing φ = 0, 0.7, 1.4 (corresponding to β = 0, 0.6, 0.89) — the orbit stays on the hyperbola while its ct and x coordinates trade off. Also draw a second hyperbola ct² − x² = −(1 s)² in the spacelike region for contrast. *Right:* the same physics in light-cone coordinates (u = ct − x horizontal, v = ct + x vertical): the boost becomes the multiplicative rescaling u′ = e^{−φ}u, v′ = e^{φ}v, shown as a point sliding along rectangular hyperbolas uv = const; the light cone collapses to the coordinate cross u = 0 / v = 0. The figure makes visible that "rotation" in spacetime preserves Minkowski length, not Euclidean length — circles become hyperbolas, and the rapidity φ is the hyperbolic angle swept.

## 4.5 Relativistic dynamics mathematics

### 4.5.1 4-velocity normalization u^μ u_μ = c²; proper-time derivative

**Definition.** The four-velocity is u^μ = dx^μ/dτ; since dτ = ds/c, differentiation of ds² gives u^μ u_μ = c² identically — the four-velocity is a unit timelike vector of fixed norm c. In components u^μ = (γc, γ**v**); the spatial part is the proper velocity, the time part γc. The proper-time derivative of any four-vector is dA^μ/dτ = γ dA^μ/dt. **Meaning.** u² = c² is why all relativistic dynamics formulas contain γ; the Minkowski force is F^μ = dp^μ/dτ (§5.4.4). **Validity.** All massive particles; photons have no proper time and use an affine parameter instead. **Illustration.** For β = 0.6 (γ = 1.25), u^μ = (1.25c, 0.75c, 0, 0): u²/c² = 1.5625 − 0.5625 = 1. ✓ **Misconception.** "Four-velocity is just (c, **v**)." It is (γc, γ**v**) — the γ factors are forced by the normalization.

### 4.5.2 4-momentum conservation; invariant mass of systems

**Definition.** The four-momentum is p^μ = m u^μ = (E/c, **p**) with E = γmc², **p** = γm**v**; its norm p² = m²c² defines the invariant (rest) mass. For a *system* of particles, total P^μ = Σ p_i^μ and the invariant mass of the system is M²c⁴ = P^μP_μ = (ΣE_i)²/c² − |Σ**p**_i|² — which is *not* Σm_i²c⁴ except in the center-of-momentum frame where **P** = 0 and M = ΣE_i/c². **Meaning.** Invariant mass is the frame-independent measure of "how much stuff" is in a system including internal kinetic energy; it is conserved in isolated systems and is the quantity measured as the mass of a resonance peak (→ D22). **Validity.** Exact for classical systems; in QFT the invariant mass of a state is the eigenvalue of P_μP^μ. **Illustration.** Two photons each of energy E emitted back-to-back have total **P** = 0 and invariant mass M = 2E/c² — a photon pair can have nonzero invariant mass even though each photon is massless. See worked example §4.5.3. **Misconception.** "The mass of a system is the sum of its parts' masses." Only in the CM frame with negligible internal energy; generally M²c⁴ = (ΣE)² − |Σ**p**c|² includes relative-motion energy.

### 4.5.3 Two-body kinematics; CM frame; Mandelstam-style invariants

**Definition.** For a two-body system, the *center-of-momentum (CM) frame* has **P** = **p**₁ + **p**₂ = 0 and moves at **V** = **P**c²/E_total; in it the particles have equal and opposite momenta with |**p***|²c² = [M² − (m₁+m₂)²][M² − (m₁−m₂)²]/(4M²). *Mandelstam invariants* s = (p₁+p₂)², t = (p₁−p₃)², u = (p₁−p₄)² label 2→2 reaction kinematics as the three independent Lorentz scalars. **Meaning.** CM-frame kinematics reduces every two-body problem to one-dimensional conservation; invariant masses of decay products are the observables of collider physics. **Validity.** Exact classical relativistic kinematics; quantum phase space is D22 (PDG B45). **Illustration.** In e⁺e⁻ → μ⁺μ⁻ at √s = 10.58 GeV, each muon has |**p**| = √s/2 ≈ 5.29 GeV/c in the CM frame. **Misconception.** "The CM frame is just the lab frame." Fixed-target collisions waste most energy on CM motion — why colliders are preferred.

**Worked example 4.1 — Invariant mass of a two-photon system.** Two photons have lab energies E₁ = 60 GeV, E₂ = 80 GeV with angle θ = 60° between them. Since |**p**_i|c = E_i, M²c⁴ = (E₁+E₂)² − |**p**₁+**p**₂|²c² = 2E₁E₂(1 − cosθ) = 2(60)(80)(0.5) = 4800 GeV², so Mc² = √4800 ≈ 69.3 GeV. This is exactly the invariant-mass reconstruction used to find resonances (π⁰ → γγ, Higgs → γγ): M is frame-independent, so it identifies the parent particle regardless of boost. *Level A* kinematics; application → D22/D34.

## 4.6 Electromagnetic tensor calculus

### 4.6.1 F^{μν} construction from potentials; Maxwell equations covariant form

**Definition.** The electromagnetic four-potential is A^μ = (φ/c, **A**); the field-strength tensor is the antisymmetric rank-2 tensor F^{μν} = ∂^μ A^ν − ∂^ν A^μ, with components F^{0i} = −E_i/c·(sign per convention) and F^{ij} = −ε_{ijk}B_k (up to conventional sign flips — the invariant content is fixed). Its covariant form in SI units gives the two Maxwell equations as

∂_μ F^{μν} = μ₀ J^ν,    ∂_[μ F_{νρ]} = 0

(the second is the Bianchi identity — no magnetic monopoles). The Lorentz force law is dp^μ/dτ = q F^{μν} u_ν. **Meaning.** Tensor form makes Lorentz covariance manifest: all quantities are tensors, so the equations hold in one inertial frame iff they hold in all; the 3-vector Maxwell equations are components of the first tensor equation. **Validity.** Classical electrodynamics; exact — Level A. **Illustration.** ∇·**B** = 0 and ∇×**E** = −∂**B**/∂t are components of the Bianchi identity, automatic in potential form. **Misconception.** "Maxwell's equations need fixing under SR." They are *already* Lorentz-covariant — Einstein's 1905 result.

### 4.6.2 Field transformations as Lorentz transformation of a tensor

**Definition.** Under a boost **v**: E′_∥ = E_∥, B′_∥ = B_∥, **E′**_⊥ = γ(**E**_⊥ + **v** × **B**), **B′**_⊥ = γ(**B**_⊥ − **v** × **E**/c²) (SI units) — the components of the Lorentz transformation of F^{μν}. The field invariants are **E**·**B** and E² − c²B² (up to conventional normalization). **Meaning.** "Electric" and "magnetic" are frame-dependent decompositions of a single tensor; a pure **E** in one frame has both **E** and **B** in another — SR's deepest unification of electromagnetism. **Validity.** Exact; the invariants are frame-independent. Level A. **Illustration.** A capacitor at rest has **B** = 0; moving at **v**, it acquires **B**′ = −γ**v** × **E**/c². **Misconception.** "E and B transform independently." They are components of one tensor — boosting **E** generates **B** unless **E** ∥ **v**.

## 4.7 Calculus needs

### 4.7.1 Hyperbolic functions; rapidity calculus

**Definition.** The calculus of SR runs on hyperbolic functions: cosh φ = γ, sinh φ = γβ, tanh φ = β; addition formulas reproduce velocity addition; artanh β = ½ ln[(1+β)/(1−β)] converts measured velocities to rapidity. **Meaning.** Every boost computation is hyperbolic trigonometry; rapidity linearizes velocity composition. **Validity.** Exact; standard numerical functions (Ungar B40). **Illustration.** The boost matrix's cosh/sinh entries are the even/odd powers of the Lie-algebra generator exponentiated — hyperbolic functions are forced by the (−) signature. **Misconception.** "Hyperbolic functions are exotic." They are the trigonometry of Minkowski space — as natural there as circular functions are in Euclidean space.

### 4.7.2 ODEs for accelerated motion (hyperbolic motion, Rindler — preview)

**Definition.** A particle under constant *proper* acceleration a has the hyperbolic worldline x² − c²t² = −(c²/a)², with rapidity φ = aτ/c growing linearly in proper time and coordinate speed v(t) = at/√(1 + a²t²/c²) → c asymptotically. Rindler coordinates covering the right wedge of spacetime make this exact; the horizon at x = ct bounds the accelerated observer's causal access. **Meaning.** Hyperbolic motion is the unique constant-proper-acceleration solution, the classical prototype of uniform acceleration in GR (→ D17), and the resolution mechanism of the twin paradox (Part 7 §7.2.3). **Validity.** Classical SR; the horizon is a coordinate artifact, not a singularity (Rindler B27; D'Inverno B42). **Illustration.** A rocket at a = 9.8 m/s² reaches β = 0.9 after τ = (c/a) artanh(0.9) ≈ 1.04 y ship time — but ~2.4 y Earth time. **Misconception.** "Constant coordinate acceleration is possible forever." It is not — only *proper* acceleration can be constant; coordinate acceleration → 0 as v → c.

### 4.8 Numerical methods — deferred

Per the plan allocation, relativistic numerical methods (event reconstruction, four-vector fitting, phase-space integration) are deferred to D42 (computational physics). The analytic machinery above suffices for all of Parts 5–10.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(This part states the operative laws of SR in their final form. Where a law was motivated historically in Part 2 or defined verbally in Part 3, here it is stated precisely with validity conditions, evidence level, and Newtonian-limit check. §5.6 contains the master equation catalog.)*

## 5.1 The two postulates

### 5.1.1 Principle of relativity

**Statement.** The laws of physics take the same form in all inertial frames of reference; no inertial frame is preferred. Equivalently: the outcome of any local experiment performed entirely within an inertial frame is independent of the frame's uniform velocity. **Meaning.** This is the *symmetry* postulate — it demands that physical laws be Lorentz-covariant, i.e., expressible in terms of Lorentz scalars and tensors. It is what makes "moving" and "stationary" physically indistinguishable for inertial observers. **Validity.** Inertial frames in flat spacetime; fails for accelerating frames (→ D17) and is modified by gravity. Level A (symmetry principle; empirical content tested via Lorentz-invariance experiments Part 8, SME constraints → D25/D46). **Illustration.** A light clock, a particle decay, and a Maxwell-equation solution give identical results whether the apparatus is "at rest" or moving at 0.999c — provided all measurements are made within the moving frame. **Misconception.** "The principle says all frames are equivalent for all physics." It is restricted to *inertial* frames and *local* experiments; accelerating observers and gravity break it (GR repairs this with the equivalence principle).

### 5.1.2 Constancy of the speed of light in vacuum

**Statement.** Light propagates in vacuum with speed c independent of the motion of source or observer; c is the same in all inertial frames. **Meaning.** The *kinematic* postulate — it fixes the space–time conversion factor and forces the Lorentz (not Galilean) transformation; with §5.1.1 it uniquely determines SR. **Validity.** Vacuum; media phase/group velocities differ without contradiction. Level A (Michelson–Morley B11; modern cavity tests B14, B19, B20 to 10⁻¹⁷; c exact by SI definition since 1983, B48). **Illustration.** A photon from a receding source at β = 0.9 is still measured at c — its frequency redshifts but its speed does not. **Misconception.** "c is the speed of light, so the postulate is about light." c is the invariant speed of *any* massless excitation and the causal bound (§3.7 item 23).

**Derivation note.** Einstein's 1905 derivation (Inst-01 §2.6.1) obtains Λ(φ) from the two postulates plus light-signal simultaneity; Poincaré's group-based derivation (1905–06, B3–B4) and Lorentz's dynamical derivation are treated in Part 6.

## 5.2 Transformation laws

### 5.2.1 Lorentz transformation equations (boost along x)

**Statement.** For frames S and S′ in relative motion v along x (S′ moves at +v as seen from S): ct′ = γ(ct − βx), x′ = γ(x − βct), y′ = y, z′ = z. Inverse: same with β → −β; general **v** uses the matrix of §4.2.1. **Meaning.** These four equations are the complete kinematic content of SR — every phenomenon in Part 7 follows from them. **Validity.** Inertial frames, |β| < 1. Level A (the defining symmetry; cavity/clock tests B14, B19, B20, B21). **Newtonian limit:** γ ≈ 1 + β²/2 gives the Galilean transformation plus O(v²/c²) corrections. ✓ **Illustration.** Inst-01 §2.8 worked β = 0.8 (γ = 5/3).

### 5.2.2 Velocity addition formula; aberration formula

**Statement.** Collinear velocity addition: u = (u′ + v)/(1 + u′v/c²). General form (§3.4.3): **u** = [**u′**_∥ + γ**v** + **u′**_⊥/γ]/(1 + **u′**·**v**/c²). Aberration: cos θ′ = (cos θ − β)/(1 − β cos θ) for light direction θ in S, θ′ in S′ moving at +v along x. **Meaning.** Velocity addition enforces c as a fixed point of the composition law; aberration is the transformation of the direction of a null ray — the relativistic beaming/headlight effect. Both follow directly from applying Λ to the relevant four-vectors (velocity = spatial/time ratio of dx^μ; photon direction = spatial/temporal ratio of k^μ). **Validity.** Inertial frames; exact for all |u′|, |v| < c; aberration applies to light (and kinematically to any signal direction). Level A (Einstein 1905 B1; modern tests B14, B20). **Newtonian limit:** u → u′ + v + O(v²/c²); aberration → classical stellar aberration (Bradley 1728) which is already the first-order term. ✓ **Illustration.** Inst-02 §3.8 worked β = 0.6, u′ = 0.8c → u ≈ 0.946c.

## 5.3 Kinematic laws

*(Each law states the measurable effect, its formula, and its origin. Full phenomenological treatment — derivations, paradoxes, diagrams — is Part 7; here the laws are cataloged with validity and level.)*

### 5.3.1 Time dilation Δt = γΔτ

**Statement.** A clock moving at speed v relative to an inertial frame ticks slow by factor γ: Δt = γΔτ, where Δτ is the proper time interval measured on the moving clock and Δt the coordinate time in the frame where the clock moves. **Meaning.** Coordinate time intervals between two events on a moving worldline exceed the proper time — the Lorentzian signature makes timelike intervals *maximal* for inertial paths (Minkowski inequality, Part 7 §7.2.2). **Validity.** Inertial motion; accelerated clocks use the instantaneous formula with integrated effects giving the twin-paradox asymmetry. Level A (muons B15/B16; Ives–Stilwell B13; Botermann B21; Hafele–Keating B17; Chou B22; GPS B18). **Newtonian limit:** Δt → Δτ as β → 0. ✓

### 5.3.2 Length contraction L = L₀/γ

**Statement.** An object of proper length L₀ moving at speed v is measured in the lab frame to have length L = L₀/γ = L₀√(1−β²) along the direction of motion; transverse dimensions are unchanged. **Meaning.** The contracted length is the spatial separation of the object's endpoints measured *simultaneously in the lab frame* — it is a statement about a simultaneity slice of the world-tube, not a dynamical compression (§3.7 items 4, 21). **Validity.** Rigid bodies in the classical limit; the "length" requires a simultaneity convention — different frames slice the world-tube differently. Level A (consequence of Lorentz covariance; direct rod tests are conceptually subtle — see Part 7 §7.3). **Newtonian limit:** L → L₀. ✓

### 5.3.3 Relativity of simultaneity Δt′ = γ(vΔx/c²)

**Statement.** Two events simultaneous in frame S (Δt = 0) but separated by Δx have time separation Δt′ = −γvΔx/c² in frame S′ moving at +v; conversely events simultaneous in S′ have Δt = γvΔx′/c² in S. **Meaning.** This is the *fundamental* kinematic law — time dilation and length contraction are both corollaries of the relativity of simultaneity (§3.7 item 11). **Validity.** Exact for inertial frames; the sign depends on the direction of relative motion and which frame is "simultaneous." Level A (Einstein's 1905 synchronization analysis; all of SR kinematics). **Newtonian limit:** Δt′ → 0 — absolute simultaneity is recovered. ✓

### 5.3.4 Relativistic Doppler (longitudinal + transverse)

**Statement.** For a source emitting at frequency ν_emit in its rest frame, the observed frequency is ν_obs = ν_emit γ(1 + β cos θ_emit), where θ_emit is the emission angle in the source frame; for direct approach/recession (θ = 0) this reduces to ν_obs = ν_emit √[(1±β)/(1∓β)]. The *transverse* Doppler (θ = 90°) gives ν_obs = ν_emit/γ — pure time dilation, a second-order effect. **Meaning.** The relativistic Doppler formula is the observable fingerprint of time dilation; the transverse term is what Ives–Stilwell measured and what distinguishes SR from classical Doppler theory. **Validity.** Inertial motion; for accelerated sources the instantaneous formula applies. Level A (Ives–Stilwell B13; Botermann B21). **Newtonian limit:** ν_obs/ν_emit → 1 + β cos θ_classical. ✓

### 5.3.5 Aberration; headlight effect; Terrell rotation

**Statement.** Light aberration: cos θ′ = (cos θ − β)/(1 − β cos θ); the solid angle transforms as dΩ′ = dΩ/[γ²(1 − β cos θ)²] — the *headlight effect* beaming emission into a forward cone of opening ~1/γ. Terrell–Penrose rotation: a moving object *appears* rotated, not contracted, to a visual observer because aberration and light-travel-time effects conspire — visual appearance differs from measured length. **Meaning.** Aberration is direction transformation; beaming is critical for synchrotron sources and jets (→ D34); Terrell rotation separates "what you see" from "what you measure." **Validity.** Exact for light; Terrell is an optical-appearance statement. Level A (aberration: Bradley 1728 historically, GPS B18 operationally; headlight: synchrotron theory → D12/D34). **Newtonian limit:** aberration → classical Bradley aberration. ✓

## 5.4 Dynamic laws

### 5.4.1 4-momentum p^μ = (E/c, **p**); E = γmc²; **p** = γm**v**

**Statement.** The four-momentum of a particle of invariant mass m is p^μ = m u^μ = (γmc, γm**v**) = (E/c, **p**) with E = γmc² the total relativistic energy (rest + kinetic) and **p** = γm**v** the relativistic momentum. **Meaning.** Energy and momentum are unified into a single conserved four-vector; "relativistic mass" γm is deprecated — m is the invariant (§3.7 item 10). **Validity.** All massive particles; m = 0 gives E = |**p**|c for photons. Level A (E = mc²: Einstein 1905 B2; accelerator kinematics to TeV scales: PDG B45). **Newtonian limit:** E → mc² + ½mv² (rest energy decouples), **p** → m**v**. ✓

### 5.4.2 Energy–momentum relation E² = p²c² + m²c⁴

**Statement.** From p² = m²c²: E² = |**p**|²c² + m²c⁴, or E = √(p²c² + m²c⁴). For m = 0: E = pc. The velocity is **v** = **p**c²/E = c²**p**/E. **Meaning.** This is the master kinematic relation of relativistic dynamics — it relates measurable energy and momentum to the invariant mass, and it is what accelerators test directly. **Validity.** All particles; exact. Level A. **Newtonian limit:** E ≈ mc² + p²/2m for p ≪ mc. ✓

### 5.4.3 Conservation laws: ∂_μ T^{μν} = 0 → particle level

**Statement.** For an isolated system, the total four-momentum is conserved: Σ p_i^μ = const, equivalently ∂_μ T^{μν} = 0 for the stress-energy tensor T^{μν} of the system (field + matter). At the particle level this gives four scalar conservation laws: energy ΣE_i = const and momentum Σ**p**_i = const — which are *components of one* four-vector law, not independent postulates. **Meaning.** Conservation of energy-momentum is the relativistic replacement for separate energy and momentum conservation; it is a consequence of translation invariance (Noether, → Part 6/D03). **Validity.** Isolated systems in flat spacetime; for interacting fields the local conservation law ∂_μ T^{μν} = 0 holds including field contributions. Level A. **Newtonian limit:** the energy component gives Σ(½mv² + mc² + V) = const → Newtonian energy conservation with the constant mc² offset; momentum gives Σm**v** = const. ✓

### 5.4.4 Minkowski force F^μ = dp^μ/dτ; dp^μ/dt = **F**

**Statement.** The four-force is F^μ = dp^μ/dτ = γ d p^μ/dt. Its spatial part gives the relativistic equation of motion dp/dt = **F** (ordinary force), while the time component gives dE/dt = **F**·**v** — the relativistic work-energy theorem. The four-force is orthogonal to four-velocity: F^μ u_μ = 0 (because p² = m²c² is constant → p·dp = 0). **Meaning.** The Minkowski force formulation makes the equation of motion manifestly covariant; the orthogonality F·u = 0 is the geometric statement that forces change direction in spacetime but not the mass shell. **Validity.** Classical particles; for fields the Lorentz force density is f^μ = F^{μν}J_ν. Level A. **Newtonian limit:** dp/dt → m d**v**/dt = **F**; dE/dt → **F**·**v**. ✓

### 5.4.5 Relativistic Lagrangian ℒ = −mc²√(1−v²/c²)

**Statement.** The relativistic free-particle Lagrangian is ℒ = −mc²√(1 − v²/c²) = −mc²/γ. Its canonical momentum ∂ℒ/∂**v** = γm**v** = **p** and Hamiltonian reproduce the relativistic dynamics; the action S = −mc ∫ ds is manifestly Lorentz-invariant (proportional to proper time). For a charged particle in an EM field: ℒ = −mc²√(1−v²/c²) − qφ + q**A**·**v**. **Meaning.** The Lagrangian formulation makes covariance manifest — the action is a scalar (proper time), so the equations of motion are automatically Lorentz-covariant. The negative sign and the square-root form are forced by requiring ℒ → ½mv² in the Newtonian limit up to the additive constant −mc². **Validity.** Classical particles; the action principle extends to fields (→ D21). Level A. **Newtonian limit:** expand √(1−β²) ≈ 1 − v²/2c²: ℒ ≈ −mc² + ½mv² — Newtonian ℒ plus the constant −mc² (which does not affect equations of motion). ✓

### 5.4.6 Relativistic kinetic energy; work-energy theorem relativistic form

**Statement.** Relativistic kinetic energy KE = (γ − 1)mc²; total energy E = γmc² = mc² + KE. The work-energy theorem in relativistic form is dE/dt = **F**·**v**, or equivalently ΔKE = ∫**F**·d**x** — same form as Newtonian but with relativistic KE. **Meaning.** The work-energy theorem survives in SR with E (total energy) replacing ½mv²; the rest energy mc² is the integration constant that does not participate in work. **Validity.** All speeds; exact. Level A. **Newtonian limit:** KE → ½mv² for β ≪ 1. ✓

## 5.5 Electrodynamic laws

### 5.5.1 Covariant Maxwell equations ∂_μ F^{μν} = μ₀J^ν; ∂_[μ F_{νρ]} = 0

**Statement.** Maxwell's equations in covariant form: ∂_μ F^{μν} = μ₀ J^ν (inhomogeneous — the sourced equations) and ∂_[μ F_{νρ]} = 0 (homogeneous — Bianchi identity, no magnetic monopoles). Here J^ν = (cρ, **J**) is the four-current and ∂_μ = (1/c ∂/∂t, ∇) the four-gradient. Charge conservation ∂_μ J^μ = 0 follows from the antisymmetry of F^{μν}. **Meaning.** These four-component tensor equations replace the eight 3-vector Maxwell equations; their covariance is manifest — they hold in all inertial frames iff they hold in one. **Validity.** Classical electrodynamics; exact. Level A (Minkowski B6; Jackson B34). **Newtonian limit:** not applicable — EM has no Galilean limit; the quasi-static approximation is the operative Newtonian regime, and this absence is what forced the Lorentz transformation (Part 2). ✓ (structural)

### 5.5.2 Field transformation laws E′, B′

**Statement.** Under a boost **v**: E′_∥ = E_∥, B′_∥ = B_∥; **E′**_⊥ = γ(**E**_⊥ + **v** × **B**), **B′**_⊥ = γ(**B**_⊥ − **v** × **E**/c²) — the components of the Lorentz transformation of F^{μν} (§4.6.2). **Meaning.** "Electric" and "magnetic" fields are frame-dependent projections of the single tensor F^{μν}; the invariants **E**·**B** and E² − c²B² classify field configurations invariantly. **Validity.** Exact; SI units. Level A. **Newtonian limit:** for v ≪ c the corrections are O(v/c) — but EM has no consistent Galilean limit (§5.5.1 note), so these are the *relativistic* transformation laws, not corrections to a Galilean law. ✓ (structural)

### 5.5.3 Lorentz force 4-vector form dp^μ/dτ = q F^{μν} u_ν

**Statement.** The covariant equation of motion for a charge q is dp^μ/dτ = q F^{μν} u_ν; its time component gives dE/dt = q**E**·**v** and its spatial components give d**p**/dt = q(**E** + **v** × **B**) — the Lorentz force law. Orthogonality F^{μν}u_ν u_μ = 0 preserves the mass shell p² = m²c²: the field does no "rest-mass work." **Meaning.** One tensor equation unifies the Lorentz force with energy conservation and is manifestly covariant — the equation solved throughout accelerator and plasma physics. **Validity.** Classical point charges; radiation reaction requires extension (→ D12). Level A (Minkowski's covariant formulation B6; Jackson B34). **Newtonian limit:** spatial part → q(**E** + **v** × **B**). ✓

### 5.5.4 Relativistic particle Lagrangian (charged)

**Statement.** For a charge q in potentials (φ, **A**): ℒ = −mc²√(1−v²/c²) − qφ + q**A**·**v**; canonical momentum **p**_can = γm**v** + q**A**; the Euler–Lagrange equations reproduce dp/dt = q(**E** + **v** × **B**). **Meaning.** The minimal-coupling prescription (∂_μ → ∂_μ + iqA_μ/ℏ in QM, → D21) has its classical root here — the interaction term q**A**·**v** − qφ is the Lagrangian form of the Lorentz force. **Validity.** Classical; exact. Level A. **Newtonian limit:** ℒ → ½mv² − qφ + q**A**·**v** — the standard classical charged-particle Lagrangian. ✓

## 5.6 Equation catalog

The master catalog of SR equations, with symbols, units, validity, and evidence level. Newtonian-limit verification is summarized in §5.6.2.

| # | Name | Equation | Symbols / units | Validity | Level |
|---|------|----------|-----------------|----------|-------|
| 1 | Metric/interval | ds² = η_{μν}dx^μdx^ν = c²dt² − dx² − dy² − dz² | η = diag(1,−1,−1,−1); m² | Flat spacetime | A |
| 2 | Lorentz factor | γ = (1 − β²)^(−1/2), β = v/c | dimensionless | |v| < c | A |
| 3 | Rapidity | φ = artanh β = ½ ln[(1+β)/(1−β)] | dimensionless | |β| < 1 | A |
| 4 | Boost (x) | ct′ = γ(ct − βx); x′ = γ(x − βct) | c in m/s, t in s | Inertial frames | A |
| 5 | Velocity addition | u = (u′+v)/(1+u′v/c²) | m/s | |u′|,|v| < c | A |
| 6 | General velocity add. | **u** = [**u′**_∥ + γ**v** + **u′**_⊥/γ]/(1+**u′**·**v**/c²) | m/s | Inertial | A |
| 7 | Aberration | cos θ′ = (cos θ − β)/(1 − β cos θ) | dimensionless | Light | A |
| 8 | Relativistic Doppler | ν_obs = ν_emit γ(1 + β cos θ_emit) | Hz | Inertial source | A |
| 9 | Time dilation | Δt = γΔτ | s | Inertial clock | A |
| 10 | Length contraction | L = L₀/γ = L₀√(1−β²) | m | Simultaneous measurement | A |
| 11 | Relativity of simultaneity | Δt′ = −γvΔx/c² (Δt = 0) | s | Inertial frames | A |
| 12 | 4-velocity | u^μ = dx^μ/dτ = (γc, γ**v**) | m/s | Massive particles | A |
| 13 | 4-momentum | p^μ = (E/c, **p**) = (γmc, γm**v**) | kg·m/s | All particles | A |
| 14 | Energy–momentum | E² = p²c² + m²c⁴ | J² | All particles | A |
| 15 | Rest energy | E₀ = mc² | J | m invariant | A |
| 16 | Kinetic energy | KE = (γ − 1)mc² | J | All speeds | A |
| 17 | Minkowski force | F^μ = dp^μ/dτ; dp/dt = **F** | N | Classical particles | A |
| 18 | Work–energy | dE/dt = **F**·**v** | W/s | Classical particles | A |
| 19 | Free Lagrangian | ℒ = −mc²√(1−v²/c²) | J | Classical particles | A |
| 20 | Conservation | ∂_μ T^{μν} = 0 ↔ Σp^μ = const | — | Isolated systems | A |
| 21 | Field tensor | F^{μν} = ∂^μA^ν − ∂^νA^μ | V·s/m² (SI) | Classical ED | A |
| 22 | Covariant Maxwell | ∂_μF^{μν} = μ₀J^ν; ∂_[μF_{νρ}] = 0 | A/m² | Classical ED | A |
| 23 | Field transforms | **E′**_⊥ = γ(**E**_⊥ + **v**×**B**); **B′**_⊥ = γ(**B**_⊥ − **v**×**E**/c²) | V/m, T | Inertial frames | A |
| 24 | Lorentz force (cov.) | dp^μ/dτ = qF^{μν}u_ν | N | Point charges | A |
| 25 | Invariant mass (system) | M²c⁴ = (ΣE)² − |Σ**p**c|² | kg²·m⁴/s⁴→J² | Any system | A |
| 26 | CM momentum | |**p***|²c² = [M²−(m₁+m₂)²][M²−(m₁−m₂)²]/4M² | (kg·m/s)² | Two-body | A |
| 27 | Hyperbolic motion | x² − c²t² = −(c²/a)²; φ = aτ/c | m² | Const. proper accel. | A |
| 28 | Headlight/beaming | dΩ′ = dΩ/[γ²(1−βcosθ)²] | sr | Light emission | A |

### 5.6.1 Catalog notes

Rows 1–28 are all Level A: they are either exact mathematical consequences of the postulates (§5.1) or experimentally confirmed to the precision cited in Part 8. No Level B–E claims appear in the catalog — SR's core laws are among the most precisely verified in physics.

### 5.6.2 Newtonian-limit verification

Every dynamical law reduces correctly: expand γ = 1 + β²/2 + 3β⁴/8 + … for β ≪ 1.

- Kinematics: Δt → Δτ, L → L₀, simultaneity → absolute (Δt′ → 0), velocity addition → Galilean u = u′ + v. ✓
- Dynamics: **p** → m**v**, E → mc² + ½mv², KE → ½mv², ℒ → ½mv² − mc² (constant offset harmless). ✓
- EM: no Galilean limit exists — the quasi-static approximation (v ≪ c, neglect displacement current and radiation) is the operative Newtonian regime, not a symmetry. This absence is precisely what forced the Lorentz transformation (Part 2). ✓

**Worked example 5.1 — Newtonian-limit check for a 1 GeV proton.** A proton with KE = 1 GeV has γ = 1 + KE/(m_p c²) = 1 + 1000/938 ≈ 2.066, β ≈ 0.875. Then E = γmc² ≈ 1.938 GeV and pc = √(E² − m²c⁴) ≈ √(3.756 − 0.880) ≈ 1.695 GeV → p ≈ 1.695 GeV/c, versus the classical estimate √(2m·KE) ≈ 1.370 GeV/c — a ~24% underestimate. Relativistic corrections are essential above ~100 MeV: this is the regime where accelerator physics lives. ✓

*Part 4 and Part 5 are complete. Installment 4 covers Part 6 (Theoretical Frameworks: postulate-based kinematics, Lorentz–Poincaré dynamical approach, Minkowski geometric framework, tensor formalism, k-calculus, pedagogical formulations, and the comparison table).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        16 — Special Relativity
CURRENT DOCUMENT ID:   PHYS-D16
CURRENT PART:          5 (laws/principles/equations) — Parts 4 and 5 both complete
CURRENT CHAPTER:       Ch. 4–5 (Parts 4–5)
COMPLETED SECTIONS:    Part 4 §§4.1–4.7 (§4.8 deferred to D42 per plan):
                       index notation/raising-lowering, signature conversion,
                       inner products/invariants, boost matrices, general
                       Lorentz transformation + P/T, rapidity plane, O(1,3)
                       components, so(1,3) Lie algebra + commutators, Casimirs,
                       light-cone coordinates, hyperbolic-rotation geometry,
                       worldline geometry/rapidity, 4-velocity normalization,
                       4-momentum conservation/invariant mass, two-body CM +
                       Mandelstam intro, F^{μν} + covariant Maxwell, field
                       transformations, hyperbolic-function calculus, hyperbolic
                       motion ODE/Rindler preview.
                       Part 5 §§5.1–5.6 COMPLETE: two postulates, transformation
                       laws, all kinematic laws (dilation, contraction,
                       simultaneity, Doppler, aberration/headlight/Terrell),
                       all dynamic laws (4-momentum, energy-momentum, conservation,
                       Minkowski force, Lagrangian, work-energy), all
                       electrodynamic laws (covariant Maxwell, field transforms,
                       Lorentz force, charged-particle Lagrangian), equation
                       catalog (28 rows, all Level A) + Newtonian-limit checks.
                       Worked examples: §4.5.3 two-photon invariant mass,
                       §5.6.2 proton Newtonian-limit check. Figure 4.1 (boost as
                       hyperbolic rotation + light-cone coordinates, §4.4) to be
                       rendered in the Part 13 archive.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §3.5.1 EM-concept subsections remain deferred to
                       Part 7 §7.8 per plan; Parts 6–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,000 this installment (body prose; raw wc -w 7,825
                       including metadata/catalog table); cumulative ~16,700 of
                       75,000 (~22%)
SOURCES CONSULTED:     All Inst-01/02 sources plus: MTW (B31, signature
                       conversion); Landau–Lifshitz CMF (B32); Schutz (B33);
                       Jackson (B34); Rindler Essential/Relativity (B27/B37);
                       Ungar rapidity (B40); Bondi k-calculus (B38); Bohm (B39);
                       D'Inverno (B42); Wald (B43); Penrose (B44); PDG (B45);
                       CODATA/BIPM (B47/B48)
EQUATIONS DOCUMENTED:  ds² = η_μν dx^μ dx^ν (+−−−); index raising/lowering;
                       boost matrix Λ(φ); rapidity φ = artanh β; Lie algebra
                       [J_i,J_j]=εJ, [J_i,K_j]=εK, [K_i,K_j]=−εJ; light-cone
                       u=ct−x, v=ct+x, ds²=du dv; u′=e^{−φ}u, v′=e^{φ}v;
                       u^μ=(γc,γv), u²=c²; p^μ=(E/c,p); E²=p²c²+m²c⁴;
                       M²c⁴=(ΣE)²−|Σpc|²; CM momentum formula; F^{μν}=∂^μA^ν−∂^νA^μ;
                       ∂_μF^{μν}=μ₀J^ν; ∂_[μF_{νρ}]=0; dp^μ/dτ=qF^{μν}u_ν;
                       E′/B′ boost transforms; ℒ=−mc²√(1−β²); dE/dt=F·v;
                       field invariants E·B and E²−c²B²; hyperbolic motion
                       x²−c²t²=−(c²/a)²; headlight dΩ′=dΩ/[γ²(1−βcosθ)²]
IMPORTANT CONCEPTS ESTABLISHED: Einstein summation; signature conversion;
                       Lorentz invariants as inner products; boost matrix +
                       rapidity additivity; O(1,3) four components;
                       SO⁺(1,3) generators J_i,K_i; so(1,3) commutation
                       relations; Casimir invariants; light-cone coordinates;
                       hyperbolic rotations; proper velocity γv vs coordinate v;
                       invariant mass of systems; CM frame; Mandelstam s,t,u;
                       field tensor F^{μν}; covariant Maxwell equations;
                       field transformation laws; Minkowski force orthogonality
                       F·u=0; manifestly covariant Lagrangian; equation catalog
                       with level tags; Newtonian-limit expansion γ=1+β²/2
CROSS-REFERENCES CREATED: D17 (GR: curvature, Rindler horizon, twin-paradox GR
                       extension); D21 (QFT: SL(2,C), Poincaré irreps, minimal
                       coupling); D22 (Casimirs classify particles, invariant
                       mass peaks, Mandelstam invariants, e+e−→μ+μ−); D12
                       (radiation covariance, characteristics of light-cone
                       coords); D34 (headlight/beaming, jets); D42 (numerical
                       methods deferred); Part 6 (framework comparison);
                       Part 7 (phenomena incl. §7.2.3 twin paradox, §7.8 EM);
                       Part 10 §10.2.1 (Wigner rotation/Thomas precession)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: §5.3.4 relativistic Doppler written in
                       source-frame-angle form ν_obs = ν_emit γ(1 + β cos θ_emit)
                       — verify sign/frame convention against Part 7 §7.5.1 when
                       written; §4.6.2 field-invariant statement carries a
                       normalization caveat (F^{μν}F_{μν} ∝ B² − E²/c²) that
                       should be fixed corpus-wide when Part 7 §7.8 sets F^{μν}
                       conventions
EXACT NEXT GENERATION TASK: Write PHYS-D16-Inst-04.md — Part 6 Theoretical
                       Frameworks & Models (postulate-based kinematics per
                       Einstein 1905, Lorentz–Poincaré dynamical approach and
                       why it fails as fundamental, Minkowski geometric
                       framework, manifestly covariant tensor formalism,
                       k-calculus/Bondi radar method, pedagogical formulations —
                       Bohm axiomatic, Taylor–Wheeler diagrammatic, Ungar
                       rapidity — and the §6.7 framework comparison table).
```
