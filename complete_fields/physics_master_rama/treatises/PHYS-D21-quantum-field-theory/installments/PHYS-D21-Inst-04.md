---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-Inst-04.md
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
actual_word_count: "7,029 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)"
completion_status: "IN PROGRESS — Installment 4 (of 12 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level"
prerequisite_knowledge: "Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50"
mathematical_requirements: "Covariant tensor/spinor notation, functional integrals, Green's functions, loop integrals, dimensional regularization, RG flow equations, topology (survey level)"
experimental_requirements: "None assumed; experiments documented in Part 8"
primary_sources: "Feynman 1948–49; Schwinger 1948–51; Faddeev–Popov 1967; Becchi–Rouet–Stora 1974–76; Kugo–Ojima 1979; 't Hooft–Veltman 1972; Wilson 1969–75; Callan–Symanzik 1970; BPST 1975"
secondary_sources: "Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Greiner–Reinhardt; Coleman, Aspects of Symmetry; Zuber 2021"
known_limitations: "Installments 5–12 pending; Parts 5–15 incomplete; §5.2.4 onward and §§5.3–5.9 deferred to Installment 5"
next_installment: "PHYS-D21-Inst-05.md (Part 5 remainder §§5.2.2–5.9: interaction-picture evolution, Schwinger–Dyson, LSZ, Ward/Slavnov–Taylor, RG equations, anomaly equations, OPE/factorization/dispersion)"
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
ACTUAL WORD COUNT:      7,029 (this installment; wc -w verified 2026-11-24; cumulative updated in continuity record and 00_metadata.json)
COMPLETION STATUS:      IN PROGRESS — Installment 4 (of 12 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D20, D11, D02, D03, D07 at statement level
PREREQUISITE KNOWLEDGE: Relativistic kinematics, single-particle QM, classical field theory, statistical mechanics, group theory at introductory level
PRIMARY SUBJECTS:       Path integrals and 1PI effective action, gauge fixing/ghosts/BRST, propagators and Green functions, perturbation theory and Feynman rules, renormalization and RG mathematics, nonperturbative mathematics, finite-temperature field theory, numerical QFT
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D22, PHYS-D25, PHYS-D26–D30, PHYS-D33, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D50
MATHEMATICAL REQUIREMENTS: Covariant tensor/spinor notation, functional integrals, Green's functions, loop integrals, dimensional regularization, RG flow equations, topology (survey level)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Feynman 1948–49; Schwinger 1948–51; Faddeev–Popov 1967; Becchi–Rouet–Stora 1974–76; Kugo–Ojima 1979; 't Hooft–Veltman 1972; Wilson 1969–75; Callan–Symanzik 1970; BPST 1975
SECONDARY SOURCES:      Peskin–Schroeder; Weinberg QTF I–III; Itzykson–Zuber; Srednicki; Zinn-Justin; Greiner–Reinhardt; Coleman, Aspects of Symmetry; Zuber 2021
KNOWN LIMITATIONS:      Installments 5–12 pending; Parts 5–15 incomplete; §5.2.4 onward and §§5.3–5.9 deferred to Installment 5
NEXT INSTALLMENT:       PHYS-D21-Inst-05.md (Part 5 remainder §§5.2.2–5.9: interaction-picture evolution, Schwinger–Dyson, LSZ, Ward/Slavnov–Taylor, RG equations, anomaly equations, OPE/factorization/dispersion)
```

**Installment:** 04 · **Parts covered:** Part 4 Part B (§4.3.3–4.11 complete — Part 4 now closed) and Part 5 Part A (§5.1 complete, §5.2 §§5.2.1–5.2.3 opening) · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D21-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Continuity note:** This installment resumes from Installment 3, which completed Part 3 in full and Part 4 through §4.3.2 (path-integral generating functionals, coherent states, Grassmann variables). Conventions unchanged: mostly-minus metric η_μν = diag(+1,−1,−1,−1); ℏ = c = 1 with SI units restored for dimensional checks; evidence tags inline as (Level X; src: ...). Carried flags honored: muon g−2 / W-mass / HVP tensions tagged Level C–D where invoked; Gribov ambiguity cited [D21-B52]; the two-dimensional integrable equivalence is stated as the sine-Gordon/Thirring duality (Coleman's analysis [D21-B78]), not "Thurston–Mandelstam"; finite-temperature/Matsubara, lattice, and semiclassical/resurgence material flagged Level C–D where interpretations are conjectural. Part 4 closes in this installment; Part 5 opens and is covered through the middle of §5.2.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (Part B: §§4.3.3–4.11)

*(§§4.3.3–4.3.2 covered the path-integral generating functional, coherent states, and Grassmann variables in Installment 3. The remainder of Part 4 develops the effective action, gauge-fixing machinery, Green functions, gauge-theory geometry, perturbation theory, renormalization mathematics, RG/EFT mathematics, nonperturbative topology, finite-temperature formalism, and numerical QFT — the working toolkit used in Parts 5–15.)*

## 4.3 Path-integral quantization (continued)

### 4.3.3 The effective action; the background field method; one-particle-irreducible vertices

The generating functional Z[J] with sources J(x) couples linearly to the fields and produces connected Green functions via W[J] = −i ln Z[J]; further Legendre transformation Γ[φ̄] = W[J] − ∫Jφ̄, with φ̄ = δW/δJ, produces the **effective action** — the generating functional of *one-particle-irreducible* (1PI) vertices, i.e., diagrams that cannot be disconnected by cutting a single internal line (Level A; src: [D21-B70], [D21-B74]). Γ encodes the full quantum dynamics: its stationary points give the quantum-corrected equations of motion, and its tree-level graphs reproduce the sum of all loop corrections of the original theory.

Two uses dominate practice. First, **symmetry breaking**: if Γ[φ̄] develops minima at nonzero φ̄ even when the classical potential does not, the symmetry is spontaneously broken — the Coleman–Weinberg mechanism (1973 [D21-B41]) of radiatively induced breaking is precisely this statement, and the finite-temperature effective potential is what drives the electroweak phase transition in early-universe calculations (Level A; src: [D21-B41], [D21-B74]). Second, the **background field method**: split φ = φ̄ + η, keep φ̄ as a classical background, and compute the effective action as a functional of φ̄ with η integrated out; choosing φ̄-dependent gauge fixing preserves manifest gauge invariance of Γ[φ̄] and yields the gauge-invariant effective potential and beta functions directly from 1PI diagrams (Level A; src: [D21-B74], [D21-B79]).

### 4.3.4 Gauge fixing; Faddeev–Popov ghosts; BRST symmetry; Kugo–Ojima physical state space

Gauge theories cannot be quantized naively: the path integral over all field configurations counts each physical state infinitely many times — once per point on its gauge orbit — so the integral diverges. The **Faddeev–Popov procedure** [D21-B27] inserts the identity 1 = Δ_FP[A] ∫𝒟g δ(F[A^g]) and changes variables to gauge-fix the orbit, producing the gauge-fixed action S_eff = S_YM + S_gf + S_ghost. The **ghost fields** c, c̄ — Grassmann-valued scalars in the adjoint representation — arise from the Jacobian Δ_FP of the gauge-fixing delta function; they are fermionic statistics fields with wrong-sign propagators that cancel the unphysical longitudinal and timelike polarizations of the gauge field in loop diagrams (Level A; src: [D21-B27], [D21-B74]).

The residual consistency of the gauge-fixed theory is guaranteed by a new symmetry: **BRST symmetry** [D21-B28], a nilpotent (s² = 0) graded transformation mixing fields, ghosts, and antighosts, under which the gauge-fixed action is invariant. Physical states are those annihilated by the BRST charge Q_B: the **Kugo–Ojima condition** Q_B|phys⟩ = 0 defines the physical Hilbert space as BRST cohomology, proving that ghosts and gauge modes form exact (unphysical) BRST doublets while gauge-invariant observables survive in the cohomology classes (Level A; src: [D21-B28], [D21-B29]). The Slavnov–Taylor identities [D21-B30] are the Ward identities of this structure: they enforce gauge invariance of physical amplitudes to all orders and guarantee that gauge-parameter dependence cancels between diagrams (Level A; src: [D21-B30], [D21-B79]).

Nonperturbatively the gauge-fixing program meets the Gribov ambiguity [D21-B52]: the gauge condition fails to select a unique orbit representative on the full configuration space, so the Faddeev–Popov determinant vanishes on the Gribov horizon and the ghost sector acquires nontrivial vacuum structure. Restricting to the fundamental modular region or the Gribov region modifies the ghost propagator and is a proposed mechanism for confinement — an active, unresolved issue deferred to Part 10 (Level A for the ambiguity itself; Level C for its role in confinement, src: [D21-B52], [D21-B95]).

**Figure 4.1 (schematic, described):** A gauge-orbit diagram for a U(1) or SU(N) configuration space: a vertical "orbit" of gauge-equivalent field configurations A^g descending through a gauge-fixing hypersurface F[A] = 0. The orbit intersects the hypersurface at multiple points labeled "Gribov copies," illustrating the ambiguity: the Faddeev–Popov determinant vanishes at each intersection's fold (the Gribov horizon). A shaded "Gribov region" is drawn as the first copy region bounded by the horizon. The figure's purpose is to show that gauge fixing is not merely a bookkeeping device but a nontrivial restriction of the configuration space whose validity must be checked beyond perturbation theory.

## 4.4 Propagators and Green functions

### 4.4.1 Free propagators for scalar, Dirac, vector, and gauge fields

The free propagator is the two-point Green function — the inverse of the quadratic operator in the free action. In momentum space, with mostly-minus metric: scalar Δ_F(k) = i/(k² − m² + iε); Dirac S_F(k) = i(k̸ + m)/(k² − m² + iε) = i/(k̸ − m + iε); massive vector (Proca) D_{μν}(k) = −i(η_{μν} − k_μk_ν/m²)/(k² − m² + iε); and the massless gauge propagator in covariant gauge, D_{μν}(k) = −i[η_{μν} − (1−ξ)k_μk_ν/k²]/(k² + iε), with ξ the gauge parameter (ξ = 1 Feynman gauge, ξ = 0 Landau gauge) (Level A; src: [D21-B70], [D21-B73]). The iε prescription encodes the Feynman boundary conditions: positive-frequency modes propagate forward in time, negative-frequency modes backward — the same content as the positive/negative frequency decomposition of §3.2.1 (Level A; src: [D21-B69]). In coordinate space each propagator is a Green function of the corresponding wave operator — e.g., (□ + m²)Δ_F(x) = −iδ⁴(x) — and its singular short-distance behavior as x → 0 is the origin of the ultraviolet divergences that drive renormalization (§4.7): the scalar propagator behaves as ~1/(4π²x²) plus a logarithmic mass correction, which is why loop integrals diverge in four dimensions (Level A; src: [D21-B70], [D21-B74]).

### 4.4.2 Spectral representation; Källén–Lehmann; positivity and unitarity

Interacting two-point functions admit the **Källén–Lehmann spectral representation**: the exact propagator is an integral over a positive spectral density ρ(μ²) of free propagators of mass μ, ρ(μ²) ≥ 0 for a unitary theory (Level A; src: [D21-B74], [D21-B70]). The spectral function encodes all one-particle states: isolated poles at physical masses (with residues giving field-strength renormalization Z), branch cuts at multiparticle thresholds, and — for unstable particles — poles on unphysical Riemann sheets interpreted as resonances (Level A; src: [D21-B74]). Positivity of ρ is the field-theoretic face of unitarity; violations diagnose ghost-like or tachyonic sectors (Level A; src: [D21-B74]).

### 4.4.3 LSZ reduction; asymptotic completeness; optical theorem

The **LSZ reduction formula** connects Green functions to S-matrix elements: amputate external legs, put them on shell, and multiply by wave-function factors √Z — correlation functions with n external fields yield the n-point amplitude plus disconnected pieces (Level A; src: [D21-B70], [D21-B73]). **Asymptotic completeness** — the assumption that the in- and out-Fock spaces of interacting asymptotic states span the Hilbert space — underwrites the whole S-matrix framework; it is a physical assumption that can fail in theories with bound states embedded in continua or confinement, where asymptotic quark states do not exist (Level A for the assumption; Level C for its failure in QCD, src: [D21-B74], [D21-B91]).

The **optical theorem** is unitarity (SS† = 1) applied to forward scattering: Im ℳ(s, t = 0) = 2|p_cm|√s σ_tot(s) — the imaginary part of the forward amplitude equals the total cross section. It follows directly from cutting rules and is the master constraint linking real and imaginary parts of amplitudes, the seed of dispersion relations (§4.4.4) (Level A; src: [D21-B70], [D21-B93]). For unstable particles the LSZ framework requires care: an unstable particle has no asymptotic one-particle state, so it appears as a resonance — a Breit–Wigner pole on the second Riemann sheet of the analytically continued amplitude — with width Γ related to the imaginary part of the pole position (Level A; src: [D21-B74]).

### 4.4.4 Dispersion relations; analyticity; crossing symmetry; sum rules

Amplitudes are analytic functions of the Mandelstam invariants s, t, u away from singularities; **dispersion relations** reconstruct the real part of an amplitude from its imaginary part via a Cauchy integral, with subtractions fixed by asymptotic behavior (Level A; src: [D21-B70], [D21-B93]). **Crossing symmetry** — the statement that the same analytic function describes s-channel and u/t-channel processes by analytic continuation — follows from locality and is the field-theoretic basis of crossing in Feynman diagrams (Level A; src: [D21-B70]). Integrated forms — the Gerasimov–Drell–Hearn sum rule and its generalizations (Adkins–Drell–Hong–Socolow–Stern, Baldin) — connect low-energy constants like polarizabilities to integrals over photoabsorption cross sections, providing some of the most precise tests of QCD's low-energy structure (Level A for the relations; Level B for current numerical status, src: [D21-B67], [D21-B93]).

**Worked example 4.1 — the Yukawa propagator as a potential, with unit check.** The Fourier transform of the massive scalar propagator gives the position-space Green function G(r) = ∫ d³k/(2π)³ e^{ik·r}/(k² + m²) = e^{−mr}/(4πr). This is exactly the Yukawa potential with coupling absorbed: V(r) = g²e^{−mr}/(4πr). Restoring units, m → mc/ℏ, so the exponential falls over the Compton wavelength ℏ/(mc). Numerically for the pion, m_πc² = 134.98 MeV [D21-B67]: ℏc = 197.327 MeV·fm, so λ = ℏc/(m_πc²) = 197.327/134.98 fm ≈ 1.462 fm. At r = 1 fm, e^{−r/λ} = e^{−0.684} ≈ 0.505; at r = 3 fm, e^{−2.05} ≈ 0.129 — the force is short-ranged on nuclear scales. **Unit check:** e^{−mr} requires mr dimensionless; with r in fm and m = m_πc/ℏc = 134.98/197.327 fm⁻¹ = 0.6841 fm⁻¹, mr = 0.684 at r = 1 fm — consistent. The 1/(4πr) factor has units of inverse length; multiplying by g² (dimensionless in natural units) gives an energy once ℏc is restored: V(r) = g²ℏc·e^{−mr}/(4πr) has units MeV·fm/fm = MeV — an energy. This is the same mathematics that generates the nuclear force's longest-range part from one-pion exchange (Level A; src: [D21-B70], [D21-B67]).

## 4.5 Gauge theory mathematics

### 4.5.1 Connections, curvature, holonomy; principal bundles at survey level

Modern gauge theory is geometry. A gauge field is a **connection** on a principal fiber bundle: it defines parallel transport of internal-symmetry "frames" along spacetime curves, and its curvature — the **field strength** F_{μν} = ∂_μA_ν − ∂_νA_μ + ig[A_μ, A_ν] for non-Abelian groups — is the field strength tensor measuring the failure of transport around infinitesimal loops to close (Level A; src: [D21-B74], [D21-B79]). The **holonomy** — the group element accumulated along a closed loop — is gauge-invariant and physical: the Wilson loop W(C) = Tr P exp(ig∮_C A·dx) is the order parameter of confinement, obeying an area law ⟨W(C)⟩ ~ e^{−σA} in the confined phase versus a perimeter law in the deconfined phase (Level A for the definition; Level C for the confinement interpretation from first principles, src: [D21-B74], [D21-B91]). The bundle viewpoint becomes essential for monopoles ('t Hooft–Polyakov [D21-B48] live on nontrivial bundles classified by π₂ of the vacuum manifold) and for instantons (classified by π₃ of the gauge group) in §4.9 (Level A; src: [D21-B48], [D21-B47]).

### 4.5.2 Non-Abelian gauge transformations; field strength; covariant derivative

Under a local gauge transformation U(x), the gauge potential transforms as A_μ → U A_μ U† − (i/g)(∂_μU)U† and matter fields as ψ → Uψ; the covariant derivative D_μ = ∂_μ + igA_μ ensures D_μψ transforms covariantly, so that L = ψ̄iγ^μD_μψ − ¼Tr F_{μν}F^{μν} is gauge invariant (Level A; src: [D21-B26], [D21-B74]). The commutator term in F_{μν} makes the theory nonlinear — gluons carry color charge and self-interact — which is the algebraic origin of asymptotic freedom and of the complexity of nonperturbative QCD (Level A; src: [D21-B36], [D21-B74]).

### 4.5.3 Faddeev–Popov quantization; ghost Lagrangian; Slavnov–Taylor identities

Covered in §4.3.4 from the path-integral side; the operator-side statement is that in a covariant gauge the gauge field has four polarizations but only two are physical, and the ghosts supply the missing negative degrees of freedom in loops so that the polarization sum η_{μν} − (1−ξ)k_μk_ν/k² is rendered consistent by Ward identities (Level A; src: [D21-B27], [D21-B30]).

### 4.5.4 BRST cohomology; gauge-invariant observables; Gribov ambiguity

The BRST charge Q_B (nilpotent, Q_B² = 0) decomposes the Hilbert space into physical states (ker Q_B / im Q_B), ghosts, and gauge modes; only BRST-invariant, BRST-closed operators are observables — gauge-invariant quantities like Wilson loops, 't Hooft operators, and gauge-invariant composite operators (Tr F², ψ̄ψ) appear as cohomology classes (Level A; src: [D21-B28], [D21-B29]). The Gribov ambiguity [D21-B52] is the obstruction to a complete gauge fixing at the nonperturbative level and remains an open structural issue for the definition of the QCD functional integral (Level A for existence; Level C for quantitative impact, src: [D21-B52], [D21-B95]).

## 4.6 Perturbation theory and Feynman rules

### 4.6.1 Feynman rules for scalar, QED, and Yang–Mills theories

The perturbative dictionary translates the Lagrangian into diagrams: each internal line carries its propagator, each vertex a factor from the interaction term, and each closed fermion loop a trace with a minus sign (Level A; src: [D21-B14], [D21-B69], [D21-B73]). Representative rules: φ⁴ vertex −iλ; QED vertex −ieγ^μ with photon propagator −iη_{μν}/k² (Feynman gauge); QCD quark–gluon vertex −ig_sγ^μT^a, three-gluon vertex −g_s f^{abc}[(p−q)_ν η_{μρ} + cyclic], four-gluon vertex −ig_s²[f^{abe}f^{cde} + cyclic combinations of ηη], and ghost–gluon vertex −g_s f^{abc}p_μ (Level A; src: [D21-B73], [D21-B79]). Momentum conservation holds at each vertex and is enforced by a (2π)⁴δ⁴(Σp) per vertex integrated over internal momenta (Level A; src: [D21-B73]). Two structural facts organize the rules. First, the rules follow directly from Wick's theorem applied to the interaction-picture expansion of §5.2.2: each contraction of two fields contributes a propagator, each vertex an interaction factor, and the sum over all pairings generates all diagrams at a given order (Level A; src: [D21-B73]). Second, the rules are *theory-specific but scheme-dependent*: the propagator and vertex factors quoted above assume Feynman gauge and on-shell or MSbar renormalized parameters; in a general R_ξ gauge the vector propagator acquires the k_μk_ν term and additional unphysical-polarization contributions appear, which must cancel in gauge-invariant quantities by the Slavnov–Taylor identities of §4.5.3 (Level A; src: [D21-B73], [D21-B79]).

### 4.6.2 Tree-level amplitudes; crossing; Mandelstam variables

Tree amplitudes are finite sums of diagrams with no loops and scale with the coupling to the power of the number of vertices. Scattering amplitudes are expressed in the **Mandelstam variables** s = (p₁+p₂)², t = (p₁−p₃)², u = (p₁−p₄)² with s + t + u = Σm_i², and **crossing symmetry** — analyticity in these variables — means the amplitude for 12→34 analytically continued gives the amplitudes for 13→24 and 14→23, so a single function describes related processes (Level A; src: [D21-B70], [D21-B73]). This is the field-theoretic content behind the crossing rules of particle physics (Level A; src: [D21-B73]).

### 4.6.3 Loop integrals; dimensional regularization; the epsilon expansion; special functions

Loop diagrams produce integrals over undetermined internal momenta that diverge in the ultraviolet. **Dimensional regularization** [D21-B33] continues the number of spacetime dimensions to d = 4 − ε; UV divergences appear as poles 1/εⁿ in the Laurent expansion of the regulated integral, and the **ε-expansion** extracts finite parts order by order (Level A; src: 't Hooft–Veltman 1972 [D21-B33]). One-loop integrals reduce to scalar bubble, triangle, and box functions expressible through logarithms and dilogarithms (Level A; src: [D21-B55], [D21-B73]); multi-loop integrals are organized by **integration by parts (IBP)** identities into a basis of **master integrals** satisfying differential equations in kinematic invariants — the Laporta algorithm being the canonical implementation [D21-B55] (Level A; src: [D21-B55]).

### 4.6.4 Cutkosky rules; unitarity; optical theorem; dispersion relations

**Cutkosky's rules** compute the discontinuity of an amplitude across a branch cut: replace internal propagators on the cut by delta functions 2πδ(p²−m²)θ(±p⁰) (on-shell delta functions) and sum over intermediate states — this is the diagrammatic form of the optical theorem and the engine of unitarity checks of loop amplitudes (Level A; src: [D21-B70], [D21-B73]). The optical theorem and dispersion relations of §4.4.3–4.4.4 are the integrated consequences; together they constrain loop integrals independently of their evaluation and are used to fix subtraction constants and to derive sum rules (Level A; src: [D21-B70], [D21-B93]).

**Figure 4.2 (described):** A two-loop QED vertex-correction diagram shown as a Feynman diagram — incoming fermion line, photon exchange forming a closed fermion loop, outgoing fermion — with the loop momentum ℓ flowing around the inner loop and labels indicating where the ultraviolet divergence arises (the region ℓ → ∞). Beside it, a small sketch of the BPHZ forest structure: nested subdivergences each enclosed by a counterterm vertex. The figure's purpose is to display the two pillars of renormalized perturbation theory: loop integrals generate divergences, and the forest formula organizes their subtraction.

## 4.7 Renormalization mathematics

### 4.7.1 Regularization schemes: cutoff, Pauli–Villars, proper time, dimensional

Four regulators are in standard use. The **hard cutoff** Λ simply discards loop momenta |k| > Λ — physical and intuitive but breaks gauge and Lorentz invariance in subtle ways. **Pauli–Villars regularization** [D21-B11] adds heavy regulator fields with wrong statistics whose contributions cancel the divergences, preserving gauge invariance manifestly at the cost of new particles. **Proper-time** regularization rewrites propagators as ∫dτ e^{−τ(k²+m²)} with a τ > 0 cutoff, making divergences appear as small-τ singularities. **Dimensional regularization** [D21-B33] is the workhorse of modern perturbation theory because it preserves gauge invariance and Lorentz invariance simultaneously (Level A; src: [D21-B11], [D21-B33]).

### 4.7.2 Counterterms; renormalization conditions; on-shell vs MS/MSbar

For each divergent 1PI diagram one adds a **counterterm** — a local operator with a coefficient chosen to cancel the divergence — order by order in perturbation theory. The counterterm Lagrangian has the same form as the original Lagrangian precisely when the theory is renormalizable: in QED only mass, field-strength, and charge renormalization are needed to all orders (Level A; src: [D21-B33], [D21-B73]). The renormalized parameters are fixed by **renormalization conditions**: the on-shell scheme ties them to pole masses and physical charges; MS [D21-B34] subtracts only the 1/ε poles; **MSbar** [D21-B35] subtracts poles together with γ_E − ln(4π) and is the standard convention for perturbative QCD and electroweak precision work (Level A; src: [D21-B34], [D21-B35]).

### 4.7.3 Beta functions; anomalous dimensions; the Callan–Symanzik equation; RG flow

The renormalized coupling depends on the subtraction scale: β(g) = μ dg/dμ. Field operators acquire **anomalous dimensions** γ_φ from wave-function renormalization, and composite operators mix under renormalization (Level A; src: [D21-B39], [D21-B40]). The **Callan–Symanzik equation** [D21-B41] — (μ∂/∂μ + β∂/∂g + nγ)G⁽ⁿ⁾ = 0 for an n-point Green function — expresses the statement that physical amplitudes cannot depend on the arbitrary scale μ; its solution resums the large logarithms ln(Q/μ) that would otherwise invalidate fixed-order perturbation theory (Level A; src: [D21-B41], [D21-B74]). RG-improved perturbation theory — choosing μ ~ Q and summing leading logs — is the practical consequence used throughout QCD phenomenology (Level A; src: [D21-B74]).

**Worked example 4.2 — extracting Λ_QCD from α_s(M_Z).** The one-loop QCD running is α_s(Q²) = 4π/[β₀ ln(Q²/Λ²)] with β₀ = 11 − 2n_f/3. For n_f = 3 light flavors, β₀ = 11 − 2 = 9 (Level A; src: [D21-B36]). The PDG value α_s(M_Z²) = 0.1179 at M_Z = 91.1876 GeV [D21-B67] fixes Λ through ln(Λ²/M_Z²) = −4π/(β₀α_s) = −4π/(9 × 0.1179) = −12.566/1.0611 = −11.844, so Λ/M_Z = e^{−11.844/2} = e^{−5.922} ≈ 2.684×10⁻³, giving Λ ≈ 0.245 GeV ≈ 245 MeV (Level A for the arithmetic; Level B for the physical interpretation since Λ is scheme- and loop-order-dependent — a two-loop analysis gives a somewhat different value). **Unit check:** β₀ is dimensionless and α_s is dimensionless, so the logarithm's argument must be dimensionless — Q²/Λ² is a ratio of squared masses, dimensionless as required. The result Λ ≈ 245 MeV is the characteristic scale at which α_s becomes O(1) and perturbation theory fails — the dimensional-transmutation scale generated when dimensional regularization breaks the classical scale invariance of massless QCD (Level A; src: [D21-B36], [D21-B74]).

### 4.7.4 Resummation; large logarithms; renormalons

Beyond fixed-order RG improvement, perturbative series are generically **asymptotic**, not convergent: coefficients grow factorially, and the series has zero radius of convergence (Level A; src: [D21-B74]). **Renormalons** — infrared or ultraviolet renormalon singularities in the Borel plane associated with chains of bubble insertions — limit the accuracy of the perturbative expansion and signal nonperturbative power corrections of order (Λ_QCD/Q)^p (Level B; src: [D21-B74], [D21-B95]). Resummation techniques — RG improvement, threshold resummation, and the modern theory of transseries/resurgence — attempt to recover nonperturbative information from the divergent series; resurgence is a frontier program flagged Level C–D at present, surveyed for Part 10 (Level C/D; src: [D21-B95], [D21-B78]).

## 4.8 Renormalization group and EFT mathematics

### 4.8.1 Wilsonian RG; coarse graining; fixed points; critical exponents

The Wilsonian program defines the RG as a semigroup of transformations R_s acting on the space of actions: integrate out ("coarse-grain") degrees of freedom at scales shorter than s·a, rescale lengths, and track how couplings flow (Level A; src: Wilson 1975 [D21-B39], Wilson–Kogut 1974 [D21-B40]). Fixed points of this flow are scale-invariant theories; linearizing around a fixed point gives the eigenvalues — relevant, marginal, irrelevant operators — whose exponents are the **critical exponents** of statistical mechanics (Level A; src: [D21-B38], [D21-B40], Cardy [D21-B81]). The ε-expansion [D21-B40] and the exact 2D results provide quantitative tests of this machinery (Level A; src: [D21-B40]).

### 4.8.2 Matching; power counting; operator product expansion; Wilson coefficients

When a heavy degree of freedom is integrated out at a matching scale M, the effective action below M contains all operators allowed by the low-energy symmetries, with coefficients fixed by **matching** to the full theory (Level A; src: Weinberg 1979 [D21-B42]). **Power counting** — the rule that an operator of mass dimension d contributes at order (E/M)^{d−4} in 4D — makes EFTs systematically improvable: at each order in E/M a finite set of operators contributes (Level A; src: [D21-B42], [D21-B74]).

The **operator product expansion** (OPE) [D21-B43] states that the product of two local operators at short distance expands as a sum over local operators with c-number coefficients: 𝒪₁(x)𝒪₂(0) ~ Σ_k C_k(x)𝒪_k(0). The **Wilson coefficients** C_k(x) are computable in the UV theory and carry the scale dependence; the operator matrix elements ⟨𝒪_k⟩ are universal and measured in different processes — the separation that makes factorization theorems possible (Level A; src: [D21-B43], [D21-B93]).

### 4.8.3 Factorization; universality; scaling and anomalous dimensions

**Factorization** expresses a physical cross section as a convolution of a process-independent nonperturbative part (parton distribution functions, fragmentation functions) with a process-dependent perturbative hard part — the theorem underlying all QCD predictions for colliders (Level A; src: Collins review [D21-B93]). **Universality** is the RG statement that microscopically different systems sharing the same fixed point and relevant operators have identical critical exponents — the deep reason why the Ising model, liquid–gas transition, and uniaxial magnets share exponents (Level A; src: [D21-B38], [D21-B40], Cardy [D21-B81]). **Anomalous dimensions** mean that scaling exponents differ from classical (engineering) values — e.g., the 2D Ising magnetization exponent β = 1/8 rather than the mean-field 1/2 (Level A; src: [D21-B56], [D21-B40]).

### 4.8.4 Conformal invariance in 2D; the Virasoro algebra; minimal models (survey → D47)

In two dimensions the conformal group is infinite-dimensional: its algebra is the **Virasoro algebra**, with central charge c labeling the theory. Primary fields are classified by conformal weights (h, h̄), and the BPZ equations [D21-B56] — differential equations for correlation functions — plus the Kac determinant condition restrict unitary theories to discrete series of **minimal models** labeled by (p, q) (Level A; src: [D21-B56], [D21-B83]). These exactly solvable CFTs underlie the 2D statistical-mechanics models of §4.8.3 and the integrable QFTs of §4.8's continuation; the full CFT/bootstrap program is surveyed to Part 10 and deferred to D47 (Level A for the framework; Level C for classification completeness, src: [D21-B82]–[D21-B84]). The Zamolodchikov c-theorem [D21-B58] — the statement that a renormalized c-function decreases monotonically along RG flows — provides a field-theoretic analogue of the second law of thermodynamics for RG trajectories and is one of the few exact nonperturbative constraints on RG flow known in any dimension (Level A; src: [D21-B58]).

## 4.9 Topology and nonperturbative mathematics

### 4.9.1 Instanton number; Pontryagin index; winding number; theta vacuum

Yang–Mills field configurations on compactified ℝ⁴ (S⁴) are classified by the **Pontryagin index** ν = (1/32π²)∫ Tr(F∧F), an integer equal to the winding number of the gauge field at Euclidean infinity; configurations with different ν are topologically distinct sectors of the path integral (Level A; src: [D21-B47], [D21-B74]). The θ-vacuum is the superposition over sectors weighted by e^{iνθ}, and the θ-term — a total derivative classically — affects physics through tunneling amplitudes (Level A; src: [D21-B45], [D21-B46]).

### 4.9.2 Solitons: kinks, vortices, monopoles, Skyrmions; BPS bounds; topological charges

Static, finite-energy, particle-like solutions — **solitons** — exist whenever the vacuum manifold has nontrivial topology: the kink in φ⁴ (π₀ = ℤ₂), the Nielsen–Olesen vortex [D21-B51] and 't Hooft–Polyakov monopole [D21-B48] in gauge theories (π₁, π₂ nontrivial), the Skyrmion in the nonlinear sigma model (π₃ = ℤ), and their condensed-matter analogues (Level A; src: [D21-B48], [D21-B51], [D21-B74]). The distinction between **solitons** (static, topological, stable or metastable) and **instantons** (Euclidean, dynamical tunneling events) is fundamental: solitons live in d-dimensional space and carry a conserved topological charge; instantons live in Euclidean spacetime and interpolate between topological sectors (Level A; src: [D21-B45], [D21-B74]). In the Skyrme model the topological charge B = (1/24π²)∫ε^{ijk}Tr(L_iL_jL_k) is identified with baryon number, and the Skyrmion mass scales as M ∼ f_π/e — a rare instance where a soliton mass is computable from first principles in a strongly coupled theory (Level B; src: [D21-B85]). The **Bogomolny bound** [D21-B50]: E ≥ |Q_top|·(central charge), with equality for **BPS states** saturating the bound — self-dual solutions whose classical mass is protected from quantum corrections by supersymmetry-like arguments (Level A; src: [D21-B50]).

### 4.9.3 Index theorem; zero modes; anomaly inflow (survey)

The Atiyah–Singer index theorem equates the difference between numbers of zero modes of a Dirac operator and its adjoint to a topological invariant of the background gauge field — the mathematical engine behind the axial anomaly, since the anomalous divergence is the index density (Level A for the statement; survey level, src: [D21-B32], [D21-B74]). Zero modes of the Dirac operator in instanton backgrounds generate effective vertices violating chiral symmetry — the 't Hooft determinant — and **anomaly inflow** describes how anomalies on boundaries are canceled by bulk Chern–Simons terms, the mechanism underlying topological phases of matter (Level A; src: [D21-B61], [D21-B59]).

### 4.9.4 Lattice discretization; strong/weak coupling expansions; Monte Carlo (concept level)

Wilson's lattice gauge theory [implicit in [D21-B74], [D21-B91]] replaces continuous spacetime by a hypercubic grid with link variables U_μ(x) = exp(iaA_μ) taking values in the gauge group; the plaquette action Σ(1 − Re Tr U_plaquette)/g² preserves gauge invariance exactly, and the continuum limit a → 0 is taken at fixed physical scale via the RG (Level A; src: [D21-B74], [D21-B91]). The **strong-coupling expansion** in 1/g² produces a convergent series at large g — the lattice analogue of the high-temperature expansion — whose leading order already exhibits confinement via an area law for Wilson loops (Level A for the method; Level C for its quantitative connection to continuum confinement, src: [D21-B74], [D21-B91]). Numerical implementation details are deferred to §4.11 and Part 8.

## 4.10 Statistical and finite-temperature field theory

### 4.10.1 Imaginary-time formalism; Matsubara frequencies; thermal Green functions

At finite temperature T = 1/β, the partition function Z = Tr e^{−βH} is a Euclidean path integral over fields periodic (bosons) or antiperiodic (fermions) in imaginary time τ ∈ [0, β]: bosonic fields satisfy φ(τ + β) = φ(τ), fermionic ψ(τ + β) = −ψ(τ) (Level A; src: [D21-B74], [D21-B76]). Fourier transforming in τ discretizes the energies into **Matsubara frequencies** ω_n = 2πn/β (bosons) or (2n+1)π/β (fermions), replacing continuous energy integrals by discrete sums — thermal propagators are the zero-T propagators with k₀ → iω_n (Level A; src: [D21-B74]). The formalism is rigorous for equilibrium thermodynamics; real-time response functions require the more subtle Schwinger–Keldysh closed-time-path formalism (survey level, Level C for detailed claims, src: [D21-B74], [D21-B76]).

### 4.10.2 Classical/quantum correspondence; the effective potential at finite T

At high temperature, heavy modes decouple and the theory dimensionally reduces: the dominant contribution comes from the static (ω_n = 0) mode, so a d-dimensional quantum field theory at high T behaves like a (d−1)-dimensional classical statistical system — the deep reason QFT at finite T and classical critical phenomena share universality classes (Level A; src: [D21-B40], [D21-B81], Zinn-Justin [D21-B76]). Quantitatively, each bosonic Matsubara sum contributes a thermal mass correction of order T² to the effective potential — the famous Debye screening mass m_D² ~ g²T² for gauge bosons — and fermionic modes are suppressed by the factor e^{−m/T} for m ≫ T, so only light degrees of freedom survive in the high-T plasma (Level A; src: [D21-B74], [D21-B76]). The **finite-temperature effective potential** V_eff(φ, T) — computed by summing Matsubara modes in loops — drives symmetry restoration: the Coleman–Weinberg potential of §4.3.3 acquires temperature-dependent corrections that can restore a broken symmetry at high T, as in the electroweak phase transition of the early universe (Level A; src: [D21-B41], [D21-B74]).

### 4.10.3 Phase transitions in field theory; universality classes

Field theories exhibit the same phase-transition phenomenology as statistical systems: order parameters, symmetry breaking, critical exponents, and universality classes — because the RG fixed-point analysis of §4.8 applies verbatim (Level A; src: [D21-B40], Cardy [D21-B81]). The QCD finite-temperature transition — deconfinement and chiral symmetry restoration at T_c ≈ 155–160 MeV — is now computed quantitatively by lattice QCD [D21-B91] with controlled systematics, though the precise order and location at nonzero baryon density remain open because of the fermion sign problem (§4.11.3) (Level A for the crossover at μ_B = 0; Level C/D for the phase diagram at finite density, src: [D21-B91], [D21-B95]).

## 4.11 Numerical and computational QFT (concept level; implementation → D42)

### 4.11.1 Lattice discretization; continuum limit; scaling

The lattice formulation of §4.9.4 defines QFT nonperturbatively: the path integral becomes a finite-dimensional integral over link variables, evaluated by Monte Carlo importance sampling, and the theory is thereby defined without any reference to a continuum Lagrangian or perturbation theory (Level A; src: [D21-B74], [D21-B91]). The continuum limit requires tuning the bare coupling to a critical point of the lattice RG flow where the correlation length in lattice units diverges; physical observables are extracted from dimensionless ratios that are insensitive to the cutoff (Level A; src: [D21-B74], [D21-B91]).

### 4.11.2 Perturbative automation; loop integrals; master integrals (survey → D47)

Modern perturbative calculations are automated: Feynman rules are generated symbolically, loop integrals reduced by IBP to master integrals [D21-B55], and the masters evaluated by differential equations or direct integration — the Laporta algorithm and its descendants being the standard tools (Level A; src: [D21-B55]). The frontier amplitude methods (spinor-helicity, unitarity methods, amplitudes bootstrap) are surveyed to Part 10 and deferred to D47 (Level C for current capabilities, src: [D21-B95]).

### 4.11.3 Monte Carlo methods; the sign problem; finite-density limitations

Lattice Monte Carlo estimates expectation values by sampling field configurations with probability ∝ e^{−S_E}; the method is exponentially hard in the sign problem — when the Euclidean action is complex, as at nonzero baryon chemical potential in QCD, the probability weight is no longer positive and standard sampling fails (Level A for the problem; Level C/D for proposed solutions — complex Langevin, Lefschetz thimbles, density-of-states methods — src: [D21-B91], [D21-B95]). This is the principal obstacle to first-principles QCD at the densities relevant to neutron-star interiors and heavy-ion collisions (Level A for the obstacle; Level C for phenomenological workarounds, src: [D21-B95]).

*(Part 4 complete: §§4.1–4.11 all covered across Installments 3–4.)*

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (Part A: §§5.1–5.2 opening)

*(Part 5 spans §§5.1–5.9, ~7,000 words total. §§5.1 complete and §§5.2 opening here; §§5.2.4–5.9 continue in Installment 5. This part collects the canonical equations of QFT — the formulas that recur throughout Parts 6–15 — with symbols, units, assumptions, and validity flags.)*

## 5.1 Field equations and classical Lagrangians

### 5.1.1 The scalar field: Klein–Gordon equation; massive and massless cases

A real scalar field φ(x) with Lagrangian density ℒ = ½(∂_μφ)(∂^μφ) − ½m²φ² − V(φ) yields the **Klein–Gordon equation** (□ + m²)φ = 0, where □ = ∂_μ∂^μ = ∂²/∂t² − ∇² in mostly-minus metric (Level A; src: [D21-B70], [D21-B74]). The massless case m = 0 gives □φ = 0, conformally invariant in 4D; the massive case describes spin-0 particles — pions in chiral EFT, the Higgs boson, inflaton candidates — with m the physical mass after renormalization (Level A; src: [D21-B74]). Interactions are encoded in V(φ): the φ⁴ term λφ⁴/4! gives the simplest renormalizable self-interacting scalar theory, and a Mexican-hat potential V = −μ²φ²/2 + λφ⁴/4! produces spontaneous symmetry breaking (§3.4.3) (Level A; src: [D21-B74]).

### 5.1.2 The Dirac equation; Weyl/Majorana spinors; gauge-covariant derivatives

A Dirac spinor ψ with ℒ = ψ̄(iγ^μ∂_μ − m)ψ satisfies the **Dirac equation** (iγ^μ∂_μ − m)ψ = 0, with γ^μ the 4×4 Dirac matrices obeying {γ^μ, γ^ν} = 2η^{μν} (Level A; src: [D21-B70], [D21-B74]). In the chiral (Weyl) basis the equation decouples into left- and right-handed two-component Weyl spinors; a **Majorana spinor** satisfies ψ = ψ^c = Cψ̄^T and describes a neutral fermion equal to its own antiparticle — the field content of possible neutrino masses and of supersymmetric partners (Level A; src: [D21-B74]). Gauge interactions replace ∂_μ by the covariant derivative D_μ = ∂_μ + igA_μ, coupling the fermion to the gauge field minimally (Level A; src: [D21-B26], [D21-B74]).

### 5.1.3 Maxwell/Yang–Mills equations; Bianchi identity; source equations

The Abelian gauge field A_μ with field strength F_{μν} = ∂_μA_ν − ∂_νA_μ gives the **Maxwell equations** ∂_μF^{μν} = j^ν (inhomogeneous) and ∂_{[λ}F_{μν]} = 0 (Bianchi identity, the homogeneous pair) — the equations of classical electrodynamics recovered as the m → 0 limit of QED (Level A; src: [D21-B70]). For non-Abelian groups the field strength acquires the commutator term and the equations become **Yang–Mills equations** D_μF^{μν} = j^ν with covariant derivative acting on the adjoint index; the Bianchi identity remains D_{[λ}F_{μν]} = 0 identically (Level A; src: [D21-B26], [D21-B74]). The Yang–Mills Lagrangian density is ℒ_YM = −(1/2g²)Tr(F_{μν}F^{μν}) — normalized so that the coupling g carries the interaction strength — and the equations of motion follow from varying A_μ: D_μF^{μν} = g j^ν, with j^ν the matter current (Level A; src: [D21-B26], [D21-B74]).

### 5.1.4 Nonlinear sigma models; WZW terms; Chern–Simons terms (survey)

Three classes of nonstandard field equations recur in modern QFT. **Nonlinear sigma models** describe maps from spacetime into a target manifold with Lagrangian ℒ = (1/2g²)Tr(∂_μφ)(∂^μφ), where φ takes values in a Lie group or coset — the effective theory of pions (chiral Lagrangian) and of Anderson localization (Level A; src: [D21-B42], [D21-B85]). The **Wess–Zumino–Witten (WZW) term** [D21-B57] adds a topological action on a 3-manifold bounding spacetime, required for the current algebra of the model to close and producing Kac–Moody symmetry at level k (Level A; src: [D21-B57]). **Chern–Simons theory** in 2+1D adds ℒ_CS = (k/4π)ε^{μνρ}Tr(A_μ∂_νA_ρ + (2i/3)A_μA_νA_ρ), a topological field theory whose equations of motion are flatness conditions F = 0 and which underlies the fractional quantum Hall effect and anyonic statistics [D21-B59–B61] (Level A; src: [D21-B59]–[D21-B61]).

## 5.2 Quantization equations

### 5.2.1 Canonical commutation/anticommutation relations; equal-time algebra

Canonical quantization promotes fields to operators obeying equal-time relations: for a real scalar field, [φ(x,t), π(y,t)] = iδ³(x−y) with π = ∂ℒ/∂φ̇ = φ̇; for a Dirac field, {ψ_a(x,t), ψ̄_b(y,t)} = γ⁰_{ab}δ³(x−y) (equivalently {ψ_a, π_b} = iδ_abδ³ with π_ψ = iψ̄γ⁰) (Level A; src: Greiner–Reinhardt [D21-B72], Peskin–Schroeder [D21-B73]). The relations are supplemented by the requirement that all other equal-time commutators vanish; they encode the uncertainty principle and, through the spin-statistics theorem, enforce that integer-spin fields commute and half-integer-spin fields anticommute for causality (Level A; src: [D21-B74]).

### 5.2.2 Heisenberg equations of motion; interaction-picture evolution (opening)

In the Heisenberg picture the field operators obey i∂_t𝒪 = [𝒪, H], with H the full interacting Hamiltonian; for the free field this reproduces the classical field equation, while interactions generate operator mixing and anomalous terms (§5.6). The interaction picture splits evolution into free propagation plus the interaction Hamiltonian H_I(t), yielding the **Dyson series** S = T exp(−i∫H_I dt) — the foundation of canonical perturbation theory and of the Feynman rules (§4.6) (Level A; src: [D21-B73], [D21-B74]). A subtlety flagged in §3.5.4: Haag's theorem implies the interaction picture is not a rigorous unitary equivalence in 4D, so perturbation theory is asymptotic — this is the price of the formalism's power (Level A for the theorem; Level B for implications, src: [D21-B74]).

### 5.2.3 Path-integral generating functionals; Schwinger–Dyson equations (opening)

The generating functional Z[J] = ∫𝒟φ exp(iS[φ] + i∫Jφ) produces all time-ordered Green functions by functional differentiation: ⟨0|T φ(x₁)…φ(x_n)|0⟩ = (−i)ⁿ δⁿZ/δJ(x₁)…δJ(x_n)|_{J=0} (Level A; src: [D21-B14], [D21-B69]). The **Schwinger–Dyson equations** follow from the invariance of the path integral under field shifts δφ: they express the quantum equations of motion as relations among Green functions — e.g., for φ⁴ theory, (□ + m²)⟨φ(x)X⟩ = −iλ⟨φ³(x)X⟩ − iδ-functional terms — and form an infinite hierarchy truncated only by approximation schemes such as the skeleton expansion or truncations of the effective action (Level A; src: [D21-B70], [D21-B73]). Their modern descendant is the exact RG flow equation, which has the same structure with a Wilsonian cutoff replacing the UV regulator (Level A; src: [D21-B39], [D21-B76]).

*(§§5.2.4–5.9 — LSZ reduction, optical theorem/un­itarity relations, Ward/Slavnov–Taylor identities, RG equations, gauge theory equations, anomaly/topology equations, finite-temperature equations, 2D/integrable equations, and the equation catalog — continue in Installment 5.)*

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        21 — Quantum Field Theory
CURRENT DOCUMENT ID:   PHYS-D21
CURRENT PART:          5 (fundamental laws/principles/equations, Part A opening)
CURRENT CHAPTER:       Ch. 1–5 (Parts 1–5 Part A)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.7, Inst-01); Part 2 complete
                       (§§2.1–2.10, Inst-01/02); Part 3 complete
                       (§§3.1–3.3 Inst-02; §§3.4–3.10 Inst-03);
                       Part 4 complete (§§4.1–4.2 Inst-03;
                       §§4.3.3–4.11 Inst-04);
                       Part 5 §5.1 (field equations and classical
                       Lagrangians) complete; §5.2 §§5.2.1–5.2.3
                       (equal-time algebra, Heisenberg/interaction
                       picture, path-integral generating functionals
                       and Schwinger–Dyson equations) complete
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.2.4–5.9; Parts 6–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,029 this installment; cumulative
                       29,896 of 80,000 target (~37.4%)
SOURCES CONSULTED:     Feynman 1948–49 [B14]; Schwinger [B13]; Faddeev–Popov
                       [B27]; BRST [B28]; Kugo–Ojima [B29];
                       Slavnov–Taylor [B30]; Ward–Takahashi [B31];
                       't Hooft–Veltman [B33]; 't Hooft MS [B34];
                       MSbar [B35]; Gross–Wilczek/Politzer [B36];
                       Bjorken/Callan–Gross [B37]; Kadanoff [B38];
                       Wilson RG [B39]; Wilson–Kogut [B40];
                       Callan–Symanzik/Coleman–Weinberg [B41];
                       Weinberg EFT [B42]; Wilson OPE [B43];
                       BPST [B47]; 't Hooft–Polyakov [B48];
                       Julia–Zee [B49]; Bogomolny [B50];
                       Nielsen–Olesen [B51]; Gribov [B52];
                       Laporta [B55]; BPZ [B56]; WZW [B57];
                       c-theorem [B58]; Witten TQFT [B59];
                       Kitaev [B60]; Wen [B61]; PDG [B67];
                       Peskin–Schroeder [B73]; Weinberg QTF [B74];
                       Itzykson–Zuber [B70]; Srednicki [B75];
                       Zinn-Justin [B76]; Zuber [B77];
                       Coleman, Aspects [B78]; Aitchison–Hey [B79];
                       Cardy RG/CFT [B81, B82]; Di Francesco [B83];
                       Ginsparg [B84]; Wen QFT many-body [B85];
                       Schweber [B87]; lattice QCD collaborations
                       [B91]; Collins factorization [B93];
                       current-research reviews [B95]
FIGURES DOCUMENTED:    Figure 4.1 — gauge orbit / gauge-fixing
                       hypersurface with Gribov copies and Gribov
                       region (described); Figure 4.2 — two-loop
                       QED vertex diagram and BPHZ forest structure
                       (described); (carried: Figures 2.2, 2.3,
                       3.1, 3.2, 3.3 from prior installments)
WORKED EXAMPLES:       Yukawa propagator Fourier transform
                       G(r) = e^{−mr}/(4πr) with numerical check
                       for pion: λ = ℏc/m_πc² = 197.327/134.98
                       ≈ 1.462 fm, V(r) unit check MeV·fm/fm = MeV;
                       Λ_QCD extraction from α_s(M_Z) = 0.1179:
                       β₀ = 9 (n_f = 3), Λ ≈ 245 MeV with
                       dimensionless-log unit check;
                       (carried: π⁰→γγ width, Schwinger term, QCD
                       beta function, running α from Inst-02/03)
CROSS-REFERENCES CREATED: D20 (QM), D16 (relativity), D07 (stat
                       mech/critical phenomena), D22
                       (phenomenology), D24/D26 (topological
                       phases/condensed matter), D33 (cosmology),
                       D42 (computation), D46/D47 (frontiers),
                       D03 (math), D11 (electromagnetism/optics)
UNRESOLVED RESEARCH QUESTIONS: muon g−2 tension (Level C/D);
                       W mass (Level C/D); lattice-vs-dispersive HVP
                       (Level C/D); strong-CP problem; Yang-Mills
                       mass gap (deferred to Parts 11–13); Gribov
                       ambiguity implications (deferred to Part 10);
                       resurgence/transseries frontier status
                       (Level C/D); sign problem at finite density
                       (Level C/D); axiomatic existence of
                       interacting 4D QFTs
KNOWN ERRORS REQUIRING REVIEW: none identified; bibliographic keys
                       B1–B95 used per plan/BIBLIOGRAPHY.md numbering
EXACT NEXT GENERATION TASK: Write PHYS-D21-Inst-05.md — complete
                       Part 5 (§§5.2.4–5.9: LSZ reduction and
                       asymptotic completeness, optical theorem and
                       unitarity relations, Ward/Slavnov–Taylor
                       identities, Callan–Symanzik/RG equations,
                       OPE/Wilson coefficients/anomalous dimensions,
                       factorization/evolution equations/dispersion
                       relations, gauge theory equations, anomaly and
                       topology equations, finite-temperature
                       equations, 2D/integrable equations, and the
                       §5.9 equation catalog) per TOC allocation
                       (~7,000 words planned for Inst-05).
```
