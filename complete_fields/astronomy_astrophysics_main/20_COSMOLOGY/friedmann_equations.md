---
domain_id: AA-20-342
title: Friedmann Equations
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-12-01
author_agent: devin-subagent
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/friedmann_equations.md
document_type: document
last_reviewed: 2026-12-01
---

# 342. The Friedmann Equations

## Abstract

The Friedmann equations are the two coupled differential equations that
govern the evolution of the scale factor a(t) in a homogeneous,
isotropic universe. Derived by Alexander Friedmann in 1922 from
Einstein's field equations under the FLRW ansatz, they express energy
conservation in an expanding universe: the expansion rate is set by
the total density, and the acceleration by the total density plus
three times the pressure. Together with an equation of state for the
cosmic contents, they yield the entire expansion history — from the
radiation-dominated early universe through matter domination to the
current dark-energy era. This treatise derives the equations, defines
all symbols and units, presents solutions for single-component and
multi-component universes, connects them to observables (H₀, t₀, q₀,
Ω_i), and discusses extensions (curvature, Λ, scalar fields,
modified gravity). Evidence labels follow corpus standards.

## Keywords

equations, scale factor, expansion rate, density parameter, deceleration,
cosmological constant, equation of state, cosmic history

---

## 1. Definition and Scope

The **Friedmann equations** are:

    H² ≡ (ȧ/a)² = (8πG/3) ρ − kc²/(a²R₀²) + Λc²/3        (First)

    ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3                    (Second)

where:
- a(t) = dimensionless scale factor (a₀ = 1 today),
- ȧ, ä = first and second time derivatives of a,
- H = ȧ/a = Hubble parameter [s⁻¹ or km/s/Mpc],
- ρ = total mass-energy density [kg/m³ or equivalently J/m³c²],
- p = total pressure [Pa or energy density],
- k = curvature constant [dimensionless if R₀ absorbed], R₀ = curvature radius [m],
- Λ = cosmological constant [m⁻²],
- G = Newton's gravitational constant [m³ kg⁻¹ s⁻²],
- c = speed of light [m/s].

They are exact solutions of Einstein's field equations for the FLRW
metric. The first equation is a constraint (energy conservation); the
second is the dynamical equation (acceleration).

Scope: derivation, interpretation, solutions for standard components,
connection to observations, and extensions.

## 2. Historical Origins

- **Einstein (1917)**: field equations; introduced Λ for a static
  universe.
- **Willem de Sitter (1917)**: vacuum solution with Λ.
- **Alexander Friedmann (1922, 1924)**: derived the general
  homogeneous, isotropic solutions; showed expansion is generic.
- **Georges Lemaître (1927, 1931)**: independently derived, applied to
  data, proposed primeval atom.
- **Howard Robertson, Arthur Walker (1935–36)**: clarified the metric
  and equations.
- **Richard Tolman (1930s)**: thermodynamic interpretation, entropy.
- **Modern usage**: the equations are the backbone of all FLRW
  cosmology; extensions (scalar fields, modified gravity) modify the
  right-hand sides.

## 3. Development of Understanding

1. **1922–1930s**: Friedmann's solutions initially doubted by Einstein;
   Lemaître applied to expansion.
2. **1940s–60s**: Gamow, Alpher, Herman used them for nucleosynthesis
   and CMB prediction.
3. **1965–1990**: CMB confirmed hot Big Bang; Friedmann equations
   tested via light-element abundances.
4. **1998–present**: acceleration requires Λ or dark energy term;
   equations extended with Ω_Λ.

## 4. Fundamental Physical Principles

### 4.1 Energy conservation in expanding space

The first Friedmann equation is the relativistic analogue of energy
conservation: the expansion "kinetic energy" (H²) equals the
"potential energy" (density terms) plus curvature. A universe with
more density expands slower (or recollapses if closed and dense).

### 4.2 Gravity and pressure

The second equation shows that pressure gravitates: a positive pressure
(p > 0) contributes to deceleration (the 3p/c² term). This is why
radiation (p = ρc²/3) decelerates more strongly than matter (p ≈ 0).
Negative pressure (p < 0, e.g., Λ with p = −ρc²) causes acceleration.

### 4.3 The continuity equation

Taking the time derivative of the first Friedmann equation and using
the second yields:

    dρ/dt + 3H(ρ + p/c²) = 0

For a component with equation of state p = wρc²:

    ρ ∝ a^{−3(1+w)}

- w = 0 (matter): ρ ∝ a⁻³
- w = 1/3 (radiation): ρ ∝ a⁻⁴
- w = −1 (Λ): ρ = const
- w < −1 (phantom): ρ grows with expansion — violates energy
  conditions, leads to "Big Rip" (SPECULATIVE).

### 4.4 Critical density

Define ρ_c = 3H²/(8πG) — the density for a flat (k = 0) universe.
Density parameters Ω_i = ρ_i/ρ_c. The first equation becomes:

    1 = ΣΩ_i + Ω_k,   Ω_k = −kc²/(a²R₀²H²)

## 5. Mathematical Foundations

### 5.1 Derivation sketch

Start with FLRW metric and Einstein field equations G_μν = 8πG T_μν/c⁴.
For a perfect fluid T_μν = (ρ+p/c²)u_μu_ν + p g_μν/c², the
(time-time) component gives the first Friedmann equation; the
(space-space) components give the second. The Bianchi identity
∇_μG^{μν} = 0 yields the continuity equation. Full derivation in
general relativity texts (e.g., Weinberg 1972, Misner–Thorne–Wheeler).

### 5.2 Single-component solutions

**Matter only (Ω_m = 1, flat)**:

    a(t) = (t/t₀)^{2/3},   t₀ = 2/(3H₀)

**Radiation only**:

    a(t) = (t/t₀)^{1/2}

**Λ only (de Sitter)**:

    a(t) = e^{H_Λ t},   H_Λ = √(Λc²/3)

**Curvature only (empty, k = −1)**:

    a(t) = t (Milne universe)

### 5.3 Two-component (matter + Λ, flat)

    H(a) = H₀ √[ Ω_m0 a⁻³ + Ω_Λ ]

The age:

    t₀ = ∫₀¹ da / [a H(a)] = (2/(3H₀√Ω_Λ)) sinh⁻¹√(Ω_Λ/Ω_m)

For Ω_m = 0.315, Ω_Λ = 0.685, H₀ = 67.4: t₀ ≈ 13.8 Gyr.

### 5.4 General multi-component

    H(a) = H₀ √[ Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_k a⁻² + Ω_Λ ]

Each term's dominance depends on a: radiation at a < ~10⁻⁴, matter at
~10⁻⁴ < a < ~0.7, Λ at a > ~0.7.

### 5.5 Worked example: deceleration parameter

For flat ΛCDM:

    q = −a ä/ȧ² = (1/2) Σ Ω_i (1 + 3w_i)

With Ω_m = 0.315 (w=0), Ω_Λ = 0.685 (w=−1):

    q₀ = (1/2)[0.315(1+0) + 0.685(1−3)] = (1/2)(0.315 − 1.37) = −0.527

Negative q₀ confirms current acceleration.

## 6. Observational Evidence

The Friedmann equations are tested indirectly through:

- **H(z) measurements**: H₀ from distance ladder (73) vs. CMB (67.4).
- **Age of universe**: t₀ ≈ 13.8 Gyr consistent with oldest stars.
- **Distance–redshift**: SNe Ia, BAO, CMB peaks fit Ω_m, Ω_Λ.
- **Growth of structure**: fσ₈ measurements constrain Ω_m.
- **BBN**: light-element abundances fix Ω_b h².

All consistent with flat ΛCDM at ~1% level — MULTI-OBSERVATION
SUPPORTED.

## 7. Major Contributors

- **Alexander Friedmann**: equations.
- **Georges Lemaître**: expansion interpretation.
- **Richard Tolman**: thermodynamics.
- **Jim Peebles**: structure formation applications.
- **Saul Perlmutter, Adam Riess, Brian Schmidt**: acceleration.
- **Planck Collaboration**: precision parameters.

## 8. Competing Models and Extensions

- **ΛCDM**: standard six-parameter model.
- **wCDM**: constant w ≠ −1 — DESI hints of w ≠ −1 (PRELIMINARY).
- **Scalar-field dark energy**: quintessence, k-essence — modifies
  effective w(a).
- **Modified gravity**: f(R), scalar-tensor — changes the ä/a equation.
- **Early dark energy**: brief Λ-like episode at z ~ 3000 — proposed
  for Hubble tension (SPECULATIVE).
- **Backreaction**: inhomogeneity averaging — SPECULATIVE.

## 9. Uncertainties and Unsolved Problems

- **Hubble tension**: may require modifying Friedmann equations at
  early times (early dark energy) or new physics.
- **Dark energy nature**: Λ vs. evolving field — DESI hints.
- **Initial singularity**: a → 0 at t → 0; equations break down;
  quantum gravity needed.
- **Curvature**: Ω_k consistent with 0 but not exactly measured to
  better than ~0.2%.

## 10. Interdisciplinary Relationships

General relativity, thermodynamics, nuclear physics (BBN), particle
physics (dark energy candidates), observational astronomy, and
mathematical physics (differential equations, dynamical systems).

## 11. Detailed Derivation from Einstein Field Equations

### 11.1 Geometry input

The derivation begins by writing the FLRW metric in the form

    ds² = −c²dt² + a²(t) dΣ_k²

where dΣ_k² is the metric of a 3-space of constant curvature k. The
only nonzero Christoffel symbols needed are

    Γ^i_{0j} = (ȧ/a) δ^i_j,   Γ^0_{ij} = (a ä/c²) g̃_ij

with g̃_ij the spatial metric. Computing the Einstein tensor for this
metric (a standard but tedious exercise — see Weinberg 1972, §13.1, or
Dodelson & Schmidt §2) gives two independent components:

    G⁰₀ = 3(ȧ²/a² + kc²/a²)   (sign conventions vary)
    G^i_j = −(2ä/a + ȧ²/a² + kc²/a²) δ^i_j   (isotropic)

### 11.2 Matter input

For a perfect fluid comoving with the expansion,
T^μ_ν = diag(−ρc², p, p, p) in the (t, x^i) frame, or equivalently
T_μν = (ρ + p/c²)u_μ u_ν + (p/c²) g_μν. The cosmological constant
contributes T^Λ_μν = −(Λc⁴/8πG) g_μν, equivalent to ρ_Λ = Λc²/(8πG)
and p_Λ = −ρ_Λc² — a fluid with w = −1 exactly.

### 11.3 The two equations

Einstein's equation G_μν = (8πG/c⁴) T_μν (with Λ moved to the
right-hand side or kept explicit) yields:

    G⁰₀ = 8πGρ/c²  ⇒  3(ȧ² + kc²)/a² = 8πGρ + Λc²

which is the first Friedmann equation after dividing by 3 and
rearranging. The spatial components give

    2ä/a + ȧ²/a² + kc²/a² = −8πGp/c² + Λc²

and eliminating ȧ²/a² using the first equation produces the second
Friedmann equation:

    ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3.

### 11.4 Why only two equations

The Bianchi identities ∇_μ G^{μν} = 0 make the field equations
automatically consistent: the time component of ∇_μ T^{μν} = 0 is
precisely the continuity equation

    ρ̇ + 3(ȧ/a)(ρ + p/c²) = 0,

so it is not independent — it follows from the two Friedmann
equations. This is why cosmology needs an *equation of state*
p(ρ) or p(a) as external input: gravity alone does not specify how
the contents respond to expansion.

### 11.5 Newtonian analogue (and its limits)

The first Friedmann equation has a Newtonian derivation (see e.g.
Peebles 1993): a uniform sphere of radius a·r has kinetic energy
(1/2)ṙ² and gravitational potential −GM/r; energy conservation for
the boundary gives H² = 8πGρ/3 − kc²/a² with k identified as
specific energy. This reproduces the first equation but *not* the
second (the factor 3p/c² and the pressure-gravity coupling are
purely relativistic). The Newtonian version is useful intuition —
expansion as energy budget — but must not be used quantitatively
where pressure or Λ matter.

## 12. Solution Catalog: Exact and Approximate Solutions

### 12.1 Single-component flat universes

| Component | w | a(t) | t(a) |
|---|---|---|---|
| Radiation | 1/3 | ∝ t^{1/2} | t ∝ a² |
| Matter (dust) | 0 | ∝ t^{2/3} | t ∝ a^{3/2} |
| Curvature | −1/3 | ∝ t | t ∝ a |
| Λ (de Sitter) | −1 | ∝ e^{Ht} | — |
| Stiff (p=ρc²) | 1 | ∝ t^{1/3} | — |

The exponents follow from ρ ∝ a^{−3(1+w)} inserted into H² ∝ ρ:
ȧ/a ∝ a^{−3(1+w)/2} integrates to a ∝ t^{2/[3(1+w)]} for w ≠ −1.

### 12.2 Curved single-component solutions

For matter with curvature (no Λ), parametric solutions exist:

- k = +1: a = a_*(1 − cos η)/2,  t = a_*(η − sin η)/2 — cycloid,
  recollapse at η = 2π.
- k = 0: a ∝ t^{2/3}.
- k = −1: a = a_*(cosh η − 1)/2, t ∝ (sinh η − η) — expands forever.

These are the "Friedmann–Lemaître" cycloidal/hyperbolic models that
pre-Λ cosmology used for the age problem.

### 12.3 Matter + Λ flat universe (the workhorse)

With Ω_m + Ω_Λ = 1, define the lookback/age integral

    t(z) = (1/H₀) ∫_z^∞ dz′/[(1+z′)√(Ω_m(1+z′)³ + Ω_Λ)].

At z = 0 the integral has the closed form

    t₀ = (2/(3H₀√Ω_Λ)) sinh⁻¹√(Ω_Λ/Ω_m)

which for Ω_m = 0.315, Ω_Λ = 0.685, H₀ = 67.4 km/s/Mpc gives
sinh⁻¹(1.473) = ln(1.473 + √(1.473²+1)) = ln(1.473 + 1.780) =
ln(3.253) = 1.181. Since H₀⁻¹ = 14.51 Gyr and √Ω_Λ = 0.828,
t₀ = 2·1.181/(3·0.828)·14.51 Gyr ≈ 13.80 Gyr. This formula is the
standard analytic
age for flat ΛCDM and is used as a sanity check on numerical
integrators.

### 12.4 Radiation + matter (pre-Λ era)

For the early universe the curvature and Λ terms are negligible and

    H²(a) = H₀²[Ω_r0 a⁻⁴ + Ω_m0 a⁻³]
       = H₀² Ω_m0 a⁻³ [1 + (Ω_r0/Ω_m0) a⁻¹]

with matter–radiation equality at a_eq = Ω_r0/Ω_m0 ≈ 2.9×10⁻⁴
(z_eq ≈ 3400). The cosmic time as a function of scale factor is the
quadrature

    t(a) = ∫₀^a da′/[a′ H(a′)]
         = (1/H₀) ∫₀^a da′ √a′ / √[Ω_r0 a′⁻¹ + Ω_m0 + Ω_k a′ + Ω_Λ a′³]

which has no elementary closed form once both Ω_r and Ω_m contribute;
a standard parametric representation (Kolb & Turner 1990, §5.3) sets
sinh²y = a/a_eq and gives t as a combination of sinh, cosh, and y.
In practice one uses the interpolation

    a(t) ≈ [ (3H₀√Ω_m/2)(t − t_*) + a_*^{3/2} ]^{2/3} matched across
    a_eq, accurate to <1%.

### 12.5 Approximate solutions and their errors

- High-z matter era: a ≈ (3H₀√Ω_m t/2)^{2/3}·(1 + O(a_eq/a)).
- Low-z Λ era: a ≈ a_Λ e^{H_Λ(t−t_Λ)} with corrections O(Ω_m/Ω_Λ ·
  e^{−3H_Λ t}).
- Small-curvature correction: distances shift by ≈ −Ω_k χ²/6 —
  used in distance formulae.

Each approximation carries a definite error budget; quoting them
without error bars is a common source of confusion in textbook
treatments.

## 13. Dynamical Systems and Phase-Space Analysis

The Friedmann equations can be recast as an autonomous dynamical
system, which reveals the global structure of possible expansion
histories without solving them explicitly.

### 13.1 Dimensionless variables

Define the expansion-normalized densities

    Ω_i ≡ 8πGρ_i/(3H²)   (or ρ_i/ρ_c),   Ω_k ≡ −kc²/(a²H²),   Ω_Λ ≡ Λc²/(3H²)

with the constraint Ω_r + Ω_m + Ω_k + Ω_Λ = 1 (first Friedmann
equation). Each density parameter evolves with scale factor; in
terms of ln a the clean result is

    d ln Ω_i/d ln a = 3(1 + w_i) − 3(1 + w_tot)

where w_tot = p_tot/ρ_tot is the total equation-of-state parameter.
Components with w_i < w_tot grow in fractional importance; those
with w_i > w_tot decay. This single rule explains the entire
sequence radiation → matter → Λ without solving anything: at early
times w_tot ≈ 1/3 (radiation), so matter (w = 0) grows relative to
radiation, then Λ (w = −1) grows relative to matter.

### 13.2 Fixed points and stability

In the (Ω_m, Ω_Λ) plane for flat universes the system has fixed
points:

- **Matter-dominated** (Ω_m = 1, w = 0): unstable node in the past —
  trajectories leave it toward Λ domination.
- **de Sitter** (Ω_Λ = 1, w = −1): stable attractor — all flat
  trajectories with Ω_Λ > 0 end here.
- **Curvature-dominated** (Ω_k = 1): a universe dominated by the
  curvature term at any epoch behaves like the empty Milne model —
  a ∝ t forever, no recollapse; recollapse requires Ω_k < 0 in the
  convention where positive Ω_k means positive spatial curvature
  (k = +1).
- **Big Rip / phantom** (w < −1): Ω_phantom grows without bound in
  finite time — a future singularity where H → ∞.

The de Sitter attractor is why "the universe ends in exponential
expansion" is generic for any component with w < −1/3, not just Λ.

### 13.3 Phase portraits and the cosmic triangle

For two-component systems (matter + Λ, matter + curvature, radiation
+ matter) the trajectories in the density plane are one-dimensional
and can be drawn exactly; the "cosmic triangle" diagram of Bahcall,
Ostriker, Perlmutter & Steinhardt (1999) plots confidence regions in
the (Ω_m, Ω_Λ) plane showing the flat-ΛCDM concordance point. The
dynamical-systems view makes precise what "fine-tuning" means: the
present epoch is special because Ω_m ≈ Ω_Λ happens near the
matter–Λ equality redshift z ≈ 0.3, a coincidence with no explanation
in ΛCDM (the "why now" problem).

### 13.4 The role of the curvature term in the phase space

Including Ω_k enlarges the state space to three dimensions but does
not change the topology of the attractors: for k = −1 universes the
curvature term redshifts as a⁻², faster than matter but slower than
radiation, so it was dynamically important only in the intermediate
era (roughly z ~ 10⁴–10⁶ in a low-density open model). A universe
that was curvature-dominated at recombination would have a radically
different CMB angular scale and structure-growth history; the
observed θ_* and fσ₈(z) exclude curvature domination at any epoch
after BBN at high confidence (MULTI-OBSERVATION SUPPORTED). The
phase-space lesson is that each component has a finite "era of
dominance" set by its w: radiation (a⁻⁴), curvature (a⁻²), matter
(a⁻³), Λ (a⁰) — ordering by how fast each dilutes determines the
sequence of epochs in any universe, regardless of the initial
conditions.

## 14. Numerical Integration and Reconstruction

### 14.1 Integrating a(t) directly

The first-order system

    da/dt = aH₀ E(a),    E(a) = √[Σ Ω_i0 a^{−3(1+w_i)} + Ω_k a^{−2}]

is trivially integrated with Runge–Kutta; for stiff early-universe
transitions (e.g., through w ≠ const regimes like annihilation
epochs) adaptive step-size control is needed because ȧ/a changes
rapidly when relativistic species annihilate.

### 14.2 Reconstructing w(a) from data

If dark energy has w(a) ≠ const, write the effective dark-energy
density as ρ_DE(a) = ρ_DE0 f(a) and

    E²(z) = Ω_m(1+z)³ + Ω_k(1+z)² + (1−Ω_m−Ω_k) f(z).

Parametrize f(z) = exp(3∫₀^z [1+w(z′)]/(1+z′) dz′). Common
parametrizations: the CPL form w(a) = w₀ + w_a(1−a), and the
logarithmic form w(a) = w₀ + w_a ln a. Each maps to a one-parameter
deformation of the
expansion history that distance measurements constrain. DESI 2024
BAO + CMB + SNe give w₀ = −0.8 to −1.0 with w_a hints of evolution —
PRELIMINARY, not a detection.

### 14.3 Error propagation and degeneracies

The distance integrals depend on E(z); fractional errors in E
propagate roughly as δd/d ≈ ∫ δE/E. The dominant degeneracy in
CMB+BAO fits is the geometric degeneracy: the CMB constrains the
angular diameter distance to last scattering d_A(z_*) and the sound
horizon r_s, leaving a degenerate combination of (Ω_m, Ω_Λ, H₀, w).
Breaking it requires
low-z distance anchors (SNe, BAO at z < 1) — the reason the Hubble
tension is fundamentally about which anchor is trusted.

## 15. Worked Examples and Consistency Checks

### 15.1 Example: age at z = 1

Matter-era approximation gives t(z=1) ≈ (2/3H₀√Ω_m)(1+z)^{−3/2}.
With Ω_m = 0.315, √Ω_m = 0.561, and H₀⁻¹ = 14.51 Gyr:
t ≈ (2/(3·0.561))·(2)^{−3/2}·14.51 ≈ 6.08 Gyr.
The exact ΛCDM integral gives t(z=1) ≈ 5.9 Gyr; the difference
(~3%) is the Λ correction, which grows at low z. This shows the
matter approximation is good to ~5% for z ≳ 1 but fails badly at z
< 0.5.

### 15.2 Example: when did acceleration begin?

q(z) = 0 requires (1/2)ΣΩ_i(z)(1+3w_i) = 0. For flat ΛCDM this gives
(1+z)³ = 2Ω_Λ/Ω_m → z_acc = (2·0.685/0.315)^{1/3} − 1 ≈ (4.35)^{1/3}
− 1 ≈ 1.633 − 1 = 0.63. The universe began accelerating at z ≈ 0.63,
roughly 6 Gyr ago — a DIRECT consequence of the Friedmann equations
given the measured parameters, and the epoch where dark energy's
effect on expansion overtook matter's deceleration.

### 15.3 Example: maximum redshift of structure formation

Structure grows only while matter dominates and perturbations are
sub-horizon: roughly z ≲ z_eq ≈ 3400 for the linear regime to begin,
and the nonlinear regime at z ≲ few. The Friedmann equations set the
background clock: t_eq ≈ 51,000 yr, t_recomb ≈ 380,000 yr,
t₀ ≈ 13.8 Gyr — three decades of expansion history each anchored
by a different observable.

### 15.4 Consistency check: t₀ vs. oldest stars

The age of the universe must exceed the age of the oldest stars.
Globular cluster ages (main-sequence turnoff + white-dwarf cooling)
give 12.5 ± 1.5 Gyr (e.g., M92, NGC 6752 analyses); the CMB+BAO age
13.80 ± 0.02 Gyr is comfortably larger. A universe with Ω_m = 1,
H₀ = 73 would give t₀ = 2/(3H₀) = 8.9 Gyr — the classic "age crisis"
of the 1990s that Λ resolved. This is the cleanest historical example
of Friedmann equations being falsified by observation and then
rescued by new physics.

### 15.5 Example: reconstructing H(z) at z = 2

For flat ΛCDM, E(z) = √(Ω_m(1+z)³ + Ω_Λ) = √(0.315·27 + 0.685) =
√(8.505 + 0.685) = √9.19 = 3.031, so H(z=2) = 67.4 × 3.031 =
204 km/s/Mpc. Compare measurements of H(z) from cosmic chronometers
(differential ages of passively evolving galaxies): H(z ≈ 2) ≈
200–230 km/s/Mpc with ~7% errors (Moresco et al. 2016, 2020) —
consistent. This illustrates the regime where the Friedmann equations
are tested most cleanly: matter dominates so strongly that the
answer is nearly model-independent (E ≈ √Ω_m (1+z)^{3/2}), which is
why high-z H(z) data anchor the matter density.

## 16. The Raychaudhuri Equation and the Focus of Worldlines

### 16.1 Raychaudhuri as the geometric origin of the second Friedmann equation

The second Friedmann equation is a special case of the Raychaudhuri
equation, which governs the convergence/divergence of a congruence of
timelike worldlines. For the FLRW congruence (the comoving observers),
the expansion scalar is Θ = 3H, the shear σ_μν = 0, and the vorticity
ω_μν = 0 by isotropy. Raychaudhuri then reads

    dΘ/dτ = −Θ²/3 − R_μν u^μ u^ν

where R_μν u^μ u^ν = 4πG(ρ + 3p/c²)/c² − Λc² (in units where the field
equations are G_μν = 8πG T_μν/c⁴ + Λ g_μν).

Substituting Θ = 3ȧ/a gives

    dΘ/dt = 3 ä/a − 3 ȧ²/a² = −3(ȧ/a)² − [4πG(ρ + 3p/c²)/c² − Λc²]

Rearranging yields ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3 — the second
Friedmann equation. This derivation makes transparent that the
"3p" factor is geometric: it comes from the Ricci tensor's dependence
on the trace of the stress-energy, not from any Newtonian force law.

### 16.2 The strong energy condition and singularity theorems

Raychaudhuri also explains why the initial singularity is generic:
if R_μν u^μ u^ν ≥ 0 (the strong energy condition, satisfied by
ordinary matter and radiation), then dΘ/dτ < 0 — worldlines
converge in the past, and tracing backward the expansion must reach
Θ → ∞ in finite proper time. This is the content of the Hawking–Penrose
singularity theorems applied to FLRW. Violating the condition
(p < −ρc²/3, i.e., w < −1/3) is precisely what allows ä > 0 —
acceleration — and it is why dark energy is "exotic" in the
geometric sense even if its microphysics is mundane.

### 16.3 Focusing and caustics

In an accelerating universe the sign of Θ̇ reverses: Θ was negative
(converging) in the past, passes through zero at the inflection of
a(t), and becomes positive. The moment q = 0 (z ≈ 0.63 today) is the
point where the focusing of comoving worldlines changed sign — the
dynamical meaning of the onset of acceleration. Before that epoch,
light cones were narrowing relative to comoving coordinates; after
it, the Hubble sphere shrinks in comoving terms and eventually every
galaxy exits the observable patch (in a pure de Sitter future).

## 17. Scalar Fields, Quintessence, and Dynamical Dark Energy

A canonical scalar field φ with potential V(φ) (using units c = 1
for compactness) has
ρ_φ = φ̇²/2 + V and p_φ = φ̇²/2 − V, so its equation of state

    w_φ = (φ̇²/2 − V)/(φ̇²/2 + V)

ranges from w = −1 (potential-dominated, slow roll) to w = +1
(kinetic-dominated, "stiff"), passing through w = −1/3 at the
boundary between deceleration and acceleration. The field obeys the
Klein–Gordon equation in expanding space:

    φ̈ + 3Hφ̇ + dV/dφ = 0

where the 3Hφ̇ term is Hubble friction — the same adiabatic damping
that makes peculiar velocities decay.

### 17.1 Tracker and thawing behaviors

- **Tracker fields** (e.g., inverse-power-law potentials V ∝ φ^{−n}):
  the field tracks the dominant background component (w_φ ≈ w_bg)
  until recently, then freezes at w ≈ −1 — naturally explaining why
  dark energy matters only at late times (the "coincidence" is
  softened, not solved).
- **Thawing fields** (e.g., V = ½m²φ²): the field was frozen at
  w ≈ −1 in the early universe and only recently started rolling,
  giving w(a) that evolves from −1 toward 0.
- **Phantom fields** have negative kinetic energy (ghost fields) —
  theoretically problematic (vacuum instability) but observationally
  unconstrained for w slightly < −1.

### 17.2 Modified Friedmann equations

For scalar-tensor theories (Brans–Dicke, f(R)), the Friedmann
equations acquire extra terms: an effective time-varying Newton's
constant G_eff(t), a scalar-field energy density, and modified
friction terms. The observational program then becomes measuring
both H(z) (background) and the growth rate fσ₈(z) (perturbations) —
the two are degenerate in w(z) parametrizations of GR but distinct
in modified gravity, which is why Stage-IV surveys combine distance
and growth probes.

### 17.3 Parametrized post-Friedmann framework

A useful model-independent compression: write

    H²(z) = H₀²[Ω_m(1+z)³ + Ω_k(1+z)² + Ω_DE f(z)]
    f(z) = exp[3∫₀^z (1 + w(z′))/(1+z′) dz′].

For w(z) = w₀ + w_a z/(1+z) (CPL in redshift form) the integral is
analytic: f(z) = (1+z)^{3(1+w₀+w_a)} exp[−3w_a z/(1+z)]. DESI's 2024
analysis combining its BAO measurements with CMB and supernovae
prefers w₀ ≈ −0.8 to −0.9 with w_a ≈ −0.5 to −1 (time-evolving w)
at ~2–3σ over ΛCDM — PRELIMINARY and under active cross-check;
Euclid and Rubin will test it definitively in the 2030s.

## 18. Singularities and the Limits of the Equations

### 18.1 The initial singularity

As a → 0, ρ → ∞ for any component with w > −1, and H → ∞ in finite
lookback time. The Friedmann equations are classical — they cannot
say what happens at a = 0. Candidates for the resolution include
quantum gravity (loop quantum cosmology predicts a bounce at
ρ ~ ρ_Planck ≈ 5×10⁹⁶ kg/m³), string gas cosmology, and the
pre-big-bang scenario; none is observationally confirmed
(SPECULATIVE). What observations *do* constrain is that whatever
replaced the singularity must reproduce the nearly scale-invariant
perturbation spectrum seen in the CMB — i.e., inflation or an
equivalent mechanism.

### 18.2 Future singularities

Depending on w(z):

- **Big Freeze** (Λ or w > −1): eternal de Sitter expansion —
  temperatures → 0, structure dissolves as bound systems are pulled
  apart by acceleration on ~10¹¹ yr timescales (galaxies leave each
  other's horizons).
- **Big Rip** (w < −1 crossing at finite time): ρ_DE → ∞, tidal
  forces eventually overcome all bound systems; H → ∞ at finite
  cosmic time. Requires phantom energy; CONTESTED, not excluded.
- **Big Crunch** (closed matter universe): recollapse in finite
  time — excluded by observed Ω_k ≈ 0 and acceleration.
- **Big Bounce / cyclic** (ekpyrotic, conformal cyclic): alternative
  histories — SPECULATIVE.

### 18.3 When the equations themselves fail

Beyond a = 0 and possible future singularities, the Friedmann
equations assume: (i) GR is correct — modified gravity replaces
them; (ii) the universe is FLRW — inhomogeneous models need the
full Einstein equations; (iii) components are perfect fluids —
real matter has viscosity, anisotropic stress, and interactions
that modify both equations at the percent level (important for
precision cosmology: e.g., massive neutrinos have w ≠ 0 during
their semi-relativistic era, and dark-matter annihilation or decay
would violate the separate continuity equations).

## 19. The Inverse Problem: What the Equations Can and Cannot Tell Us

### 19.1 Forward vs. inverse problems

The Friedmann equations are a *forward* problem: given the contents
(ρ_i, w_i, Λ, k), integrate to get a(t), H(z), distances. Observations
pose the *inverse* problem: given distance and growth measurements,
constrain the contents. The inverse problem is ill-posed in several
ways:

- **Non-uniqueness**: many (Ω_m, w(z)) pairs produce nearly identical
  d_L(z) over 0 < z < 2.5 — the well-known dark-energy degeneracy.
  Only adding the growth of structure or early-universe physics
  (CMB) breaks it.
- **Epoch sensitivity**: the integrals weight different epochs
  differently. d_L(z) is most sensitive to H(z) near z ≈ 1–2 (the
  integrand peaks there for typical cosmologies); the CMB acoustic
  scale probes z ≈ 1100; BBN probes z ~ 10⁹–10¹⁰. No single observable
  samples all epochs, so "the expansion history" is a patchwork
  reconstruction.
- **Initial conditions**: a(t) requires only one constant (a₀ = 1
  normalization) because the equations are first-order in H and
  second-order in a — remarkably economical. But perturbations need
  separate initial conditions (the primordial power spectrum), which
  the background equations say nothing about.

### 19.2 What is directly measured vs. inferred

- **Directly measured**: redshifts, fluxes, angular sizes, CMB
  temperature anisotropies, BAO peak positions.
- **Inferred via Friedmann equations**: H₀, Ω_m, Ω_Λ, w(z), t₀,
  ρ_c. Every "cosmological parameter" is a parameter of the
  equations, not a direct observable — this is why the Hubble
  tension is a tension about *which model parameters* different
  data prefer, and why it cannot be settled by a single new
  measurement.
- **Assumed, not measured**: the FLRW symmetry itself, the perfect-
  fluid approximation, and (in most analyses) GR as the correct
  theory of gravity on cosmological scales.

### 19.3 Self-consistency requirements

Any proposed modification must satisfy internal consistency checks:

- The continuity equation must hold separately for each component
  unless interactions are explicitly modeled.
- The distance duality relation d_L = (1+z)²d_A must hold unless
  photon number is violated.
- The growth rate must be consistent with the expansion history in
  GR — modified gravity that changes H(z) must also change f(z),
  and surveys test both.
- Early-universe physics (BBN, CMB) must remain consistent — e.g.,
  early dark energy that solves the Hubble tension must not spoil
  nucleosynthesis or shift z_* too much.

These checks are why the space of viable extensions is narrower than
the space of possible w(z) functions: the equations couple every
epoch to every other.

## 20. Comprehensive Synthesis

The Friedmann equations are the mathematical core of modern cosmology:
two equations governing a(t), derived exactly from GR, tested to ~1%
precision by diverse observations. They encode the competition between
expansion (kinetic) and gravity (density/pressure), with Λ providing
the current acceleration. Their solutions reproduce the observed cosmic
history from the hot Big Bang to the present. Extensions for dark
energy evolution, modified gravity, and early-universe physics are
active research areas. Evidence: THEORETICALLY DERIVED and
MULTI-OBSERVATION SUPPORTED.

## 21. Bibliography

**Books**
- Weinberg, *Gravitation and Cosmology*, 1972.
- Ryden, *Introduction to Cosmology*, 2017.
- Dodelson & Schmidt, *Modern Cosmology*, 2016.

**Original papers**
- Friedmann, A. (1922), *Z. Phys.* 10, 377; (1924), *Z. Phys.* 21, 326.
- Lemaître, G. (1927), *Ann. Soc. Sci. Bruxelles* A53, 51.
- Tolman, R. C. (1934), *Relativity, Thermodynamics, and Cosmology*.

**Reviews**
- Planck Collaboration (2020), *A&A* 641, A6.

## 22. Glossary

- **Scale factor a(t)**: universe size vs. today.
- **Hubble parameter H**: expansion rate.
- **Density parameter Ω**: density / critical density.
- **Equation of state w**: p = wρc².
- **Deceleration parameter q**: −aä/ȧ².
- **Critical density ρ_c**: 3H²/8πG.

## 23. Equation Index

| Equation | Content |
|---|---|
| H² = 8πGρ/3 − kc²/a² + Λc²/3 | First Friedmann |
| ä/a = −4πG(ρ+3p/c²)/3 + Λc²/3 | Second Friedmann |
| dρ/dt + 3H(ρ+p/c²) = 0 | Continuity |
| ρ ∝ a^{−3(1+w)} | Component scaling |
| q = (1/2)ΣΩ_i(1+3w_i) | Deceleration parameter |
| t₀ = ∫da/(aH) | Cosmic age |

## 24. Suggested Further Study

Domains 343 (FLRW), 346 (expansion history), 351 (dark energy),
354 (ΛCDM), 359 (cosmic fate).
