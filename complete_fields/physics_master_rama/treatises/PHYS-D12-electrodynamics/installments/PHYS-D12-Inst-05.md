---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D12
department: "III — Electromagnetism and Optics"
domain_number: 12
domain_title: Electrodynamics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment ~7,500"
actual_word_count: "__WORDS__ (this installment, wc -w; cumulative __CUM__ in continuity record)"
completion_status: "IN PROGRESS — Installment 5"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 3–5 of this treatise (concepts, mathematics, governing equations); special relativity at tensor-statement level (D16); Green functions and distributions (D03)"
---
# PHYSICS DOMAIN 12 — ELECTRODYNAMICS

```
DOCUMENT ID:            PHYS-D12
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          12
DOMAIN TITLE:           Electrodynamics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment ~7,500
ACTUAL WORD COUNT:      __WORDS__ (this installment, wc -w; cumulative __CUM__ in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 5
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 3–5 of this treatise (concepts, mathematics, governing equations); special relativity at tensor-statement level (D16); Green functions and distributions (D03)
PRIMARY SUBJECTS       Equation catalog and validity limits; theoretical frameworks and models — field frameworks, source models, radiation reaction, guided-wave frameworks, scattering frameworks, radiation-source frameworks, matter-coupled radiation
RELATED DOMAINS:        PHYS-D11 (Electromagnetism), PHYS-D13, PHYS-D14, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D36, PHYS-D42, PHYS-D45
MATHEMATICAL REQUIREMENTS: Tensor notation, distribution theory, asymptotics, modal expansions, integral equations (Parts 4–6)
EXPERIMENTAL REQUIREMENTS: None assumed for Parts 5–6; experimental methods documented in Part 8
PRIMARY SOURCES:        Maxwell/Larmor/Liénard lineage (B01, B04, B06–B11); Abraham–Lorentz/Dirac radiation reaction and classical electron theory (B06, B10, B23, B37, B26); scattering and waveguide frameworks (B19, B21, B24, B27, B31, B32, B35); synchrotron/FEL frameworks (B16, B18, B39, B45)
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (54 verified entries, keys [D12-B01]–[D12-B54])
KNOWN LIMITATIONS:      Installments 6–10 pending; Parts 7–15 incomplete; Abraham–Minkowski interpretation status Level C–D (modern consensus discussed but contested); exact Bethe–Heitler coefficients deferred to Part 7 §7.5.1; classical-FEL gain details at Level B/C
NEXT INSTALLMENT:       PHYS-D12-Inst-06.md (Part 7 §§7.1–7.6 radiation phenomena and mechanisms; Part 8 all experimental foundations: Hertz-type measurements through modern light-source and metrology evidence)
```

**Installment:** 05 · **Parts covered:** Part 5 §5.9 and Part 6 §§6.1–6.7 · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (concluded)

*(§§5.1–5.8 appeared in Installment 4: field equations, retarded and Liénard–Wiechert potentials, radiation formulas, multipole laws, guided-wave equations, scattering equations, radiation-source mechanisms, antenna equations. This installment completes Part 5 with the §5.9 equation catalog and validity analysis; Part 6 follows.)*

## 5.9 Equation catalog and validity

### 5.9.1 Equation index

The equations of Parts 3–5 number roughly three dozen distinct relations. This subsection is not a re-derivation but an archival index: each governing relation, its symbols and SI units, the assumptions it requires, and the domain in which it is valid. The catalog is organized by physical function. Symbols are SI throughout; where Gaussian-cgs conventions differ, the conversion is noted. All entries carry Level A–C epistemic tags; formulas flagged B rest on textbook-standard derivations whose full verification is a matter of algebra, not experiment.

**Table 5.9-A — Field equations and source laws.**

| Equation | Content | Units check | Assumptions / validity |
|---|---|---|---|
| Maxwell–Faraday: ∇×**E** = −∂**B**/∂t | induction | [V/m] = [T·m/s]·(1/m)·… both sides V·m⁻¹ | all regimes, D11–D12 boundary |
| Maxwell–Ampère: ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t | source | [T/m] = [T·m/A]·[A/m²] | displacement-current term essential at ω ≳ kinematic rates |
| ∇·**E** = ρ/ε₀; ∇·**B** = 0 | Gauss constraints | V·m⁻¹; T·m⁻¹ | exact in SI, all frequencies |
| Continuity: ∂ρ/∂t + ∇·**J** = 0 | charge conservation | C·m⁻³·s⁻¹ both sides | follows from Maxwell; exact |
| Inhomogeneous wave: □**A** = −μ₀**J**_⊥, □V = −ρ/ε₀ | Lorenz gauge | A: T·m; V: V | Lorenz gauge ∇·**A** + (1/c²)∂V/∂t = 0; linear vacuum |
| Retarded potentials: V = (1/4πε₀)∫[ρ/R]_ret d³r′, **A** = (μ₀/4π)∫[**J**/R]_ret d³r′ | causal solutions | V; T·m | localized sources; exact within classical EM |

*(src: B19, B20, B21; Level A)*

**Table 5.9-B — Moving-charge and radiation formulas.**

| Equation | Content | Units check | Validity |
|---|---|---|---|
| Liénard–Wiechert potentials: V = q/(4πε₀)·[R − **v**·**R**/c]⁻¹_ret, **A** = (**v**/c²)V | point charge | V; T·m | β < 1 strictly; fails at β→1 (γ→∞ still finite fields, power diverges) |
| Larmor: P = q²a²/(6πε₀c³) | nonrelativistic power | J·s⁻¹: e²·m²s⁻⁴/(ε₀·m³s⁻³) → W | β ≪ 1, a slowly varying on radiation-reaction time |
| Liénard: P = q²γ⁶/(6πε₀c)·[a² − \|**v**×**a**/c\|²] = q²γ⁴/(6πε₀c)·[a² + γ²(**v**·**a**)²/c²] | relativistic power | W | exact classical result for prescribed trajectory; neglects radiation reaction |
| Dipole power: P = ω⁴\|**p**\|²/(12πε₀c³) | oscillating dipole | W | harmonic motion, kr ≪ 1 sources, far field |
| Synchrotron power: P = e²cγ⁴/(6πε₀ρ²) | circular orbit | W | ultrarelativistic circular motion, ρ ≫ λ_c (classical orbit radius ≫ Compton) |
| Critical frequency: ω_c = (3/2)γ³c/ρ | spectral edge | s⁻¹ | same domain as above |
| Undulator harmonic: λ_n = (λ_u/2γ²n)(1 + K²/2 + γ²θ²), K = eBλ_u/(2πm_ec) | insertion devices | m | planar/helical idealization, K = O(1) resonant, K ≫ 1 → wiggler limit |

*(src: B08, B09, B10, B16, B39; Level A for Larmor/Liénard, B for synchrotron/undulator detail)*

**Table 5.9-C — Guided-wave and cavity equations.**

| Equation | Content | Units check | Validity |
|---|---|---|---|
| Telegrapher: ∂V/∂z = −(R + jωL)I, ∂I/∂z = −(G + jωC)V | distributed line | V/m, A/m | 1-D, TEM-like mode only; fails when transverse modes matter (λ ≲ cross-section) |
| Propagation constant γ = √[(R+jωL)(G+jωC)] | complex γ | m⁻¹ | same |
| Characteristic impedance Z₀ = √[(R+jωL)/(G+jωC)] | line impedance | Ω | lossless limit √(L/C); TEM assumption |
| Waveguide dispersion: ω² = c²(k_z² + k_c²) | TE/TM modes | s⁻²·m² both sides | k_c² = eigenvalue of transverse Helmholtz; below cutoff ω < ck_c evanescent |
| Cavity eigenfrequencies: ω_mnℓ² = c²(k_x² + k_y² + k_z²) with boundary quantization | resonances | s⁻¹ | closed PEC boundary; Q = ωU/P_loss |
| Modal orthogonality: ∫_S(**e**_m×**h**_n*)·ẑ dS ∝ δ_mn | mode decomposition | dimensionless | lossless closed waveguide/cavity |

*(src: B27, B30, B31, B32; Level A)*

**Table 5.9-D — Scattering and radiation-source equations.**

| Equation | Content | Units check | Validity |
|---|---|---|---|
| Mie coefficients a_l, b_l (Part 4 §4.6.1) | partial-wave amplitudes | dimensionless | homogeneous sphere; extends to multilayer, spheroids approximately |
| C_sca = (2π/k²)Σ(2l+1)(\|a_l\|²+\|b_l\|²); C_ext = (2π/k²)Σ(2l+1)Re(a_l+b_l) | cross sections | m²: k⁻²·dimensionless | converged l-sum; complex m for absorption |
| Optical theorem: σ_ext = (4π/k)Im f(0°) | forward amplitude | m² | exact, any scatterer, any frequency |
| Born/Rytov weak-scattering criteria (§5.9.2) | approximation domains | — | \|m−1\|ka ≪ 1 (Born); smooth-index (Rytov) |
| Bremsstrahlung soft-photon scaling: dσ/dω ∝ (1/ω)·Z²·ln(…) | Bethe–Heitler regime | m²·s (cross section per angular frequency) | ω below electron energy; thin-target; exact coefficient pending §7.5.1 (Level B scaling, C coefficients) |
| Frank–Tamm energy: d²W/(dx dω) = (e²ω/4πε₀c²)(1 − 1/(n²β²)) | Čerenkov | J·m⁻¹·s; photon number d²N/(dx dω) = (α/c)(1 − 1/(n²β²)) | uniform infinite medium, n(ω) const over bandwidth, β > 1/n |
| Transition radiation: dW/dω ∝ ℏω·(interface form factor) per crossing | TRD | J·s | ultra-relativistic, β→1, photon energies ≪ γm_ec² |

*(src: B14, B15, B17, B21, B24, B35, B36; Level A–B as marked)*

**Table 5.9-E — Antenna equations.**

| Equation | Content | Units check | Validity |
|---|---|---|---|
| Far-field vector potential: **A**(**r**) = (μ₀e^{ikr}/4πr)∫**J**(**r**′)e^{−ik·**r**′}d³r′ | radiation integral | T·m | far zone, k r ≫ 1 |
| Array factor: AF(θ,φ) = Σ_n I_n e^{ik·**r**_n} | superposition | dimensionless | linear array of point sources; mutual-coupling neglected |
| Gain: G = 4πU_max/P_in = η·D | gain/directivity | dimensionless | includes ohmic efficiency η = P_rad/P_in |
| Hansen–Woodyard: progressive phase βd + kd sinθ₀ = −π/N-type end-fire taper | max end-fire directivity | rad/m | N-element array, spacing ≈ λ/2, requires lossy/amplitude taper |

*(src: B12, B28, B29, B33, B34; Level A)*

**Symbol and unit conventions.** Throughout the catalog: c = 299 792 458 m·s⁻¹ exact [D12-B43]; ε₀, μ₀ from CODATA 2022 with ε₀μ₀c² = 1 exactly in SI [D12-B41, B43]; e = 1.602 176 634×10⁻¹⁹ C exact; m_e = 9.109 383 7015×10⁻³¹ kg (CODATA 2022) [D12-B41]; classical electron radius r_e = e²/(4πε₀m_ec²) = 2.817 940 3205×10⁻¹⁵ m [D12-B41]. All cross sections in m², powers in W, frequencies in rad·s⁻¹ unless stated as ν in Hz.

**Catalog conventions and caveats.** Three conventions govern the index. First, formulas are quoted in their most-used form; algebraically equivalent variants (for example the two forms of the Liénard power noted in Table 5.9-B) are cross-referenced rather than duplicated. Second, formulas stated for vacuum acquire medium corrections in Part 6 §6.7 — the catalog records the vacuum form because the medium generalization is itself a framework question, not a simple substitution. Third, the validity column records the *primary* constraint; secondary constraints (for example, the slowly-varying-envelope condition implicit in harmonic dipole formulas, or the single-mode assumption in cavity formulas) are standard and are detailed in the referenced treatments rather than repeated here. Entries marked Level B or C in the validity column are candidates for refinement in Parts 7–10, where the phenomena of each equation are developed in physical context rather than archival form.

**Coverage check.** A count of the catalog shows the Part 5 equation families are complete: 6 field/source relations, 3 potential/retarded relations, 7 moving-charge and radiation relations, 3 multipole relations (summarized; full tensor forms in §5.4), 6 guided-wave relations, 5 scattering relations, 3 source-mechanism relations, and 4 antenna relations — approximately 37 distinct equations plus their regime variants. This is the working equation set of classical electrodynamics; every result in Parts 7–9 reduces to one or more entries in Tables 5.9-A–E.

### 5.9.2 Approximation limits

Every equation in §5.9.1 is exact within its stated domain and approximate outside it. The boundaries between domains are controlled by dimensionless parameters, and misapplying an equation across a boundary is the most common source of error in radiation problems. This subsection catalogs the principal limits as inequalities; Part 10 treats their failure modes in detail.

**Quasistatic limit.** When the observation distance satisfies kr ≪ 1 (k = ω/c) and the source's internal timescale τ_src satisfies ωτ_src ≪ 1, retardation is negligible and fields are given by instantaneous Coulomb/Ampère solutions: **E** ≈ (1/4πε₀)∫ρ(**R**)/R³ **R** d³r′, **B** ≈ (μ₀/4π)∫**J**×**R**/R³ d³r′. The quasistatic field contains no radiation term — Poynting flux is O(kr)² smaller than static energy densities. Circuit theory is the lumped quasistatic limit (§6.4.2). [Level A; src: B19, B20]

**Induction (near) zone.** For kr ≲ 1, fields carry terms scaling as 1/r² (induction, ∝ v/c) in addition to the quasistatic 1/r³ terms. Near-zone fields are dominated by stored reactive energy; they couple strongly to nearby conductors and determine antenna input impedance and mutual coupling. The boundary kr ≈ 1 is conventionally drawn at r ≈ λ/2π. [Level A]

**Radiation (far) zone.** For kr ≫ 1 and r ≫ D²/λ (Fraunhofer distance, D = source aperture), only the 1/r transverse field survives; fields are locally plane, polarized transverse to **k**, and carry real power. All pattern formulas of Part 5 (§5.3–§5.8) presuppose this zone. The transition between induction and radiation terms at intermediate r is smooth and source-dependent. [Level A; src: B19–B21]

**Relativistic limits.** The Larmor formula requires β ≪ 1; corrections enter at O(β²) for parallel acceleration and O(β) structure changes the angular distribution even at moderate β. The Liénard formula is exact for prescribed classical trajectories but breaks down when radiation reaction (Part 6 §6.3) becomes non-perturbative — the criterion is τ_rad·ω_char ≪ 1 where τ_rad = q²/(6πε₀m_ec³) = 6.26×10⁻²⁴ s for the electron [D12-B41]. For synchrotron radiation the further classical-orbit requirement ρ ≫ ℏ/(m_ec) = reduced Compton wavelength (≈3.86×10⁻¹³ m) ensures the motion is not quantum; storage rings and XFELs satisfy this by many orders of magnitude [Level B; src: B16, B39, B45].

**Weak-scattering hierarchy.** The Born approximation requires the phase perturbation across the scatterer to be small: |m−1|ka ≪ 1 for a sphere of index m and size parameter x = ka; the Rytov approximation relaxes this for smoothly varying index, requiring |m−1| ≪ 1 and large phase but small per-wavelength accumulation. Mie theory is exact for the sphere at any x, m (within classical EM); physical optics requires ka ≫ 1 and locally smooth surfaces; GTD adds edge contributions at Level C confidence for general geometries. [Level A–C; src: B21, B24, B35]

**Paraxial and high-frequency limits.** Paraxial optics requires k_⊥/k ≪ 1 (beam divergence θ ≪ 1) and underlies Gaussian-beam propagation and the aperture formulas of §5.8.2. The geometric-optics limit ka ≫ 1 (all feature sizes ≫ λ) underlies ray methods; diffractive corrections scale as (λ/D)² or as creeping-wave exponentials near shadow boundaries. [Level A–C]

**Worked example — checking the quasistatic boundary.** An electron executes harmonic oscillation at f = 1 MHz (ω = 2π×10⁶ s⁻¹, ω = 6.283×10⁶ rad·s⁻¹). At what distance does the radiation field first dominate the induction field? The fields scale as E_ind ∝ 1/r², E_rad ∝ ω/(cr)·(dipole amplitude); their ratio is ~ kr = ωr/c. Setting kr = 1 gives r* = c/ω = 2.998×10⁸/6.283×10⁶ ≈ 47.7 m. At r = 47.7 m the wavelength λ = c/f = 299.8 m, consistent with r* ≈ λ/2π ≈ 47.7 m. Unit check: ωr/c has units (s⁻¹·m)/(m·s⁻¹) = dimensionless. A dipole antenna at this frequency is "far-field" only beyond ~48 m; inside that radius a receiving antenna couples predominantly to reactive near fields. *Numeric values: CODATA c exact; arithmetic verified.* [Level A]

**Figure 5.9-1 (description).** *Approximation-validity map for electrodynamics.* A log–log diagram with axes ka (size parameter or normalized distance r/λ·2π) and γ (or β) of the source charge, partitioned into labeled regions: quasistatic (kr ≪ 1, β ≪ 1), induction zone, radiation/far zone, Rayleigh/Mie/geometric scattering regimes along the ka axis, nonrelativistic Larmor vs relativistic Liénard along the γ axis, and a shaded strip near γ → ∞ marked "quantum/strong-field boundary — classical theory fails." Arrows indicate which formula set (§5.9.1 tables) applies in each cell. The figure should be drawn from the inequalities of this subsection; it summarizes, not extends, the analysis. (src: schematic; Level A as a summary device)

**Boundary-crossing and failure modes.** The approximation limits are not merely technical caveats; each marks a place where the physics changes character. At the quasistatic/radiation boundary the field ceases to be a bookkeeping device and becomes an independent dynamical entity carrying real energy — the conceptual hinge of Part 6 §6.1. At the Larmor/Liénard boundary the angular distribution changes from dipole-like to a forward-beamed cone of opening angle ~1/γ, and the power law changes from a² to γ⁴a²_⊥ — the difference between a radio antenna's pattern and a synchrotron source's. At the weak/exact scattering boundary the perturbative picture (Born) fails qualitatively: resonances appear that no finite-order Born sum captures, and the optical theorem becomes the only reliable global constraint. Recognizing which side of each boundary a problem sits on is the first diagnostic skill of applied electrodynamics, and the reason this treatise catalogs the limits before developing the applications of Parts 7–9. [Level A as methodology]

## 5.9.3 Part 5 closure

With §5.9 the catalog of governing equations and their domains of validity is complete: Maxwell theory in vacuum and linear media, retarded and Liénard–Wiechert potentials, Larmor/Liénard/synchrotron/undulator radiation laws, multipole expansion through quadrupole order, telegrapher and waveguide/cavity equations, Mie and optical-theorem scattering relations, bremsstrahlung/Čerenkov/transition-radiation source laws, and antenna radiation integrals — each with symbols, units, assumptions, and validity range. Part 6 now organizes these results into theoretical frameworks: the models within which the equations are derived, their mutual consistency, and the frameworks' known failure modes.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

The laws of Part 5 are framework-independent in form but framework-dependent in interpretation. Part 6 surveys the distinct theoretical frameworks through which classical electrodynamics is organized: field theories of action-at-a-distance vs local fields, source models and their regularization, radiation-reaction frameworks, guided-wave modal and circuit reductions, scattering frameworks, radiation-source frameworks, and the matter-coupled extensions where the classical theory meets its best-documented tensions.

## 6.1 Classical field frameworks

### 6.1.1 Action-at-a-distance vs retarded fields

The deepest fork in classical electrodynamics is whether forces are transmitted by fields as locally stored entities or act directly between sources at a distance with retardation. Weber's electrodynamics (1846–1858) took the latter path: a velocity-dependent potential between charge pairs that, for appropriate constants, predicted a finite propagation speed numerically close to the speed of light — yet with the wrong velocity dependence to survive experiment. Ampère's force law had already been expressed action-at-a-distance with an instantaneous-constraint structure; Weber, Neumann, and Grassmann refined it into potential-based schemes [Level A historically; src: B48, B49].

Maxwell's synthesis inverted the priority: the field is the primary dynamical entity, locally defined at every spacetime point, carrying energy (u = ε₀E²/2 + B²/2μ₀), momentum (**g** = **E**×**B**/c²), and stress (the Maxwell tensor), with sources merely exciting it. The Poynting theorem converts field energy balance into a continuity equation — the statement that makes radiation possible, since energy can leave the source region and propagate independently of any material medium [Level A; src: B01, B19, B20]. Retardation is not imposed as a propagation rule for forces but emerges from the wave equation: the retarded Green function G_ret(**R**,t) = δ(t − R/c)/(4πR) selects the causal solution, and advanced solutions (incoming from future) are discarded not by mathematics but by the boundary condition of an absorptive universe — a point whose quantum generalization (Feynman–Wheeler absorber theory) was explored historically but is not part of standard classical electrodynamics [Level B; src: B48, B49].

The framework-level difference is testable in principle: action-at-a-distance theories that reproduce all electromagnetic observations are not logically excluded by any single experiment, but the field framework's local energy-momentum accounting — verified directly by radiation pressure, antenna recoil, and Poynting-vector measurements — gives it unique explanatory economy. [Level A for the field theory's verified predictions; Level B for the meta-claim of uniqueness]

### 6.1.2 Covariant electrodynamics

Minkowski's 1908 formulation recast the field as a rank-2 antisymmetric tensor F^{μν} = ∂^μ A^ν − ∂^ν A^μ with the four-potential A^μ = (V/c, **A**) in SI-style normalization, and the current as a four-vector j^μ = (cρ, **J**) [Level A; src: B11, B26]. Maxwell's equations compress to ∂_μ F^{μν} = μ₀ j^ν (in vacuum) and ∂_μ(ε^{μνρσ}F_{ρσ}) = 0; the Lorenz gauge ∂_μ A^μ = 0 makes the wave operator □ = ∂_μ∂^μ Lorentz invariant. Part 4 §4.1.4 introduced the two Lorentz invariants I₁ = c²B² − E² and I₂ = **E**·**B**; their classification organizes field phenomenology:

- I₁ = I₂ = 0: null fields (plane waves in vacuum) — radiation.
- I₂ = 0, I₁ ≠ 0: purely electric or magnetic field in some frame (e.g., electrostatic fields).
- I₂ ≠ 0: fields with crossed electric and magnetic components in every frame.

Under a boost of velocity **v**, transverse fields mix: E′_⊥ = γ(E + **v**×**B**)_⊥, B′_⊥ = γ(**B** − **v**×**E**/c²)_⊥ — the mechanism by which a pure **B** field in one frame acquires an **E** component in another, underlying the synchrotron radiation of Part 5 §5.3.3: a charge at rest in the lab sees only **B**, but in its instantaneous rest frame it sees **E** ⊥ its motion, which is what accelerates it and (transformed back) produces the beamed radiation pattern. [Level A; src: B11, B16, B26]

The framework's practical payload is that radiation formulas derived nonrelativistically become manifestly covariant: the Liénard power can be written P = −(q²/6πε₀c³) a_μ a^μ where a^μ is the four-acceleration — the same quantity in every frame. Abraham and Minkowski built rival electrodynamics of moving bodies on this foundation (Part 6 §6.3.2); their differences concern how field momentum is defined in media, not the vacuum covariance itself. [Level A for covariance; Level C for framework interpretations]

## 6.2 Source models

### 6.2.1 Point charges and currents

The idealized source of Part 5 is the prescribed point charge: **J**(**r**,t) = Σ_q q **v**_q(t) δ(**r** − **r**_q(t)), ρ = Σ_q q δ(**r** − **r**_q(t)). This is a distributional source — mathematically consistent as a source of the wave equation, but producing two framework-level problems:

**Self-field divergence.** The field of a point charge diverges as 1/r² at the charge location; the field energy ∫u d³r diverges, and the self-force (the field's back-action on the charge) is formally infinite. Every classical radiation formula inherits this: the Larmor power is the finite, observable part of an interaction whose total energy bookkeeping diverges. Resolution proceeds by *regularization*: replace the point charge with an extended charge distribution of radius a, compute the finite self-force, and take a → 0 while absorbing the divergent mass into a renormalized "electromagnetic mass." For a spherical shell of total charge q and radius a, the electromagnetic self-energy is U_em = q²/(8πε₀a) — diverging as a → 0 and, for the electron, exceeding its observed rest energy unless a ~ r_e = 2.82 fm [D12-B41], which is below any classical length scale where the point model is meaningful. [Level A for the mathematics; Level B for the physical interpretation as a real cutoff]

**Extended distributions.** The Abraham rigid electron (1903) and the Lorentz deformable electron were the first extended-source models; both failed experimentally (no classical model reproduces electron spin, g ≈ 2, or the correct gyromagnetic ratio — a boundary detailed in Part 10). The surviving framework position is pragmatic: point sources are exact *mathematical* sources, and the self-energy problem is deferred to the classical/quantum boundary where renormalization proper takes over. [Level A historically; src: B06, B10, B37]

**Prescribed vs self-consistent sources.** Part 3 distinguished prescribed trajectories (given, not solved) from self-consistent motion (Lorentz force + radiation reaction determining **r**_q(t)). All of Part 5's radiation formulas assume prescribed motion; §6.3 removes that assumption.

### 6.2.2 Antenna and aperture models

Antennas are sources whose framework is *equivalent currents*: by the equivalence principle (Schelkunoff–Love), the fields radiated by an aperture or structure can be computed as if an imaginary surface S just outside the structure carried equivalent electric and magnetic surface currents **J**_s = n̂×**H** and **M**_s = −n̂×**E**, with the interior region field-free [Level A; src: B33, B34]. This converts a boundary-value scattering problem into a radiation-integral problem — the far-field pattern then follows from the §5.8.1 integrals applied to **J**_s, **M**_s.

The **physical-optics (PO) approximation** is the workhorse implementation: assume the surface current equals that induced by the incident field on an infinite tangent plane (image theory for PEC), ignore multiple scattering and edge diffraction, then integrate the equivalent currents. PO is exact in the high-frequency limit for smooth convex surfaces and fails at edges, cavities, and shadow boundaries — where GTD/UTD (Keller's geometrical theory of diffraction and its uniform successors) supplies diffracted-ray corrections. Both frameworks' validity conditions trace to §5.9.2: PO needs ka ≫ 1 per feature; UTD additionally resolves the transition regions where PO and GTD individually diverge. [Level A for equivalence principle; Level B for PO accuracy; Level C for GTD general-geometry confidence; src: B24, B27, B33]

*Figure 6.2-1 (description).* *Aperture equivalence and diffraction framework.* Left panel: a conducting screen with an aperture, showing equivalent electric current **J**_s = n̂×**H**_inc flowing on the screen surface and the resulting diffracted field computed by the §5.8.1 radiation integral. Right panel: a wedge edge with incident, reflected, and Keller diffracted rays, illustrating where the physical-optics approximation fails and the geometrical theory of diffraction must be invoked; labels mark the shadow boundary and the transition region where UTD is required. (src: schematic; Level A as methodology)

## 6.3 Radiation-reaction frameworks

### 6.3.1 Abraham–Lorentz/Dirac models

Energy conservation demands that a charge losing energy to radiation experience a recoil force — the radiation-reaction force. For nonrelativistic motion the Abraham–Lorentz force is

**F**_rad = (q²/6πε₀c³) d**a**/dt = m τ_a d**a**/dt,   τ_a = q²/(6πε₀m c³) = 6.26×10⁻²⁴ s (electron),

proportional to the *jerk* (da/dt), not the acceleration — the signature that radiation reaction is a third-order-in-time effect [Level A derivation; src: B19, B23, B37]. Dirac's 1938 covariant generalization replaces it with the Lorentz–Abraham–Dirac equation of motion, in which the reaction is the difference of advanced and retarded self-fields — a formulation that makes manifest the theory's causality tension.

**Pathologies.** The Abraham–Lorentz equation admits runaway solutions (**a** grows exponentially on timescale τ_a with no external force) and preacceleration (the charge begins accelerating *before* an external force arrives, over ~τ_a). These are not artifacts of approximation: they are exact solutions of the classical equation, signaling that point-particle electrodynamics with radiation reaction is internally inconsistent at timescales τ_a — the same scale where quantum effects dominate anyway. [Level A for the mathematics; Level B for the interpretation]

**Landau–Lifshitz reduction.** The practical resolution is perturbative: substitute the zeroth-order equation of motion into the reaction term, expressing d**a**/dt in terms of the external force and its derivatives, yielding a second-order equation containing only position, velocity, and external force — the Landau–Lifshitz form [Level A; src: B23, B26, B37]. Validity requires the reaction to be a small correction: τ_a·ω_char ≪ 1, where ω_char is the characteristic frequency of the motion.

**Worked example — radiation-reaction validity for a storage-ring electron.** Take a 1 GeV electron (γ = E/m_ec² = 10⁹ eV/0.511 MeV ≈ 1957) in a bending field giving ρ = 20 m. The orbital angular frequency is ω₀ = c/ρ ≈ 1.5×10⁷ rad·s⁻¹; the synchrotron-radiation characteristic frequency is ω_c = (3/2)γ³c/ρ ≈ 1.69×10¹⁷ rad·s⁻¹ (Part 5 §5.3.3 worked example). Radiation reaction matters only if τ_a·ω_char ~ 1; the relevant comparison is τ_a/T_orbit or τ_a·(rate of change of acceleration). Orbit period T = 2πρ/c ≈ 4.19×10⁻⁷ s, so τ_a/T ≈ 6.26×10⁻²⁴/4.19×10⁻⁷ ≈ 1.5×10⁻¹⁷ — the reaction force is smaller than the Lorentz force by ~17 orders of magnitude per orbit. Even at the radiation frequency ω_c the ratio τ_a·ω_c ≈ 10⁻⁶, still perturbative. Conclusion: Landau–Lifshitz reduction is essentially exact for all storage-ring and FEL regimes; the Abraham–Lorentz pathologies are confined to sub-Compton-scale or ultra-intense-field physics. *Unit check: τ_a [s] dimensionless × ω [s⁻¹] = dimensionless; γ from eV/MeV ratio unitless; ρ/c in s.* [Level A]

### 6.3.2 Classical electron models

The classical electron was never a solved problem — it is the model's most instructive failure. Three framework strands:

**Abraham vs Minkowski electrodynamics of moving bodies** (1903–1908): rival Lagrangian formulations for charged spheres in motion, differing in how field momentum is assigned to the particle vs the field. Their dispute seeded what became the Abraham–Minkowski momentum controversy in media (§6.7.2). [Level A historically; src: B10, B11, B49]

**Self-energy and the classical electron radius** r_e = e²/(4πε₀m_ec²) = 2.82 fm: the radius at which electrostatic self-energy equals m_ec² — interpreted as the classical "size" of the electron, though the true electron shows no structure down to ~10⁻¹⁸ m. The classical electron's magnetic moment is μ = eℏ/2m_e (Bohr magneton scale), but its g-factor prediction g = 1 (orbital) vs observed g ≈ 2.0023 requires spin — a purely quantum property no classical model supplies. [Level A for the numbers; Level A for the classical-model failure; src: B41, B42]

**Radiation damping in practice**: even where reaction forces are perturbatively small, cumulative radiation losses over many orbits matter enormously — synchrotron light sources exist *because* γ⁴-enhanced radiation damps electron beams into useful brightness. The framework correctly predicts damping rates; this is one of classical electrodynamics' most quantitatively successful domains. [Level A; src: B16, B39, B47]

## 6.4 Guided-wave frameworks

### 6.4.1 Modal theory

The framework underlying §5.5 and Part 4 §4.5: fields in a source-free guide/cavity expand in orthogonal eigenmodes satisfying the transverse eigenvalue problem of §4.5.2. Each mode carries propagation constant β_m = √(k² − k_{c,m}²) (real above cutoff, imaginary below — evanescent), and orthogonality ∫_S(**e**_m × **h**_n*)·ẑ dS ∝ δ_mn makes modal amplitudes independently excitable [Level A; src: B27, B32]. Sources and irregularities couple modes through the coupling integrals κ_mn = ∫_S(**J**·**e**_m + **M**·**h**_m)dS; coupled-mode theory then gives da_m/dz = −iβ_m a_m + Σ_n κ_mn a_n — the standard tool for bends, discontinuities, and mode converters [Level B; src: B31, B32]. Perturbation theory for cavity walls (Slater's formula δω_m/ω_m = (ΔW_m − ΔW_e)/(W_m + W_e)-type energy bookkeeping) predicts resonance shifts from small deformations; its validity requires perturbations small compared to the modal field scale. [Level B]

### 6.4.2 Network/circuit reduction

At frequencies where all transverse dimensions ≪ λ, the distributed field problem collapses to the lumped circuit: telegrapher equations reduce to Kirchhoff's laws, waveguide junctions to S-parameter networks, cavity resonances to parallel RLC. The boundary between distributed and lumped descriptions is the framework's key validity question: the engineering rule is that lumped models are adequate when structure size D satisfies D ≲ λ/10 (some texts use λ/20 for <1% error); above that, retardation across the element is non-negligible and distributed or full-wave treatment is required [Level C engineering rule; src: B27, B30, B31]. This is precisely the §5.9.2 quasistatic→radiation transition seen from the circuit side. The framework's utility is enormous — microwave engineering runs almost entirely on S-parameters and equivalent circuits — but its limits are sharp: no lumped model can represent radiation loss, and treating an antenna as a circuit element is exactly the mistake §5.8 warns against. [Level A for the mathematics; Level C for the boundary rule]

## 6.5 Scattering frameworks

### 6.5.1 Boundary-condition scattering

The exact-scattering framework solves Maxwell's equations with the scatterer's boundary conditions directly. For the sphere this is Mie theory (Part 4 §4.6, Part 5 §5.6): separation of variables in spherical coordinates yields the a_l, b_l coefficients as ratios of Riccati–Bessel functions and their derivatives — the unique framework where the "solution" is a closed-form special-function expansion valid at any size parameter [Level A; src: B21, B24, B35]. Spheroids and other separable geometries admit analogous separation (spheroidal wave functions — the framework extends but with special functions of higher complexity); for non-separable bodies no exact solution exists and the framework hands off to §6.5.2. Stratton's integral-equation formulation (field = incident + boundary-integral of surface currents) is the general exact framework underlying all numerical methods of Part 4 §4.8. [Level A]

### 6.5.2 Approximate methods

The approximate-scattering hierarchy, in order of decreasing generality and increasing frequency specialization:

- **Born series / Rytov**: perturbation in the susceptibility or phase; valid for weak scatterers (|m−1|ka ≪ 1); the first Born approximation is σ_Born = k⁴\|∫(m²−1)e^{iΔ**k**·**r**}d³r\|²/(16π²)-type form, the classical precursor of X-ray crystallography's structure-factor formalism [Level B; src: B21, B35].
- **Physical optics**: high-frequency tangent-plane currents; exact asymptotically for smooth convex PEC; misses edge diffraction (Level B).
- **GTD/UTD**: Keller's geometrical theory — rays plus diffracted rays from edges/wedges with transition functions; Level C for general 3-D confidence, indispensable for RCS estimation at electrical sizes ka ≫ 1 [src: B24, B27].
- **Full-wave numerical**: MoM/FDTD/FEM of Part 4 §4.8 — the fallback when no approximation is trustworthy; cost scales as (D/λ)³–(D/λ)⁴. [Level A for existence; Level B for performance claims]

The framework lesson: scattering has no universal method; method selection is a regime-mapping problem governed by the §5.9.2 inequalities, and the optical theorem supplies the consistency check that any approximate method must satisfy. [Level A]

## 6.6 Radiation-source frameworks

### 6.6.1 Synchrotron/undulator theory

Schwinger's 1949 classical theory (Part 2 §2.4.2, Part 5 §5.3.3) established the framework for radiation from relativistic charges in prescribed orbits. Its modern development splits by insertion-device parameter K = eBλ_u/(2πm_ec):

- **Synchrotron regime (K ≫ 1, bending magnets)**: the orbit curvature radius ρ is set by the magnet; radiation is a smooth continuum with critical frequency ω_c = (3/2)γ³c/ρ, total power P = e²cγ⁴/(6πε₀ρ²), and strong polarization (linear in the orbital plane, elliptical out of plane). Storage rings operate here; brightness scales as γ⁴/ρ²·(bunch compression) — the driver of fourth-generation light sources [Level A; src: B16, B39, B47].
- **Undulator regime (K ~ 1)**: the periodic transverse field produces interference of radiation from successive periods; the spectrum collapses to odd harmonics (planar) or all harmonics (helical) at λ_n = (λ_u/2γ²n)(1 + K²/2 + γ²θ²). Planar undulators emit linearly polarized fundamental + odd harmonics; helical undulators emit circularly polarized radiation with all harmonics — the polarization control that makes helical devices essential for magnetic circular dichroism beamlines [Level A; src: B39, B47].

The framework's boundary is quantum: when the emitted photon energy ℏω_c approaches γm_ec² or the electron energy spread becomes comparable to the harmonic bandwidth, the classical spectrum must be convolved with quantum recoil (Sokolov–Ternov-type corrections) — a Level B extension beyond this treatise's classical scope, flagged for Part 10. [Level B]

### 6.6.2 Coherent emission

The framework for collective radiation distinguishes two regimes: **incoherent** emission, where N radiating charges produce power ∝ N (each radiates independently — ordinary synchrotron light with thermal electron bunches); and **coherent** emission, where charge density modulations at wavelength λ radiate in phase, giving power ∝ N² within the coherence bandwidth [Level A physics; src: B18, B36, B45].

The **bunch form factor** |F(ω)|² = |∫ρ_z(z)e^{iωz/c}dz|² quantifies coherence: for a Gaussian bunch of rms length σ_z, |F(ω)|² = exp(−ω²σ_z²/c²), cutting off coherent emission at ω ≲ c/σ_z. A 100 fs (σ_z ≈ 30 μm) bunch coheres below ω ~ 2πc/σ_z ~ 6×10¹³ rad·s⁻¹ — optical/IR coherent THz, not X-rays; X-ray FEL coherence comes not from the raw bunch but from *microbunching* at the radiation wavelength created by the FEL interaction itself [Level A; src: B45, B46].

The **classical FEL framework** treats the electron bunch as a classical charge density coupled self-consistently to the radiation field: energy modulation at the undulator wavelength creates density modulation (bunching) at the radiation wavelength via the wiggler's dispersive path-length dependence; the radiated field grows exponentially with gain length L_g until saturation when the energy spread detunes the resonance. Madey's theorem connects the gain to the derivative of the spontaneous (single-electron) spectrum — the framework's deepest result, verified quantitatively at LCLS (first lasing 2010, Ångström wavelengths, attosecond pulse capability) [Level A; src: B18, B45, B46]. Quantum effects enter only at the single-photon recoil level; the LCLS demonstration that classical theory predicts the gain, spectrum, and saturation power confirmed the framework within its domain. [Level A for classical-FEL validity; Level B for quantum corrections]

## 6.7 Matter-coupled radiation

### 6.7.1 Radiation in media

The vacuum framework extends to linear media by replacing ε₀ → ε(ω), μ₀ → μ(ω): the wave equation acquires the refractive index n(ω) = √(ε_rμ_r), dispersion and absorption enter through Im n(ω) (Kramers–Kronig-linked to Re n, Part 4 §4.3), and the radiation formulas acquire medium factors — the Čerenkov threshold β > 1/n(ω) and the Frank–Tamm spectrum of Part 5 §5.7.2 are direct consequences [Level A; src: B25, B36, B40]. Phase velocity v_p = c/n and group velocity v_g = c/n_g differ; only v_g carries energy, and anomalous dispersion regions (v_g > c) are exactly where absorption is strong — the consistency condition that keeps relativity intact [Level A; src: B25]. Radiation-reaction formulas in media acquire Abraham–Minkowski-dependent terms (§6.7.2), and bremsstrahlung/transition radiation cross sections gain density-effect (Landau–Pomeranchuk–Migdal) corrections in condensed matter — Part 7 §7.5 territory. [Level B]

### 6.7.2 Abraham–Minkowski issue

The deepest unresolved-at-classical-level question in this treatise concerns the momentum of light in a dielectric. Two candidate definitions coexist:

- **Minkowski**: **g**_M = **D**×**B** = n²(**E**×**H**)/c² — the momentum density that makes photon momentum ℏ**k** = nℏω/c, matching the wavevector measured in refraction experiments.
- **Abraham**: **g**_A = (**E**×**H**)/c² = **g**_M/n² — the momentum density entering the mechanical force on embedded matter.

The difference is not error but *bookkeeping*: Minkowski momentum is canonical (wave) momentum; Abraham is kinetic (matter-frame) momentum. Experiments measuring radiation pressure on dielectrics (Jones–Richards-type measurements, 1950s) appeared to favor Minkowski, but modern consensus — developed through the 1970s–2000s and reviewed in the historical literature — holds that both are correct in different contexts: canonical momentum governs wave refraction, kinetic momentum governs mechanical recoil, and the difference is carried by the medium's own momentum (the "Abraham force" term). [Level B for the modern resolution; Level C–D for residual interpretive disputes; src: B10, B11, B25, B48, B49]

For this corpus the issue is flagged as an open problem (00_metadata.json): the classical resolution is operationally settled for macroscopic media, but the Abraham–Minkowski split in complex/dispersive media, and its quantum-mechanical reading (photon momentum vs polariton momentum), remains an active research question carried into Parts 10 and 12. [Level D for open status]

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          Part 3 complete; Part 4 complete; Part 5 complete
                       (through §5.9); Part 6 complete
CURRENT CHAPTER:       Ch. 5–6 (Parts 5–6)
COMPLETED SECTIONS:    Part 5 §5.9 (equation index tables 5.9-A–E
                       covering Maxwell/source, moving-charge/
                       radiation, guided-wave, scattering, and
                       antenna equations with symbols, units,
                       assumptions, validity; approximation-limit
                       catalog §5.9.2 — quasistatic, induction,
                       radiation zones, relativistic, weak-
                       scattering, paraxial/high-frequency limits;
                       worked example: quasistatic boundary at
                       1 MHz dipole, r* ≈ 47.7 m; Figure 5.9-1
                       validity-map description; Part 5 complete);
                       Part 6 §§6.1–6.7 (all frameworks):
                       action-at-a-distance (Weber) vs retarded
                       field theory; Minkowski covariant F^μν
                       and invariants I₁/I₂; point-charge source
                       model with self-energy divergence,
                       r_e = 2.82 fm, Abraham/Lorentz electron
                       models; equivalence principle, physical
                       optics, GTD/UTD aperture models;
                       Abraham–Lorentz/Dirac radiation reaction,
                       runaway/preacceleration pathologies,
                       Landau–Lifshitz reduction, worked
                       example τ_a/T ≈ 1.5×10⁻¹⁷ for 1 GeV/20 m
                       electron; classical electron model
                       failures (g-factor, self-energy);
                       modal theory, coupled modes, Slater
                       perturbation, network/circuit reduction
                       and λ/10 lumped boundary; Mie/spheroidal
                       boundary-condition scattering and
                       Born/PO/GTD approximation hierarchy;
                       synchrotron vs undulator K-parameter
                       regimes, helical vs planar polarization;
                       coherent emission, bunch form factor,
                       classical FEL with Madey theorem and LCLS
                       evidence; radiation in media, dispersion/
                       absorption consistency, Abraham–Minkowski
                       issue (canonical vs kinetic momentum)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Parts 7–15 per TOC — Part 7 §§7.1–7.14
                       (physical phenomena and mechanisms);
                       Part 8 all experiments; Part 9 all
                       applications; Parts 10–15
APPROXIMATE WORD COUNT: __WORDS__ this installment (wc -w;
                       cumulative __CUM__ of 75,000, ~XX%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D12-B01]–[D12-B54];
                       primary anchors used: Maxwell 1865 [B01],
                       Larmor 1897 [B04], Lorentz 1909 [B06],
                       Heaviside [B07], Liénard 1898 [B08],
                       Wiechert 1900 [B09], Abraham 1903 [B10],
                       Minkowski 1908 [B11], Čerenkov 1937 [B13],
                       Frank–Tamm 1937 [B14], Ginzburg–Frank
                       [B15], Schwinger 1949 [B16], Koch–Motz
                       [B17], LCLS 2010 [B18]; textbooks
                       Jackson [B19], Griffiths [B20], Zangwill
                       [B21], Schwartz [B22], Panofsky–Phillips
                       [B23], Stratton [B24], Landau–Lifshitz
                       [B25, B26], Harrington [B27], Pozar [B30],
                       Collin [B31, B32], Silver [B33],
                       Schelkunoff–Friis [B34], Kong [B35],
                       Rybicki–Lightman [B36], Rohrlich [B37],
                       Hofmann [B39], Jelley [B40]; CODATA 2022
                       [B41], PDG [B42], NIST SI [B43],
                       Frank Čerenkov review [B44], FEL review
                       [B45], facilities [B46, B47]; historical
                       Whittaker [B48], Darrigol [B49]
EQUATIONS DOCUMENTED:  retarded potentials; Liénard–Wiechert
                       potentials; Larmor/Liénard/synchrotron
                       power; undulator harmonic condition;
                       telegrapher equations, γ, Z₀; waveguide
                       dispersion; cavity eigenfrequencies;
                       modal orthogonality; Mie C_sca/C_ext;
                       optical theorem; Frank–Tamm d²W/dxdω;
                       antenna radiation integral, array factor,
                       gain, Hansen–Woodyard; Abraham–Lorentz
                       F_rad = mτ_a ȧ with τ_a = 6.26×10⁻²⁴ s;
                       classical electron radius r_e = 2.82 fm;
                       bunch form factor |F(ω)|²;
                       Minkowski/Abraham momentum densities
WORKED EXAMPLES:       quasistatic boundary for 1 MHz dipole
                       (r* = c/ω = λ/2π ≈ 47.7 m, unit checks);
                       radiation-reaction validity for 1 GeV
                       electron at ρ = 20 m (T = 4.19×10⁻⁷ s,
                       τ_a/T ≈ 1.5×10⁻¹⁷, τ_a·ω_c ≈ 10⁻⁶,
                       unit checks)
IMPORTANT CONCEPTS ESTABLISHED: equation catalog with
                       units/assumptions/validity; approximation-
                       limit hierarchy (quasistatic→far zone,
                       weak→exact scattering, lumped→distributed);
                       Weber vs Maxwell action-at-a-distance;
                       covariant F^μν and invariants; distributional
                       sources and self-energy regularization;
                       equivalence principle and PO/GTD;
                       radiation reaction, Landau–Lifshitz
                       reduction, runaway/preacceleration;
                       modal theory and circuit reduction boundary;
                       scattering method hierarchy; K-parameter
                       synchrotron/undulator regimes; bunch form
                       factor and classical FEL; dispersion/
                       absorption consistency; Abraham–Minkowski
                       canonical vs kinetic momentum
CROSS-REFERENCES CREATED: D03 (distributions/renormalization
                       analogy), D11 (matter-response boundary),
                       D13 (circuit boundary sharpened by
                       lumped/distributed criterion), D14
                       (diffraction boundary via GTD), D16
                       (covariance foundations), D20/D21 (quantum
                       photon boundary for FEL), D36 (plasma),
                       D42 (CEM V&V), D45 (accelerator facilities)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in
                       complex/dispersive media (Level C–D,
                       carried); classical radiation-reaction
                       consistency beyond Landau–Lifshitz
                       (Part 10); Bethe–Heitler exact coefficients
                       (Part 7 §7.5.1); quantum corrections to
                       classical FEL (Level B, Part 10);
                       self-energy renormalization connection
                       to QED (Level D)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-06.md — Part 7
                       §§7.1–7.6 (physical phenomena and
                       mechanisms: oscillating-dipole, multipole,
                       synchrotron/undulator, bremsstrahlung,
                       Čerenkov, transition radiation phenomena)
                       then Part 8 all experimental foundations
                       §§8.1–8.x (Hertz-type measurements,
                       antenna/gain metrology, synchrotron
                       spectral measurements, Čerenkov detectors,
                       transition-radiation detectors,
                       bremsstrahlung spectra, LCLS/FEL lasing,
                       XFEL pulse characterization).
```

*Installment 5 completes Part 5 (§5.9 equation catalog and validity limits) and completes Part 6 (all frameworks §§6.1–6.7). Installment 6 opens Part 7 (physical phenomena and mechanisms) and covers all of Part 8 (experimental foundations and measurement).*
