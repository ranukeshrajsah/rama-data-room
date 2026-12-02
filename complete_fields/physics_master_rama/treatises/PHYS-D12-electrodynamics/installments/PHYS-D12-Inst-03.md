---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-03.md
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
target_word_count: "75,000 (treatise); this installment ~8,000"
actual_word_count: "7,276 (this installment, wc -w; cumulative 22,238 in continuity record)"
completion_status: "IN PROGRESS — Installment 3"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
primary_subjects: "Scattering cross sections, radiation mechanisms, terminology, vector/tensor calculus, Green functions, Fourier methods, multipole mathematics, guided-wave mathematics"
related_domains: "PHYS-D11 (Electromagnetism), PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D49"
mathematical_requirements: "Vector/tensor calculus, Green functions, Fourier analysis, spherical harmonics, separation of variables (developed in Parts 4–5)"
experimental_requirements: "None assumed for Parts 3–4; experimental methods documented in Part 8"
primary_sources: "Larmor 1897; Liénard 1898; Wiechert 1900; Schwinger 1949; Čerenkov 1937; Frank–Tamm 1937; Ginzburg–Frank 1945/46; Koch–Motz 1959"
secondary_sources: "plan/BIBLIOGRAPHY.md (54 verified entries, keys [D12-B01]–[D12-B54])"
known_limitations: "Installments 4–10 pending; Parts 4–15 incomplete (Part 4 through §4.5); concepts presented at statement level, derivations deferred to Parts 5–10"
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
TARGET WORD COUNT:      75,000 (treatise); this installment ~8,000
ACTUAL WORD COUNT:      7,276 (this installment, wc -w; cumulative 22,238 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus; Maxwell's equations and matter response (D11); special-relativistic four-vector notation at statement level (D16); Green's functions and distributions (D03); Newtonian mechanics (D01)
PRIMARY SUBJECTS:       Scattering cross sections, radiation mechanisms, terminology, vector/tensor calculus, Green functions, Fourier methods, multipole mathematics, guided-wave mathematics
RELATED DOMAINS:        PHYS-D11 (Electromagnetism), PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector/tensor calculus, Green functions, Fourier analysis, spherical harmonics, separation of variables (developed in Parts 4–5)
EXPERIMENTAL REQUIREMENTS: None assumed for Parts 3–4; experimental methods documented in Part 8
PRIMARY SOURCES:        Larmor 1897; Liénard 1898; Wiechert 1900; Schwinger 1949; Čerenkov 1937; Frank–Tamm 1937; Ginzburg–Frank 1945/46; Koch–Motz 1959
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (54 verified entries, keys [D12-B01]–[D12-B54])
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 4–15 incomplete (Part 4 through §4.5); concepts presented at statement level, derivations deferred to Parts 5–10
NEXT INSTALLMENT:       PHYS-D12-Inst-04.md (Part 4 §§4.6–4.12: scattering mathematics, asymptotics/special functions, numerical methods pointers; Part 5 §§5.1–5.8: field equations and source laws, retarded potentials, radiation formulas, multipole radiation laws, guided-wave equations, scattering equations)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.5–3.12 (scattering concepts, source mechanisms, terminology and misconceptions — completing Part 3), Part 4 §§4.1–4.5 (vector/tensor calculus, Green functions, Fourier methods, multipole mathematics, guided-wave mathematics) · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (continued)

*(§§3.1–3.4 appeared in Installment 2: source concepts, field concepts, radiation concepts, guided-wave concepts. This installment completes Part 3 with §§3.5–3.7 — the TOC allocates §3.5 scattering concepts, §3.6 source mechanisms, and §3.7 terminology/misconceptions; no §3.8–§3.12 subsections are defined in the approved TOC, so Part 3 ends with §3.7.)*

## 3.5 Scattering concepts

### 3.5.1 Cross sections and patterns

When an incident electromagnetic field illuminates a body, the body reradiates — *scatters* — part of the field into other directions. Scattering is the boundary-value counterpart of radiation: radiation asks "what field does this source produce?"; scattering asks "given an incident field, what field does this object produce?" The formal treatment is deferred to Part 4 (§4.6) and Part 5 (§5.6); here we fix the concepts and quantities [D12-B21, B24, B35; Level A].

**Differential cross section.** For a plane wave incident along direction **k**_i, the scattered field in the far zone has the asymptotic form

E_scat(**r**) ~ f(**k**_i, **k**_s) · e^{ikr}/r ,   dσ/dΩ = |f|² ,

where f is the *scattering amplitude* (dimension of length) and dσ/dΩ has units of area per solid angle [D12-B21, B24; Level A]. The total scattering cross section is σ_sca = ∫|f|² dΩ. Three distinct cross sections must be kept distinct and are a frequent source of confusion (§3.7.1): the *scattering* cross section (energy removed from the beam by all channels), the *absorption* cross section (energy converted to heat or internal excitations), and the *extinction* cross section σ_ext = σ_sca + σ_abs — the total energy removed from the incident beam, which is what a transmission measurement actually sees.

**Optical theorem.** Energy conservation applied to the forward-scattered wave yields the optical theorem: σ_ext = (4π/k) Im f(**k**_i, **k**_i) — the total extinction cross section is determined entirely by the imaginary part of the forward-scattering amplitude [D12-B21, B24; Level A]. This is one of the most powerful statements in scattering theory: a single number in one direction fixes the total energy budget, and it is the classical ancestor of the unitarity relations of quantum scattering. For an opaque object much larger than the wavelength, geometric optics gives σ_ext ≈ 2σ_geom — twice the geometric cross section — the "extinction paradox" that arises because the scattered wave interferes destructively with the incident wave in the forward direction, removing an amount of energy equal to the geometric shadow plus an equal amount scattered into all directions [D12-B21, B24; Level A].

**Radar cross section.** In radar engineering the relevant quantity is the *monostatic radar cross section* (RCS), σ_RCS = 4πR²|E_s(R)|²/|E_i|² evaluated in the backscattering direction — the area of a perfectly conducting sphere that would return the same echo [D12-B28, B33; Level A]. RCS is a convenient engineering normalization but is only a special case of |f|²: it equals 4π|f(π)|² for backscatter and should not be confused with a physical cross-sectional area. A stealth aircraft's "small RCS" is a statement about |f| in the threat direction, not about its geometric size.

**Scattering amplitude and Born approximation.** In the weak-scattering limit — small dielectric contrast or small particle — the Lippmann–Schwinger integral equation can be iterated once, giving the Born approximation f_B(**k**_i, **k**_s) = −(k²/4π) ∫ e^{i(**k**_i−**k**_s)·**r**′} [ε_r(**r**′) − 1] d³r′, proportional to the Fourier transform of the susceptibility distribution [D12-B21, B35; Level A]. The Born approximation is exact for transparent objects in the limit ε_r → 1 and underlies much of biomedical and soft-matter scattering analysis; its validity condition is |ε_r − 1| k a ≪ 1 for an object of size a.

**Patterns.** The angular distribution |f(θ,φ)|² is the scattering *pattern*; for small dielectric spheres it reduces to the Rayleigh form ∝ (1 + cos²θ)/2 for unpolarized light, symmetric forward–backward because a small induced dipole radiates the dipole pattern [D12-B20, B21; Level A]. Scattering resonances — Mie resonances for spheres, creeping-wave resonances for large bodies — appear when the size parameter x = ka is of order unity or larger and are treated in §4.6.

**Partial waves and unitarity.** For spherically symmetric scatterers the scattering amplitude decomposes into partial waves labeled by angular momentum l: f(θ) = (1/k) Σ_l (2l+1) e^{iδ_l} sin δ_l P_l(cos θ), where δ_l is the phase shift of the l-th partial wave. Unitarity (conservation of probability/energy) requires |e^{2iδ_l}| = 1 for lossless scatterers — each partial wave merely phase-shifts — while absorption makes δ_l complex with Im δ_l > 0. The optical theorem in partial-wave form, σ_ext = (4π/k²) Σ_l (2l+1) Im(1 − e^{2iδ_l}), makes the bookkeeping explicit: each partial wave contributes at most 4π(2l+1)/k² to the extinction cross section, and the sum over l up to ~ka is what produces the geometric-optics limit σ_ext → 2πa². The Rayleigh regime is l = 1 dominance (electric dipole); the Mie regime is the interference of many partial waves producing the ripple structure of large-sphere scattering; the geometric-optics regime is the stationary-phase limit of the same sum [D12-B21, B24, B35; Level A]. This partial-wave language is the classical counterpart of quantum partial-wave scattering and is developed quantitatively in §4.6.

**Symmetry constraints.** Beyond energy conservation, the scattering amplitude obeys the discrete symmetries of the problem: reciprocity f(**k**_i,**k**_s) = f(−**k**_s,−**k**_i) for scatterers invariant under time reversal combined with parity (the classical statement of the detailed-balance theorem); rotational symmetry constrains the pattern to spherical-harmonic form; mirror symmetry kills odd-parity harmonics. These constraints are not optional — they are the classical shadow of the unitarity and symmetry structure of the S-matrix that quantum scattering inherits [D12-B21, B24; Level A for classical results, Level B for the quantum analogy].

**Figure 3.1 (schematic).** Geometry of a scattering measurement: a plane wave with incident wavevector **k**_i illuminates an object at the origin; the scattered far field propagates along **k**_s and is detected at distance R. Labels: incident E_i, scattered E_s ∝ f e^{ikR}/R, scattering angle θ between **k**_i and **k**_s, differential cross section dσ/dΩ = |f|², extinction = scattering + absorption. Inset: polar plot of the Rayleigh pattern (1 + cos²θ)/2 showing forward–backward symmetry for unpolarized incident light. (Textual description; figure to be rendered in Part 13 archive. Methodology: schematic reconstruction of the standard far-field scattering geometry [D12-B21, B24].)

## 3.6 Source mechanisms

### 3.6.1 Accelerated-charge radiation and collective emission

The *source mechanisms* of electrodynamics are the physical processes by which charge and current distributions are set into motion and thereby generate the fields studied throughout this treatise. Part 2 (§§2.3–2.5) documented their discovery; here we fix their conceptual taxonomy before the quantitative laws of Part 5 [D12-B19–B22; Level A].

**Single-particle mechanisms.** In order of increasing complexity: (i) *Larmor/Liénard radiation* — any accelerated charge radiates, with the nonrelativistic and relativistic formulas of §2.3; (ii) *synchrotron radiation* — circular acceleration in magnetic fields, with the γ⁴-dependence and critical-frequency spectrum of §2.4.2; (iii) *bremsstrahlung* — acceleration in the Coulomb field of nuclei, producing continuous X-ray spectra quantified by Bethe–Heitler theory and the Koch–Motz compilation [D12-B17, B36; Level A]; (iv) *Čerenkov radiation* — superluminal-in-medium motion producing the Frank–Tamm cone spectrum [D12-B13, B14; Level A]; (v) *transition radiation* — emission at dielectric boundaries even at constant velocity, per Ginzburg–Frank [D12-B15; Level A]. Each mechanism has a distinct spectral signature, angular pattern, and scaling with particle energy, which is why radiation itself is a diagnostic of the accelerator or astrophysical environment producing it.

**Collective and coherent mechanisms.** When many charges radiate in phase, the emitted power scales as N² rather than N and the spectrum acquires structure impossible for a single particle. The simplest case is the **bunch form factor**: a relativistic bunch of N electrons with longitudinal density profile ρ(z) emits coherent radiation only at wavelengths longer than the bunch length, with intensity suppressed by |∫ρ(z)e^{ikz}dz|². The **classical free-electron laser** is the paradigmatic collective mechanism: microbunching at the radiation wavelength develops through the ponderomotive interaction between electrons and the undulator field, producing exponential gain at harmonics of the fundamental — a fully classical instability whose theory was completed before the quantum laser theory it resembles [D12-B45, B46; Level A for classical theory]. The boundary between classical coherent emission and quantum (photon-statistics) coherence is a D15/D21 boundary discussed in Part 12; within this treatise all coherence is classical coherence of the fields.

**Boundary and medium mechanisms.** Radiation can also be driven by the environment rather than by prescribed particle acceleration: surface waves on gratings and plasmas (spoiler/Smith–Purcell and surface-plasmon polariton emission — the latter with quantum-hybrid character, Level C–D boundary), wakefield radiation in plasmas (D36 boundary), and parametric processes in nonlinear media. These bridge D12 to D36 (plasma physics) and D14/D15 (optics and quantum optics); they are flagged here as mechanisms whose field-theoretic core is classical but whose quantitative regime often requires matter or quantum theory.

**Diagnostic hierarchy.** The practical importance of the mechanism taxonomy is diagnostic: each mechanism leaves a distinct fingerprint. Bremsstrahlung produces a continuous spectrum with a characteristic endpoint at the electron energy; synchrotron produces the ω^{1/3}-rise/exponential-cutoff shape with critical frequency set by γ and ρ; Čerenkov produces a sharp threshold and a cone angle fixed by nβ; transition radiation produces a forward-peaked burst at every interface crossing with a spectrum tied to the plasma frequency; coherent bunch emission produces narrow-band spikes at harmonics of the bunch repetition frequency. In accelerator physics, beam-loss monitors and synchrotron-light beamlines exploit exactly these signatures to identify which mechanism is operating — a discipline documented in Part 8 (§8.x) [D12-B36, B39, B47; Level A].

**Worked example (unit check).** The Larmor power scaling makes radiation negligible at human scales and dominant at atomic scales — verify both ends. For a = 9.81 m/s² (a falling mass), e = 1.602176634×10⁻¹⁹ C [D12-B41; Level A]: P = e²a²/(6πε₀c³) = (2.56697×10⁻³⁸ kg²·m⁴·s⁻⁴·C⁻²·C²)... (SI evaluation) = (2.56697×10⁻³⁸)(96.24)/[(6π)(8.8541878×10⁻¹²)(2.6979×10²⁵)] ≈ 5.4×10⁻⁵⁵ W. (Unit check: e²/ε₀ has units J·m = kg·m³·s⁻²; a²/c³ has units m²s⁻⁴ / m³s⁻³ = s/m; product = kg·m²·s⁻³·(1/s)·... = J/s = W. ✓) At atomic scales, an electron bound in a hydrogen atom experiences a ~ 10²² m/s²; the same formula gives P ≈ e²a²/(6πε₀c³) ≈ 5.4×10⁻³⁰ W — still small per atom, but multiplied by Avogadro-scale numbers of emitters it is measurable, and its quantum interpretation (photon emission at discrete frequencies) is precisely what Larmor could not supply. The classical formula's domain ends where ℏω ~ mc² or field strengths approach the Schwinger limit (Level D handoff, §12.2). (Level A for formula; Level B for numerical evaluation.)

## 3.7 Terminology and misconceptions

### 3.7.1 Distinction table

Electrodynamics suffers from a notorious proliferation of near-synonymous symbols. The following distinctions are binding throughout the treatise [D12-B19, B25, B26; Level A]:

| Pair | Distinction |
|---|---|
| **E** vs **D** vs **P** | **E** is the force-per-charge field (vacuum or total); **D** = ε₀**E** + **P** is the displacement field sourced by *free* charge only; **P** is the bound dipole moment density. In vacuum D = ε₀E. |
| **B** vs **H** vs **M** | **B** is the magnetic induction (force on moving charge, ∇·**B** = 0 always); **H** = **B**/μ₀ − **M** is the auxiliary field; **M** is bound magnetization. |
| Retarded vs advanced potentials | Retarded: fields at t depend on sources at t_r = t − R/c (causal, physical). Advanced: dependence on t_a = t + R/c (anti-causal, excluded by boundary conditions; appears only in formal Green-function completeness relations). |
| Radiation vs induction fields | Radiation fields fall as 1/R, are transverse, carry energy to infinity, ∝ acceleration. Induction/near fields fall as 1/R² (and 1/R³), are tied to the source, vanish on time-average for periodic motion. |
| Group vs phase velocity | v_ph = ω/k (phase fronts); v_g = dω/dk (envelope/energy). v_g ≤ c always for passive media; v_ph can exceed c or be negative without violating relativity. Waveguide v_ph > c while v_g < c — a standard exam trap. |
| Gain vs directivity vs efficiency | Directivity: pattern shape relative to isotropic. Gain: directivity × radiation efficiency (accounts for ohmic/ dissipative loss). Efficiency: radiated power / accepted input power. High directivity with 1% efficiency is a poor antenna. |
| Cross section vs scattering amplitude | f has units of length; dσ/dΩ = |f|² has units of area/steradian; σ = ∫dσ/dΩ is an area. Confusing f with σ is a units error, not a convention. |
| Charge vs current vs polarization current | Bound charges move too: polarization current **J**_p = ∂**P**/∂t and magnetization current ∇×**M** are *fictitious* currents that make bound sources look like free sources; they are not charge transport. |
| Energy vs energy flux vs momentum | **S** = **E**×**H** is energy flux [W/m²]; ∫**S**·d**A** is power; field momentum is ∫ε₀**E**×**B** dV [kg·m/s] — the Abraham–Minkowski ambiguity lives here (§2.4.1). |

### 3.7.2 Misconception catalog

Each entry states the misconception, the correct statement, and the level of evidence for the correction.

1. **"Fields exist only near sources."** False. The radiation-zone field of any accelerated charge propagates to infinity carrying energy; this is the entire content of §§2.3–2.4. A charge stopped suddenly leaves a detached radiation shell expanding at c (Level A; [D12-B19–B21]).
2. **"The Larmor formula applies at all energies."** False. It is the nonrelativistic limit; at γ ≫ 1 the Liénard formula with γ⁴–γ⁶ factors applies, and at high field strengths quantum corrections enter (Level A for the classical formulas; Level D for the quantum boundary).
3. **"Čerenkov radiation violates relativity."** False. The particle speed is below c in vacuum; it exceeds only the *phase* velocity c/n in the medium. The emitted photons travel at c/n; no signal exceeds c in vacuum (Level A; [D12-B14, B44]).
4. **"Classical FEL equals quantum laser theory."** False. The classical theory predicts coherent amplification and microbunching correctly, but photon statistics, shot noise, and spontaneous-emission seeding require quantum treatment (Level A for classical core; Level D for the quantum overlay; D15/D21 boundary).
5. **"A moving charge at constant velocity radiates."** False in its own rest frame — only acceleration radiates classically. A uniformly moving charge has static-like fields (Heaviside–Feynman fields reduce to the Coulomb field Lorentz-transformed); apparent "radiation" from constant-velocity charges in media is actually Čerenkov/transition radiation driven by the medium, not by the velocity itself (Level A).
6. **"v_ph > c means superluminal signal."** False. Phase velocity is not a signal velocity; information and energy travel at v_g ≤ c in passive media. Superluminal v_ph occurs in waveguides, plasmas, and anomalous-dispersion regions without paradox (Level A; [D12-B27, B30]).
7. **"Antennas radiate because charges move through the wire."** Misleading. Radiation requires *accelerated* charge; in an antenna the relevant acceleration is the oscillation of the conduction current, and the far field is computed from the *current distribution* via the radiation integral, not from individual electron trajectories (Level A; [D12-B28, B33]).
8. **"The Abraham–Minkowski question is settled."** Contested. The two momenta differ by a medium-response partition; experiments support different assignments in different geometries; the issue remains Level C–D interpretive territory (§6.7.2, Part 12) [D12-B25, B26].
9. **"Retarded potentials are the only causal solution."** Incomplete. Retarded potentials are the *physical* boundary condition; advanced potentials are formal solutions excluded by causality. The full Green function is the retarded one plus, in some formalisms, an advanced piece used only for completeness in static or bounded problems (Level A).
10. **"Cross section is the physical size of the target."** False except in geometric-optics limits. A radio antenna's RCS can exceed its physical area by orders of magnitude (resonant scattering); a subwavelength particle's cross section can be thousands of times its geometric area (Rayleigh σ ∝ a⁶ but enhanced by polarizability) (Level A).

*(Part 3 complete. Installment 4 continues with Part 4 §§4.6–4.12 and Part 5 §§5.1–5.8.)*

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(Part 4 supplies the mathematical machinery used by every later part: differential operators and tensors, Green functions, Fourier methods, multipole expansions, guided-wave eigenfunctions, scattering mathematics, asymptotics, and numerical pointers. This installment covers §§4.1–4.5; §§4.6–4.12 continue in Installment 4.)*

## 4.1 Vector and tensor calculus for radiation

### 4.1.1 Del operators and identities

Classical electrodynamics is written in the language of vector fields on ℝ³, and the radiation theory of Parts 5–7 depends on fluency with the three systems of orthogonal curvilinear coordinates — Cartesian, cylindrical (ρ, φ, z), and spherical (r, θ, φ) — in which the gradient, divergence, curl, and Laplacian take distinct forms [D12-B19, B20, B22, B24; Level A].

In Cartesian coordinates, with ∇ = **i**∂_x + **j**∂_y + **k**∂_z:

∇·**A** = ∂A_x/∂x + ∂A_y/∂y + ∂A_z/∂z ,   ∇×**A** = (∂A_z/∂y − ∂A_y/∂z, ∂A_x/∂z − ∂A_z/∂x, ∂A_y/∂x − ∂A_x/∂y) ,   ∇²**A** = ∇(∇·**A**) − ∇×(∇×**A**).

In cylindrical coordinates the divergence carries metric terms, ∇·**A** = (1/ρ)∂(ρA_ρ)/∂ρ + (1/ρ)∂A_φ/∂φ + ∂A_z/∂z, and the scalar Laplacian is ∇²f = (1/ρ)∂(ρ∂f/∂ρ)/∂ρ + (1/ρ²)∂²f/∂φ² + ∂²f/∂z² — the form in which separation of variables produces Bessel-function solutions for waveguides (§4.5). In spherical coordinates, ∇·**A** = (1/r²)∂(r²A_r)/∂r + (1/(r sinθ))∂(sinθ A_θ)/∂θ + (1/(r sinθ))∂A_φ/∂φ, and the scalar Laplacian separates into radial and angular parts — the form in which multipole expansions produce spherical-harmonic solutions (§4.4). The non-commutativity of ∇² with the unit vectors (**e**_r, **e**_θ, **e**_φ depend on position) is the mathematical origin of the distinction between scalar and vector spherical harmonics: ∇² acting on a vector field is not simply the scalar Laplacian applied componentwise.

The vector identities used repeatedly in radiation derivations are few but essential: ∇·(∇×**A**) = 0 identically; ∇×(∇ψ) = 0; ∇×(∇×**A**) = ∇(∇·**A**) − ∇²**A**; ∇·(**A**×**B**) = **B**·(∇×**A**) − **A**·(∇×**B**); and the product rules for ∇·(f**A**) and ∇×(f**A**). The identity ∇·(∇×**A**) = 0 is what makes **B** = ∇×**A** automatically divergence-free — the mathematical reason the vector potential exists — and ∇×(∇ψ) = 0 is what makes **E** = −∇ψ − ∂**A**/∂t consistent with ∇×**E** = −∂**B**/∂t [D12-B19, B20, B24; Level A].

**Integral theorems.** Three integral identities carry the physics: Gauss's theorem ∮**A**·d**S** = ∫(∇·**A**)dV converts flux through a closed surface to volume divergence — applied to **S** = **E**×**H** it converts field energy to source work; Stokes' theorem ∮**A**·d**l** = ∫(∇×**A**)·d**S** converts circulation to curl — applied to **E** it yields the EMF driving antennas; and Green's first identity relates a volume integral of ψ∇²φ − φ∇²ψ to surface terms — the workhorse of all Green-function derivations in §4.2 [D12-B19, B20, B24; Level A].

**Why three coordinate systems.** The choice of coordinates is dictated by the symmetry of the problem, and the radiation theory exploits this ruthlessly: Cartesian for plane waves and Cartesian multipoles (§4.4.2); cylindrical for waveguides and line sources (§4.5.1, where Bessel functions J_m(k_ρρ) replace sines); spherical for point sources and multipole fields (§4.4.1, where spherical harmonics replace Fourier series). Problems without symmetry — arbitrary antennas, rough surfaces — have no separating coordinates and require either numerical solution (§4.8) or asymptotic methods (§4.7); this is the precise sense in which "solvable" electromagnetic problems are those with a symmetry group [D12-B24, B35; Level A].

**Tensor viewpoint.** Although written in three-vectors, the theory is really tensorial: **E**, **D**, **P**, **J** are polar vectors (they flip sign under parity); **B**, **H**, **M** are axial vectors (they do not). This distinction is the origin of the parity selection rules of §4.4.2 and of the fact that an electric dipole **p** and a magnetic dipole **m** produce orthogonally polarized radiation. The electromagnetic field itself is the rank-2 antisymmetric tensor F_{μν} of §4.1.2; three-vector notation is the (0,i) and (i,j) components of that tensor in a chosen frame [D12-B26; Level A].

### 4.1.2 Four-vector notation

Special-relativistic electrodynamics is most transparent in four-vector notation, which Part 2 (§2.4.1) introduced at the level of the field tensor. Here we fix the conventions used throughout Parts 4–10 [D12-B26; Level A]:

**Coordinates and metric.** Spacetime point x^μ = (ct, x, y, z) with metric signature (+,−,−,−); raising/lowering indices with g_{μν} = diag(1,−1,−1,−1); Einstein summation over repeated indices. The wave four-vector is k^μ = (ω/c, **k**) with k^μk_μ = ω²/c² − |**k**|² = 0 for a plane wave in vacuum; the four-velocity is u^μ = γ(c, **v**) with u^μu_μ = c²; the four-potential is A^μ = (V/c, **A**) in SI-normalized form; and the field tensor F^{μν} has components F^{0i} = E_i/c (Gaussian-normalized variants differ by factors of c — the convention is stated wherever used) and F^{ij} = ε_{ijk}B_k [D12-B26; Level A].

**Wave operator and Green function.** The d'Alembertian □ = ∂_μ∂^μ = (1/c²)∂²/∂t² − ∇² is Lorentz-invariant; Maxwell's equations in Lorenz gauge become □A^μ = −μ₀J^μ. The retarded Green function satisfying □G_R = −δ⁴(x−x′) is

G_R(x−x′) = δ(t − t′ − |**x**−**x**′|/c) / (4π |**x**−**x**′|) ,

and A^μ(x) = μ₀ ∫ G_R(x−x′) J^μ(x′) d⁴x′ — the covariant form of the retarded potentials of §3.2.1. The Lorentz invariance of the delta-function constraint δ(x⁰ − x′⁰ − |**x**−**x**′|/c)/|**x**−**x**′| is what guarantees that the retarded solution is the same physical statement in every inertial frame; the corresponding statement for the advanced function δ(t − t′ + |**x**−**x**′|/c) is anti-causal and excluded by boundary conditions [D12-B26; Level A].

**Invariants.** Two Lorentz invariants classify electromagnetic fields: **E**·**B** (zero for purely electric or magnetic fields in any frame; nonzero signals crossed fields) and E² − c²B² (positive → electric-dominated, negative → magnetic-dominated). These invariants are the covariant criterion for whether a frame exists in which the field is purely electric or purely magnetic — used in radiation-reaction and strong-field contexts (Parts 10, 12) [D12-B26; Level A].

## 4.2 Green functions and distributions

### 4.2.1 Scalar and vector Green functions

The Green function is the field produced by a point source, and every radiation formula in this treatise is an integral of a Green function against a source. The three cases needed are [D12-B19, B20, B21, B24; Level A]:

**Static (Poisson) Green function.** For ∇²φ = −ρ/ε₀ in unbounded space, G(**r**,**r**′) = 1/(4π|**r**−**r**′|), giving φ(**r**) = (1/4πε₀)∫ρ(**r**′)/|**r**−**r**′| d³r′ — Coulomb's law as an integral. The same G solves the magnetostatic ∇²**A** = −μ₀**J** in Coulomb gauge.

**Helmholtz Green function.** For time-harmonic problems (∇² + k²)G = −δ, outgoing-wave boundary conditions select G_k(**R**) = e^{ikR}/(4πR) with **R** = **r**−**r**′ — the spatial part of the retarded solution; the e^{ikR}/R structure is the origin of the radiation-zone 1/R falloff and the e^{−iωt} convention.

**Wave-equation Green function.** The full retarded Green function of §4.1.2, G_R(**r**,t;**r**′,t′) = δ(t−t′−R/c)/(4πR), incorporates causality explicitly. Its Fourier transform in time gives the frequency-domain Green function G_ω(**R**) = e^{ikR}/(4πR), connecting the time-domain retarded picture to the phasor formalism of §4.3.2.

**Boundary-value Green functions.** In bounded domains — waveguides, cavities, half-spaces — the free-space G must be supplemented by image or eigenfunction terms enforcing boundary conditions. In a perfectly conducting waveguide the Green function is expanded in the TE/TM eigenfunctions of §4.5, producing a *modal Green function* whose poles at the modal wavenumbers encode cutoff and resonance. In a cavity, the eigenfunction expansion is discrete, and the Green function's poles are the cavity resonances with residues giving the mode quality factors. These constructions are the mathematical basis of cavity perturbation theory and of the equivalence principle for aperture problems [D12-B24, B31, B32; Level A].

### 4.2.2 Distributions for point sources

Point sources are distributions, not functions: ρ = qδ(**r**−**r**′(t)), and the current of a moving point charge is **J** = q**v**δ(**r**−**r**′(t)). Three distributional facts are essential [D12-B19, B21; Level A]:

**The delta function and its derivatives.** δ(**r**) is defined by ∫f(**r**)δ(**r**)d³r = f(0); its derivatives ∂_iδ appear whenever a point dipole or higher multipole is represented — a point electric dipole **p** is ρ = −**p**·∇δ(**r**), **J** = ∂**p**/∂t δ(**r**). The multipole hierarchy of §4.4 is, at root, a systematic expansion of source distributions in derivatives of δ.

**Retarded-time implicit equation.** For a moving point source the field at ( **r**, t ) samples the source at t_r defined by t_r = t − |**r**−**r**′(t_r)|/c. Differentiating gives dt_r/dt = 1/(1 − **n**·**v**/c) — the retardation factor already encountered in the Liénard–Wiechert potentials of §2.3.3. This factor is the Jacobian of the retarded-time transformation and is the mathematical origin of relativistic beaming: directions where **n**·**v** > 0 compress the emission interval and enhance the field by (1−**n**·**β**)⁻³.

**Self-force and regularization.** A point charge's field diverges at the charge's own location, so the Lorentz force **q**(**E**+**v**×**B**) acting on the charge itself is infinite — the classical self-force problem. Abraham (1903) and Dirac (1938) regularized it by subtracting the Coulomb self-field of a small sphere of radius r₀, obtaining a finite radiation-reaction force proportional to the time derivative of acceleration; the result still contains a divergent electromagnetic mass absorbed into the observed mass. The Landau–Lifshitz form of the radiation-reaction equation avoids the runaway solutions of the Abraham–Lorentz equation by expressing the reaction force in terms of the external force. This material is treated fully in Part 10 (§10.x); here we note only that the mathematical machinery — distributions, principal-value regularization, and the classical electron radius r_e = 2.818×10⁻¹⁵ m [D12-B41] — is already present at the Green-function level [D12-B23, B37; Level A for the classical problem, Level D for any claim of a complete resolution].

**Figure 4.1 (schematic).** Support of the retarded Green function in spacetime. Axes: horizontal spatial separation R = |**x**−**x**′|, vertical time separation (t−t′). The retarded Green function is nonzero only on the past light cone t−t′ = R/c (a 45° line in the (R, ct) plane); field at event ( **r**, t ) receives contributions only from source events on its past light cone. An inset shows the equal-time snapshot: a spherical shell of radius ct centered on the source position at retarded time. Labels: "past light cone", "spacelike region: G = 0", "retarded Green function δ(t−t′−R/c)/(4πR)". (Textual description; figure to be rendered in Part 13 archive. Methodology: schematic reconstruction of the standard light-cone Green-function picture [D12-B26].)

## 4.3 Fourier and spectral methods

### 4.3.1 Fourier transforms

Radiation is intrinsically spectral: an accelerated charge's motion is decomposed into frequency components, and each frequency radiates independently in the linear theory. The Fourier transform pair

f̃(ω) = ∫_{−∞}^{∞} f(t) e^{iωt} dt ,   f(t) = (1/2π) ∫_{−∞}^{∞} f̃(ω) e^{−iωt} dω

(with the e^{−iωt} time convention used throughout) converts a time-dependent source into its spectrum; Parseval's theorem ∫|f(t)|²dt = (1/2π)∫|f̃(ω)|²dω converts the time-integrated energy into a frequency-integrated spectral energy — the statement that the total radiated energy is the integral of the spectral power [D12-B19, B20, B21; Level A].

For a *periodic* source with period T, the spectrum is discrete: the motion **r**′(t) = Σ_n **r**_n e^{−inΩt} (Ω = 2π/T) generates radiation only at harmonics nΩ — the classical origin of spectral lines and of the harmonic structure of synchrotron and undulator radiation (§2.4.2). For a *transient* source — a single bunch passage, a collision — the spectrum is continuous, peaked near the inverse pulse duration. For a *stochastic* source — incoherent emission from many independent particles — the spectrum is the single-particle spectrum weighted by the bunch form factor of §3.6.1.

**Angular spectrum.** Any field in a source-free region can be expanded as a superposition of plane waves **E**(**r**) = ∫ **E**̃(**k**) e^{i**k**·**r**} d³k with |**k**| = k in vacuum — the angular-spectrum representation. In the far zone the stationary-phase evaluation of this integral shows that the far field is the Fourier transform of the aperture or source-plane field evaluated on the Ewald sphere |**k**_⊥|² + k_z² = k² — the mathematical statement that antenna patterns are Fourier transforms of aperture fields (§3.4.1, Part 7) [D12-B24, B27; Level A].

**Coherence functions.** For stochastic or partially coherent sources the Fourier transform of the *two-time* correlation function matters: the Wiener–Khinchin theorem identifies the spectral density of a stationary random process with the Fourier transform of its autocorrelation, S(ω) = ∫⟨f(t)f*(t+τ)⟩e^{iωτ}dτ. The first-order coherence function γ⁽¹⁾(τ) introduced in §3.3.2 is precisely this normalized correlation; its decay time is the coherence time, and its Fourier transform is the linewidth. Classical coherence theory — developed by Wiener, Hopkins, and others — thus reduces to Fourier analysis of correlations, and its quantum counterpart (photon statistics) begins where the field can no longer be treated as a classical random variable [D12-B20, B22; Level A for classical coherence, Level D for the quantum boundary].

### 4.3.2 Harmonic time dependence

Most engineering and much of physics analysis uses the *phasor* convention: write every field as the real part of a complex amplitude times e^{−iωt}, **E**(**r**,t) = Re{**E**_ω(**r**)e^{−iωt}}. The time-harmonic Maxwell equations become ∇×**E**_ω = iω**B**_ω and ∇×**H**_ω = **J**_ω − iω**D**_ω, converting the wave equation into the Helmholtz equation (∇² + k²)**E**_ω = source — the form solved by the Green function of §4.2.1 [D12-B27, B30, B31; Level A].

Three consequences organize the rest of the formalism. First, *complex amplitudes* encode phase: |**E**_ω| is the amplitude, arg(**E**_ω) the phase relative to the source; power quantities use time-averaged products ⟨**E**×**H***⟩ = (1/2)Re{**E**_ω×**H**_ω*}. Second, *causality in frequency*: the frequency-domain susceptibility ε(ω) of any passive medium is analytic in the upper half-plane, and its real and imaginary parts are related by the Kramers–Kronig dispersion relations — the mathematical expression of "response cannot precede cause" [D12-B25; Level A]. Third, *the retarded boundary condition in frequency*: outgoing-wave solutions ~ e^{ikR}/R correspond, for real ω, to poles of G_ω approached from the correct side; the prescription k → k + i0⁺ implements retardation in the frequency domain [D12-B19, B21; Level A].

## 4.4 Multipole mathematics

### 4.4.1 Spherical harmonics and vector harmonics

The scalar Laplacian separates in spherical coordinates into a radial part and the angular operator whose eigenfunctions are the spherical harmonics Y_{lm}(θ,φ), l = 0,1,2,…, m = −l,…,l, satisfying ∇²_Ω Y_{lm} = −l(l+1)Y_{lm} [D12-B19, B20, B24; Level A]. Solutions of the Helmholtz equation regular at the origin are j_l(kr)Y_{lm}(θ,φ) — spherical Bessel functions times harmonics — and the outgoing solutions are h_l^{(1)}(kr)Y_{lm}, whose asymptotic form ~ e^{ikr}/(kr) displays the radiation-zone structure directly.

Electromagnetic multipole fields require *vector* spherical harmonics, because **E** and **B** are vector fields. The standard construction (used in Mie theory, §4.6, and in multipole radiation, §5.4) defines TE (magnetic) and TM (electric) multipoles from the scalar harmonics: the TE multipole has **E** ∝ ∇×(**r**ψ) with ψ = h_l^{(1)}(kr)Y_{lm}, and the TM multipole has **H** ∝ ∇×(**r**ψ) — the two transverse polarizations of each (l,m) mode [D12-B24, B35; Level A]. The far-zone fields of a general localized source decompose uniquely into these multipoles, with coefficients given by integrals of the source currents against the harmonics — the multipole expansion is the systematic version of the near/far-zone analysis of §3.2.2. Addition theorems for spherical harmonics allow the field of an arbitrary source distribution to be re-expanded about any interior point — the mathematical basis of translating multipole moments and of the T-matrix formulation of scattering.

**Orthogonality and completeness.** The spherical harmonics satisfy ∫Y*_{lm}Y_{l′m′}dΩ = δ_{ll′}δ_{mm′} and form a complete basis on the sphere — any angular function expands uniquely, which is why multipole expansions of localized sources are exact (not approximate) when summed to infinity. The vector harmonics inherit orthogonality on the sphere but also carry a radial/longitudinal component structure that must be handled separately; the resulting eigenfunction basis is complete for source-free regions outside the source, which is the mathematical reason the multipole expansion converges [D12-B19, B24; Level A].

**Radiation-zone hierarchy.** The exact multipole fields contain all powers of 1/(kr): the leading term is transverse and ∝ 1/r (radiation), the next ∝ 1/r² (induction), and higher terms ∝ 1/r³ (electrostatic-like). The multipole order l controls which power dominates at a given kr: low-l (dipole) fields reach the radiation zone at smaller r than high-l (octupole) fields. This is the quantitative version of the near/far-zone picture of §3.2.2 and explains why electrically small sources are dipole-dominated while extended sources (antennas, nuclei) require high-l content [D12-B19, B20, B21; Level A].

### 4.4.2 Cartesian multipoles

For sources small compared with the wavelength, the spherical-harmonic expansion is reorganized into *Cartesian* multipoles defined by moments of the source distribution [D12-B19, B20, B21; Level A]:

- **Electric dipole moment**: **p** = ∫**r**′ρ(**r**′)d³r′ (units C·m). Radiated power P = μ₀ω⁴|**p**|²/(12πc) for harmonic p — the dipole formula from which antenna theory starts.
- **Magnetic dipole moment**: **m** = (1/2)∫**r**′×**J**(**r**′)d³r′ (units A·m²). Radiates with the same angular pattern as an electric dipole but orthogonal polarization — a small loop antenna.
- **Electric quadrupole tensor**: Q_{ij} = ∫(3x_i′x_j′ − r′²δ_{ij})ρ d³r′ — symmetric and traceless by construction, so it has five independent components (l=2, m=−2..2).
- **Magnetic quadrupole** and higher moments follow the same pattern.

Parity organizes the hierarchy: electric multipoles of order l have parity (−1)^l, magnetic multipoles (−1)^{l+1}; selection rules in atomic and nuclear radiation follow directly. Tracelessness of Q_{ij} is not a convenience but a consequence of charge conservation — the trace would correspond to a spherically symmetric charge pulsation, which cannot radiate. The multipole expansion converges rapidly when ka ≪ 1; for ka ~ 1 and beyond, the full partial-wave (Mie) expansion of §4.6 is required — the formal statement of when "small source" approximations fail.

## 4.5 Guided-wave mathematics

### 4.5.1 Separation of variables

Guided-wave theory is the application of separation of variables to Maxwell's equations in domains with translational symmetry — waveguides (§3.4.1) and transmission lines. For a hollow waveguide uniform along z, fields are written as mode functions times e^{i(k_z z − ωt)} or e^{γz} depending on regime; Maxwell's equations separate into transverse and longitudinal parts, reducing the problem to a two-dimensional eigenvalue problem on the guide cross-section [D12-B31, B32, B35; Level A]:

∇_t² e_z + k_c² e_z = 0 (TM modes, E_z ≠ 0),   ∇_t² h_z + k_c² h_z = 0 (TE modes, H_z ≠ 0),

with k_c² = ω²/c² − k_z² and boundary conditions e_z = 0 or ∂h_z/∂n = 0 on the perfectly conducting wall. The eigenvalues k_c are the *cutoff wavenumbers*; only modes with ω > ck_c propagate, with longitudinal wavenumber k_z = √(ω²/c² − k_c²), phase velocity v_ph = ω/k_z > c, and group velocity v_g = c²/v_ph < c — the waveguide's built-in resolution of the v_ph > c paradox of §3.7.2. Below cutoff k_z = −iα is imaginary and the mode evanesces with attenuation α = √(k_c² − ω²/c²).

For a rectangular guide of width a (x-direction) and height b (y-direction), the TE_mn modes have k_c² = (mπ/a)² + (nπ/b)²; the dominant TE_10 mode has k_c = π/a and cutoff frequency f_c = c/(2a). The dispersion relation ω² = c²(k_z² + k_c²) is a hyperbola in the (ω, k_z) plane — the signature of a waveguide mode — versus the straight line ω = ck of free space [D12-B30, B31; Level A].

**Worked example (unit check and numerical evaluation).** Take the standard X-band waveguide WR-90: broad dimension a = 22.86 mm = 2.286×10⁻² m, narrow dimension b = 10.16 mm [D12-B43 for SI conventions; dimensions are the universally standardized EIA/IEC values, Level A]. The TE_10 cutoff is f_c = c/(2a) = (2.99792458×10⁸ m/s)/(2 × 2.286×10⁻² m) = 6.557×10⁹ Hz ≈ 6.56 GHz — inside the IEEE X-band (8.2–12.4 GHz), as expected for a guide designed for that band. (Unit check: c/a has units (m/s)/m = s⁻¹ = Hz. ✓) At the band center f = 10 GHz, the free-space wavenumber is k₀ = 2πf/c = 2π(10¹⁰)/(2.9979×10⁸) ≈ 209.6 rad/m; the TE_10 cutoff wavenumber is k_c = π/a = π/(2.286×10⁻²) ≈ 137.4 rad/m; the longitudinal wavenumber is k_z = √(k₀² − k_c²) = √(43932 − 18879) = √25053 ≈ 158.3 rad/m. Phase velocity v_ph = ω/k_z = (2π·10¹⁰)/158.3 ≈ 3.97×10⁸ m/s > c; group velocity v_g = c²/v_ph = ω/k₀ · c... more precisely v_g = c²k_z/(ω)·... = c²/v_ph ≈ 2.27×10⁸ m/s < c. (Unit check: v_ph·v_g = c² exactly for this dispersion — verify: (3.97×10⁸)(2.27×10⁸) = 9.01×10¹⁶ ≈ c² = 8.99×10¹⁶. ✓) The guide supports TE_10, TE_20 (f_c = c/a ≈ 13.1 GHz — above band, so single-mode operation across X-band), and higher modes are cut off; this is why WR-90 is the workhorse of 10 GHz radar and test equipment. (Level A for formulas and standard dimensions; Level B for the numerical evaluation.)

### 4.5.2 Modal expansions

Because the transverse eigenfunctions {e_{mn}(x,y)} of a waveguide are orthogonal — ∫_S e_m e_n* dS = δ_mn N_m — any field inside the guide expands as a sum of modes with coefficients determined by the excitation. This *modal expansion* is the field-theoretic analogue of a Fourier series: the cross-section plays the role of the period, the modes of the harmonics [D12-B32, D34; Level A].

Three constructions follow. **Coupling between modes** at discontinuities (steps, bends, apertures) is computed by mode-matching: the tangential fields are expanded on each side and the continuity conditions projected onto the eigenfunction basis, yielding a matrix equation for the modal coefficients — the basis of modern waveguide-filter and junction design. **Impedance matrices** relate modal voltage and current amplitudes; for TE/TM modes the wave impedance is Z_TE = ωμ₀/k_z and Z_TM = k_z/(ωε₀), and mode orthogonality guarantees that modes of different symmetry do not couple at symmetric junctions — a selection rule with practical consequences (degenerate modes in circular guides do couple). **Aperture equivalence**: an aperture in a conducting wall is replaced by equivalent magnetic (or electric) surface currents **M**_s = −2**n**×**H**_ap, radiating as in free space; expanding the aperture field in the eigenfunctions of the exterior region (plane waves, spherical waves, or guide modes) converts the diffraction problem into a mode-coupling calculation — the mathematical implementation of the equivalence principle stated in §3.4.1 [D12-B24, B31, B32; Level A].

The cavity is the closed-guide limit: both ends terminated, the allowed k_z quantized, the spectrum discrete, and each mode a resonator with Q = ωU/P_dissipated. The modal density of a large cavity grows as ω² (Weyl's law), explaining the dense spectra of microwave cavities at high frequency and the transition from cavity to statistical (ray-chaotic) behavior as mode overlap increases — a connection to quantum chaos flagged for Part 12 [D12-B31; Level A for modal theory, Level B for the chaos connection].

**Numerical implementation.** The modal formalism is also the interface between analytic and numerical electromagnetics: commercial CEM codes (HFSS, CST, FEKO) expand fields in basis functions — rooftop rooftop functions on surfaces, edge elements in volumes — and solve the resulting matrix system; the mathematical structure is identical to mode-matching, only the basis differs. Verification of CEM results against analytic modal solutions of canonical guides is the standard verification-and-validation practice of §4.8 — a D42 (computational physics) boundary — and underlies the engineering discipline of Part 9 [D12-B38; Level B for software specifics].

---

*Installment 3 ends at §4.5.2. Installment 4 continues Part 4 (§§4.6–4.12: scattering mathematics, asymptotics and special functions, numerical-methods pointers) and begins Part 5 (§§5.1–5.8: field equations, retarded potentials, radiation formulas, multipole radiation laws, guided-wave equations, scattering equations).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          3 complete; Part 4 through §4.5.2
CURRENT CHAPTER:       Ch. 3–4 (Parts 3–4)
COMPLETED SECTIONS:    Part 3 §§3.5–3.7 (completing Part 3): cross sections,
                       optical theorem, extinction paradox, RCS, Born
                       approximation, Rayleigh pattern; source-mechanism
                       taxonomy (Larmor/Liénard, synchrotron, bremsstrahlung,
                       Čerenkov, transition radiation, coherent bunch/FEL,
                       boundary mechanisms); terminology distinction table
                       (10 pairs); misconception catalog (10 items);
                       Part 4 §§4.1–4.5: del operators in 3 coordinate
                       systems, integral theorems, four-vector notation,
                       invariants, Green functions (Poisson/Helmholtz/wave/
                       boundary-value), distributions and self-force
                       regularization, Fourier/angular spectrum, phasor
                       formalism and Kramers–Kronig, spherical/vector
                       harmonics and TE/TM multipoles, Cartesian
                       multipoles, waveguide separation of variables,
                       modal expansions and cavity limit
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.6–4.12 (Mie/Born/physical-optics math,
                       asymptotics, special functions, CEM pointers);
                       Parts 5–15 per TOC
APPROXIMATE WORD COUNT: 7,276 this installment (wc -w; cumulative 22,238 of
                       75,000, ~30%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D12-B01]–[D12-B54];
                       primary anchors used: Larmor 1897 [B04],
                       Liénard 1898 [B08], Wiechert 1900 [B09],
                       Schwinger 1949 [B16], Čerenkov 1937 [B13],
                       Frank–Tamm 1937 [B14], Ginzburg–Frank [B15],
                       Koch–Motz 1959 [B17]; textbooks Jackson [B19],
                       Griffiths [B20], Zangwill [B21], Schwartz [B22],
                       Panofsky–Phillips [B23], Stratton [B24],
                       Landau–Lifshitz [B25, B26], Harrington [B27],
                       Balanis [B28], Stutzman–Thiele [B29], Pozar [B30],
                       Collin [B31, B32], Silver [B33],
                       Schelkunoff–Friis [B34], Kong [B35],
                       Rybicki–Lightman [B36], Rohrlich [B37],
                       Taflove [B38], Hofmann [B39], Jelley [B40],
                       CODATA 2022 [B41], NIST SI 9th ed. [B43];
                       FEL review [B45], facilities [B46, B47]
EQUATIONS DOCUMENTED:  differential cross section dσ/dΩ = |f|²;
                       optical theorem σ_ext = (4π/k)Im f(0);
                       extinction paradox σ_ext ≈ 2σ_geom; Born
                       approximation; Rayleigh pattern (1+cos²θ)/2;
                       Larmor power worked example; d'Alembertian,
                       retarded Green function G_R and G_ω, Lorentz
                       invariants E·B and E²−c²B²; Poisson/Helmholtz
                       Green functions; Fourier/Parseval/angular spectrum;
                       phasor convention e^{−iωt}; spherical harmonics
                       Y_lm, TE/TM vector harmonics, Cartesian multipole
                       moments p, m, Q_ij; waveguide eigenvalue problem,
                       k_z dispersion, TE_10 cutoff f_c = c/2a,
                       WR-90 numerical evaluation (f_c ≈ 6.56 GHz,
                       k_z ≈ 158 rad/m at 10 GHz, v_ph ≈ 3.97×10⁸ m/s,
                       v_g ≈ 2.27×10⁸ m/s)
WORKED EXAMPLES:       Larmor power for gravitational acceleration
                       (P ≈ 5.4×10⁻⁵⁵ W, unit check); Larmor power for
                       atomic-scale acceleration (P ≈ 5.4×10⁻³⁰ W);
                       WR-90 waveguide TE_10 cutoff and propagation
                       constants at 10 GHz (unit checks, v_ph·v_g = c²
                       verified)
IMPORTANT CONCEPTS ESTABLISHED: scattering vs radiation as dual
                       problems; extinction = scattering + absorption;
                       optical theorem and unitarity; RCS as special case
                       of |f|²; Born approximation validity condition;
                       coherent vs incoherent emission; bunch form factor;
                       classical FEL boundary; E/D/P and B/H/M
                       distinctions; retarded vs advanced potentials;
                       radiation vs induction fields; group vs phase
                       velocity; gain/directivity/efficiency; cross
                       section vs amplitude; Green functions of three
                       types; boundary-value/modal Green functions;
                       distributional point sources; self-force
                       regularization; Fourier/angular spectrum;
                       Kramers–Kronig causality; spherical vs vector
                       harmonics; TE/TM multipole parity; waveguide
                       eigenvalue problem and modal orthogonality;
                       equivalence principle; cavity mode density (Weyl)
CROSS-REFERENCES CREATED: D11 (matter response), D13 (transmission-line
                       boundary), D14 (diffraction/aperture boundary),
                       D15 (quantum coherence boundary), D16 (covariance
                       foundations), D21 (QED boundary), D36 (plasma
                       wakefield boundary), D42 (CEM verification)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in media
                       (Level C–D, carried from Inst-02); classical
                       radiation-reaction consistency; classical-to-
                       quantum coherence boundary for FELs; Schwinger-
                       limit handoff
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-04.md — complete Part 4
                       (§§4.6–4.12: Mie/partial-wave coefficients,
                       Born and physical-optics methods, saddle-point/
                       stationary-phase asymptotics, special functions
                       Hankel/Airy/Bessel, CEM method pointers) then
                       Part 5 §§5.1–5.8 (Maxwell equations in vacuum,
                       inhomogeneous wave equations, retarded potentials,
                       Liénard–Wiechert potentials, Larmor and Liénard
                       formulas, synchrotron formulas, multipole radiation
                       laws, transmission-line and waveguide equations,
                       Mie scattering and optical theorem per TOC).
```
