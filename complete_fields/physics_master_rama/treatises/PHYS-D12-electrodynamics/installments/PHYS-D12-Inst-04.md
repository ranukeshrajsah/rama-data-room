---
title: "PHYSICS DOMAIN 12 — ELECTRODYNAMICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D12-electrodynamics/installments/PHYS-D12-Inst-04.md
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
actual_word_count: "7,253 (this installment, wc -w; cumulative 29,491 in continuity record)"
completion_status: "IN PROGRESS — Installment 4"
academic_level: "Postgraduate/research monograph; prerequisites stated per section"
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
ACTUAL WORD COUNT:      7,253 (this installment, wc -w; cumulative 29,491 in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus; Maxwell's equations and matter response (D11); special-relativistic four-vector notation at statement level (D16); Green's functions and distributions (D03); Newtonian mechanics (D01)
PRIMARY SUBJECTS:       Mie scattering mathematics, Born and physical-optics methods, asymptotics and special functions, numerical-methods pointers, Maxwell equations and source laws, retarded and Liénard–Wiechert potentials, radiation formulas, multipole radiation laws, guided-wave equations, scattering equations, radiation-source mechanisms, antenna equations
RELATED DOMAINS:        PHYS-D11 (Electromagnetism), PHYS-D13, PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector/tensor calculus, Green functions, Fourier analysis, spherical harmonics, asymptotic methods, special functions (Parts 4–5)
EXPERIMENTAL REQUIREMENTS: None assumed for Parts 4–5; experimental methods documented in Part 8
PRIMARY SOURCES:        Maxwell equations and Larmor/Liénard radiation laws (B04, B06–B11, B16–B18); Mie scattering theory and stratton/Kong treatments (B21, B24, B35)
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (54 verified entries, keys [D12-B01]–[D12-B54])
KNOWN LIMITATIONS:      Installments 5–10 pending; Parts 5 (through §5.8)–15 incomplete; several advanced topics (Bethe–Heitler details, transition-radiation coefficients) flagged Level B/C pending full derivation in Parts 5–10
NEXT INSTALLMENT:       PHYS-D12-Inst-05.md (Part 5 §5.9 equation catalog and validity limits; Part 6 §§6.1–6.7 all frameworks: field frameworks, source models, radiation reaction, guided-wave frameworks, scattering frameworks, radiation-source frameworks, matter-coupled radiation)
```

**Installment:** 04 · **Parts covered:** Part 4 §§4.6–4.12 and Part 5 §§5.1–5.8 · **Evidence classification:** Levels A–E marked inline; source class noted as `(src: …)`.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

*(§§4.1–4.5 appeared in Installment 3: vector/tensor calculus, Green functions, Fourier methods, multipole mathematics, guided-wave mathematics. This installment completes Part 4. The approved TOC defines only §§4.6, 4.7, and 4.8 for the remainder of Part 4 — no §§4.9–4.12 subsections exist in `plan/TOC_AND_ALLOCATION.md`. This mirrors the situation documented in Installment 3 for Part 3, where earlier draft labels "§§3.5–3.12" referred to the remaining Part-3 material (§§3.5–3.7); Part 4 therefore ends with §4.8, and Part 5 follows.)*

## 4.6 Scattering mathematics

### 4.6.1 Partial-wave/Mie coefficients

The exact solution of electromagnetic scattering by a homogeneous sphere — Mie theory (1908), the canonical solution against which all approximate scattering methods are calibrated — is a partial-wave expansion in the vector spherical harmonics of §4.4.1. The sphere's radius a, wavenumber k = 2π/λ in the surrounding medium, refractive index m (relative to the medium), and size parameter x = ka = 2πa/λ organize everything [D12-B21, B24, B35; Level A].

The radial functions are the Riccati–Bessel functions ψ_l(x) = x j_l(x) and ξ_l(x) = x h_l^{(1)}(x), and the logarithmic derivative ψ′_l(x) = dψ_l/dx. The Mie coefficients for electric (TM, a_l) and magnetic (TE, b_l) partial waves are

a_l = [m ψ_l(mx) ψ′_l(x) − ψ_l(x) ψ′_l(mx)] / [m ψ_l(mx) ξ′_l(x) − ξ_l(x) ψ′_l(mx)] ,
b_l = [ψ_l(mx) ψ′_l(x) − m ψ_l(x) ψ′_l(mx)] / [ψ_l(mx) ξ′_l(x) − m ξ_l(x) ψ′_l(mx)] ,

with the understanding that complex m (absorbing particles) makes the coefficients complex with Im parts controlling absorption [D12-B24, B35; Level A]. Each coefficient is a partial-wave scattering amplitude in disguise: a_l = (S_l − 1)/(2i)·(phase convention dependent), where S_l = e^{2iδ_l} is the partial-wave S-matrix element of §3.5.1, and unitarity for a lossless sphere demands |S_l| = 1, i.e., each Mie coefficient has unit-modulus-modified real and imaginary parts satisfying |a_l + i/2| = 1/2-type relations. Resonances occur when the denominator of a_l or b_l nearly vanishes — the denominator zeros are the *Mie resonances* (also called morphology-dependent resonances or whispering-gallery modes of the sphere), which produce sharp structure in the scattering cross section as x varies [D12-B21, B35; Level A].

The cross sections follow by integrating the scattered intensity and applying the optical theorem:

C_sca = (2π/k²) Σ_{l=1}^∞ (2l+1)(|a_l|² + |b_l|²) ,
C_ext = (2π/k²) Σ_{l=1}^∞ (2l+1) Re(a_l + b_l) ,
C_abs = C_ext − C_sca .

The l-sum converges rapidly for small x and requires l_max ≈ x + 4x^{1/3} + 2 terms for large x (the Wiscombe truncation rule, a standard engineering estimate) [D12-B35; Level B for the precise truncation constant, Level A for convergence].

**Regime structure.** Three limits organize the phenomenology (§3.5.1's three regimes made quantitative):

- *Rayleigh regime* x ≪ 1: only a_1 survives, a_1 ≈ −i(2/3)[(m²−1)/(m²+2)]x³, giving the famous σ_sca = (8π/3)k⁴a⁶|(m²−1)/(m²+2)|² — the λ⁻⁴ law responsible for the blue sky (§7.4.1 develops this). Magnetic-dipole b_1 is smaller by O(x²) and is negligible for nonmagnetic particles.
- *Mie regime* x ~ 1–10: many partial waves interfere; resonances produce ripples in σ_ext(x); the extinction efficiency Q_ext = C_ext/(πa²) oscillates about 2 — the extinction paradox made quantitative.
- *Geometric-optics regime* x ≫ 1: the partial-wave sum is evaluated by stationary phase (§4.7.1), yielding σ_ext → 2πa² (extinction paradox), σ_sca → πa² (geometric shadow), and a forward diffraction lobe of angular width ~1/x carrying the extinction-paradox interference.

**Worked example (unit check).** Rayleigh scattering cross section of a water droplet surrogate: take a dielectric sphere of radius a = 0.5 µm = 5×10⁻⁷ m and refractive index m = 1.33 (water at visible wavelengths, approximate) at λ = 550 nm in air. Then k = 2π/λ = 1.142×10⁷ m⁻¹ and x = ka = 5.71 — this is actually Mie regime, not Rayleigh; to demonstrate the Rayleigh formula cleanly use instead a = 50 nm: x = 1.142×10⁷ × 5×10⁻⁸ = 0.571 ≪ 1, so Rayleigh applies. With (m²−1)/(m²+2) = (1.769−1)/(1.769+2) = 0.769/3.769 = 0.204, |factor|² = 0.0416:

σ_sca = (8π/3)(1.142×10⁷)⁴(5×10⁻⁸)⁶(0.0416) = (8π/3)(1.701×10²⁸)(1.5625×10⁻⁴⁴)(0.0416)
= (8.378)(1.701×10²⁸)(1.5625×10⁻⁴⁴)(0.0416) ≈ 9.3×10⁻¹⁹ m².

(Unit check: k⁴a⁶ has units m⁻⁴·m⁶ = m² = area ✓.) Compare with geometric cross section πa² = π(5×10⁻⁸)² = 7.9×10⁻¹⁵ m²: the Rayleigh cross section is ~10⁻⁴ of the geometric area — small particles scatter weakly per particle, but σ ∝ a⁶/λ⁴ explains why molecular scattering (a ~ 10⁻¹⁰ m) still produces visible skylight when multiplied by ~10²⁵ molecules per cubic meter of atmosphere. (Level A for formulas; Level B for the numerical evaluation and the approximate refractive index.)

### 4.6.2 Born and physical-optics methods

At the two ends of the size-parameter spectrum, exact solutions give way to approximations whose domain of validity is set by dimensionless parameters [D12-B21, B24, B35; Level A].

**Born approximation** (§3.5.1). The first Born approximation replaces the exact internal field by the incident field inside the scatterer; in the Lippmann–Schwinger form the scattering amplitude becomes the Fourier transform of the susceptibility contrast. Its validity condition is |m²−1|x ≪ 1 — weak contrast and/or small size — and it fails qualitatively near resonances where the internal field is enhanced. The second Born approximation and the distorted-wave Born series extend it perturbatively; the Rytov approximation (eikonal regime) is better for large smooth objects where phase, not amplitude, is the perturbation. These form a hierarchy: Born (weak scattering), Rytov (smooth large objects), Mie (spheres of any size), physical optics (very large smooth objects).

**Physical optics (PO).** In the high-frequency limit x ≫ 1, the scatterer's surface is divided into a lit region (where the incident field penetrates and reflects specularly) and a shadow region; the lit region carries induced surface currents **J**_s = 2**n**̂×**H**_inc (the factor 2 from the tangential-field doubling at a conducting surface), which radiate in free space. The result for a large perfectly conducting sphere at high frequency is σ_sca ≈ πa² — the geometric cross section — with the extinction cross section 2πa² recovered only after adding the forward-diffraction contribution computed by physical theory of diffraction (PTD) or the optical theorem. Physical optics thus reproduces the geometric limit but misses creeping waves, edge diffraction, and resonances; those are supplied by the geometrical theory of diffraction (GTD/UTD) of Keller and successors, which treats edges and curved surfaces as secondary sources. The PO/PTD/GTD hierarchy is the classical machinery of radar cross-section prediction for electrically large targets [D12-B33, B35, B38; Level A for the methods, Level B for specific RCS claims].

## 4.7 Asymptotics and special functions

### 4.7.1 Saddle-point and stationary-phase methods

Much of electrodynamics reduces to oscillatory integrals of the form I(λ) = ∫ g(x) e^{iλf(x)} dx with λ ≫ 1; radiation integrals, Mie partial-wave sums, and synchrotron spectra are all of this type [D12-B19, B24, B35; Level A].

**Stationary phase.** Where f′(x₀) = 0, contributions add in phase and dominate:

I ≈ g(x₀) e^{iλf(x₀)} e^{iπσ/4} √(2π/(λ|f″(x₀)|)) ,   σ = sign f″(x₀).

Applied to the far-field radiation integral, the stationary-phase evaluation shows that the far-zone field pattern is the Fourier transform of the source distribution on the Ewald sphere — the precise statement underlying the aperture–pattern relation of §4.3.1 and the Fraunhofer diffraction limit [D12-B24, D14-boundary; Level A]. Applied to the Mie coefficients for x ≫ 1, the Bessel functions are replaced by their Debye asymptotic forms and the partial-wave sum is converted to contour integrals evaluated by steepest descent, producing the geometric-optics rays (reflected, refracted, and diffracted) plus creeping-wave corrections — this is the rigorous bridge between wave and ray optics [D12-B24, B35; Level A].

**Saddle-point method.** For integrals without a real stationary point, the contour is deformed through complex saddle points of the exponent; the steepest-descent path gives exponentially accurate asymptotics. In electrodynamics this is used for evanescent-wave tunneling ( frustrated total internal reflection), for the transition from propagating to evanescent guided modes at cutoff, and for quasimode/whispering-gallery resonances of high-l partial waves [D12-B24; Level A].

**Synchrotron spectrum asymptotics.** The spectral power of a relativistic charge in circular motion involves the integral representation of the Airy function; in the ultrarelativistic limit the spectrum per unit angular frequency is

dP/dω = (√3 e² γ /(4πε₀ c)) · (ω/ω_c) ∫_{ω/ω_c}^∞ Ai(ξ) dξ ,   ω_c = (3/2) γ³ c/ρ ,

where the critical frequency ω_c marks where the spectrum falls exponentially: below ω_c the power rises roughly as (ω/ω_c)^{1/3}, above it decays as e^{−ω/ω_c}. The total power integrated over all ω reproduces P = e²cγ⁴/(6πε₀ρ²) of §5.3.2 — an important consistency check on the whole formalism [D12-B39; Level A].

### 4.7.2 Special functions

The special functions of radiation theory are few but each earns its place [D12-B19, B24, B35; Level A]:

- **Hankel functions** H^{(1,2)}_ν(z) = J_ν(z) ± iY_ν(z) are the outgoing/incoming cylindrical waves; their large-argument asymptotics √(2/πz) e^{±i(z−νπ/2−π/4)} make the radiation condition manifest. In three dimensions the spherical analogues are h_l^{(1,2)}(kr) of §4.4.1.
- **Bessel functions** J_m(x) govern circularly symmetric problems: waveguide modes (§4.5), ring sources, and cylindrical antennas. Uniform asymptotics (Debye expansions) are needed when both order and argument are large — the regime of high-order waveguide modes.
- **Airy functions** Ai(x) and Bi(x) govern the turning-point problem — the coalescence of two saddle points — and appear in synchrotron radiation (above), in rainbow theory (the 42° rainbow is an Airy catastrophe), and in whispering-gallery-mode quantization.
- **Associated Legendre functions** P_l^m(cosθ) are the θ-dependent part of Y_{lm}; their addition theorems underpin multipole translations.
- **Confluent hypergeometric and Coulomb wavefunctions** enter the quantum-mechanical treatment of bremsstrahlung (Bethe–Heitler theory, §5.7.1) and of scattering from charged targets; at the classical level they appear in the regularized self-force problem.

The modern special-function environment (mpmath, SciPy special functions, Mathematica) makes these evaluations routine; the analytical content that remains is *choosing the right uniform asymptotic* so that approximations do not fail at turning points — a skill exercised throughout Parts 5–7 [D12-B42; Level B for software specifics].

## 4.8 Numerical methods pointers

When separation of variables fails — arbitrary geometry, inhomogeneous or anisotropic media, multi-scale structure — radiation problems are solved numerically. The four standard methods and their domains [D12-B27, B30, B32, B38; Level A for method existence and domains, Level B for implementation specifics]:

- **Method of moments (MoM)**: boundary-integral formulation; the surface equivalence principle (§3.4.1, §4.5.2) reduces a volume problem to currents on a surface, discretized in basis functions (Rooftop/RWG for surfaces, pulse/point matching for wires). Best for electrically moderate problems with homogeneous background.
- **Finite-difference time-domain (FDTD)**: direct time-stepping of Maxwell's equations on a Yee grid; naturally broadband and handles transient/pulse problems; constrained by the Courant condition Δt ≤ 1/(c√(1/Δx²+1/Δy²+1/Δz²)) and by grid dispersion. The canonical method for antenna pulsing, EMC, and biological exposure studies [D12-B38].
- **Finite-element method (FEM)**: volume discretization with edge (Nédélec) elements that preserve ∇·**B** = 0 exactly; best for complex inhomogeneous structures and eigenvalue problems (cavity modes, waveguide modes with dielectric loading).
- **High-frequency asymptotics hybrid (PO/PO/PTD/UTD, GO)**: ray-based methods seeded by physical-optics currents; the only feasible methods for electrically very large structures (aircraft, antennas on ships, terrain).

**Verification and validation.** The discipline connecting analytic and numerical work is V&V: numerical results are verified against canonical analytic solutions (Mie sphere, rectangular waveguide modes, dipole patterns) at matched parameters, and validated against measurement (Part 8). Mesh-convergence studies, energy-conservation checks, and reciprocity tests are the standard diagnostics; commercial CEM suites (HFSS, CST, FEKO) implement these workflows, and their predictions are trusted only to the extent their verification base covers the problem class [D12-B38; Level B]. This boundary — numerical electromagnetics as a computational-physics discipline — belongs to D42; D12 owns the analytic solutions against which numerics are verified.

**Figure 4.3 (schematic).** Decision map for scattering-method selection as a function of size parameter x = ka and contrast |m²−1|. Axes: vertical |m²−1|, horizontal x on log scale. Regions labeled: Born/Rytov (small x·contrast), Mie exact (moderate x, any contrast), physical optics + PTD/GTD (x ≫ 1, smooth), full-wave CEM (complex geometry any x). Boundary curves marked with their validity conditions; a marker shows the worked-example point (x = 0.57, |m²−1| ≈ 0.77) in the Rayleigh/Mie boundary zone. (Textual description; figure to be rendered in Part 13 archive. Methodology: schematic reconstruction of the standard method-selection diagram [D12-B21, B35, B38].)

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS

*(Part 5 assembles the governing equations of electrodynamics as a law catalog: field equations, potentials, radiation formulas, multipole laws, guided-wave and scattering equations, source-mechanism formulas, and antenna equations, each with units, assumptions, and validity. §5.9, the formal equation index and approximation-limit catalog, closes Part 5 in Installment 5.)*

## 5.1 Field equations and source laws

### 5.1.1 Maxwell equations in vacuum

The complete classical system, in SI units, for fields in vacuum produced by charge density ρ and current density **J** [D12-B19, B20, B21, B26; Level A]:

∇·**E** = ρ/ε₀ ,   ∇·**B** = 0 ,   ∇×**E** = −∂**B**/∂t ,   ∇×**B** = μ₀**J** + μ₀ε₀ ∂**E**/∂t ,

with c² = 1/(μ₀ε₀). Taking the divergence of the curl equations gives the continuity equation ∇·**J** + ∂ρ/∂t = 0 — charge conservation is not an extra assumption but a consistency condition of the field equations [D12-B19, B20; Level A]. Eliminate **B** (or **E**) to obtain the wave equations

∇²**E** − (1/c²)∂²**E**/∂t² = ρ/ε₀ source terms ,   ∇²**B** − (1/c²)∂²**B**/∂t² = μ₀∇×**J** ,

showing that disturbances propagate at exactly c = 1/√(μ₀ε₀) — Maxwell's great quantitative triumph, the numerical coincidence with the measured speed of light [D12-B01; Level A].

The energy law follows from **E**·(Ampère) − **H**·(Faraday): ∂u/∂t + ∇·**S** = −**J**·**E** with u = (ε₀E² + B²/μ₀)/2 and **S** = **E**×**H** — Poynting's theorem, the statement that field energy is conserved with sources as sinks. The momentum law gives the Maxwell stress tensor T_{ij} = ε₀(E_iE_j − ½δ_{ij}E²) + (B_iB_j − ½δ_{ij}B²)/μ₀ with ∂g/∂t + ∂_jT_{ij} = −(ρE + **J**×**B**)_i — field momentum density g = ε₀**E**×**B** = **S**/c² in vacuum, and the Abraham–Minkowski ambiguity of §3.7.1 lives in how this is generalized to media [D12-B19, B25, B26; Level A].

### 5.1.2 Inhomogeneous wave equations

Maxwell's equations are first-order in space and time; to solve for the fields from prescribed sources one introduces potentials. With **B** = ∇×**A** and **E** = −∇V − ∂**A**/∂t, the two inhomogeneous equations become, in the Lorenz gauge ∇·**A** + (1/c²)∂V/∂t = 0 [D12-B19, B26; Level A]:

□V = −ρ/ε₀ ,   □**A** = −μ₀**J** ,   □ ≡ ∇² − (1/c²)∂²/∂t² ,

the inhomogeneous wave equations whose retarded solutions are the integrals of §5.2.1. The Lorenz gauge is distinguished because it is Lorentz-invariant: the four-potential A^μ = (V/c, **A**) satisfies □A^μ = −μ₀J^μ covariantly (§4.1.2), and the gauge condition ∂_μA^μ = 0 is preserved by the wave equation — unlike the Coulomb gauge, which is convenient for statics but nonrelativistic in its instantaneous V. In the Coulomb gauge ∇·**A** = 0, V satisfies Poisson's equation instantaneously (∇²V = −ρ/ε₀) while **A** satisfies a wave equation sourced by the *transverse* current **J**_t = **J** − ε₀∇∂V/∂t — the decomposition that makes radiation manifestly transverse, but at the price of acausal instantaneous potentials; the physical fields remain causal because the instantaneous and retarded pieces of **E** combine correctly [D12-B19, B23; Level A].

## 5.2 Retarded potentials and moving charges

### 5.2.1 Retarded scalar/vector potentials

The retarded Green function of §4.1.2, integrated against the source distributions of §4.2.2, gives the potentials at field point (**r**, t) [D12-B19, B21, B26; Level A]:

V(**r**,t) = (1/4πε₀) ∫ ρ(**r**′, t_r)/|**r**−**r**′| d³r′ ,   **A**(**r**,t) = (μ₀/4π) ∫ **J**(**r**′, t_r)/|**r**−**r**′| d³r′ ,

t_r = t − |**r**−**r**′|/c .

Every element of the source is evaluated at its own retarded time — the field "sees" each source point as it was when the signal now arriving left it. For a *moving* source the integration acquires the retardation factor: because t_r depends on **r**′ through the implicit equation of §4.2.2, d³r′ transforms with Jacobian (1 − **n**̂·**v**/c)⁻¹, and the Liénard–Wiechert potentials of §5.2.2 carry the factor (1 − **n**̂·**β**)⁻¹ in their denominators. Fields follow from **B** = ∇×**A** and **E** = −∇V − ∂**A**/∂t; equivalently, the electric field decomposes into velocity fields (∝ 1/R², present for any motion, tied to the instantaneous Coulomb field) and acceleration/radiation fields (∝ 1/R, carrying energy to infinity, requiring acceleration) — the precise split anticipated in §3.2.2 [D12-B19, B20, B21; Level A].

### 5.2.2 Liénard–Wiechert potentials

For a point charge q on trajectory **r**′(t), the retarded potentials are [D12-B08, B09, B19, B21; Level A]:

φ(**r**,t) = q / [4πε₀ R (1 − **n**̂·**β**)] ,   **A**(**r**,t) = q**v** / [4πε₀c² R (1 − **n**̂·**β**)] ,

all quantities on the right evaluated at t_r, with **R** = **r** − **r**′(t_r), R = |**R**|, **n**̂ = **R**/R, **β** = **v**(t_r)/c. The factor (1 − **n**̂·**β**) is the retardation Jacobian of §5.2.1: it vanishes in the direction of motion for β → 1, which is the mathematical origin of relativistic beaming — the field is compressed into a cone of opening angle ~1/γ ahead of the charge [D12-B19, B21, B26; Level A].

The corresponding fields split into three inverse-power terms in R: an electrostatic-like velocity field ∝ 1/R² (the Lorentz-contracted Coulomb field of the charge's instantaneous position, present at constant velocity), an induction field ∝ 1/R² tied to velocity changes, and the radiation field ∝ 1/R proportional to the *acceleration* — which is why only acceleration radiates (§3.7.2, misconception 5). In the radiation zone the fields are transverse with **B** = **n**̂×**E**/c and carry the Liénard angular distribution of §5.3.2 [D12-B19, B21; Level A].

The Liénard–Wiechert construction is exact for a point charge in vacuum and is the generating function for every radiation formula in Part 5: expand in powers of R (near zone), in powers of source size (multipole expansion, §5.4), in powers of 1/ω (spectral decomposition, §4.3.1), or evaluate the energy flux at infinity (Larmor/Liénard formulas, §5.3). Its limitations are equally precise: it treats the charge as a prescribed classical point, ignores self-interaction (the self-force problem of §4.2.2), and fails at field strengths approaching the Schwinger limit where QED takes over (Part 12 boundary, Level D) [D12-B37; Level A for the classical construction, Level D for self-consistent extension].

## 5.3 Radiation formulas

### 5.3.1 Larmor formula

For a nonrelativistic charge q with acceleration **a**, the total radiated power and its angular distribution are [D12-B04, B19, B20; Level A]:

P = q² a² / (6πε₀ c³) ,   dP/dΩ = q² a² sin²θ / (16π² ε₀ c³) ,

where θ is the angle between **a** and the observation direction **n**̂. The pattern is the figure-8 of an oscillating dipole: maximum perpendicular to the acceleration, zero along it; the radiation is linearly polarized with **E** in the plane containing **a** and **n**̂, and carries no net angular momentum along **a**. The Larmor formula is the v ≪ c limit of the Liénard formula (§5.3.2); its domain ends when β becomes non-negligible or when the acceleration varies on timescales comparable to the light-crossing time of the source — the condition for the nonrelativistic dipole approximation of §5.4.1 [D12-B20; Level A].

### 5.3.2 Liénard relativistic generalization

For arbitrary velocity, the exact radiated power of a point charge is the Liénard formula [D12-B08, B09, B19, B21; Level A]:

P = q² γ⁶ / (6πε₀ c³) · [a² − |**v**×**a**|²/c²] = q² γ⁴ / (6πε₀ c³) · [a²_∥ + γ² a²_⊥] ,

where a_∥, a_⊥ are acceleration components parallel and perpendicular to **v**. Two consequences organize relativistic radiation physics: (i) *parallel acceleration is unenhanced* — the γ⁴ factor multiplies only the perpendicular part, so linear accelerators (linacs, bremsstrahlung) radiate far less per unit energy than circular ones; (ii) *perpendicular acceleration is enhanced by γ⁴* relative to the Larmor value — the reason synchrotron radiation dominates storage rings and why the Larmor formula fails catastrophically for γ ≫ 1 [D12-B19, B21; Level A].

The angular distribution is correspondingly beamed: in the instantaneous rest frame the pattern is the Larmor figure-8; Lorentz transformation to the lab compresses it into a forward cone of opening angle θ ~ 1/γ, with intensity enhanced by ~γ⁸ in the forward direction — the classical origin of the relativistic Doppler beaming that makes synchrotron and undulator light so bright and directional [D12-B21, B39; Level A].

### 5.3.3 Synchrotron formulas

For circular motion in a magnetic field with radius of curvature ρ, the ultrarelativistic formulas are [D12-B16, B39; Level A]:

P = e² c γ⁴ / (6πε₀ ρ²) ,   ω_c = (3/2) γ³ c/ρ ,

the total power and the critical angular frequency, with the spectral density of §4.7.1. The critical *photon energy* is ε_c = ℏω_c; practical light sources are characterized by ε_c (keV to hundreds of keV) and by the brightness (photons/s/mm²/mrad²/0.1% bandwidth). For an *undulator* — a periodic magnetic structure of period λ_u and field amplitude B₀ — the electron executes a sinusoidal trajectory with dimensionless strength K = eB₀λ_u/(2πm_ec) ≈ 0.934 B₀[T] λ_u[cm]; radiation is concentrated in harmonics n of the fundamental

λ_n = λ_u (1 + K²/2) / (2γ² n) ,   n = 1, 2, 3, …,

each with bandwidth ~1/N_u (N_u = number of periods) and tunable by gap (K) and beam energy — the workhorse of modern synchrotron light sources [D12-B39, B46, B47; Level A].

**Worked example (unit check).** A 1 GeV electron (γ = E/m_ec² = 10⁹ eV / 5.1099895×10⁵ eV = 1957.0) in a bending magnet of radius ρ = 20 m:

ω_c = (3/2) γ³ c/ρ = 1.5 × (1957)³ × (2.99792458×10⁸ m/s) / (20 m)
    = 1.5 × 7.501×10⁹ × 1.4990×10⁷ s⁻¹ ≈ 1.687×10¹⁷ rad/s.

(Unit check: c/ρ has units (m/s)/m = s⁻¹; γ³ dimensionless → ω_c in rad/s ✓.) The critical frequency f_c = ω_c/2π ≈ 2.685×10¹⁶ Hz = 26.8 PHz, and the critical photon energy ε_c = ℏω_c = (1.054571817×10⁻³⁴ J·s)(1.687×10¹⁷ s⁻¹) = 1.779×10⁻¹⁷ J = 111.0 keV — hard X-rays, as expected for a GeV-class light source [D12-B41; constants CODATA 2022, Level A].

The total radiated power per electron is P = e²cγ⁴/(6πε₀ρ²) = (2.56697×10⁻³⁸)(2.9979×10⁸)(1957⁴)/[(6π)(8.8541878×10⁻¹²)(400)] ≈ 1.69×10⁻⁹ W ≈ 1.7 nW — utterly negligible for one electron, but a storage ring carries bunches of ~10⁹–10¹⁰ electrons, so a 1 nC bunch radiates ~10 W of bending-magnet power; this scaling is why synchrotron light sources need dedicated RF systems merely to replenish the radiated energy. (Unit check: e²/ε₀ has units J·m; cγ⁴/ρ² has units (m/s)/m² = 1/(m·s); product = J/s = W ✓. Level A for formulas and constants; Level B for the numerical evaluation.)

## 5.4 Multipole radiation laws

### 5.4.1 Electric and magnetic dipole radiation

For a localized source small compared with the wavelength (ka ≪ 1), the exact multipole fields of §4.4 reduce to the leading Cartesian moments of §4.4.2 [D12-B19, B20, B21; Level A]:

- *Electric dipole*: with **p**(t) the dipole moment, the far fields are **E** = (1/4πε₀c²R)[**n**̂×(**n**̂×**p**̈)] and **B** = **n**̂×**E**/c, giving P = |**p**̈|²/(6πε₀c³); for harmonic **p** = Re{**p**₀e^{−iωt}}, ⟨P⟩ = ω⁴|**p**₀|²/(12πε₀c³) = μ₀ω⁴|**p**₀|²/(12πc). This is exactly the Larmor formula with q**a** → **p**̈ — the dipole is the Larmor radiator of §5.3.1.
- *Magnetic dipole*: **m**(t) = (1/2)∫**r**′×**J**d³r′ radiates with the same angular pattern about the **m** axis but orthogonal polarization; P = |**m**̈|²μ₀/(6πc³). A small current loop is the canonical realization.
- *Selection rules*: electric multipoles have parity (−1)^l and magnetic (−1)^{l+1} (§4.4.2); an E1 transition connects states of opposite parity, M1 same parity — the selection rules of atomic and nuclear spectroscopy are classical multipole parity in quantum clothing (quantum formulation is a D20/D18 boundary, Level D for quantum claims).

### 5.4.2 Quadrupole and higher multipoles

Beyond the dipole, the symmetric traceless quadrupole tensor **Q** of §4.4.2 radiates with power scaling as P_Q ~ |Q⃛|²/(ε₀c⁵) — suppressed relative to dipole radiation by (ka)² for a source of size a — and with a characteristic four-lobed angular pattern. Each successive multipole order l is suppressed by an additional factor (ka)² in power for ka ≪ 1: this is the quantitative content of the multipole hierarchy, and it is why atomic spectroscopy is dipole-dominated, why quadrupole (E2/M1) transitions appear only as weak "forbidden" lines, and why nuclear gamma transitions often proceed by high-l multipoles [D12-B19, B20; Level A].

Angular momentum bookkeeping closes the classical story: an electric multipole of order l carries away angular momentum in units of lℏ per quantum of radiation (the classical statement is that the radiation pattern has 2l-fold azimuthal structure); magnetic multipoles carry lℏ with opposite parity. In the classical limit this is consistent with the rotational symmetry of the source; the photon interpretation is a D20/D21 boundary flagged Level D [D12-B26; Level A for the classical pattern, Level D for the quantum reading].

**Figure 5.1 (schematic).** The three inverse-power zones of the Liénard–Wiechert field of an accelerated point charge, plotted as |E| versus distance R from the charge at fixed retarded time. Zone labels: R ≪ λ (near/induction zone, fields ∝ 1/R², energy sloshes back and forth, time-average power zero for periodic motion); R ~ λ (intermediate zone, mixed terms); R ≫ λ (radiation zone, transverse field ∝ 1/R carrying energy to infinity). Inset: angular pattern of the Larmor figure-8 (sin²θ about **a**) and its relativistic-beamed version (cone ~1/γ about **v**). (Textual description; figure to be rendered in Part 13 archive. Methodology: schematic reconstruction of the standard near/far-zone field decomposition [D12-B19, B21].)

## 5.5 Guided-wave equations

### 5.5.1 Transmission-line equations

The bridge between lumped circuits and waveguides is the telegrapher equations for a uniform line with per-unit-length inductance L, capacitance C, resistance R, and conductance G [D12-B30, B31; Level A]:

∂V/∂z = −L ∂I/∂t − RI ,   ∂I/∂z = −C ∂V/∂t − GV .

For time-harmonic signals e^{iωt} (or e^{−iωt} per the corpus convention), the propagation constant is γ = √[(R+iωL)(G+iωC)] and characteristic impedance Z₀ = √[(R+iωL)/(G+iωC)]. The lossless limit R = G = 0 gives γ = iω√(LC), v_p = 1/√(LC), Z₀ = √(L/C) — pure propagation at velocity v_p with no dispersion, the TEM mode that exists only on two-conductor lines. Terminations produce reflections with Γ = (Z_L − Z₀)/(Z_L + Z₀); standing waves have VSWR = (1+|Γ|)/(1−|Γ|); a quarter-wave section transforms impedance as Z_in = Z₀²/Z_L [D12-B30, B31; Level A].

**Worked example (unit check).** A 50 Ω polyethylene-dielectric coaxial line with v_p = 0.667c = 2.0×10⁸ m/s (typical velocity factor): Z₀ = √(L/C) = 50 Ω and v_p = 1/√(LC) = 2.0×10⁸ m/s. Solving: L = Z₀/v_p = 50/(2.0×10⁸) = 2.5×10⁻⁷ H/m = 250 nH/m; C = 1/(v_p Z₀) = 1/(2.0×10⁸ × 50) = 1.0×10⁻¹⁰ F/m = 100 pF/m. (Unit checks: √(H/m / F/m) = √(H/F) = √(Ω²·s·s)... = Ω ✓; LC has units s²/m² so 1/√(LC) = m/s ✓.) These are the canonical RG-58-class values; at 1 GHz the wavelength in the cable is λ = v_p/f = 0.20 m, so a "quarter-wave" stub is 5 cm of cable — the dimensional intuition behind every microwave fixture. (Level A for formulas; Level B for the assumed line parameters, which are representative rather than measured.)

### 5.5.2 Waveguide mode equations and cavity resonances

For a hollow guide uniform along z, the eigenvalue problem of §4.5.1 yields the dispersion relation ω² = c²(k_z² + k_c²) for propagating modes, with k_z = √(ω²/c² − k_c²), v_ph = ω/k_z, v_g = c²/v_ph, and v_ph·v_g = c² — the product relation verified numerically in the WR-90 example of Installment 3. Below cutoff the mode evanesces with α = √(k_c² − ω²/c²); at cutoff the group velocity vanishes and energy transport stops — the waveguide's built-in low-pass filter [D12-B30, B31, B32; Level A].

Terminating both ends at distance d quantizes k_z = ℓπ/d and turns the guide into a cavity with resonant frequencies ω_{mnℓ} = c√[(mπ/a)² + (nπ/b)² + (ℓπ/d)²] for rectangular geometry — the three-dimensional version of the eigenvalue problem. Each mode stores energy U and loses power P_diss to wall currents, defining Q = ωU/P_diss; the cavity's response to detuning δω has linewidth δω/ω = 1/Q. The modal density of a large cavity grows as ω² (Weyl's law, §4.5.2), so high-frequency cavities are densely multimoded — the classical setting for quantum chaos and for the statistical theory of nuclear resonances (Level B boundary) [D12-B31, B32; Level A].

Wave impedances Z_TE = ωμ₀/k_z and Z_TM = k_z/(ωε₀) govern mode matching at discontinuities; TE and TM modes of the same (m,n) have different impedances and do not couple at symmetric junctions, while degenerate modes in circular guides do — the mode-orthogonality selection rules of §4.5.2 expressed in circuit language [D12-B32; Level A].

## 5.6 Scattering equations

### 5.6.1 Mie scattering

The Mie solution of §4.6.1 is the exact partial-wave decomposition of scattering by a homogeneous sphere: the incident plane wave is expanded in vector spherical harmonics, each (l,m) harmonic scatters independently through the coefficients a_l (electric) and b_l (magnetic), and the scattered field is the outgoing multipole series. The cross sections C_sca, C_ext, C_abs of §4.6.1 are the integrated statements of energy conservation applied to that series; the phase shifts δ_l of §3.5.1 are recovered from the coefficients via a_l = (1/2i)(1 − e^{2iδ_l^{(a)}})-type relations (convention-dependent) [D12-B21, B24, B35; Level A].

The optical theorem is built into the coefficient structure: C_ext = (4π/k²)Σ(2l+1)Re(a_l + b_l) is precisely (4π/k)Im f(0) summed over partial waves — the forward amplitude being the coherent sum of all scattered partial waves. In the Rayleigh limit only a_1 contributes, reproducing σ_sca ∝ k⁴a⁶|(m²−1)/(m²+2)|²; in the geometric limit the sum over l ~ x partial waves saturates at σ_ext → 2πa², with each partial wave contributing at most its unitarity bound 4π(2l+1)/k² — the counting that explains why the extinction paradox requires interference, not just absorption [D12-B21, B24; Level A].

### 5.6.2 Optical theorem and unitarity

The optical theorem σ_ext = (4π/k)Im f(**k**_i, **k**_i) is the statement that total extinction equals the forward-scattered amplitude's imaginary part — energy removed from the beam is exactly the destructive interference between incident and forward-scattered waves in the forward direction [D12-B21, B24; Level A]. In partial-wave form,

σ_ext = (4π/k²) Σ_l (2l+1) Im(1 − S_l) ,   S_l = e^{2iδ_l} ,

unitarity |S_l| = 1 for lossless scatterers bounds each term: Im(1 − S_l) ≤ 2, so each partial wave contributes at most 4π(2l+1)/k² to extinction. Summing l up to ~ka and including both polarizations yields the geometric-optics result σ_ext → 2σ_geom for an opaque large object — the extinction paradox derived, not assumed [D12-B21, B35; Level A].

The same bookkeeping gives the *extinction efficiency* Q_ext = σ_ext/(πa²) → 2 for large spheres, the ripple structure of Mie resonances for intermediate x, and the absorption cross section σ_abs = σ_ext − σ_sca as the unitarity deficit Im δ_l > 0. These relations are the classical prototype of quantum scattering unitarity and the partial-wave S-matrix — the correspondence is structural (Level B for the quantum analogy; the classical results are Level A) [D12-B21, B24; Level A].

## 5.7 Radiation-source mechanisms

### 5.7.1 Bremsstrahlung

*Bremsstrahlung* (braking radiation) is the radiation emitted when a charged particle is accelerated in the Coulomb field of a nucleus — the mechanism behind X-ray tubes, thick-target spectra, and a major background in particle detectors [D12-B17, B36; Level A]. In the Born approximation (high-energy electrons, unscreened nucleus), the Bethe–Heitler cross section for emitting a photon of energy ℏω by an electron of energy E is

dσ/dω ∝ (Z²α/ω) · [logarithmic kinematic factor] ,

the characteristic 1/ω spectrum: bremsstrahlung is *soft-photon dominated*, with intensity diverging logarithmically at low photon energy and cutting off sharply at ℏω ~ E (energy conservation: the photon cannot exceed the electron's kinetic energy). The total radiated power follows the Liénard formula with the Coulomb-field acceleration a ~ Ze²/(4πε₀m r²), giving the characteristic thick-target yield proportional to Z² and to the electron energy in the relativistic regime [D12-B17, B23, B36; Level A for the mechanism and scaling, Level B for detailed cross-section coefficients — full Bethe–Heitler tables are the Koch–Motz compilation's domain].

### 5.7.2 Čerenkov radiation

When a charged particle moves through a dielectric medium faster than the phase velocity c/n of light in that medium (βn > 1), it emits a coherent shockwave of light — the Čerenkov effect predicted by Frank and Tamm (1937) [D12-B13, B14; Level A]. The Frank–Tamm formula gives the energy radiated per unit path length per unit angular frequency:

d²W/(dx dω) = e² ω / (4πε₀ c²) · (1 − 1/(β²n²)) ,   βn > 1 ,

proportional to ω — the spectrum rises linearly with frequency until material dispersion/dielectric absorption cuts it off in the X-ray regime. The emission forms a cone with cos θ_c = 1/(βn) — fixed by the particle speed and refractive index, independent of frequency (neglecting dispersion) — and the Frank–Tamm yield per unit length in the optical range is of order 10²–10³ photons/cm in dense radiators, the basis of ring-imaging Čerenkov (RICH) detectors for particle identification [D12-B40, B44; Level A]. The effect violates no relativity principle: the particle speed is below c in vacuum; only the *phase* velocity c/n in the medium is exceeded (§3.7.2, misconception 3) [D12-B14; Level A].

### 5.7.3 Transition radiation

*Transition radiation* is emitted when a relativistic charge crosses a boundary between media of different dielectric constant — even at constant velocity, because the charge's Coulomb field must rearrange to match the new medium, and the transient emits radiation [D12-B15; Level A]. Predicted by Ginzburg and Frank (1945/46), it occurs at every interface crossing (forward and backward components), is concentrated at frequencies below the medium's plasma frequency ω_p, and has a characteristic angular distribution peaked at θ ~ 1/γ.

The spectral-angular intensity per interface involves the difference of the two media's dielectric response; integrated over angles, the energy radiated per interface scales as W_TR ~ αγℏω_p (with α = e²/4πε₀ℏc ≈ 1/137 the fine-structure constant) — parametrically larger than Čerenkov for ultrarelativistic particles and the basis of transition-radiation detectors (TRDs) for electron/pion separation and of transition-radiation X-ray sources [D12-B15, B40; Level A for the mechanism and scaling, Level B for the precise coefficient — the full Ginzburg–Frank formula includes the interface dielectric functions and is developed in Part 7 §7.6.2].

**Figure 5.2 (schematic).** The Čerenkov cone geometry: a particle moving at βc through a medium of index n emits wavelets that interfere constructively on a cone of half-angle θ_c with cos θ_c = 1/(βn). Labels: particle trajectory, wavefront spheres of radius ct/n, tangent cone, θ_c, threshold condition βn = 1. Inset: Frank–Tamm spectrum dW/dω ∝ ω rising linearly to the X-ray cutoff set by material dispersion. (Textual description; figure to be rendered in Part 13 archive. Methodology: schematic reconstruction of the standard Čerenkov geometry [D12-B14, B40].)

## 5.8 Antenna equations

### 5.8.1 Radiation integrals

The far-zone field of an arbitrary current distribution is the radiation integral (§3.4.1, §4.3.1): in the Fraunhofer/radiation zone, the vector potential is

**A**(**r**) ≈ (μ₀ e^{ikr}/4πr) ∫ **J**(**r**′) e^{−ik**n**̂·**r**′} d³r′ ,

the spatial Fourier transform of the current evaluated on the radiation sphere — the precise statement that the far field is the Fourier transform of the source (§4.3.1, §4.7.1). The transverse electric field is **E** = −iω**A**_⊥ with the pattern determined by the θ̂, φ̂ projections; power radiated P = (r²/2η)∫|**E**|²dΩ (η = √(μ₀/ε₀) ≈ 377 Ω), and the *radiation resistance* R_rad = 2P/I₀² refers the radiated power to the feed current [D12-B27, B28, B34; Level A].

For the canonical half-wave dipole, the radiation integral gives the famous R_rad ≈ 73 Ω (more precisely ~73.1 Ω for an infinitesimally thin half-wave dipole, rising slightly with thickness); the short dipole gives R_rad = 80π²(l/λ)² Ω ≈ 789(l/λ)² Ω. Effective length, directivity D = 4π/U_max, and gain G = η_rad·D complete the standard antenna parameter set — the engineering quantities of §3.3.1 made quantitative [D12-B28, B29, B34; Level A for formulas, Level B for the numerical resistance values].

### 5.8.2 Array factor and pattern synthesis

For an array of N elements with currents I_n at positions **r**_n, the far field factors exactly:

**E** ∝ (element pattern) × AF(θ,φ) ,   AF = Σ_{n=1}^{N} I_n e^{ik**n**̂·**r**_n} ,

where the array factor is the discrete Fourier transform of the excitation — the array's pattern is the element pattern multiplied by the transform of its geometry [D12-B28, B34; Level A]. Uniform linear arrays produce the classic result AF = sin(Nψ/2)/sin(ψ/2) with ψ = kd cosθ + β (progressive phase); the first sidelobe sits at −13.3 dB for uniform illumination, and narrowing the main beam requires either more elements or amplitude tapering at the cost of efficiency [D12-B28, B29; Level A for the uniform-array result, Level B for general taper values].

Two constraints organize array design. *Grating lobes*: if element spacing d exceeds λ, the array factor repeats its maximum at angles satisfying kd(cosθ_m − cosθ_0) = 2πm — spurious beams carrying radiated power away from the intended direction; the constraint d < λ/(1+|sinθ_0|) avoids them for scan angle θ_0. *End-fire directivity*: the Hansen–Woodyard condition (1938) showed that maximum end-fire directivity requires progressive phase β ≈ −kd + π/N plus amplitude taper — the classical optimum that anticipated modern superdirective-array theory and its bandwidth limitations [D12-B12, B28; Level A]. Gain connects to aperture: G = η·4πA_eff/λ² for an aperture antenna — the λ⁻² scaling that makes short wavelengths so valuable for high-gain systems and so punishing for fabrication tolerances [D12-B28; Level A].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        12 — Electrodynamics
CURRENT DOCUMENT ID:   PHYS-D12
CURRENT PART:          Part 3 complete; Part 4 complete; Part 5 through §5.8
CURRENT CHAPTER:       Ch. 4–5 (Parts 4–5)
COMPLETED SECTIONS:    Part 4 §§4.6–4.8 (Part 4 complete; TOC defines no
                       §§4.9–4.12 — documented in installment header,
                       same resolution as Part 3's "§§3.5–3.12" label):
                       Mie coefficients a_l/b_l with Riccati–Bessel
                       functions, cross sections C_sca/C_ext/C_abs,
                       regime structure (Rayleigh/Mie/geometric),
                       Wiscombe truncation note; Born/Rytov hierarchy
                       and physical optics + PTD/GTD high-frequency
                       methods; stationary-phase and saddle-point
                       asymptotics, synchrotron Airy spectrum and
                       critical frequency, special functions
                       (Hankel/Bessel/Airy/Legendre/hypergeometric);
                       MoM/FDTD/FEM/GO numerical pointers and V&V
                       boundary to D42; Part 5 §§5.1–5.8:
                       Maxwell equations in vacuum, continuity
                       equation, Poynting theorem, stress tensor,
                       inhomogeneous wave equations in Lorenz and
                       Coulomb gauges; retarded potentials with
                       retardation Jacobian; Liénard–Wiechert
                       potentials and field decomposition;
                       Larmor formula and angular distribution;
                       Liénard relativistic formula with γ⁴/γ⁶
                       structure and beaming; synchrotron power,
                       critical frequency, undulator harmonic
                       formula; electric/magnetic dipole radiation,
                       quadrupole suppression (ka)², parity and
                       angular-momentum bookkeeping; telegrapher
                       equations, propagation constant,
                       characteristic impedance, reflection
                       coefficient, quarter-wave transformer;
                       waveguide dispersion, cavity eigenfrequencies,
                       Q factor, Weyl modal density; Mie scattering
                       equation summary, optical theorem partial-
                       wave form and unitarity bounds;
                       bremsstrahlung Bethe–Heitler scaling;
                       Frank–Tamm Čerenkov formula and cone angle;
                       Ginzburg–Frank transition radiation scaling;
                       antenna radiation integrals, radiation
                       resistance, array factor, grating lobes,
                       Hansen–Woodyard condition, aperture gain
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §5.9 (equation catalog and validity
                       limits — completes Part 5); Parts 6–15 per
                       TOC (Part 6 all frameworks §§6.1–6.7 next)
APPROXIMATE WORD COUNT: 7,253 this installment (wc -w; cumulative
                       29,491 of 75,000, ~39%)
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md keys [D12-B01]–[D12-B54];
                       primary anchors used: Maxwell 1865 [B01],
                       Larmor 1897 [B04], Liénard 1898 [B08],
                       Wiechert 1900 [B09], Heaviside [B07],
                       Lorentz 1909 [B06], Abraham 1903 [B10],
                       Minkowski 1908 [B11], Hansen–Woodyard 1938
                       [B12], Čerenkov 1937 [B13], Frank–Tamm 1937
                       [B14], Ginzburg–Frank 1945/46 [B15],
                       Schwinger 1949 [B16], Koch–Motz 1959 [B17];
                       textbooks Jackson [B19], Griffiths [B20],
                       Zangwill [B21], Schwartz [B22],
                       Panofsky–Phillips [B23], Stratton [B24],
                       Landau–Lifshitz [B25, B26], Harrington [B27],
                       Balanis [B28], Stutzman–Thiele [B29],
                       Pozar [B30], Collin [B31, B32], Silver [B33],
                       Schelkunoff–Friis [B34], Kong [B35],
                       Rybicki–Lightman [B36], Rohrlich [B37],
                       Taflove [B38], Hofmann [B39], Jelley [B40],
                       CODATA 2022 [B41], NIST SI 9th ed. [B43],
                       Frank Čerenkov review [B44], FEL review [B45],
                       facilities [B46, B47]
EQUATIONS DOCUMENTED:  Mie coefficients a_l, b_l; C_sca/C_ext/C_abs
                       partial-wave sums; Rayleigh σ_sca formula;
                       optical theorem σ_ext = (4π/k)Im f(0) and
                       partial-wave form; stationary-phase formula;
                       synchrotron dP/dω Airy form, ω_c = (3/2)γ³c/ρ;
                       Larmor P and dP/dΩ; Liénard P formula;
                       synchrotron P = e²cγ⁴/(6πε₀ρ²); undulator
                       λ_n harmonic condition; dipole P = ω⁴|p|²/
                       (12πε₀c³); telegrapher equations, γ and Z₀;
                       waveguide ω² = c²(k_z²+k_c²), cavity
                       ω_mnℓ eigenfrequencies; Frank–Tamm d²W/
                       (dxdω); antenna far-field integral, array
                       factor, grating-lobe condition, aperture
                       gain G = η·4πA_eff/λ²
WORKED EXAMPLES:       Rayleigh scattering cross section of 50 nm
                       water-index sphere at 550 nm (σ_sca ≈
                       9.3×10⁻¹⁹ m², unit check); synchrotron
                       critical frequency and power for 1 GeV
                       electron at ρ = 20 m (ω_c ≈ 1.687×10¹⁷
                       rad/s, ε_c ≈ 111 keV, P ≈ 1.7 nW per
                       electron, unit checks); 50 Ω coaxial line
                       L = 250 nH/m, C = 100 pF/m at v_p = 0.667c
                       (unit checks)
IMPORTANT CONCEPTS ESTABLISHED: Mie partial-wave coefficients and
                       unitarity bounds; three scattering regimes
                       (Rayleigh/Mie/geometric) and method-
                       selection map; physical optics and creeping
                       waves; stationary-phase and saddle-point
                       methods; Airy-function synchrotron spectrum;
                       Maxwell equations as wave equations with
                       c = 1/√(μ₀ε₀); Poynting theorem and stress
                       tensor; Lorenz vs Coulomb gauge; retarded
                       potentials and retardation Jacobian;
                       Liénard–Wiechert potentials and beaming;
                       Larmor/Liénard radiation laws and γ⁴
                       perpendicular-acceleration enhancement;
                       synchrotron critical frequency and undulator
                       harmonics; dipole/quadrupole multipole
                       radiation laws and parity selection rules;
                       telegrapher equations and impedance
                       matching; waveguide dispersion and cavity
                       Q; optical theorem and extinction paradox;
                       bremsstrahlung 1/ω spectrum; Čerenkov cone
                       and Frank–Tamm formula; transition
                       radiation at interfaces; antenna radiation
                       integrals, radiation resistance, array
                       factor, grating lobes, Hansen–Woodyard
CROSS-REFERENCES CREATED: D03 (Green functions/distributions),
                       D11 (matter response boundary), D13
                       (transmission-line/circuit boundary),
                       D14 (diffraction boundary), D15/D20/D21
                       (quantum coherence/photon boundaries),
                       D36 (plasma boundary), D42 (CEM V&V
                       boundary), D45 (accelerator facilities)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in media
                       (Level C–D, carried); classical radiation-
                       reaction consistency (Part 10); Bethe–Heitler
                       coefficient details pending Part 7 §7.5.1;
                       transition-radiation exact coefficient
                       pending Part 7 §7.6.2; quantum reading of
                       multipole angular momentum (Level D)
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D12-Inst-05.md — Part 5 §5.9
                       (equation index and approximation-limit
                       catalog, completing Part 5) then Part 6
                       §§6.1–6.7 (all frameworks: action-at-a-
                       distance vs retarded fields, covariant
                       electrodynamics, point charges and self-force,
                       antenna/aperture models, Abraham–Lorentz/
                       Dirac radiation reaction and classical
                       electron models, modal theory and circuit
                       reduction, Mie/approximate scattering
                       frameworks, synchrotron/undulator and coherent
                       emission frameworks, radiation in media and
                       Abraham–Minkowski issue).
```

*Installment 4 ends at Part 5 §5.8. Installment 5 completes Part 5 (§5.9 equation catalog and validity limits) and covers all of Part 6 (Theoretical Frameworks and Models, §§6.1–6.7 per TOC).*
