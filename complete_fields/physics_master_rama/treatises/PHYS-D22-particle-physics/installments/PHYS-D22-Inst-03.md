---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-03.md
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
actual_word_count: "6,977 (this installment, wc -w verified; cumulative ~22,521)"
completion_status: "IN PROGRESS — Installment 3 of 11 planned"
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
ACTUAL WORD COUNT:      6,977 (this installment, wc -w verified; cumulative ~22,521)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; full QFT and special relativity assumed
PREREQUISITE KNOWLEDGE: Quantum mechanics (D20), special relativity (D16), quantum field theory
                        formalism (D21: canonical quantization, path integrals, renormalization)
PRIMARY SUBJECTS:       Relativistic kinematics, group theory, Dirac algebra, scattering theory,
                        phase space, CKM/PMNS parametrization, renormalization group, lattice gauge
                        theory, HEP statistics, detector geometry
RELATED DOMAINS:        PHYS-D21 (QFT formalism — this part applies it), PHYS-D16 (relativity),
                        PHYS-D03 (mathematical methods), PHYS-D41 (experimental method),
                        PHYS-D45 (accelerator physics)
MATHEMATICAL REQUIREMENTS: Special relativity, group theory (Lie groups SU(N), U(1)),
                        tensor analysis, complex analysis (analyticity), linear algebra
EXPERIMENTAL REQUIREMENTS: None (mathematical foundations part)
PRIMARY SOURCES:        Peskin & Schroeder (QFT toolbox); Muta (perturbative QCD); Giunti & Kim
                        (neutrino parametrization); PDG Review (parameter values)
SECONDARY SOURCES:      Martin & Shaw; Griffiths; Halzen & Martin; Thomson
KNOWN LIMITATIONS:      Installments 4–11 pending; Parts 1–3 complete; Part 4 in progress
NEXT INSTALLMENT:       PHYS-D22-Inst-04.md (Part 5 Fundamental Laws, Principles & Equations)
```

**Installment:** 03 · **Part covered:** Part 4 — Mathematical Foundations (§§4.1–4.12) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7 with source classes per STANDARDS_ADDENDUM S2; citations use [D22-Bnn] keys from `plan/BIBLIOGRAPHY.md`. Numerical parameter values trace to PDG/NuFIT compilations (B47, B50) where noted; all such values are flagged for audit verification.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

Particle physics is distinguished from most of physics by the *simultaneous* demand for special relativity, quantum mechanics, and group theory in a single formalism. This part develops the mathematical machinery that every subsequent part of the treatise uses: the relativistic kinematics of colliders, the group-theoretic language of gauge symmetry and flavor, the spinor algebra underlying fermions, the QFT toolbox inherited from D21, scattering theory and phase space, the CKM and PMNS mixing parametrizations, renormalization-group flow, lattice gauge theory, the statistical toolkit of high-energy experiments, and the geometry mathematics of detectors. Throughout, the guiding principle is that each mathematical structure is presented with its *physical* interpretation, its assumptions, and its domain of validity — mathematics without physics is notation, and physics without mathematics is anecdote.

## 4.1 Relativistic kinematics for particle physics

### 4.1.1 Natural units and dimensional bookkeeping

Particle physics is conducted almost entirely in **natural units** ℏ = c = 1, in which energy, momentum, mass, inverse length, and inverse time all carry the same dimension and are measured in electronvolts (eV; 1 GeV = 10⁹ eV) [Level A; src: B30–B35]. The conversion factors are constants of nature, not approximations:

- ℏ = 6.582119569 × 10⁻²⁵ GeV·s (CODATA, via PDG B47);
- ℏc = 0.1973269804 GeV·fm;
- 1 GeV⁻¹ = 1.97327 × 10⁻¹⁶ m = 6.5821 × 10⁻²⁵ s (since c = 1);
- 1 GeV = 1.60218 × 10⁻¹⁰ J;
- a cross section of 1 GeV⁻² equals (ℏc)² = 0.389379 mb = 3.89379 × 10⁸ pb.

The last conversion is the workhorse of collider physics: theoretical amplitudes are computed in powers of GeV⁻² and must be multiplied by (ℏc)² ≈ 0.3894 mb·GeV² to yield barn-scale cross sections. Forgetting this factor is the single most common dimensional error in particle-physics calculations (cf. Part 3 misconceptions catalog, Inst-02 §3.11). Natural units are not a change of physics but a change of bookkeeping: restoring SI units at any point is always possible and is the required unit-check discipline of this treatise (MASTER_DIRECTIVE §6C).

### 4.1.2 Four-momenta, invariant mass, and Mandelstam variables

All relativistic kinematics rests on the Minkowski metric signature (+, −, −, −) used throughout this corpus (consistent with D16 and D21), under which the four-momentum of a particle of mass m is p^μ = (E, **p**) with the mass-shell constraint

> p² ≡ p^μ p_μ = E² − |**p**|² = m²   (Level A)

where E = √(|**p**|² + m²). The quantity E is the *total* energy including rest mass — a point of perpetual confusion with nonrelativistic students (see §3.10 distinctions).

For a 2 → 2 scattering process a(p₁) + b(p₂) → c(p₃) + d(p₄), the complete kinematic content is captured by the **Mandelstam variables**:

> s = (p₁ + p₂)²,   t = (p₁ − p₃)²,   u = (p₁ − p₄)²   (Level A; src: B32, B38)

with the identity s + t + u = m₁² + m₂² + m₃² + m₄². Each variable is Lorentz-invariant: s is the squared center-of-mass (CM) energy; t is the squared four-momentum transfer in the "direct" channel (the momentum carried from particle 1 to particle 3); u is the crossed-channel transfer. The physical meaning of s, t, u is that they are the three independent ways to pair four four-momenta into Lorentz scalars — the kinematics of any 2 → 2 process is fully described by two independent invariants (say s and t) plus azimuthal symmetry.

**Kinematic thresholds.** Production of a final state is possible only when s ≥ (Σ_f m_f)² in the CM frame — the total energy must at least equal the sum of final-state rest masses. For example, e⁺e⁻ → W⁺W⁻ requires √s ≥ 2M_W ≈ 160.8 GeV using M_W = 80.377 GeV (PDG 2024, Level A; src: B47). This is why the LEP2 program began scanning just above threshold and why the LHC's parton-level √ŝ = √s_pp·√(x₁x₂) must exceed threshold even though √s_pp = 13 TeV: most parton pairs carry only a few percent of the proton momentum.

**Figure 4.1** (description): a standard two-by-two diagram showing incoming four-momenta p₁ (top left) and p₂ (bottom left) annihilating into an intermediate state, emerging as p₃ (top right) and p₄ (bottom right); the three Mandelstam pairings are drawn as three different ways of grouping the four external legs — s pairs (12)↔(34), t pairs (13)↔(24), u pairs (14)↔(23) — illustrating that s, t, u are the three Lorentz-invariant "channels" of one process, related by crossing symmetry (the same amplitude describes related processes with particles analytically continued between channels). This crossing/channel structure underlies dispersion relations and unitarity constraints used in Part 10 (amplitude methods).

### 4.1.3 Collider reference frames: CM versus laboratory

In fixed-target experiments the laboratory frame is natural; in colliders it is not. A collider with beam energies E₁, E₂ and a crossing angle produces partonic collisions whose CM frame generally moves along the beam axis relative to the lab. For symmetric pp or p p̄ collisions at √s = 13 TeV, the partonic CM moves with rapidity boost β_cm ≈ ½ ln(x₁/x₂), which for typical x₁ ≠ x₂ is O(1) units of rapidity — substantial. All scattering amplitudes, cross-section formulas, and decay kinematics are simplest in the CM frame; detector observables must be boosted back to the lab frame (§4.12). The invariant mass of any system of particles is computed directly from summed four-momenta, M² = (Σᵢ pᵢ)², and is frame-independent — the workhorse of resonance reconstruction (Part 7, §7.1).

### 4.1.4 Rapidity, pseudorapidity, and transverse observables

Because beams are along the z-axis, the natural coordinates are transverse. The **transverse momentum** p_T = √(p_x² + p_y²) is Lorentz-invariant under boosts along z and is the primary momentum variable at hadron colliders. The **rapidity**

> y = ½ ln[(E + p_z)/(E − p_z)]   (Level A)

has the property that it adds under longitudinal Lorentz boosts: a boost by β shifts y → y + ½ ln[(1+β)/(1−β)], so differences Δy are boost-invariant. For massless particles (or ultra-relativistic approximations) rapidity reduces to **pseudorapidity** η = −ln tan(θ/2), a purely geometric function of the polar angle θ measured from the beam axis, used universally in detector acceptance (|η| < 2.5 for ATLAS/CMS central trackers, Level A; src: B33, B34). Pseudorapidity coverage defines the "central" versus "forward" detector regions and hence what physics each can see — e.g., forward detectors like LHCb and the proposed Forward Physics Facility exploit the high-pseudorapidity region where SM cross sections for electroweak and diffractive processes remain large relative to backgrounds.

## 4.2 Group theory as used in particle physics

Symmetry is the deepest organizing principle of the Standard Model (Part 3, §3.4), and its mathematics is Lie group theory. The needed structures are compact, simply-connected Lie groups and their representations.

### 4.2.1 Lie algebras and generators

For a compact Lie group G, the Lie algebra 𝔤 is the tangent space at the identity, spanned by Hermitian generators T^a satisfying

> [T^a, T^b] = i f^{abc} T^c   (Level A)

where f^{abc} are the (real, totally antisymmetric) structure constants. Elements of the group near the identity are U = exp(i α_a T^a). The two groups that dominate particle physics are:

- **SU(2)** (isospin, weak isospin, spin): generators T^a = σ^a/2 (Pauli matrices), f^{abc} = ε^{abc}, dimension 3, fundamental representation **2** (doublet), adjoint **3**.
- **U(1)** (hypercharge, electromagnetism): single generator, abelian (f = 0), fundamental representation is a phase e^{iα}.
- **SU(3)** (flavor — historical Eightfold Way; color — QCD): generators T^a = λ^a/2 with the eight Gell-Mann matrices λ^a, Tr(λ^a λ^b) = 2δ^{ab}, fundamental **3**, antifundamental **3̄**, adjoint **8**.

The normalization convention matters: with T^a = σ^a/2, Tr(T^a T^b) = ½δ^{ab} for SU(2) and Tr(T^aT^b) = ½δ^{ab} for SU(3) as well (both conventions appear in the literature; this treatise uses the "half-Gell-Mann" normalization consistently, as in B31, B32).

### 4.2.2 Representations and Casimir operators

Physical states transform under representations of the symmetry group; the *dimension* of the representation determines how many states appear. For SU(3), irreducible representations are labeled by two integers (p, q) — the numbers of upper and lower indices in Young-tableau notation — giving dimensions like **1** (singlet), **3** and **3̄** (triplet/antitriplet), **8** (octet), **10** and **10̄** (decaplet/antidecuplet). The hadron spectrum of §2.7 is precisely the decomposition of qqq and qq̄ systems into these representations: the light baryons fill an octet plus decuplet; mesons fill singlets and octets. **Casimir operators** — group-invariant quadratic (and higher) combinations of generators — label representations: for SU(3), C₂ = Σ_a T^a T^a has eigenvalues (p² + q² + pq + 3p + 3q)/3, distinguishing e.g. singlet (C₂ = 0), triplet (4/3), octet (3), decuplet (6). Mass splittings within a multiplet are governed by symmetry *breaking* — for flavor SU(3), by the different masses of u, d, s quarks; for color SU(3), the symmetry is exact but *hidden* by confinement, so only color-singlet states are physical (Level A; src: B31, B32, B35).

### 4.2.3 Young tableaux for hadrons

Young tableaux give the combinatorial rule for decomposing tensor products of quark representations: totally symmetric tableaux correspond to symmetric flavor-spin states, antisymmetric columns to color singlets, etc. The rule that three quarks must form a color antisymmetric singlet (the only gauge-invariant qqq state under SU(3)_color) is what forces the spin-flavor wavefunction to be symmetric and resolves the Δ⁺⁺(uuu) spin-statistics puzzle of §2.7 — three identical fermions cannot occupy a fully symmetric state without an antisymmetric degree of freedom, which color supplies. Young-tableau methods remain the fastest way to enumerate hadron multiplets and are still taught as the standard tool for flavor classification (Level A; src: B31, B35).

### 4.2.4 From global to local symmetry: the gauge principle

The decisive step from classification to dynamics is *gauging*: promoting a global symmetry to a local one — parameters α_a(x) depending on spacetime point — requires introducing gauge fields A^a_μ that transform inhomogeneously, with field strength F^a_{μν} = ∂_μA^a_ν − ∂_νA^a_μ + g f^{abc} A^b_μ A^c_ν. The non-Abelian term g f^{abc}A^b_μA^c_ν makes gluons self-interact — the structural origin of asymptotic freedom (§4.9). The Standard Model gauge group is G_SM = SU(3)_C × SU(2)_L × U(1)_Y, with the product structure meaning each factor acts independently: color on quarks, weak isospin on left-handed doublets, hypercharge on all fields. The electric charge emerges as a *combination* Q = T³ + Y/2, unbroken after electroweak symmetry breaking (Part 5, §5.2; Level A; src: B37, B40, B42).

## 4.3 Spinors and the Dirac algebra

Fermions — quarks, leptons, and their antiparticles — are described by Dirac spinors, the mathematical objects that carry both spin-½ angular momentum and the particle–antiparticle doubling of relativistic quantum mechanics.

### 4.3.1 The Clifford algebra and gamma matrices

The Dirac equation (iγ^μ∂_μ − m)ψ = 0 requires matrices satisfying the Clifford algebra

> {γ^μ, γ^ν} = γ^μγ^ν + γ^νγ^μ = 2g^{μν} 1₄   (Level A; src: B38)

with γ^μ 4×4 complex matrices in the Dirac (standard) representation, and γ⁵ ≡ iγ⁰γ¹γ²γ³ = diag(−1,−1,+1,+1) (or the opposite sign convention — this treatise uses γ⁵ = iγ⁰γ¹γ²γ³ with (γ⁵)² = 1). The algebra has 16 independent basis elements {1, γ^μ, γ^{μν} ≡ (i/2)[γ^μ,γ^ν], γ^μγ⁵, γ⁵}; any product of gamma matrices reduces via the anticommutation relations to a linear combination of these — the computational engine of every QED/QCD amplitude.

**Trace identities** are the workhorse for unpolarized cross sections. In d = 4 dimensions:

> Tr(γ^μγ^ν) = 4g^{μν};  Tr(γ^μγ^νγ^ργ^σ) = 4(g^{μν}g^{ρσ} − g^{μρ}g^{νσ} + g^{μσ}g^{νρ})
> Tr(odd number of γ's) = 0   (Level A; src: B38)

The four-gamma trace underlies e.g. the e⁺e⁻ → μ⁺μ⁻ cross section of §4.5's worked example, and its generalization to six and eight gammas underlies QCD jet calculations.

### 4.3.2 Spin sums, completeness, and the u, v spinors

For an on-shell fermion of momentum p and mass m, the positive-energy (particle) and negative-energy (antiparticle) solutions satisfy the completeness relations

> Σ_s u_s(p) ū_s(p) = p̸ + m,    Σ_s v_s(p) v̄_s(p) = p̸ − m   (Level A; src: B38)

where p̸ ≡ γ^μp_μ and ū ≡ u†γ⁰. These replace polarization sums for unpolarized calculations: wherever an external fermion is unobserved or unpolarized, the spin sum converts |ℳ|² into traces of gamma matrices. For polarized initial/final states, one instead inserts spin projectors — the (1 ± γ⁵)/2 chiral projectors or helicity projectors — into the amplitude squared.

### 4.3.3 Helicity, chirality, and the parity violation of weak interactions

Two distinct notions are perpetually conflated (cf. §3.10): **helicity** h = **S**·**p̂**/|**p**| is the spin projection along the *momentum* direction — frame-dependent in general but Lorentz-invariant for massless particles; **chirality** is the eigenvalue of γ⁵ (left-handed vs right-handed Weyl components ψ_L = (1−γ⁵)/2 ψ, ψ_R = (1+γ⁵)/2 ψ), which is Lorentz-invariant for all fermions but coincides with helicity only for massless particles. The weak interaction couples *only to left-chiral* fields — the structural origin of parity violation discovered by Wu et al. (1957, §2.12): the W bosons carry only left-handed fermions and right-handed antifermions in their couplings. Massive fermions, however, have both chiralities present in a given helicity eigenstate (a suppression by m/E), which is why parity violation in weak decays is maximal for ultra-relativistic fermions but diluted by mass effects — the origin of the m_f²/M_W² suppression factors in weak decay amplitudes. Neutrinos are the extreme case: if neutrino masses are the small Majorana/Dirac masses of §4.8, helicity ≈ chirality to excellent approximation and the right-handed neutrino is effectively sterile under weak interactions (Level A; src: B36, B39, B44).

## 4.4 The quantum field theory toolbox (recap from D21)

The QFT machinery developed in D21 is applied here without re-derivation; this section fixes notation and states the SM-specific content. Full treatments: Peskin & Schroeder [B38]; Bjorken & Drell [B45]; Halzen & Martin [B32].

**Canonical quantization** promotes fields to operators with equal-time commutation (bosons) or anticommutation (fermions) relations; particles are quanta of the field's normal modes. **Path integrals** Z = ∫𝒟φ exp(iS[φ]/ℏ) provide the Lorentz-covariant formulation in which gauge invariance is manifest and which underlies lattice gauge theory (§4.10). **Propagators** are the field-theoretic Green's functions: for a free scalar ⟨0|Tφ(x)φ(y)|0⟩ = ∫d⁴p/(2π)⁴ i e^{−ip·(x−y)}/(p²−m²+iε); fermions i(p̸+m)/(p²−m²+iε); gauge bosons carry polarization sums Σ_λ ε_μ(λ)ε*_ν(λ) = −g_{μν} + gauge-dependent terms. **Feynman rules** translate each SM vertex into a momentum-space factor: QED vertex −ieγ^μ; QCD quark-gluon vertex −ig_sγ^μT^a (with T^a in the fundamental 3); three-gluon vertex −g_s f^{abc}(p−q)_ν g_{μρ} + cyclic; four-gluon vertex −ig_s²(f^{abe}f^{cde} + …); weak charged-current vertex −(ig/2√2)γ^μ(1−γ⁵)T^±; neutral-current vertex −(ig/2cosθ_W)γ^μ(g_V − g_Aγ⁵); Yukawa vertex −iy_f (for fermion–Higgs couplings). **LSZ reduction** connects S-matrix elements to time-ordered correlation functions: external legs are amputated and replaced by on-shell spinors/polarizations.

Two conventions recur and must be kept straight: the invariant amplitude ℳ defined by S = 1 + i(2π)⁴δ⁴(P_i − P_f)ℳ, and the T-matrix element T = iℳ (or T = −iℳ in some texts). This treatise uses S = 1 + i(2π)⁴δ⁴ℳ consistently (Peskin convention, B38). Every cross-section and width formula in §4.5–4.6 carries the matching normalization.

## 4.5 Scattering theory: the S-matrix and cross sections

### 4.5.1 The S-matrix and unitarity

The scattering operator S maps asymptotic in-states to out-states: |out⟩ = S|in⟩. Unitarity S†S = 1 encodes probability conservation and, expanded perturbatively, generates the optical theorem and the Cutkosky cutting rules that relate real (absorptive) parts of amplitudes to physical intermediate states — the foundation of dispersion relations and of nonperturbative constraints on amplitudes (Level A; src: B38). The S-matrix is the object experiments actually measure: cross sections are its squared elements integrated over phase space (§4.6).

### 4.5.2 Two-body cross sections in the CM frame

For a 2 → 2 process with initial CM momentum |**p**_i| and final |**p**_f|, the differential cross section in the CM frame is

> dσ/dΩ = (1/(64π² s)) (|**p**_f|/|**p**_i|) |ℳ|²   (for distinct initial particles; Level A; src: B38)

and the total cross section is the integral over solid angle. The |**p**_f|/|**p**_i| factor is the two-body phase-space ratio; for elastic scattering it is 1. For identical particles in the final state a symmetry factor 1/2! appears, and for unpolarized beams/averages an initial-state averaging factor 1/(2s₁+1)(2s₂+1) is included in |ℳ|².

### 4.5.3 The optical theorem

Unitarity relates the *forward* elastic amplitude to the *total* cross section:

> Im ℳ(s, t=0) = 2√s |**p**_i| σ_tot   (Level A; src: B38)

This single equation explains why total cross sections are constrained by forward scattering: a resonance with a large total cross section must have a large imaginary part in its forward amplitude — which is precisely what a Breit–Wigner resonance provides. The optical theorem is also the entry point to dispersion relations (real parts determined by imaginary parts via analyticity) used in precision electroweak and hadronic physics.

### 4.5.4 Partial waves and angular momentum

Because rotational invariance decomposes the amplitude into angular-momentum eigenstates, one expands

> ℳ(s, cosθ) = 16π Σ_L (2L+1) P_L(cosθ) a_L(s)   (convention-dependent prefactor; Level A; src: B38)

with partial-wave amplitudes a_L(s). Unitarity bounds each partial wave: |a_L| ≤ 1 (in suitable normalization), and inelastic channels saturate the bound at resonances — a resonance of spin L appears as a unitarity-circle trajectory in the complex a_L plane. This is the rigorous version of the "bump in the cross section" resonance phenomenology of §2.5: a hadronic resonance is a pole of the S-matrix at complex s = M² − iMΓ, i.e., a complex-energy eigenvalue of the Hamiltonian — a state, not a stable particle, which is why resonances have widths Γ and lifetimes τ = ℏ/Γ (§4.6).

### 4.5.5 Worked example — e⁺e⁻ → μ⁺μ⁻ at √s = 10 GeV (unit check)

**Setup.** Pure QED tree-level annihilation through a virtual photon (Z contribution is small but nonzero at 10 GeV — we compute the QED part only; interference/Z ignored, flagging the ~10–20% correction as Level C for the numerical claim). The unpolarized invariant amplitude squared, averaged over initial spins, is |ℳ|² = 2e⁴[(t² + u²)/s²] where s,t,u are Mandelstam variables and the factor 2 counts μ⁺μ⁻ spin sums.

**Formula.** For massless leptons, |**p**_i| = |**p**_f| = √s/2, and angular integration of (t²+u²)/s² = 2(1 + cos²θ) yields the textbook result

> σ(e⁺e⁻ → μ⁺μ⁻) = (4πα²)/(3s)   (Level A; src: B32, B38)

**Numbers.** Take √s = 10 GeV → s = 100 GeV². The running fine-structure constant at 10 GeV is α ≈ 1/127.9 (Level A; src: B47). Then

σ = 4π (1/127.9)² / (3 × 100 GeV²) = 4π × 6.11 × 10⁻⁵ / 300 GeV⁻² ≈ 2.56 × 10⁻⁶ GeV⁻².

**Unit check.** Multiply by (ℏc)² = 0.3894 mb·GeV²: σ ≈ 2.56 × 10⁻⁶ × 0.3894 mb ≈ 1.00 × 10⁻⁶ mb = 1.00 nb ≈ 10⁶ pb. Equivalently in barn units: 1.00 nb.

**Interpretation.** This is the canonical "point cross section" σ₀ = 86.8 nb·(1 GeV²/s)·(α/α(0))²... more precisely σ₀ ≈ 86.8 nb·(1 GeV)²/s for unit charges; at s = 100 GeV² it gives ~0.9–1.0 nb, matching collider measurements of the μμ continuum at that energy to within the neglected electroweak corrections (Level B for agreement; the pure-QED number itself is Level A mathematics). The exercise demonstrates the full chain: Feynman amplitude → spin-averaged |ℳ|² → phase-space-integrated cross section → natural-unit conversion to barns — the pipeline every Part 7 collider observable flows through.

## 4.6 Phase space and decay widths

### 4.6.1 Lorentz-invariant phase space

The probability for a decay or scattering is an amplitude squared times a **phase-space factor** that counts the number of ways energy and momentum can be shared among final states. The Lorentz-invariant n-body phase space is

> dΦ_n = (2π)⁴ δ⁴(P − Σp_i) Π_i [d³p_i/((2π)³ 2E_i)]   (Level A; src: B38)

with P the total four-momentum. Its recursive structure — dΦ_n = dΦ_{n−1} · dΦ₂ · (2π)³ ... — reduces any n-body integral to nested two-body integrals, which is why two-body kinematics is the atomic unit of all decay calculations.

### 4.6.2 Two-body decays and the width formula

For a particle of mass M decaying to two bodies of masses m₁, m₂, the two-body phase space in the rest frame is dΦ₂ = |**p**_f|/(8π M) dΩ (with |**p**_f| = √[λ(M²,m₁²,m₂²)]/(2M), λ the Källén function). Integrating over angles and averaging over initial spins gives the standard width formula

> Γ = (|**p**_f| / (8π M²)) |ℳ|²   (Level A; src: B38)

where |ℳ|² is the spin-averaged squared amplitude (and a 1/(2J+1) spin average is understood for the decaying particle). The corresponding lifetime is τ = ℏ/Γ, so Γ in GeV converts to seconds via τ[s] = 6.582 × 10⁻²⁵/Γ[GeV].

### 4.6.3 Worked example — the muon lifetime (real numbers, unit check)

**Setup.** Muon decay μ⁻ → e⁻ ν̄_μ ν_e is a pure weak charged-current three-body decay mediated by W exchange; at energies far below M_W the amplitude reduces to the Fermi contact interaction with coupling G_F = 1.1663787 × 10⁻⁵ GeV⁻² (Level A; src: B47, B38).

**Amplitude estimate.** For a contact four-fermion interaction, dimensional analysis fixes the amplitude: [ℳ] = [G_F]·[spinor normalization]² gives |ℳ|² ∝ G_F² (dimension GeV⁻⁴). The three-body phase space for m_e, m_ν → 0 contributes ∝ M⁵/(2⁷·3π³) (the classic result dΦ₃ = M⁵/(256π³)·(...)—standard muon-decay phase space gives Γ ∝ G_F² m_μ⁵). Including the (1 − 4sin²θ_W + 8sin⁴θ_W) electroweak correction ≈ 1 for a first estimate, the leading-order result is

> Γ_μ = G_F² m_μ⁵ / (192π³)   (Level A; src: B38)

**Numbers.** m_μ = 0.105658 GeV; G_F = 1.1663787 × 10⁻⁵ GeV⁻².

- m_μ⁵ = (0.105658)⁵ = 1.3156 × 10⁻⁵ GeV⁵ (check: 0.1057² = 0.01117, ³ = 1.1806e-3, ⁴ = 1.248e-4, ⁵ = 1.319e-5 GeV⁵ — recompute: 0.105658⁵ ≈ 1.316 × 10⁻⁵ GeV⁵ ✓).
- G_F² = 1.3604 × 10⁻¹⁰ GeV⁻⁴.
- Numerator: G_F² m_μ⁵ = 1.7906 × 10⁻¹⁵ GeV.
- Denominator: 192π³ = 192 × 31.006 = 5953.2.
- Γ_μ = 1.7906 × 10⁻¹⁵ / 5953.2 = 3.008 × 10⁻¹⁹ GeV.

**Unit check and lifetime.** τ_μ = ℏ/Γ = 6.58212 × 10⁻²⁵ GeV·s / 3.008 × 10⁻¹⁹ GeV = 2.188 × 10⁻⁶ s. The measured muon lifetime is τ_μ = 2.1969811 × 10⁻⁶ s (PDG 2024, Level A; src: B47). The tree-level Fermi formula agrees to ~0.4%, with the residual absorbed by electroweak radiative corrections (~3.9‰, dominated by the (1+δ_EW) factor with δ_EW ≈ α/2π·(25/4 − π² + …) ≈ 4×10⁻³, Level A; src: B38). This example is the paradigm of precision weak physics: a parameter-free prediction (given G_F and m_μ) verified to four significant figures, and it demonstrates why G_F is *defined* through the muon lifetime — the decay width formula of §4.6.2 is the operational definition of the Fermi constant.

### 4.6.4 Three-body and n-body decays

For three-body decays (like muon decay or K → πℓν) the Dalitz plot — the distribution of events in the two independent invariant-mass-squared variables m²₁₂, m²₂₃ — provides a complete kinematic description; its boundaries are determined by energy-momentum conservation and its density by |ℳ|², making Dalitz-plot analysis a model-independent probe of decay dynamics (Level A; src: B32, B38). For n ≥ 4 bodies, phase space is integrated numerically (Monte Carlo generators such as MadGraph/HELAC encode these integrals); the factorial growth of combinatorial channels is why automated amplitude computation became essential to the field (Level B; src: B42).

## 4.7 CKM parametrization: the quark flavor sector

### 4.7.1 Unitarity and parameter counting

Quark flavor eigenstates are related to mass eigenstates by the Cabibbo–Kobayashi–Maskawa matrix V, a 3×3 unitary matrix acting on down-type quarks (with up-type absorbed by convention): (d′, s′, b′) = V (d, s, b). A general N×N unitary matrix has N² real parameters; removing 2N−1 unphysical phases (rephasing of quark fields) leaves N(N−1)/2 mixing angles and (N−1)(N−2)/2 CP-violating phases. For N = 3: **3 angles + 1 phase** — the phase being the unique source of CP violation in the quark sector within the SM (Level A; src: B31, B37).

### 4.7.2 Wolfenstein parametrization

Because the CKM matrix is nearly diagonal (mixing is small), the **Wolfenstein parametrization** expands in the small parameter λ ≡ |V_us| ≈ 0.225 (the sine of the Cabibbo angle):

> V = [[1 − λ²/2,            λ,                Aλ³(ρ − iη)],
>      [−λ,                  1 − λ²/2,          Aλ²],
>      [Aλ³(1 − ρ − iη),     −Aλ²,              1]]   + O(λ⁴)   (Level A; src: B37)

with A ≈ 0.826 and the CP-violating combination (ρ, η) or equivalently (ρ̄, η̄) determined from unitarity-triangle fits. The hierarchical structure — |V_ud| ≈ |V_cs| ≈ |V_tb| ≈ 1, |V_us| = λ ≈ 0.225, |V_cb| ≈ Aλ² ≈ 0.04, |V_ub| ≈ Aλ³ ≈ 0.004 — is not accidental: it reflects an unexplained pattern in the Yukawa couplings (the flavor puzzle, Part 12 §12.3) and is one of the deepest empirical regularities of the SM.

### 4.7.3 The Jarlskog invariant

CP violation requires a rephasing-invariant measure: the **Jarlskog invariant**

> J = Im[V_{us} V_{cb} V*_{ub} V*_{cs}] = Im[V_{ud} V_{cs} V*_{us} V*_{cd}] = …   (Level A; src: B37)

is the same for all 144 products of four CKM elements; it vanishes if any mixing angle is 0 or π/2 or if the CP phase is 0 or π. Numerically J ≈ A²λ⁶η ≈ 3.0 × 10⁻⁵ (Level A; src: B47). J controls the size of *all* SM CP-violating observables — the ε and ε′ parameters of kaon physics, the sin(2β) asymmetry of B decays — making it the single most important CPV parameter in quark physics.

### 4.7.4 Unitarity triangles

Unitarity of V, V†V = 1, gives six relations; the nontrivial complex ones form **unitarity triangles**. The standard one divides V_{ud}V*_{ub} + V_{cd}V*_{cb} + V_{td}V*_{tb} = 0 by V_{cd}V*_{cb} to give a triangle in the complex plane with vertices at (0,0), (1,0), and (ρ̄, η̄) in Wolfenstein coordinates — the apex height η̄ ≈ 0.35 sets the overall CP-violation scale (Level A; src: B47, B49). Different experimental observables measure different sides and angles of this triangle (e.g., B_s mixing measures the side opposite the apex angle γ; B_d mixing measures a side via V_td; CP asymmetries measure angles), and the closure test — whether all measurements agree on one triangle — is the precision test of the CKM paradigm. Current global fits (CKMfitter, UTfit; Level A compilations, src: B47–B49) find consistency within ~few-percent uncertainties, with small residuals in some B-physics observables that constitute the "flavor anomalies" program (Level C; detailed in Part 10 §10.5).

**Figure 4.2** (description): the CKM unitarity triangle drawn in the complex plane: horizontal base from (0,0) to (1,0) representing V_{cd}V*_{cb} normalized to unity, apex at (ρ̄, η̄) ≈ (0.16, 0.35) (PDG-era central values, flagged for audit), with the three sides labeled by which CKM product each represents and the three interior angles labeled α, β, γ — the angles measurable via time-dependent CP asymmetries in B decays. This figure is the standard visualization of the entire quark-flavor CP-violation program.

## 4.8 PMNS parametrization: the lepton flavor sector

### 4.8.1 Structure and parameter counting

The leptonic mixing matrix U_PMNS (Pontecorvo–Maki–Nakagawa–Sakai) is the lepton analogue of the CKM matrix, relating flavor eigenstates (ν_e, ν_μ, ν_τ) to mass eigenstates (ν₁, ν₂, ν₃). It is a 3×3 unitary matrix with the same parameter count: **3 mixing angles + 1 Dirac CP phase**, *plus* two additional **Majorana phases** if neutrinos are Majorana particles (i.e., if they are their own antiparticles) — phases that do not affect oscillations but enter neutrinoless double-beta decay (Level A; src: B36, B39, B44).

### 4.8.2 Angles, phases, and mass ordering

The standard parametrization mirrors CKM:

> U = R₂₃(θ₂₃)·U_δ·R₁₃(θ₁₃)·U_δ†·R₁₂(θ₁₂)·diag(1, e^{iα₂₁/2}, e^{iα₃₁/2})   (Level A; src: B36)

with θ₁₂ ≈ 33.4°, θ₂₃ ≈ 45–49° (octant unresolved), θ₁₃ ≈ 8.5°, and Dirac phase δ_CP ≈ −90° (NuFIT 2024-era values, Level A for approximate magnitudes; precise values and uncertainties per B50 — flagged for audit against latest NuFIT). Unlike CKM, PMNS mixing is *large* — θ₂₃ near maximal — which is a profound structural difference between the quark and lepton sectors and a central clue to the flavor puzzle. The **mass ordering** — whether m₃ is heavier (normal ordering, NO) or lighter (inverted ordering, IO) than m₁, m₂ — remains undetermined (Level D for both hypotheses; JUNO, DUNE, HK will resolve, Part 12 §12.4). The mass-squared differences Δm²₂₁ ≈ 7.5 × 10⁻⁵ eV² (solar) and |Δm²₃₁| ≈ 2.5 × 10⁻³ eV² (atmospheric) are the measured oscillation parameters; absolute masses remain bounded only by kinematic (KATRIN: m_β < 0.45 eV at 90% CL, Level A; src: B47) and cosmological limits (Σm_ν < ~0.12 eV, Level B; src: B33).

### 4.8.3 Oscillation physics and the Jarlskog analogue

The oscillation probability for ν_α → ν_β in vacuum, in the two-flavor approximation, is P = sin²(2θ) sin²(Δm²L/4E) — the formula already applied in a worked example in Inst-02 (flagged there for audit re: NuFIT-era values); the full three-flavor expression includes the Jarlskog-like CP-odd term ∝ J_PMNS sin(Δm²L/4E) that changes sign under ν ↔ ν̄ and under δ → −δ, which is what long-baseline experiments (T2K, NOvA, DUNE) exploit to measure δ_CP and the mass ordering (Level A for formalism; Level B for current δ constraints). The CP-odd Jarlskog invariant for leptons is J_PMNS = (1/8)sin2θ₁₂ sin2θ₂₃ sin2θ₁₃ cosθ₁₃ sinδ_CP — numerically ~0.03, roughly 1000× larger than the quark J, suggesting leptonic CP violation may be far more accessible experimentally (Level B; src: B36, B50).

## 4.9 Perturbation theory and the renormalization group

### 4.9.1 Loop expansion and running couplings

Physical amplitudes are computed as power series in coupling constants; each loop contributes powers of g²/16π². The essential physics is that couplings are **scale-dependent**: a coupling measured at momentum transfer Q differs from that at Q′ because virtual particles screen or antiscreen the charge. The **renormalization group equation** (RGE) governs this flow:

> dg/d ln μ = β(g),   β(g) = −β₀ g³/(16π²) + O(g⁵)   (Level A; src: B38, B46)

with solution for a single coupling g(μ) = g(μ₀)/[1 + β₀g(μ₀)²/(16π²)·ln(μ/μ₀)]. For QCD, β₀ = 11 − (2/3)n_f > 0 for n_f ≤ 16 flavors — the positive β₀ yields **asymptotic freedom**: α_s(μ) = 4π/[β₀ ln(μ²/Λ²_QCD)] *decreases* logarithmically at high energy and *grows* at low energy, hitting nonperturbative values around Λ_QCD ≈ 200–300 MeV where confinement sets in (Level A; src: B20, B46, B47). For QED, β₀ < 0 (fermion screening) so α grows with energy — from α(0) = 1/137.036 to α(m_Z) ≈ 1/128.16 (Level A; src: B47). This running is why precision electroweak calculations must use couplings evaluated at the appropriate scale — a major source of theoretical uncertainty budgeted in LEP-era precision observables.

### 4.9.2 The effective potential and spontaneous symmetry breaking

The Higgs mechanism (§2.9, Part 3 §3.5) is expressed through the **effective potential** V_eff(φ), the quantum-corrected generalization of the classical V(φ) = −μ²|φ|² + λ|φ|⁴. Its loop corrections (Coleman–Weinberg mechanism, 1973) can generate symmetry breaking even when the tree-level mass parameter is positive — the original motivation for technicolor and other dynamical symmetry-breaking scenarios (Level B; src: B37). The same effective potential controls the **vacuum stability** question: whether the SM Higgs potential remains bounded below up to the Planck scale, which depends on the measured m_H = 125.1 GeV and m_t = 172.7 GeV — current analyses (Level B; NNLO+ calculations) suggest the electroweak vacuum is metastable with a lifetime vastly exceeding the age of the universe, a profound but harmless-seeming result pending precise top/Higgs mass improvements (Part 10 §10.10, Part 12 §12.2).

## 4.10 Lattice gauge theory concepts

Confinement and hadron masses are nonperturbative — no expansion in α_s converges in the infrared. **Lattice gauge theory** solves QCD by discretizing spacetime on a hypercubic grid of spacing a and replacing the path integral with a finite-dimensional statistical-mechanical partition function evaluable by Monte Carlo [Level A; src: B46, B51].

**Discretization.** Gauge fields become link variables U_μ(x) = exp(igaA_μ(x)) ∈ SU(3); the Wilson gauge action S = β Σ_p (1 − (1/3)Re Tr U_p) with β = 6/g² replaces the continuum Yang–Mills action (the plaquette U_p is the product of four links around an elementary square). Fermions are discretized (Wilson, staggered, or domain-wall formulations), each with known artifacts — chiral symmetry is the hardest to preserve on the lattice and is the source of systematic uncertainties in light-quark calculations. The continuum limit is a → 0 with physical quantities held fixed; in practice simulations run at several lattice spacings and extrapolate.

**Scale setting and observables.** The lattice spacing a is fixed in physical units by matching one calculated quantity (e.g., the pion decay constant f_π or a hadron mass) to experiment; all other quantities are then predictions. Modern calculations (FLAG collaboration, B51; Level A) determine quark masses (m_u, m_d, m_s, m_c, m_b), decay constants (f_K, f_D, f_B), and form factors needed for CKM extractions to sub-percent precision — lattice QCD is now the dominant source of several SM flavor parameters. Confinement is demonstrated directly: the static quark–antiquark potential rises linearly at large separation, V(r) ≈ σr with string tension σ ≈ (440 MeV)², until the flux tube breaks by pair creation — the QCD string picture underlying hadronization models (Level A; src: B46, B51).

**Limitations.** The sign problem prevents Monte Carlo at finite baryon density; real-time dynamics is inaccessible (Euclidean formulation only); very light quark masses require large lattices; and computational cost scales steeply with lattice volume — the reason exascale computing is now essential to the field (Level A; src: B42, B46).

## 4.11 Statistical methods for high-energy physics

Particle-physics inference is dominated by counting experiments with Poisson statistics, profile likelihoods, and the problem of separating signal from large backgrounds.

**Likelihood and χ².** For a counting experiment, the likelihood is L(θ|data) = Π Poisson(n_i | μ_i(θ) + b_i), where μ_i(θ) = σ_i(θ)·ℒ·ε_i is the expected signal in bin i given cross section σ_i, integrated luminosity ℒ, and efficiency ε_i, and b_i are expected backgrounds. For Gaussian-distributed observables, −2 ln L reduces to the χ² = Σ (x_i − μ_i)²/σ_i², and Wilks' theorem gives parameter uncertainties from Δχ² = 1 (68% CL) contours. In practice HEP uses **extended maximum likelihood** with nuisance parameters for systematic uncertainties profiled or marginalized — the profile-likelihood ratio λ(θ) = L(θ, θ̂̂)/L(θ̂, θ̂) is the standard test statistic.

**Discovery and limits: CLs.** For a possible signal strength μ (μ = 0 background-only, μ = 1 SM prediction), the test statistic q₀ = −2 ln λ(0) measures compatibility with the background hypothesis; discovery requires p₀ < 2.87 × 10⁻⁷ (the famous "5σ" threshold, corresponding to a local p-value of ~3 × 10⁻⁷, Level A; src: B48). For exclusion, the **CLs** criterion CLs = p_{s+b}/(1 − p_b) is used to avoid excluding models the experiment has no sensitivity to — the method adopted by LHC Higgs and BSM searches (Level A; src: B48, B33). Systematic uncertainties enter as nuisance parameters with constraint terms in the likelihood; correlations between channels are handled by simultaneous fits.

**The look-elsewhere effect.** Searching over many bins, masses, or channels inflates the probability of a fluctuation somewhere; the global significance is reduced relative to the local one by the trials factor — the correction applied to the 750 GeV diphoton excess of 2015 (which faded) and essential for interpreting broad BSM searches (Level A; src: B48).

**Unfolding.** Detector-level distributions must be corrected for efficiency and resolution to compare with theory: the **unfolding** problem inverts the detector response matrix, typically via regularized matrix inversion (SVD) or iterative Bayesian methods (D'Agostini), with uncertainties propagated — a mathematically delicate inverse problem treated extensively in D41 (Level A; src: B48).

## 4.12 Detector geometry mathematics

The final mathematical layer connects theoretical observables to what detectors measure.

### 4.12.1 Magnetic spectrometers and track curvature

Charged particles in a solenoidal magnetic field B along z follow helical trajectories with transverse momentum related to curvature radius R by

> p_T[GeV/c] = 0.3 B[T] R[m]   (Level A; src: B33, B48)

(the 0.3 = c/10 in mixed units: p_T = qBR with q in units of e, p in GeV/c, B in tesla, R in meters — p_T[GeV] ≈ 0.2998 B[T]R[m]). Track fitting extracts the helix parameters (d₀, z₀, φ₀, cotθ, q/p_T) by χ² minimization of hit positions; momentum resolution is limited by multiple scattering (dominant at low p_T) and hit-position resolution (dominant at high p_T), scaling roughly as σ(p_T)/p_T² ∝ 1/(BL²√(N_hits))·(...) — the lever-arm and field-strength dependence that makes large-radius solenoids (CMS: 6 m diameter, 4 T; ATLAS: 2 T, 25 m diameter) the precision momentum machines of the LHC era (Level A; src: B33, B34).

### 4.12.2 Lorentz boosts and jet reconstruction

Hadron-collider collisions produce highly boosted objects: a Higgs boson produced with p_T ~ 100 GeV has γ ~ 1, but a top quark or a boosted W/Z/H decays into a *single jet* whose substructure encodes the decay. The invariant mass of a jet is M² = (Σᵢ p_i)² summed over constituents — frame-independent and the basis of jet-mass resonance searches. Jet clustering uses the anti-k_T algorithm, which sequentially merges particles i, j minimizing d_ij = min(p_Ti^{−2}, p_Tj^{−2})ΔR_ij²/R² with ΔR = √(Δη² + Δφ²) the pseudorapidity–azimuth distance — infrared- and collinear-safe by construction, making jet cross sections calculable in perturbative QCD (Level A; src: B33, B46). Boosted-object techniques (jet substructure: N-subjettiness, soft-drop grooming) mathematically decompose the radiation pattern inside a jet to distinguish 2-prong (W/Z/H→bb) from 1-prong (QCD) decays — a field that grew directly out of the Run-2 top/Higgs physics program.

### 4.12.3 Calorimetry: shower mathematics

Calorimeters measure energy by total absorption: particles initiate electromagnetic or hadronic showers whose longitudinal development scales with the **radiation length** X₀ (EM) or **interaction length** λ_I (hadronic). The critical energy E_c — below which ionization dominates over bremsstrahlung/pair production — sets the shower maximum depth t_max ≈ ln(E/E_c)/ln(E_c/E_0) and the Molière radius R_M ≈ X₀·E_s/E_c (E_s = 21.2 MeV the scale energy) controls the transverse spread. Energy resolution follows stochastic statistics: σ(E)/E ≈ a/√E ⊕ b ⊕ c/E, with the stochastic term a ~ 10%/√E[GeV] for EM calorimeters and ~50–100%/√E for hadronic — the fundamental reason jets have worse mass resolution than electrons/photons and why particle-flow techniques (combining tracker and calorimeter information optimally) became standard at CMS/ATLAS (Level A; src: B33, B34, B48). The electromagnetic/hadronic response difference (e/h ≠ 1) is compensated by software weighting or dual-readout designs — a calibration mathematics problem as much as a hardware one.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        22 — Particle Physics
CURRENT DOCUMENT ID:   PHYS-D22
CURRENT PART:          4 (complete, §§4.1–4.12)
CURRENT CHAPTER:       Ch. 4 (Part 4 complete)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.12); Part 3 (§§3.1–3.11);
                       Part 4 (§§4.1–4.12)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 5–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~22,521 of 80,000 target (~28%) cumulative
                       (Inst-01 6,985 + Inst-02 8,559 + Inst-03 6,977, wc -w verified)
SOURCES CONSULTED:     B30–B35 (texts), B36–B44 (SM phenomenology texts), B38 (Peskin &
                       Schroeder), B46 (Muta), B47 (PDG 2024), B48 (Amsler PDG review),
                       B49 (HFLAV), B50 (NuFIT), B51 (FLAG), B52 (PDG mini-book)
EQUATIONS DOCUMENTED:  s+t+u=Σm² (Mandelstam); {γ^μ,γ^ν}=2g^{μν}; Tr γ^μγ^νγ^ργ^σ;
                       Σuū=p̸+m; dσ/dΩ=|p_f||ℳ|²/(64π²s|p_i|); Im ℳ(s,t=0)=2√s|p_i|σ_tot;
                       Γ=|p_f||ℳ|²/(8πM²); dΦ_n definition; Γ_μ=G_F²m_μ⁵/(192π³)
                       (worked example → τ_μ=2.188e-6 s vs measured 2.197e-6 s);
                       σ(e+e-→μμ)=4πα²/(3s) (worked example → ~1.0 nb at √s=10 GeV);
                       Wolfenstein CKM; J=Im[V_usV_cbV*_ubV*_cs]; U_PMNS parametrization;
                       dg/dlnμ=β(g); α_s=4π/(β₀ln(μ²/Λ²)); p_T[GeV]=0.3B[T]R[m];
                       M²=(Σp_i)²; anti-k_T d_ij measure; σ(E)/E stochastic form
IMPORTANT CONCEPTS ESTABLISHED: natural units & (ℏc)² conversion; Mandelstam s,t,u &
                       thresholds; rapidity/pseudorapidity; Lie groups SU(2)/U(1)/SU(3),
                       generators, Casimirs, Young tableaux, gauge principle;
                       Clifford algebra, spin sums, helicity vs chirality;
                       S-matrix, unitarity, optical theorem, partial waves;
                       phase space & decay widths; CKM Wolfenstein/Jarlskog/triangles;
                       PMNS angles/phases/mass ordering; RG running & β-function;
                       effective potential & vacuum stability; lattice gauge theory;
                       likelihood/CLs/look-elsewhere/unfolding; detector geometry math
CROSS-REFERENCES CREATED: PHYS-D16 (metric signature, boosts), PHYS-D21 (QFT formalism),
                       PHYS-D03 (mathematical methods), PHYS-D41 (unfolding/detectors),
                       PHYS-D45 (accelerator beams), PHYS-D42 (lattice/HPC)
UNRESOLVED RESEARCH QUESTIONS: none blocking; Part 5 (Fundamental Laws, Principles &
                       Equations) assigned to Inst-04 per ~8,800-word allocation
KNOWN ERRORS REQUIRING REVIEW: none new flagged in this installment; carried-over flags:
                       (a) Inst-02 oscillation worked example uses two-flavor
                       approximation and 1.27 coefficient — verify vs NuFIT central
                       values at audit; (b) Inst-02 eightfold-way octet figure was
                       removed during trimming — candidate errata to restore; (c) this
                       installment's PMNS angle values (θ12≈33.4°, θ23≈45–49°,
                       θ13≈8.5°, δ≈−90°) and CKM Wolfenstein params are NuFIT/PDG-era
                       approximations — verify exact central values and uncertainties
                       against B47/B50 at audit; (d) muon-decay worked example uses
                       leading-order formula — radiative correction quoted as ~4‰
                       should be checked against the precise δ_EW coefficient.
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-04.md — Part 5 Fundamental Laws,
                       Principles & Equations (~8,800 words): Lorentz invariance & CPT;
                       gauge invariance & Ward identities; SM Lagrangian term-by-term;
                       equation archive (Klein-Gordon, Dirac, Proca, Yang-Mills, SM
                       vertices, decay width, cross-section, RG, Higgs potential,
                       M_W/M_Z relations, oscillation probability); conservation laws
                       & selection rules; CP violation sources; equation catalog table.
```
