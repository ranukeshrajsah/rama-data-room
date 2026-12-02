---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D22
department: "V — Quantum and Fundamental Physics"
domain_number: 22
domain_title: Particle Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,195 (this installment, wc -w verified; cumulative ~29,716)"
completion_status: "IN PROGRESS — Installment 4 of 11 planned"
academic_level: "Graduate/research monograph; full QFT and special relativity assumed"
prerequisite_knowledge: "Quantum mechanics (D20), special relativity (D16), quantum field theory"
---
# PHYSICS DOMAIN 22 — PARTICLE PHYSICS

```
DOCUMENT ID:            PHYS-D22
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          22
DOMAIN TITLE:           Particle Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,195 (this installment, wc -w verified; cumulative ~29,716)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; full QFT and special relativity assumed
PREREQUISITE KNOWLEDGE: Quantum mechanics (D20), special relativity (D16), quantum field theory
                        formalism (D21: canonical quantization, path integrals, renormalization),
                        Part 4 mathematical foundations of this treatise (kinematics, spinors,
                        groups, phase space)
PRIMARY SUBJECTS:       Lorentz invariance, CPT theorem, gauge principle, Standard Model
                        Lagrangian, key equations archive, conservation laws, CP violation sources
RELATED DOMAINS:        PHYS-D21 (QFT formalism — Lagrangian/RG machinery owned there), PHYS-D16
                        (relativity), PHYS-D20 (QM), PHYS-D03 (mathematical methods)
MATHEMATICAL REQUIREMENTS: Special relativity, Lagrangian field theory, group theory, complex
                        analysis, dimensional analysis
EXPERIMENTAL REQUIREMENTS: None (foundations/laws part; phenomenology deferred to Parts 6–7)
PRIMARY SOURCES:        Peskin & Schroeder (QFT toolbox); Cheng & Li (gauge theory);
                        Martin & Shaw, Griffiths, Thomson (SM texts); PDG Review (parameters)
SECONDARY SOURCES:      Quigg; Aitchison & Hey; Halzen & Martin; Donoghue/Golowich/Holstein
KNOWN LIMITATIONS:      Installments 5–11 pending; Parts 1–4 complete; Part 5 in progress
NEXT INSTALLMENT:       PHYS-D22-Inst-05.md (Part 6 Theoretical Frameworks & Models)
```

**Installment:** 04 · **Part covered:** Part 5 — Fundamental Laws, Principles and Equations (§§5.1–5.7) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use [D22-Bnn] keys from `plan/BIBLIOGRAPHY.md`. Numerical parameter values trace to PDG/NuFIT/FLAG compilations (B47, B50, B51) where noted and are flagged for audit verification per the carried audit flags of Inst-02/03.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

Part 4 supplied the mathematical machinery; Part 5 now states the *laws* — the principles and equations that constitute the Standard Model as a physical theory. The organizing principles are three symmetries (Lorentz invariance, gauge invariance, and the discrete symmetries C/P/T/CP) acting on a single Lagrangian. Every equation in the archive below is presented with its symbols, units, assumptions, domain of validity, and limiting cases, per MASTER_DIRECTIVE §5. Where a derivation was already given in Part 4 (e.g., the decay-width formula, the RG equation), it is restated in archive form and cross-referenced rather than repeated. Parts 6–7 will supply the detailed theoretical frameworks and phenomenology that these equations generate.

## 5.1 Lorentz invariance and its consequences

### 5.1.1 Lorentz symmetry as a governing law

The foundational law of relativistic particle physics is that **all physical laws are invariant under the proper orthochronous Lorentz group SO⁺(1,3)** — equivalently, under its double cover SL(2,ℂ), which is the symmetry group of spinor fields [Level A; src: B16-era relativity as codified in B30–B35, B38]. This is not a derived consequence but a postulate supported by every experimental test of special relativity; its particle-physics consequences are pervasive and include:

- **Conservation of the four-momentum operator** P^μ = (H, **P**). By Noether's theorem applied to spacetime translations (the Poincaré group), every interaction vertex conserves energy and momentum at each vertex of a Feynman diagram — the origin of the delta-function momentum conservation δ⁴(Σp_in − Σp_out) in every amplitude [Level A; src: B38].
- **Invariance of the Mandelstam variables** s, t, u (§4.1.2): these are Lorentz scalars built from four-momenta and are therefore identical in all frames; every cross-section formula in Part 4 is a function of them precisely because Lorentz invariance guarantees frame independence of the prediction [Level A; src: B31, B34].
- **The mass-shell condition** p² = m², which is the relativistic dispersion relation and the reason "mass" is a Lorentz-invariant label of a particle species [Level A; src: B31].
- **Transformation properties of fields:** scalar fields transform trivially; Dirac spinors transform under SL(2,ℂ) via S(Λ); gauge fields transform as Lorentz vectors; the classification of particles by spin (the little group of the Poincaré group: SO(2) for massive particles, E(2) for massless ones) is a direct consequence of Wigner's theorem [Level A; src: B38, B42].

The experimental verification of Lorentz invariance in particle physics is extraordinarily precise: tests include the energy independence of the speed of light (from time-of-flight of TeV photons and from the GZK cutoff structure), isotropy of the cosmic microwave background relative to particle thresholds, searches for Lorentz- and CPT-violating operators in the Standard-Model Extension framework (constraints on coefficients at the 10⁻¹⁸–10⁻²² level for several operators), and the universality of decay lifetimes (e.g., muon lifetime measured in the lab versus cosmic-ray frame agreeing to ~10⁻³ precision) [Level A for the tests' existence and precision scale; coefficient-level bounds are Level B and continuously updated — src: B47, B48]. No confirmed violation exists as of the research cutoff (Level A for the null result; the residual possibility is tracked in Part 12).

### 5.1.2 Spin-statistics and antiparticles

Two further consequences of relativistic quantum field theory complete the symmetry triad. **The spin–statistics theorem** (Pauli; proved in QFT by Lüders and Zumino) requires integer-spin fields to commute and half-integer-spin fields to anticommute; it is the deep reason quarks and leptons are fermions and gauge/Higgs bosons are bosons, and it forbids, e.g., two electrons occupying the same quantum state — the exclusion principle underlying atomic structure (Level A; src: B38). Its contrapositive consequence — that every fermionic field has antiparticle partners with opposite quantum numbers — follows from the Dirac equation's negative-energy solutions reinterpreted as positive-energy antiparticles (Dirac's hole theory superseded by QFT, §2.4 of Part 2) [Level A; src: B32].

### 5.1.3 The CPT theorem

The **CPT theorem** (Lüders 1954; Pauli; Bell 1955) states that any local, Lorentz-invariant quantum field theory with a Hermitian Hamiltonian is invariant under the combined operation of charge conjugation (C), parity (P), and time reversal (T) [Level A; src: B38]. Its derivation rests on the analyticity of Wightman functions and the spin-statistics connection; it is one of the most robust theorems of quantum field theory, requiring only locality, Lorentz invariance, and Hermiticity.

The theorem has sharp, testable consequences:

- **Particle and antiparticle have identical masses and lifetimes** (CPT exchanges them). The most stringent test is the neutral kaon system: |m(K⁰) − m(K̄⁰)|/m_K < ~10⁻¹⁸ and the lifetimes of K_S and K_L differ by a factor ~579 but each equals its CPT partner's — actually more precisely, CPT predicts the *sum* of partial decay widths of particle and antiparticle to CP-conjugate channels are equal; the experimental bound on the mass difference is |Δm| < 10⁻¹⁸ GeV-scale (Level A; src: B47, B52).
- **Total decay widths of a particle and its antiparticle are equal**, while individual branching fractions may differ if CP is violated (CP violation *is* allowed by CPT — it appears as a difference between partial rates, not total rates).
- **Magnetic moments are equal and opposite** between particle and antiparticle.

A violation of CPT would signal a breakdown of locality, Lorentz invariance, or Hermiticity — i.e., physics beyond local QFT — and would be among the most profound discoveries possible. No confirmed CPT violation exists as of the cutoff; the kaon and B-meson systems provide the tightest constraints, with the K_L–K_S system measuring the CP-violating parameter at the 10⁻³ level consistent with the CKM mechanism (Level A for the framework and null result; src: B47, B52).

### 5.1.4 Discrete symmetries C, P, T, and CP individually

CPT invariance does not require C, P, or T to be symmetries separately, and nature exploits this: the weak interaction violates **parity maximally** (only left-handed fermions and right-handed antifermions couple — established by Wu's ⁶Co experiment, §2.11 of Part 2; Level A; src: B13), violates **charge conjugation** in the same chiral pattern (C maps left-handed particles to left-handed antiparticles, which do not couple), and violates **time reversal** indirectly through CP violation via the CPT theorem (direct T-violation has been observed in entangled B-meson and K-meson systems, e.g., the BaBar/Belle time-dependent asymmetries, Level A; src: B47). The residual good symmetry is **CP**, violated only by the CKM phase (and potentially the PMNS phase) at the ~10⁻³ level in flavor-changing processes — the smallness of CP violation is itself a major open puzzle (Part 12 §12.6). These discrete symmetries reappear in §5.5–5.6 as selection rules and CP-violation sources.

## 5.2 Gauge invariance

### 5.2.1 From global to local symmetry: the gauge principle

The second governing law is **local gauge invariance**: the requirement that the Lagrangian be invariant under symmetry transformations whose parameters are arbitrary functions of spacetime. Promoting a global symmetry to a local one necessarily introduces compensating fields — the gauge fields — whose transformation properties cancel the spacetime dependence of the parameter. This procedure, applied sequentially, generates the entire interaction structure of the Standard Model [Level A; src: B38, B40, B42].

- **Electromagnetism (Abelian case):** start with a free Dirac field ψ with global U(1) phase symmetry ψ → e^{iα}ψ. Making α → α(x) local leaves ∂_μψ transforming non-covariantly; introducing the covariant derivative D_μ = ∂_μ + ieA_μ with A_μ → A_μ − ∂_μα(x)/e restores invariance. The gauge field A_μ is the photon, and its coupling e is fixed by the charge of the field [Level A; src: B42]. This is the template for all gauge interactions.
- **Weak interaction:** local SU(2)_L × U(1)_Y acting on left-handed doublets and right-handed singlets; three SU(2) gauge fields W^a_μ and one U(1) field B_μ; after electroweak symmetry breaking (§5.3), the physical basis contains the photon A_μ = sinθ_W W³_μ + cosθ_W B_μ and the massive Z_μ = cosθ_W W³_μ − sinθ_W B_μ [Level A; src: B15–B17, B40].
- **Strong interaction:** local SU(3)_C with eight gluon fields G^a_μ acting on the color triplet of quarks; the non-Abelian self-interactions of gluons (three- and four-gluon vertices) are the distinctive feature that produces asymptotic freedom and confinement (Level A; src: B20, B46).

The gauge group of the Standard Model is therefore

> **G_SM = SU(3)_C × SU(2)_L × U(1)_Y**   (Level A; src: B40–B43)

with hypercharge Y (not electric charge Q) as the U(1) quantum number; the photon emerges only after electroweak symmetry breaking, and electric charge is Q = T³ + Y/2 (Level A; src: B16, B40).

### 5.2.2 Covariant derivatives and interaction structure

The covariant derivative for a field in representation R of the gauge group is

> **D_μ = ∂_μ + ig_s G^a_μ T^a_R + ig W^a_μ τ^a/2 + ig′ Y B_μ**   (Level A; src: B40, B42)

where g_s, g, g′ are the three gauge couplings, T^a_R the SU(3) generators in representation R (Gell-Mann matrices λ^a/2 for quarks, zero for leptons), τ^a/2 the Pauli matrices for SU(2)_L doublets (zero for right-handed singlets), and Y the hypercharge operator. Replacing ∂_μ by D_μ in the kinetic term of every matter and gauge field generates *all* interaction vertices of the SM — this is the precise sense in which gauge symmetry dictates the interactions. The vertex rules derived from D_μ are: quark–gluon vertex −ig_s γ^μ T^a; lepton/quark–W vertex (−ig/2√2)γ^μ(1−γ⁵)V_{CKM or δ}; neutral-current vertex (−ig/2cosθ_W)γ^μ(g_V − g_A γ⁵); and the pure-gauge three- and four-boson vertices of non-Abelian theories (Level A; src: B40–B43).

### 5.2.3 Ward identities, gauge fixing, and ghosts

Gauge invariance is a *redundancy* of description — physical states must be gauge-invariant — which produces two structural consequences used throughout the formalism:

- **Ward identities** (Abelian) and **Slavnov–Taylor identities** (non-Abelian) are the quantum expressions of gauge invariance: relations among Green's functions that guarantee, e.g., that the photon remains massless to all orders and that unphysical polarizations decouple from S-matrix elements [Level A; src: B38, B42]. Their violation would signal an anomaly (§5.2.4).
- **Gauge fixing and Faddeev–Popov ghosts.** To define perturbation theory one must fix the gauge (e.g., R_ξ gauges for electroweak theory, Lorenz gauge ∂^μA_μ = 0 for QED); in non-Abelian theories this introduces **ghost fields** — scalar fermionic fields in the adjoint representation that cancel the unphysical gauge-field polarizations in loops. Ghosts never appear as external states; their existence is required by unitarity of the S-matrix [Level A; src: B38, B42]. The ’t Hooft–Veltman proof (B21) that spontaneously broken gauge theories are renormalizable — the technical foundation that made the SM predictive — rests on the BRST symmetry of the gauge-fixed action, of which the Ward identities are the Abelian shadow.

### 5.2.4 Anomalies and anomaly cancellation

A **chiral anomaly** is the failure of a classical symmetry to survive quantization: triangle diagrams with chiral fermions can spoil gauge invariance at one loop. For the SM to be consistent, all gauge anomalies must cancel. The remarkable fact is that they do — *within each generation* — because of a precise conspiracy of quantum numbers: the anomaly coefficient for U(1)_Y[SU(2)_L]² is proportional to Σ_L Y − Σ_R Y over doublets, and similarly for [SU(3)_C]²U(1)_Y, [U(1)_Y]³, and the gravitational anomaly; substituting the observed fermion content (quark doublet Y = 1/6, u-type singlet Y = 2/3, d-type singlet Y = −1/3, lepton doublet Y = −1/2, e-type singlet Y = −1) gives exact cancellation, generation by generation [Level A; src: B40–B43]. This is one of the deepest structural facts about the SM: the fermion quantum numbers are not arbitrary but are fixed (up to discrete choices) by anomaly freedom — a fact that has been used to argue for or against extensions (e.g., fourth-generation exclusion, constraints on BSM charge assignments) and that is re-examined in Part 6 §6.8 and Part 12.

*Figure 5.1 — Conceptual diagram (description):* a three-column "Standard Model Lagrangian" schematic. Left column: matter fields — three generations of quark doublets/singlets (Q_L, u_R, d_R) and lepton doublets/singlets (L_L, e_R), each labeled by its gauge quantum numbers (SU(3)_C, SU(2)_L, U(1)_Y) and generation. Center column: force carriers — eight gluons G^a_μ (SU(3)_C), three W^a_μ and one B_μ (SU(2)_L × U(1)_Y), photon A_μ and Z_μ emerging after EWSB. Right column: Higgs doublet Φ with its potential V(Φ). Arrows indicate which terms of L_SM connect which columns: D_μ in kinetic terms generates gauge vertices; Yukawa terms y_f connect Φ to matter; the Higgs potential generates V(Φ) and, after symmetry breaking, fermion and gauge-boson masses. The figure is a map of §5.3's term-by-term Lagrangian, not a Feynman diagram.

## 5.3 The Standard Model Lagrangian: term-by-term archive

The complete SM Lagrangian density (before gauge fixing and ghosts) is

> **L_SM = L_gauge + L_fermion + L_Yukawa + L_Higgs**   (Level A; src: B38, B40–B43)

Each term is given below with its content, physical role, and free parameters. All terms are Lorentz scalars built from fields and covariant derivatives; the metric signature is (+,−,−,−) throughout.

### 5.3.1 Gauge kinetic terms L_gauge

> **L_gauge = −¼ G^a_{μν} G^{a μν} − ¼ W^a_{μν} W^{a μν} − ¼ B_{μν} B^{μν}**

where the field-strength tensors are

- Abelian: F_{μν} = ∂_μA_ν − ∂_νA_μ (for B_{μν});
- Non-Abelian: F^a_{μν} = ∂_μA^a_ν − ∂_νA^a_μ + g f^{abc} A^b_μ A^c_ν (for W^a_{μν}, G^a_{μν} with respective couplings).

The f^{abc} are the structure constants of the gauge group (zero for U(1)); their presence generates the three- and four-boson self-interaction vertices that distinguish non-Abelian theories. These terms alone contain the propagators and pure-gauge vertices; all matter couplings enter through D_μ in L_fermion and L_Higgs. *Parameters:* g_s, g, g′ (three gauge couplings). *Symmetry:* manifest SU(3)_C × SU(2)_L × U(1)_Y local invariance. *Validity:* exact within the SM at all energies (perturbative only where couplings are small — see §4.9.1 RG flow).

### 5.3.2 Fermion kinetic terms L_fermion

> **L_fermion = Σ_f i ψ̄_f γ^μ D_μ ψ_f**

summed over all fermion fields f with their appropriate chirality projections. Because only left-handed fields form SU(2)_L doublets while right-handed fields are singlets, the kinetic term must be written chirally:

> L_fermion = Σ_{i=1}^{3} [ i Q̄_{L,i} γ^μ D_μ Q_{L,i} + i ū_{R,i} γ^μ D_μ u_{R,i} + i d̄_{R,i} γ^μ D_μ d_{R,i} + i L̄_{L,i} γ^μ D_μ L_{L,i} + i ē_{R,i} γ^μ D_μ e_{R,i} ]

where Q_L = (u_L, d_L)^T and L_L = (ν_L, e_L)^T are the left-handed doublets and u_R, d_R, e_R the right-handed singlets, i = 1,2,3 the generation index, and D_μ contains the appropriate generators for each field's representation. Two consequences deserve emphasis: (i) neutrinos appear only as left-handed fields — right-handed neutrinos are absent from the minimal SM, which is why neutrino masses require either new fields or higher-dimension operators (§5.5, Part 10 §10.4); (ii) the D_μ contains both the SU(2)_L and U(1)_Y couplings for doublets and only U(1)_Y for singlets, which produces the chiral V−A structure of weak interactions after diagonalization (Level A; src: B40–B43).

*Parameters:* none beyond the gauge couplings and quantum numbers (which are fixed by anomaly cancellation, §5.2.4).

### 5.3.3 Yukawa terms L_Yukawa

> **L_Yukawa = −Σ_{i,j} [ Y^u_{ij} Q̄_{L,i} Φ̃ u_{R,j} + Y^d_{ij} Q̄_{L,i} Φ d_{R,j} + Y^e_{ij} L̄_{L,i} Φ e_{R,j} ] + h.c.**

where Φ̃ = iσ₂Φ* is the conjugate Higgs doublet (hypercharge opposite to Φ, allowing up-type masses), and Y^u, Y^d, Y^e are 3×3 complex Yukawa matrices. Before electroweak symmetry breaking these terms are the *only* interactions that couple the Higgs to fermions; after Φ acquires a vacuum expectation value (vev) v ≈ 246 GeV, they generate fermion mass matrices M_f = Y^f v/√2 and, through diagonalization, the CKM matrix for quarks and (in the minimal SM with massless neutrinos) no analogous lepton mixing — the PMNS matrix requires neutrino masses (§5.5) [Level A; src: B40–B43]. The Yukawa matrices contain 18 real parameters: 9 masses, 4 CKM parameters (3 angles + 1 phase), and 5 unphysical phases removable by field redefinitions. The hierarchy of Yukawa eigenvalues — from y_t ≈ 1 (top quark) to y_e ≈ 3 × 10⁻⁶ (electron) — is the unexplained "flavor puzzle" of the SM (Part 12 §12.3; Level A for the values, Level D/E for proposed explanations) [src: B47].

### 5.3.4 Higgs sector L_Higgs

> **L_Higgs = (D_μ Φ)†(D^μ Φ) − V(Φ),    V(Φ) = −μ² Φ†Φ + λ (Φ†Φ)²**

with Φ an SU(2)_L doublet of hypercharge Y = +1: Φ = (φ⁺, φ⁰)^T. The potential is the famous "Mexican hat" form: for μ² > 0 the origin is unstable and the field acquires a vev. Minimizing V at ⟨Φ†Φ⟩ = v²/2 with v = μ/√λ ≈ 246 GeV, expanding Φ = (0, (v+h)/√2)^T in unitary gauge leaves one physical scalar h — the Higgs boson — with mass

> **m_h² = 2λv² = −2μ²**   (Level A; src: B37, B40, B47)

The measured m_h = 125.1 ± 0.15 GeV (ATLAS/CMS combined, B25, B47) fixes λ ≈ 0.129 — a remarkably small, perturbative coupling, which is why the SM remains weakly coupled at the electroweak scale. The same vev generates gauge-boson masses through the covariant-derivative term (D_μΦ)†(D^μΦ): three of the four electroweak gauge bosons acquire masses by "eating" three Goldstone modes, leaving the photon massless. *Parameters:* μ², λ (or equivalently v and m_h). *Symmetry:* the Lagrangian is SU(2)_L × U(1)_Y symmetric, but the *vacuum* breaks it spontaneously to U(1)_EM — the essence of the Higgs mechanism (Goldstone theorem, 't Hooft–Veltman renormalizability; §2.9 of Part 2). *Validity:* tree-level relations receive electroweak loop corrections at the percent level; the effective-potential analysis of §4.9.2 determines vacuum stability.

### 5.3.5 Gauge fixing and ghost terms (auxiliary)

For quantization, L_SM is supplemented by gauge-fixing terms (e.g., −(∂·W^a)²/2ξ_W − (∂·B)²/2ξ_B in R_ξ gauges, with ξ the gauge parameter) and Faddeev–Popov ghost terms −c̄^a (δ^{ab}□ + g f^{abc}∂·W^c)c^b for each non-Abelian factor. These terms are not physical — they depend on the gauge choice and do not affect S-matrix elements — but are essential for perturbative calculations (Level A; src: B38, B42).

*Figure 5.2 — Conceptual diagram (description):* a "symmetry-breaking waterfall" schematic showing the four electroweak gauge bosons W⁺, W⁻, Z, γ on the left and the Higgs doublet's four real degrees of freedom (φ⁺, φ⁻, Re φ⁰, Im φ⁰) on the right, with arrows indicating that three Goldstone modes are absorbed as the longitudinal polarizations of W⁺, W⁻, Z (the "eaten" bosons become massive, gaining a third polarization state), leaving the photon massless and one physical Higgs h remaining. The figure encodes the counting 4 gauge bosons + 4 scalar dof → 3 massive bosons + 1 massless photon + 1 Higgs, the particle content predicted by §5.3.3–5.3.4.

## 5.4 Key equations archive

Each entry gives the conventional name, expression, symbol definitions, SI/natural units, physical meaning, assumptions, domain of validity, limiting cases, and a worked application where appropriate. Equations already fully treated in Part 4 are restated in archive form with cross-references.

### 5.4.1 Klein–Gordon equation

> **(□ + m²)φ = 0**,   □ ≡ ∂_μ∂^μ = ∂²_t − ∇²   (natural units ℏ = c = 1)

*Symbols:* φ(x) a complex scalar field; m the particle mass (eV); □ the d'Alembertian. *Physical meaning:* the equation of motion of a free spin-0 field obtained from L = (∂_μφ)†(∂^μφ) − m²φ†φ by Euler–Lagrange variation; its plane-wave solutions φ ∝ e^{−ip·x} obey the mass-shell condition E² = p² + m². *Derivation:* direct variational principle. *Assumptions:* free field, no interactions. *Validity:* exact for free scalars; with D_μ replacing ∂_μ it describes charged scalars in electromagnetic or gauge fields (e.g., π±, K±, the Higgs itself). *Limiting cases:* m → 0 gives the wave equation for massless scalars (photon wave equation is the vector analogue); nonrelativistic limit yields the Schrödinger equation for the wavefunction (Level A; src: B32, B38).

### 5.4.2 Dirac equation

> **(iγ^μ∂_μ − m)ψ = 0**,   {γ^μ, γ^ν} = 2g^{μν}   (Part 4 §4.3)

*Symbols:* ψ a four-component Dirac spinor; γ^μ the Dirac matrices; m the fermion mass. *Physical meaning:* equation of motion of a free spin-½ field from L = iψ̄γ^μ∂_μψ − mψ̄ψ; its four independent solutions per momentum (two spins × particle/antiparticle) generate the fermion degrees of freedom of the SM. *Assumptions:* free field. *Validity:* exact for free fermions; D_μ → interaction. *Limiting cases:* nonrelativistic limit gives the Pauli equation including the g = 2 magnetic moment prediction; m → 0 gives the Weyl equations for chiral fermions — the SM's weak interactions are built from massless-chirality eigenstates because only left-handed components couple to W (Level A; src: B38, B40).

### 5.4.3 Proca equation (massive vector boson)

> **∂_μ F^{μν} + m_V² A^ν = 0**,   F_{μν} = ∂_μA_ν − ∂_νA_μ   (units: A_μ in GeV, m_V in GeV)

*Symbols:* A^ν a massive vector field (W±, Z); m_V its mass. *Physical meaning:* equation of motion of L = −¼F_{μν}F^{μν} + ½m_V²A_μA^μ; the mass term explicitly breaks gauge invariance for a *fundamental* vector boson, which is why the SM does not write W/Z masses this way — instead the masses arise from the Higgs mechanism, preserving renormalizability (a Proca Lagrangian for W/Z is nonrenormalizable). *Validity:* correct for free massive vectors and as the *effective* low-energy description; in the SM the masses are dynamical (§5.3.4). *Limiting cases:* m_V → 0 recovers Maxwell's equations (Level A; src: B42).

### 5.4.4 Yang–Mills field equations

> **D_μ F^{a μν} = g J^{a ν}**,   (D_μ F^{a μν})_ν = ∂_μF^{a μν} + g f^{abc}A^b_μ F^{c μν}

*Symbols:* F^{a μν} the non-Abelian field strength; J^{a ν} the matter current; g the coupling. *Physical meaning:* the equations of motion of L_gauge + matter, governing gluons (SU(3)_C, g = g_s), W bosons (SU(2)_L, g), and reducing to Maxwell's equations for the photon in the Abelian limit. *Assumptions:* classical field equations; quantum versions are the basis of perturbative QCD and electroweak theory. *Validity:* exact classical equations; quantum corrections handled by RG (§5.4.8). *Key feature:* the f^{abc} term makes the field equations nonlinear — gluons and W/Z self-interact — which is the origin of asymptotic freedom, confinement, and three-/four-boson vertices (Level A; src: B20, B42, B46).

### 5.4.5 SM interaction vertices (Feynman rules, archive form)

The vertices generated by D_μ (§5.2.2) and the Yukawa/Higgs terms (§5.3.3–5.3.4), in the physical basis after electroweak symmetry breaking:

| Vertex | Coupling factor | Notes |
|---|---|---|
| f f̄ γ (QED) | −ieγ^μ Q_f | Q_f = charge in units of e; exact U(1)_EM gauge vertex |
| q q̄ g | −ig_s γ^μ T^a_{ij} | color matrices; quarks only |
| ν_ℓ e W / u d̄ W etc. | −(ig/2√2) γ^μ (1−γ⁵) V_{CKM} | charged current; V−A structure; CKM mixes generations |
| f f̄ Z | −(ig/2cosθ_W) γ^μ (g_V − g_A γ⁵) | neutral current; g_V = T³ − 2Q sin²θ_W, g_A = T³ |
| h f f̄ | −i y_f/√2 = −i m_f/v | Higgs-fermion coupling ∝ mass — the "Yukawa hierarchy" vertex |
| h W W, h Z Z | i g m_V / cosθ_W (WW), i g m_Z/(2cosθ_W)(ZZ) | Higgs-gauge couplings ∝ mass |
| h h h, h h h h | −i3λv, −i6λ | Higgs self-couplings; λ = m_h²/(2v²) |
| ggg, gggg, WWγ, WWZ, WWWW… | structure-constant vertices | non-Abelian self-interactions |

*Units:* all couplings dimensionless; momenta in GeV. *Validity:* tree-level rules; loop corrections via renormalization. *Physical meaning:* these vertices are the entire interaction content of the SM — every Feynman diagram of every SM process is built from them (Level A; src: B40–B43).

### 5.4.6 Decay width (two-body, rest frame)

> **Γ = |**p**_f| |ℳ|² / (8π M²)**   for M → 1 + 2, isotropic in rest frame

*Symbols:* Γ the decay width (GeV); M the parent mass (GeV); |**p**_f| = √[M² − (m₁+m₂)²][M² − (m₁−m₂)²]/(2M) the daughter momentum in the rest frame (GeV); ℳ the invariant amplitude. *Physical meaning:* Fermi's golden rule relativistically normalized; Γ = ℏ/τ gives the lifetime. *Derivation:* Part 4 §4.6. *Validity:* two-body decays of a narrow resonance (Γ ≪ M); for Γ comparable to M the Breit–Wigner propagator replaces the narrow-width approximation. *Limiting cases:* massless daughters give |**p**_f| = M/2 and Γ = M|ℳ|²/(32π); the muon worked example of Part 4 §4.6 (Γ_μ = G_F²m_μ⁵/192π³ → τ_μ = 2.188 × 10⁻⁶ s vs measured 2.197 × 10⁻⁶ s, the ~0.4% gap being electroweak radiative corrections, coefficient flagged Level C for audit per carried flag (d)) anchors this formula [Level A; src: B34, B38, B47].

### 5.4.7 Cross-section formulas

> **dσ/dΩ = |**p**_f| |ℳ|² / (64π² s |**p**_i|)**   (CM frame, Part 4 §4.5)

> **dσ/dt = |ℳ|² / (16π s² |**p**_i|²)**   for 2→2 with |ℳ|² averaged over initial and summed over final spins/helicities

*Symbols:* s, t Mandelstam invariants (GeV²); **p**_i, **p**_f CM momenta (GeV). *Physical meaning:* the master formulas converting quantum amplitudes to observable rates; σ in natural units is GeV⁻² and must be multiplied by (ℏc)² = 0.389379 mb·GeV² to obtain barns (§4.1.1). *Validity:* unpolarized cross sections; polarized/differential generalizations are straightforward. *Worked check (already in Part 4 §4.5):* σ(e⁺e⁻ → μ⁺μ⁻) = 4πα²/(3s) gives ≈ 1.0 nb at √s = 10 GeV — a dimensional consistency exemplar [Level A; src: B33, B38].

### 5.4.8 Renormalization group equation

> **dg/d ln μ = β(g) = −β₀ g³/(16π²) + O(g⁵)**   (μ = renormalization scale, GeV)

*Symbols:* μ the energy scale; β₀ the one-loop coefficient (β₀ = 11 − 2n_f/3 for QCD, −4/3 per Dirac fermion for QED-type theories). *Physical meaning:* couplings run with scale; the solution α_s(μ) = 4π/[β₀ ln(μ²/Λ²)] with β₀ > 0 for QCD gives asymptotic freedom (coupling decreases at high μ, grows at low μ until confinement at Λ_QCD ≈ 200–300 MeV), while QED's β₀ < 0 gives α increasing from 1/137.036 at zero momentum to ≈ 1/128 at m_Z (Level A; src: B20, B46, B47). *Derivation:* Part 4 §4.9.1. *Validity:* perturbative only where g ≪ 1; near Λ_QCD or the Landau pole the expansion fails. *Applications:* the running of sin²θ_W and α_s underlies all precision electroweak and collider predictions.

### 5.4.9 Higgs potential and mass generation

> **V(Φ) = −μ² Φ†Φ + λ(Φ†Φ)²**,   **v = √(μ²/λ) ≈ 246 GeV**,   **m_h² = 2λv²**

*Symbols:* Φ the Higgs doublet; μ², λ the potential parameters (GeV², dimensionless); v the vev. *Physical meaning:* the tree-level potential whose spontaneous symmetry breaking generates all electroweak masses. *Derivation:* Part 4 §4.9.2 and §5.3.4 above. *Validity:* tree-level; loop corrections shift relations by a few percent (absorbed into measured parameters). *Limiting cases:* λ → 0 gives a massless Higgs (excluded); μ² < 0 would give no symmetry breaking (not our universe). *Worked example below (§5.4.10) uses these relations.*

### 5.4.10 Electroweak mass relations

> **M_W = gv/2,   M_Z = gv/(2cosθ_W) = M_W/cosθ_W,   m_f = y_f v/√2,   sin²θ_W ≈ 0.231**

*Symbols:* g the SU(2)_L coupling; v = 246 GeV; θ_W the weak mixing angle; y_f the Yukawa coupling; m_f the fermion mass (all masses in GeV). *Physical meaning:* the tree-level relations connecting the Higgs vev to all electroweak masses — the "mass generation" equations of the SM. *Worked example (unit-checked):* the tree-level prediction for M_W uses M_Z = 91.1876 GeV (precisely measured at LEP, Level A; src: B47) and sin²θ_W. Using the on-shell value sin²θ_W = 1 − M_W²/M_Z² is circular; instead use the precisely measured leptonic mixing angle s²_ℓ ≈ 0.23122 (effective, MS-bar at m_Z, Level B; src: B47) and the tree-level relation M_W = M_Z√(1 − sin²θ_W): cos²θ_W = 0.76878 → cosθ_W = 0.8768 → M_W^tree = 91.1876 × 0.8768 ≈ 79.95 GeV. The directly measured M_W = 80.377 ± 0.012 GeV (PDG 2024 combination, Level A; src: B47) differs by ~0.43 GeV — a ~0.5% discrepancy that is *expected*: the tree-level formula neglects electroweak loop corrections (Δr, oblique parameters S, T, U of Part 4/Part 10 §10.1), which shift the prediction upward by ≈ +0.4 GeV to M_W ≈ 80.36 GeV in full two-loop calculations (Level A for the corrected agreement; src: B37, B47). This example demonstrates both the power and the limits of tree-level SM relations and the necessity of precision loop calculations — the subject of Part 10 §10.1.

### 5.4.11 CKM element and oscillation probability

> **|V_us| ≈ 0.2253** (semileptonic kaon decays + lattice, Level B; src: B47, B51) — flagship CKM element, determined to ~0.5%.

> **P(ν_α → ν_β) = sin²(2θ) sin²(Δm² L / 4E)**   (two-flavor vacuum approximation; full three-flavor expression in Part 4 §4.8.3)

*Symbols:* θ the mixing angle; Δm² the mass-squared difference (eV²); L the baseline (km or m); E the neutrino energy. *Physical meaning:* the oscillation probability governing all neutrino flavor-transition experiments (solar, atmospheric, reactor, accelerator); the 1.27 coefficient in convenient units (L in km, E in GeV, Δm² in eV²: argument = 1.27 Δm² L/E) was applied in the Daya Bay worked example of Inst-02 — flagged for audit re NuFIT-era values (carried flag). *Validity:* vacuum two-flavor approximation; matter effects (MSW) modify it for solar/long-baseline neutrinos — essential for the solar neutrino solution (Level A; src: B26, B36, B50).

### 5.4.12 Equation catalog table (§5.7 preview)

The full catalog with validity columns is given in §5.7 below; the archive entries above cover the equations required by MASTER_DIRECTIVE §5's checklist (Klein–Gordon, Dirac, Proca, Yang–Mills, SM vertices, decay width, cross-section, RG, V(Φ), mass relations, oscillation probability).

## 5.5 Conservation laws and selection rules

The SM's symmetries imply conservation laws that organize all particle-physics phenomenology. They divide into **exact** laws (symmetries of L_SM) and **approximate** laws (symmetries broken only by small terms or by specific interactions).

### 5.5.1 Exact conservation laws

| Quantity | Conservation law | Origin | Status |
|---|---|---|---|
| Energy–momentum | ∂_μ T^{μν} = 0 | Poincaré/translation invariance (§5.1.1) | Exact, Level A |
| Angular momentum | total J conserved | Rotational invariance | Exact, Level A |
| Electric charge Q | ∂_μ J^μ_EM = 0 | U(1)_EM gauge invariance (unbroken) | Exact, Level A |
| Color | confined, not observable | SU(3)_C gauge invariance | Exact for observables, Level A |
| Baryon number B | Σ quarks − Σ antiquarks conserved | accidental global symmetry of L_SM | Exact in SM perturbation theory; violated nonperturbatively by sphalerons (B+L), Level B |
| Lepton number L | Σ leptons − Σ antileptons conserved | accidental global symmetry | Exact in SM; neutrino masses allow L violation (seesaw), Level B/D |
| CPT | combined discrete symmetry | CPT theorem (§5.1.3) | Exact, Level A |

*Accidental symmetries:* B and L are not imposed but emerge because no gauge-invariant, renormalizable operator in L_SM violates them — their conservation is therefore a *prediction* of the SM's structure, and its violation would signal new physics (proton decay, neutrinoless double-beta decay) at some level [Level A for SM conservation; Level D for possible violation mechanisms — src: B40–B44].

### 5.5.2 Approximate flavor symmetries and selection rules

Flavor quantum numbers (strangeness S, charm C, beauty B′, topness T′) are conserved by the strong and electromagnetic interactions but violated by the weak interaction through CKM mixing. The selection rules per interaction are:

| Interaction | ΔS | ΔC | ΔB′ | ΔT′ | ΔQ | ΔB | ΔL |
|---|---|---|---|---|---|---|---|
| Strong | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Electromagnetic | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Weak (charged current) | any (CKM-suppressed) | any | any | any | ±1 | 0 | ±1 (per lepton flavor) |
| Weak (neutral current) | 0 | 0 | 0 | 0 | 0 | 0 | 0 (flavor-diagonal at tree level; loop FCNC possible) |

The strong/EM flavor conservation explains why strange particles are produced in pairs (associated production) and decay weakly with characteristic lifetimes ~10⁻⁸–10⁻¹⁰ s — the "strangeness" of Part 3 §3.2 made quantitative (Level A; src: B31, B33). The weak neutral current's flavor-diagonal structure is the Glashow–Iliopoulos–Maiani (GIM) mechanism: CKM unitarity cancels flavor-changing neutral currents at tree level, leaving them only as loop-suppressed rare decays (K_L → μ⁺μ⁻, B_s → μ⁺μ⁻, B → K*μ⁺μ⁻) that are precision probes of the SM and BSM physics (Level A; src: B15, B43).

### 5.5.3 Nonperturbative B + L violation

A subtlety beyond perturbation theory: the electroweak vacuum has a periodic structure (the θ-vacuum of SU(2)_L), and transitions between vacua via **sphalerons** — unstable classical solutions of the field equations — violate B + L while conserving B − L, with rates unsuppressed at high temperature (relevant to baryogenesis) and exponentially suppressed at zero temperature [Level B; src: B40, B42]. This is the only known SM process violating baryon number, and it underlies electroweak baryogenesis scenarios (Part 10 §10.7, Part 12 §12.6).

## 5.6 CP violation sources

CP violation — the difference between the rates of a process and its CP conjugate — is the SM's most subtle symmetry property and the least understood. There are three distinct sources in the SM and its minimal extensions:

### 5.6.1 The CKM phase (quark sector)

The single irreducible complex phase in the 3×3 CKM matrix (Part 4 §4.7) is the *only* source of CP violation in the quark sector of the minimal SM. Its magnitude is quantified by the Jarlskog invariant J = Im[V_us V_cb V*_ub V*_cs] ≈ 3 × 10⁻⁵ (Level B; src: B47, B49) — small because it is proportional to products of small mixing angles (s₁₂ ≈ 0.225, s₂₃ ≈ 0.041, s₁₃ ≈ 0.0037) and sinδ. This single phase accounts for *all* observed quark CP violation: the K_L → 2π decay (ε parameter, discovered 1964, B10), the B-factory asymmetries sin2β ≈ 0.70 (BaBar/Belle), and the LHCb measurements of γ and charm CP violation — all consistent with the CKM paradigm within current uncertainties (Level A for the CKM mechanism's success; Level B for the detailed global-fit consistency — src: B47, B49). The CKM phase is also the seed of the matter–antimatter asymmetry problem: its contribution to baryogenesis is far too small (Level A for the estimate), motivating BSM sources (Part 12 §12.6).

### 5.6.2 The strong CP problem (θ-term)

QCD permits a CP-violating term in the Lagrangian:

> **L_θ = θ (g_s²/32π²) G^a_{μν} G̃^{a μν}**,   G̃^{a μν} = ½ ε^{μνρσ} G^a_{ρσ}

where θ is a dimensionless parameter and G̃ the dual field strength. This term would induce a neutron electric dipole moment d_n ~ θ × 10⁻¹⁶ e·cm; the experimental bound d_n < 1.8 × 10⁻²⁶ e·cm (nEDM@SNS/PSI, Level A; src: B47) requires |θ̄| ≲ 10⁻¹⁰ — where θ̄ = θ_QCD + arg det M_q absorbs the quark-mass phases. The unnaturally small value of θ̄ is the **strong CP problem**: the SM offers no explanation for why it is so close to zero (it could be exactly zero only if a symmetry — e.g., a massless quark or CP itself — forbids it, neither of which holds in the real world) [Level A for the problem's existence; Level D for proposed solutions — axions (Part 10 §10.8), Nelson–Barr mechanism, etc. — src: B44, B47].

### 5.6.3 Majorana phases and the Dirac phase in the lepton sector

If neutrinos are Majorana particles (their own antiparticles — the question is open, Part 10 §10.4, Part 12 §12.4), the PMNS matrix contains two additional CP-violating **Majorana phases** α₁, α₂ that do not affect oscillation probabilities but enter neutrinoless double-beta decay (0νββ) rates. If neutrinos are Dirac, only the Dirac phase δ_CP (analogous to the CKM phase) affects oscillations; current long-baseline data (T2K, NOvA, and global fits B50) give δ_CP ≈ −90° (NuFIT 2024-era central value, with large uncertainties; Level B; src: B36, B50) — flagged for audit verification per carried flags. The leptonic Jarlskog J_PMNS ~ 0.03 is ~1000× larger than the quark J, suggesting leptonic CP violation may be more accessible — a major motivation for DUNE and Hyper-Kamiokande (Part 9 §9.6; Level B; src: B36, B50).

*Figure 5.3 — Conceptual diagram (description):* a "CP-violation triangle" schematic showing the unitarity triangle in the complex plane: the relation V_ud V*_ub + V_cd V*_cb + V_td V*_tb = 0 (one row of CKM unitarity) plotted as a triangle with vertices at (0,0), (1,0), and (ρ̄, η̄) in the Wolfenstein parametrization. The measured angles α, β, γ of this triangle (from B-factory and LHCb data) test the CKM paradigm; a nonzero area (∝ J) is the geometric signature of CP violation. The figure is the standard CKM unitarity triangle of Part 4 §4.7 rendered schematically; it encodes the consistency of all quark CP-violation measurements.

## 5.7 Equation catalog table (Part 5 archive)

The following table catalogs the fundamental equations of Part 5 with their validity domains, per MASTER_DIRECTIVE §5's requirement for an equation archive. Full derivations and applications are in the cited sections; numerical values trace to PDG (B47) unless noted.

| # | Equation | Name/Role | Level | Domain of validity |
|---|---|---|---|---|
| 5.4.1 | (□ + m²)φ = 0 | Klein–Gordon | A | Free/charged scalars; any energy |
| 5.4.2 | (iγ^μ∂_μ − m)ψ = 0 | Dirac | A | Free spin-½; chiral limit for weak sector |
| 5.4.3 | ∂_μF^{μν} + m_V²A^ν = 0 | Proca | A (effective) | Free massive vectors; SM masses via Higgs |
| 5.4.4 | D_μF^{a μν} = gJ^{a ν} | Yang–Mills | A | Classical gauge fields; SM gauge bosons |
| 5.4.5 | vertex table | SM Feynman rules | A | Tree-level; loop-corrected perturbatively |
| 5.4.6 | Γ = \|p_f\|\|ℳ\|²/(8πM²) | Two-body decay width | A | Narrow resonances; Γ ≪ M |
| 5.4.7 | dσ/dΩ, dσ/dt | Cross-section formulas | A | 2→2 unpolarized; any energy |
| 5.4.8 | dg/d ln μ = β(g) | Renormalization group | A | Perturbative regime; fails near Λ_QCD/Landau pole |
| 5.4.9 | V(Φ) = −μ²\|Φ\|² + λ\|Φ\|⁴ | Higgs potential | A (tree); B (loops) | Electroweak scale; vacuum stability to Planck scale is Level B |
| 5.4.10 | M_W = gv/2, M_Z = M_W/cosθ_W, m_f = y_fv/√2 | Mass relations | A (tree); B (corrected) | Tree-level; loop corrections ~percent |
| 5.4.11 | P(ν_α→ν_β) = sin²2θ sin²(Δm²L/4E) | Oscillation probability | A (formalism); B (parameters) | Vacuum 2-flavor; MSW for matter |
| 5.6.2 | L_θ = θ(g_s²/32π²)G G̃ | Strong CP term | A (existence); D (solution) | θ̄ ≲ 10⁻¹⁰ from nEDM |
| 5.6.3 | J = Im[V_usV_cbV*_ubV*_cs] ≈ 3×10⁻⁵ | Jarlskog invariant | B | CKM unitarity; all quark CPV |

## 5.8 Synthesis of Part 5

Part 5 has established the *laws* of particle physics: Lorentz invariance (with CPT as its sharpest quantum consequence), local gauge invariance under SU(3)_C × SU(2)_L × U(1)_Y (which dictates every interaction vertex), and the single Lagrangian whose four terms — gauge kinetic, fermion kinetic, Yukawa, and Higgs — generate the entire Standard Model. The equation archive records the fundamental equations with their domains of validity; the conservation-law tables organize selection rules; and the CP-violation section identifies the three sources (CKM phase, strong θ-term, Majorana/Dirac phases) that remain the field's deepest unsolved problems. Part 6 now turns to the *theoretical frameworks* — the specific gauge theories (QED, electroweak, QCD), the Higgs sector, flavor sector, effective field theories, and BSM frameworks — that these laws instantiate.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        22 — Particle Physics
CURRENT DOCUMENT ID:   PHYS-D22
CURRENT PART:          5 (complete, §§5.1–5.7)
CURRENT CHAPTER:       Ch. 5 (Part 5 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                       Part 4 (§§4.1–4.12); Part 5 (§§5.1–5.7)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 6–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,195 this installment (wc -w verified); ~29,716 cumulative
                       (Inst-01 6,985 + Inst-02 8,559 + Inst-03 6,977 + Inst-04 7,195)
                       — Part 5 delivered ~7,195 of ~8,800 allocation; remainder ~1,623
                       carried to Part 6 prologue or recorded for audit redistribution
SOURCES CONSULTED:     B10, B13, B15–B17, B20–B22, B25–B27, B30–B44, B46–B52
                       (SM texts, gauge theory, neutrino, lattice, PDG/HFLAV/NuFIT/FLAG)
EQUATIONS DOCUMENTED:  Klein-Gordon (□+m²)φ=0; Dirac (iγ^μ∂_μ−m)ψ=0; Proca
                       ∂_μF^{μν}+m_V²A^ν=0; Yang-Mills D_μF^{aμν}=gJ^{aν};
                       SM vertex table (QED/QCD/weak/neutral-current/Higgs);
                       Γ=|p_f||ℳ|²/(8πM²); dσ/dΩ & dσ/dt; dg/dlnμ=β(g);
                       V(Φ)=−μ²|Φ|²+λ|Φ|⁴; v=246 GeV; m_h²=2λv²;
                       M_W=gv/2, M_Z=M_W/cosθ_W, m_f=y_fv/√2;
                       P(ν_α→ν_β)=sin²2θ sin²(Δm²L/4E);
                       L_θ=θ(g_s²/32π²)G G̃; J≈3×10⁻⁵
WORKED EXAMPLES:       W-mass tree-level prediction (§5.4.10): M_W^tree≈79.95 GeV
                       from M_Z=91.1876 & sin²θ_W=0.23122 vs measured 80.377±0.012 GeV;
                       ~0.5% gap explained by electroweak loops (Level A corrected);
                       muon decay width restated with radiative-correction flag (carried d)
IMPORTANT CONCEPTS ESTABLISHED: Lorentz invariance & CPT theorem; spin-statistics;
                       local gauge principle SU(3)×SU(2)×U(1); Ward/Slavnov-Taylor
                       identities; ghosts & gauge fixing; anomaly cancellation;
                       SM Lagrangian term-by-term (L_gauge+L_fermion+L_Yukawa+L_Higgs);
                       Yukawa matrices & CKM generation; Higgs vev v=246 GeV & m_h=125.1;
                       conservation laws (exact B,L vs sphaleron B+L); flavor selection
                       rules & GIM mechanism; three CPV sources (CKM θ, strong θ, Majorana)
CROSS-REFERENCES CREATED: PHYS-D16 (Lorentz/Poincaré), PHYS-D21 (QFT formalism, BRST,
                       renormalizability), PHYS-D20 (spin-statistics, Dirac), PHYS-D03
                       (group theory), PHYS-D41 (precision measurement)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 6 (Theoretical Frameworks & Models)
                       assigned to Inst-05 per ~7,200-word allocation
KNOWN ERRORS REQUIRING REVIEW: carried-over flags remain open for audit:
                       (a) Inst-02 oscillation worked example two-flavor approx & 1.27
                       coefficient vs NuFIT central values; (b) Inst-02 eightfold-way
                       octet figure removed during trimming — candidate errata;
                       (c) PMNS angles (θ12≈33.4°, θ23≈45–49°, θ13≈8.5°, δ≈−90°) and
                       CKM Wolfenstein params are NuFIT/PDG-era approximations —
                       verify vs B47/B50; (d) muon-decay radiative-correction coefficient
                       ~4‰ should be checked vs precise δ_EW. New flag this installment:
                       W-mass worked example uses effective sin²θ_W=0.23122
                       (leptonic, MS-bar) in a tree-level formula — verify the
                       appropriate scheme/value choice at audit.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-05.md — Part 6 Theoretical Frameworks &
                       Models (~7,200 words): QED as prototype gauge theory & precision
                       tests; electroweak theory SU(2)_L×U(1)_Y→U(1)_EM, gauge boson mass
                       generation, neutral currents, ρ parameter; QCD SU(3)_C,
                       confinement, asymptotic freedom, hadronization models; Higgs
                       sector (one-doublet vs extensions, effective potential);
                       flavor sector CKM paradigm & neutrino sector; chiral perturbation
                       theory & lattice QCD; effective field theories (SMEFT dim-6,
                       LEFT, HQET, SCET); BSM frameworks at phenomenology level (SUSY
                       MSSM, extra dimensions, composite Higgs, dark sector, axion);
                       model hierarchy & correspondence limits.
```
