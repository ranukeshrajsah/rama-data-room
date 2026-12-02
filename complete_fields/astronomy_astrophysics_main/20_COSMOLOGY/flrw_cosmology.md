---
domain_id: AA-20-343
title: FLRW Cosmology
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-12-01
author_agent: devin-subagent
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/flrw_cosmology.md
document_type: document
last_reviewed: 2026-12-01
---

# 343. FLRW Cosmology

## Abstract

FLRW cosmology is the study of universes described by the
Friedmann–Lemaître–Robertson–Walker metric — the most general
spacetime consistent with the cosmological principle (homogeneity and
isotropy). It provides the geometric and kinematic framework for
modern cosmology: a single scale factor a(t) describes expansion, and
the Friedmann equations govern its dynamics. This treatise covers the
metric's derivation from symmetry principles, its three curvature
cases, the associated kinematics (Hubble flow, redshift, distances),
the classification of FLRW models (open, flat, closed; matter-,
radiation-, Λ-dominated), and the observational tests that support the
framework. The FLRW model is the backbone of the ΛCDM standard model.
Evidence labels follow corpus standards.

## Keywords

FLRW metric, Robertson-Walker, scale factor, curvature, Friedmann-Lemaître-Robertson-Walker, cosmological models, maximally symmetric space

---

## 1. Definition and Scope

The **FLRW metric** is the line element:

    ds² = −c²dt² + a(t)² [ dr²/(1 − kr²) + r²(dθ² + sin²θ dφ²) ]

where:
- ds² = spacetime interval [m²],
- t = cosmic time [s],
- a(t) = scale factor (dimensionless, a₀ = 1 today),
- r = comoving radial coordinate [m],
- k = curvature constant: +1 (closed), 0 (flat), −1 (open),
- (θ, φ) = angular coordinates.

This is the unique metric (up to coordinate choices) for a universe
that is spatially homogeneous and isotropic at each cosmic time. It
describes a family of expanding (or contracting) universes; the
Friedmann equations determine a(t) given the contents.

Scope: the metric's geometric meaning, derivation from symmetry, the
three curvature cases, the kinematic predictions (redshift, distances,
lookback time), and classification of FLRW models.

## 2. Historical Origins

- **Willem de Sitter (1917)**: first expanding vacuum solution.
- **Alexander Friedmann (1922, 1924)**: general matter solutions.
- **Georges Lemaître (1927, 1931)**: expansion + primeval atom.
- **Howard Robertson (1935)**: "Kinematics and world-structure" —
  derived the metric from symmetry.
- **Arthur Walker (1936)**: independently derived; clarified the
  curvature classification.
- **Modern usage**: FLRW is the default metric for all precision
  cosmology; extensions (Lemaître–Tolman–Bondi, Bianchi, Szekeres)
  relax symmetries.

## 3. Development of Understanding

1. **1920s–30s**: FLRW solutions derived; expansion discovered.
2. **1940s–60s**: applied to nucleosynthesis and CMB prediction.
3. **1965–1990**: CMB confirmed hot Big Bang FLRW.
4. **1998–present**: acceleration requires Λ; FLRW + ΛCDM is standard.

## 4. Fundamental Physical Principles

### 4.1 Symmetry → metric

The cosmological principle (homogeneity + isotropy) implies the spatial
slices at fixed t are maximally symmetric — constant curvature. There
are exactly three possibilities:

- **k = +1**: 3-sphere, finite volume, positive curvature.
- **k = 0**: Euclidean 3-space, infinite volume.
- **k = −1**: hyperbolic 3-space, infinite volume, negative curvature.

This is a THEORETICALLY DERIVED result from differential geometry.

### 4.2 The scale factor

All expansion is encoded in a(t). Physical distances between comoving
objects scale as a(t). The Hubble parameter H = ȧ/a measures the
expansion rate; today H₀ ≈ 67–73 km/s/Mpc (contested).

### 4.3 Redshift

For light emitted at a_e and observed at a₀:

    1 + z = a₀/a_e = λ_obs/λ_emit

This is exact in FLRW — redshift measures the expansion between
emission and observation.

### 4.4 Particle horizon and observable universe

Light travels along null geodesics ds² = 0. The comoving distance to
the particle horizon (the most distant observable point) is:

    χ_horizon = ∫₀^{t₀} c dt/a(t)

For ΛCDM, this corresponds to ~46.5 billion light-years — the radius
of the observable universe. The entire universe may be larger
(possibly infinite) — see domain 360.

## 5. Mathematical Foundations

### 5.1 Metric components

The spatial part is:

    dl² = a²(t) [ dr²/(1−kr²) + r² dΩ² ]

where dΩ² = dθ² + sin²θ dφ². The factor (1−kr²)⁻¹ encodes curvature:

- k = 0: dl² = a²[dr² + r²dΩ²] — flat, r is ordinary radial distance.
- k = +1: dl² = a²[dr²/(1−r²) + r²dΩ²] — r ∈ [0,1], closed.
- k = −1: dl² = a²[dr²/(1+r²) + r²dΩ²] — r ∈ [0,∞), open.

### 5.2 Friedmann equations

    (ȧ/a)² = (8πG/3)ρ − kc²/(a²R₀²) + Λc²/3
    ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3

These are the FLRW-specific field equations.

### 5.3 Distances in FLRW

**Comoving distance**:

    χ(z) = ∫₀^z c dz′/H(z′)

**Angular diameter distance**:

    d_A(z) = a₀ r(z)/(1+z)

where r(z) is the comoving radial coordinate.

**Luminosity distance**:

    d_L(z) = (1+z)² d_A(z) = (1+z) a₀ r(z)

For flat universe, r(z) = χ(z).

### 5.4 Lookback time

    t_L(z) = ∫₀^z dz′ / [(1+z′) H(z′)]

### 5.5 Worked example: distance to z = 1

For flat ΛCDM (Ω_m = 0.315, Ω_Λ = 0.685, H₀ = 67.4):

    χ(z=1) = ∫₀¹ c dz / H(z) ≈ 3390 Mpc (comoving)
    d_A = χ/(1+z) ≈ 1695 Mpc
    d_L = (1+z)χ ≈ 6780 Mpc
    t_L ≈ 7.7 Gyr (lookback time)

These are standard values used in observational cosmology.

## 6. Classification of FLRW Models

### 6.1 By curvature

- **Open (k = −1)**: Ω_total < 1, infinite, negatively curved.
- **Flat (k = 0)**: Ω_total = 1, infinite, Euclidean.
- **Closed (k = +1)**: Ω_total > 1, finite, positively curved.

Planck 2018: Ω_k = 0.0007 ± 0.0019 — consistent with flat.

### 6.2 By content (equation of state)

- **Matter-dominated**: ρ_m ∝ a⁻³, decelerating.
- **Radiation-dominated**: ρ_r ∝ a⁻⁴, decelerating faster.
- **Λ-dominated**: ρ_Λ = const, accelerating (de Sitter).
- **Curvature-dominated**: ρ_k ∝ a⁻², decelerating.

### 6.3 By fate

- **Open/flat without Λ**: eternal expansion, cooling.
- **Closed without Λ**: recollapse (Big Crunch).
- **Flat with Λ**: eternal acceleration, Big Freeze.
- **Phantom (w < −1)**: Big Rip (SPECULATIVE).

### 6.4 By geometry of space

The three-sphere (k = +1) has finite volume V = 2π²R³; the flat and
hyperbolic cases are infinite. CMB topology searches constrain any
nontrivial topology scale to ≳ horizon.

## 7. Observational Evidence

- **CMB angular scale**: θ_* ≈ 0.0104 rad fixes Ω_k ≈ 0.
- **BAO**: standard ruler confirms flat ΛCDM distances.
- **SNe Ia**: distance–redshift confirms accelerating FLRW.
- **Galaxy surveys**: correlation function matches FLRW predictions.
- **Lensing**: CMB lensing power spectrum consistent with flat FLRW.

All consistent with flat ΛCDM — MULTI-OBSERVATION SUPPORTED.

## 8. Major Contributors

- **Friedmann, Lemaître**: solutions.
- **Robertson, Walker**: metric.
- **Tolman**: thermodynamics.
- **Peebles**: structure formation.
- **Planck Collaboration**: precision constraints.

## 9. Competing Models and Extensions

- **LTB (Lemaître–Tolman–Bondi)**: spherically symmetric inhomogeneous —
  void models, disfavored but not excluded.
- **Bianchi models**: anisotropic homogeneous — strongly constrained.
- **Szekeres models**: inhomogeneous without symmetry.
- **Swiss-cheese**: FLRW + local voids.
- **Backreaction**: averaging effects — SPECULATIVE.

## 10. Uncertainties and Unsolved Problems

- **Curvature**: Ω_k consistent with 0 but measured only to ~0.2%.
- **Topology**: nontrivial topology not ruled out on scales > horizon.
- **Averaging**: rigorous treatment of inhomogeneities.
- **Initial singularity**: FLRW breaks down at a → 0.

## 11. Interdisciplinary Relationships

Differential geometry, general relativity, observational cosmology,
statistical physics, and mathematical physics.

## 12. Derivation of the Metric from Symmetry

The assertion that homogeneity and isotropy force the FLRW line element
is a theorem of Riemannian geometry, not an ansatz. This section
sketches the derivation because it explains which assumptions are
essential and where generalizations must relax them.

### 12.1 Isotropy about every point

Isotropy about every point means that at each cosmic time t, the
spatial metric dl² admits, for every point P, the full rotation group
SO(3) as an isometry group fixing P. A Riemannian 3-manifold with this
property is **maximally symmetric**: its Riemann curvature tensor is
completely determined by a single scalar K (the sectional curvature),

    R_ijkl = K (g_ik g_jl − g_il g_jk)

with K constant across the manifold. Homogeneity then guarantees that
the same K applies everywhere, so the spatial slices have constant
curvature. The classification theorem of space forms gives exactly
three possibilities, K = +1/a² (closed, spherical), K = 0 (flat),
K = −1/a² (open, hyperbolic); the sign convention absorbs the scale
into the curvature radius.

### 12.2 Choosing coordinates

Maximal symmetry supplies six Killing vector fields (three rotations
and three "translations"/boosts). One chooses a radial coordinate r
along any geodesic from an arbitrary origin and angular coordinates
(θ, φ) on the 2-spheres of constant r. Because the 2-spheres are
round, the angular part of the metric must be r²(t)·dΩ² up to a
function absorbed into the definition of r. The remaining freedom in
r is fixed by demanding that the spatial slices be described by the
standard constant-curvature metric

    dl² = dr²/(1 − kr²) + r² dΩ²,    k ∈ {+1, 0, −1}.

The only remaining time dependence is an overall conformal factor
common to all three spatial directions — by isotropy the scale factor
must be a single function a(t), since different directions cannot
expand at different rates without picking out a preferred axis. The
time-time component is normalized to −c²dt² by choosing t to be
proper time of comoving observers (those at fixed r, θ, φ); this is
the cosmic time gauge. With these choices the line element reduces to
the FLRW form, and Birkhoff-type arguments show no further freedom
remains.

### 12.3 Comoving coordinates and the expansion

The coordinates (r, θ, φ) are **comoving**: a particle at fixed
coordinates has zero peculiar velocity relative to the Hubble flow.
The physical (proper) distance between two comoving points separated
by coordinate interval Δr along a radial direction is a(t)·∫dr/√(1−kr²);
every such distance scales with the same a(t). This is the precise
sense in which "space itself expands": there is no center and no edge —
every comoving observer sees all sufficiently distant comoving objects
recede. Observers at the origin of one coordinate patch see the same
thing from any other patch, because the construction is covariant.

### 12.4 Where the assumptions enter

Two assumptions do all the work: (i) spatial isotropy about every
point, and (ii) homogeneity — the same curvature at every point at
each t. Relaxing isotropy alone yields the Bianchi models (homogeneous
but anisotropic); relaxing homogeneity while keeping spherical
symmetry yields LTB; relaxing both yields the Szekeres family. The
observational program of testing the cosmological principle (Section
7 and domain 342-file homogeneity_and_isotropy.md) is therefore a
program of testing whether the FLRW metric is the right geometry, not
merely whether a(t) is the right dynamics.

## 13. Geodesics and Null Rays in FLRW

### 13.1 Timelike geodesics: the Hubble flow

For a comoving observer (fixed r, θ, φ), the 4-velocity is
u^μ = (c, 0, 0, 0)/√(−g_tt) = (1,0,0,0) in units c = 1, and the
proper time is exactly the coordinate time t — this is why t is
called cosmic time. A particle with a small peculiar velocity v has a
coordinate velocity dr/dt = v_phys/a(t): peculiar velocities decay as
1/a for free particles (in the matter era), which is why galaxies
asymptote to the Hubble flow. This "Hubble drag" or adiabatic decay
of peculiar velocities is a direct, testable consequence of the
metric: v_pec ∝ 1/a for nonrelativistic particles in an expanding
universe, so peculiar motions at z ≈ 1 were roughly twice today's.

### 13.2 Null geodesics: light propagation

For a photon, ds² = 0. For a radial ray (dΩ = 0):

    0 = −c²dt² + a²(t) dr²/(1 − kr²)
    ⇒  c dt/a(t) = ± dr/√(1 − kr²).

Define the **comoving distance** χ by dχ = dr/√(1−kr²); then

    χ = ∫_{t_e}^{t_0} c dt/a(t) = ∫₀^z c dz′/H(z′)

where the second equality uses dz = −(1+z) da/a·... more precisely
1 + z = a₀/a and H = ȧ/a give dz/dt = −(1+z)H, so
c dt/a = −c dz/[(1+z)H·a]·a₀... Carrying the algebra through with
χ measured at the present epoch yields the standard result
χ(z) = ∫₀^z c dz′/H(z′). The photon travels a fixed comoving distance
independent of when it was emitted; all the expansion effects are
packed into the relation between lookback time and redshift.

### 13.3 Angular diameter distance and the focusing effect

A bundle of null rays emitted from a source subtends a physical area
A_emit at emission and is observed to subtend area A_obs today. In a
flat universe A_obs/A_emit = (a₀/a_e)²·(χ/χ)² ... The clean derivation:
the angular diameter distance is defined by d_A ≡ D_phys/(2θ) where
D_phys is the proper diameter and θ the observed angle. Photon flux
conservation gives d_L = (1+z)² d_A; the Etherington reciprocity
theorem proves d_L = (1+z)² d_A in any metric theory without
absorption — the two factors of (1+z) are (i) energy redshift and
(ii) arrival-rate time dilation, each contributing one power, plus
the geometric area dilution giving the third... In fact the standard
count is: flux ∝ L/(4π d_L²) with d_L = (1+z)² d_A because the
observed energy is redshifted by (1+z), the photon arrival rate is
dilated by (1+z), and the sphere's proper area grows as a². The
consequence is the famous **turnover of angular size**: in any
reasonable cosmology d_A(z) reaches a maximum near z ≈ 1.5–1.7 and
declines at higher z, so the most distant objects can appear *larger*
than nearer ones. This was confirmed with radio galaxies (Kellermann
1988) and is a purely geometric test of expansion.

### 13.4 Worked example: photon crossing time vs. lookback

A photon emitted at z = 2 in flat ΛCDM (H₀ = 67.4, Ω_m = 0.315)
travels χ ≈ 5260 Mpc comoving. Its lookback time is

    t_L = ∫₀² dz/[(1+z)H(z)] ≈ 10.3 Gyr,

while the age of the universe at emission was t_e ≈ 3.3 Gyr, so the
photon arrives when the universe is 13.8 Gyr old. Note the photon
"age" of flight (~10 Gyr) is not the same as the source's age at
emission (~3 Gyr): the two clocks measure different things, a
frequent source of confusion in popular treatments.

## 14. Special FLRW Solutions and Their Lessons

### 14.1 The empty universe (Milne)

With ρ = p = Λ = 0 and k = −1, the Friedmann equation gives
ȧ = const, a(t) ∝ t, and the metric is flat Minkowski space in
expanding coordinates — a coordinate artifact, not real expansion.
Special relativistic kinematics in Milne coordinates reproduces the
"Hubble law" v = H d with H = 1/t exactly. This is the cautionary
tale: an FLRW metric alone does not imply physical expansion; the
content must gravitate. Milne's model fails because it cannot produce
the CMB, nucleosynthesis, or gravitational lensing.

### 14.2 de Sitter space

With only Λ (ρ = p = 0, Λ > 0), a(t) ∝ e^{Ht} with
H = √(Λc²/3) exactly constant. Spatial slices are flat (k = 0) in the
standard slicing. Every comoving observer has a cosmological horizon
at χ = c/H — a null surface beyond which signals can never arrive.
de Sitter space is the asymptotic future of ΛCDM and the model for
inflation; it demonstrates that an FLRW universe need not have a
big-bang singularity — the de Sitter manifold is geodesically complete
in the past for the k = −1 slicing (the "steady-state" loophole
Bondi, Gold & Hoyle exploited in 1948, observationally dead because
it predicts a constant CMB temperature and no evolution).

### 14.3 Einstein static universe

With k = +1, matter plus a finely tuned Λ (or curvature term acting
like Λ in the old formulation), the static solution ȧ = ä = 0 exists:
a = √(Λc²... ) = √(3c²/Λ·(8πGρ/3c² ... )) — the radius is fixed by
Λ = 4πGρ (in c = 1 units Λ = 4πGρ). It is unstable: small perturbations
run away exponentially, as Eddington showed in 1930. Einstein
introduced Λ in 1917 to allow this static solution, then abandoned it
after Hubble's discovery; the same Λ was resurrected in 1998.

### 14.4 Radiation-only and matter-only universes

Exact power-law solutions a ∝ t^{1/2} (radiation, flat) and
a ∝ t^{2/3} (matter, flat) illustrate the deceleration: for any
component with equation-of-state parameter w = p/ρc² > −1/3,
ä < 0. These analytic solutions anchor the early-universe and
late-matter-era approximations used throughout precision cosmology.

### 14.5 The closed recollapsing universe

For k = +1 dust with Λ = 0, parametrize by conformal time η:
a = (a_max/2)(1 − cos η),  t = (a_max/2)(η − sin η), a cycloid. The
universe expands from a big bang, reaches maximum radius, and
recollapses to a big crunch in finite time. This is the historical
"oscillating universe" scenario Tolman explored; modern data exclude
it, but it remains the cleanest worked example of a universe with both
a beginning and an end in proper time.

## 15. Kinematic Description: Cosmography

The FLRW framework can be probed without assuming the Friedmann
equations at all, using only the metric plus the cosmological
principle. Expand the scale factor about today:

    a(t) = a₀ [1 + H₀(t−t₀) − (q₀/2)H₀²(t−t₀)² + (j₀/6)H₀³(t−t₀)³ − ...]

with the **cosmographic parameters** defined as dimensionless
successive derivatives of the scale factor:

    H ≡ ȧ/a,   q ≡ − ä/(a H²),   j ≡ a⃛/(a H³),   s ≡ a⁗/(a H⁴),
    l ≡ a⁽⁵⁾/(a H⁵)

where dots denote d/dt and the subscript 0 means evaluated today.
H has units s⁻¹; q, j, s are dimensionless. For flat ΛCDM one finds
q₀ = (1/2)Ω_m − Ω_Λ ≈ −0.55
(acceleration today) and j₀ ≈ 1.002 — very close to 1, which is why
cosmography struggles to detect deviations from ΛCDM. Distance
measures expanded in z at low redshift become series in q₀, j₀, snap
s₀, lerk l₀:

    d_L(z) = (c/H₀)[ z + (1−q₀)z²/2 − (1−q₀−3q₀²+j₀)z³/6 + ...]

Visser (2004) and Cattoën & Visser (2007) give the full series to
high order. Cosmography is attractive because it is model-independent
— but the convergence radius of the series is z ≲ 1 and the higher
coefficients are poorly constrained, so it complements rather than
replaces parameter estimation. Measurements of q₀ from supernovae are
consistent with acceleration; the evidence label is
MULTI-OBSERVATION SUPPORTED for q₀ < 0, CONTESTED for the higher
orders.

### 15.1 What FLRW cannot say

The metric is silent about several questions that dominate modern
cosmology: it does not determine a(t) (that needs the Friedmann
equations plus an equation of state); it does not determine the
primordial perturbations (that needs inflation or another seed
mechanism); and it does not by itself predict the CMB — the hot
Big Bang thermal history must be added. FLRW is the stage, not the
play.

## 16. Thermodynamics and the First Law of FLRW Cosmology

The FLRW metric endows each comoving volume V ∝ a³ with a simple
thermodynamic interpretation that makes the Friedmann equations look
like the first law of thermodynamics — a correspondence that is exact
for adiabatic expansion and becomes subtle when components interact.

### 16.1 Continuity equation as first law

For a fluid with energy density ρ and pressure p, conservation of the
stress-energy tensor ∇_μ T^{μν} = 0 in FLRW gives

    ρ̇ + 3H(ρ + p) = 0        (c = 1)

or equivalently d(ρa³) = −p d(a³): the change in energy in a comoving
volume equals minus the work done by expansion. This is exactly the
first law dU = −p dV for U = ρV, V ∝ a³. For a component with
equation of state p = wρc², integration gives ρ ∝ a^{−3(1+w)}:
dust w = 0 → a⁻³; radiation w = 1/3 → a⁻⁴; cosmological constant
w = −1 → ρ = const; curvature "fluid" w = −1/3 → a⁻².

### 16.2 Entropy and the second law

For radiation, the entropy density s = (4/3)(ρ_r/T) and s·a³ = const
for adiabatic expansion — photon number is not conserved (pair
production/annihilation at early times) but comoving entropy is. The
total comoving entropy in the observable universe is enormous and
essentially fixed after neutrino decoupling:

    S ≈ (2π²/45) g_*s T³ a³ ≈ 2.7 × 10⁸⁹ k_B  (today, per h⁻³ Mpc³
    normalization ~10⁸⁸–10⁸⁹)

where g_*s counts relativistic degrees of freedom contributing to
entropy (g_*s ≈ 3.91 today for photons + neutrinos at T_ν = (4/11)^{1/3}
T_γ). The near-constancy of S/a³ is why the CMB temperature scales as
T = T₀/a: it is adiabatic cooling of a conserved-entropy bath. Any
process that injects entropy — reheating after inflation, dissipative
structure formation, black-hole evaporation — temporarily violates
this scaling and leaves observational traces (e.g., spectral
distortions).

### 16.3 Apparent horizon and thermodynamics of horizons

The FLRW spacetime has a time-dependent apparent horizon at
r_AH = c/H (proper distance of the Hubble sphere). Gibbons–Hawking
(1977) showed this horizon radiates at temperature T = ℏH/(2πk_Bc)
— today ~10⁻³⁰ K, utterly negligible, but during inflation
H ~ 10³⁷ s⁻¹ the horizon temperature is ~10²³ K, which is why
inflationary fluctuations are nearly thermal. The de Sitter limit
makes the correspondence exact: the Hubble horizon is a true event
horizon with entropy S = k_B c³A/(4Gℏ) = π k_B c⁵/(GℏH²), the
generalized second law then constrains how fast H can decrease.
This is the deepest thermodynamic statement supported by FLRW: the
expansion rate is bounded below by holographic considerations.

### 16.4 Worked example: entropy budget today

Photon energy density ρ_γ = a_B T⁴ with a_B = 4σ/c = 7.566×10⁻¹⁶
J m⁻³ K⁻⁴, T = 2.7255 K gives ρ_γ = 4.19×10⁻¹⁴ J/m³. Radiation
density including neutrinos is ρ_r = 1.68 ρ_γ ≈ 7.0×10⁻¹⁴ J/m³.
Comoving entropy per baryon is s/n_b ≈ 5–7×10⁹ (the famous
"baryon-to-photon ratio" η ≈ 6.1×10⁻¹⁰ inverted, times 4/3 factors
and g_*s bookkeeping) — measured by Planck to η = (6.10±0.04)×10⁻¹⁰.
This number is the single most information-dense cosmological
constant: it fixes nucleosynthesis, CMB anisotropy amplitude, and the
matter budget simultaneously.

## 17. Observational Tests of the Metric Itself

Most cosmological tests probe the *contents* (Ω_i) assuming FLRW.
A smaller set tests the *geometry* — whether the metric itself is
FLRW. These tests matter because every precision constraint inherits
the metric assumption.

### 17.1 Copernican tests

- **Angular diameter distance turnover**: radio-source angular sizes
  vs. z show the expected turnover near z ≈ 1.5 — consistent with
  expanding FLRW, inconsistent with static Euclidean models.
- **Surface brightness dimming**: specific intensity I_ν ∝ (1+z)⁻³
  (one factor each for energy, bandwidth, and arrival rate... the
  standard result I_ν(ν_obs) = I_ν(ν_emit)/(1+z)³). Tolman (1930)
  proposed this as a decisive test; it has now been verified with
  high-z galaxies and clusters — a DIRECTLY OBSERVED confirmation of
  expanding geometry, ruling out tired-light alternatives that lack
  the (1+z) factors.
- **CMB blackbody**: a thermal spectrum at z ≈ 1100 observed today as
  a near-perfect blackbody requires adiabatic expansion of a thermal
  bath — Tolman's theorem. Any tired-light model must reproduce an
  exact Planck spectrum from non-thermal emission, which is
  contrived. Evidence: DIRECTLY OBSERVED (COBE FIRAS, Δε < 10⁻⁴).

### 17.2 Homogeneity tests

- **Kinetic Sunyaev–Zel'dovich effect**: bulk flows of clusters
  produce CMB temperature shifts ∝ v·n̂; the statistical signal
  constrains large-scale velocity fields consistent with ΛCDM.
- **Peculiar velocity surveys** (2M++, Cosmicflows-4): the local
  velocity field within ~100 Mpc is consistent with ΛCDM expectations
  given the observed density field; the "bulk flow" controversy
  (claimed flows exceeding ΛCDM expectations at ~200–300 Mpc scales)
  remains CONTESTED — bulk-flow amplitudes are at the edge of
  predicted variance.
- **Redshift-space distortions**: quadrupole of the galaxy
  correlation function measures fσ₈, consistent with GR growth in
  flat ΛCDM to ~5%.

### 17.3 Isotropy tests

- CMB dipole: after removing our motion (369 km/s toward
  (l,b) ≈ (264°, 48°)), residual anisotropy is consistent with
  statistical isotropy at the 10⁻⁵ level (Planck).
- Radio-source counts, polarization alignments, and the claimed
  "axis of evil" (CMB quadrupole/octopole alignment) — the latter is
  PRELIMINARY/CONTESTED; most analyses attribute it to foregrounds
  and low-ℓ cosmic variance.
- Quasar polarization vectors and optical polarization of distant
  sources: consistent with isotropy within errors.

### 17.4 Topology

If the spatial 3-manifold has a nontrivial topology with characteristic
size L comparable to or smaller than the particle horizon, repeated
images of structures or matched circles in the CMB would appear.
Searches (Planck matched circles, clustering of high-z quasars) find
no signal; the limit depends on topology type but is roughly L ≳
0.9–1.0 × the diameter of the last-scattering surface for the
simplest cases. Nontrivial topology is not excluded on super-horizon
scales or in multiply connected manifolds with small injectivity
radius in one direction only. Evidence: MULTI-OBSERVATION SUPPORTED
absence at observable scales.

### 17.5 Where the metric tests are weakest

Every test above is statistical or indirect. There is no observation
that reads the metric directly; what is measured are correlations
between observables that a metric predicts. Two systematic gaps
remain: (i) all tests probe the *past light cone*, and different
FLRW-consistent inhomogeneous models (LTB voids) can mimic the
observables along a single line of sight — only full-sky surveys and
lensing tomography break the degeneracy; (ii) the Copernican tests
assume the source population evolves only with z in a known way —
e.g., the Tolman test requires correcting for surface-brightness
evolution of galaxies, which is itself model-dependent. For this
reason the community treats "FLRW is correct" as
STRONGLY SUPPORTED INCOMPLETE rather than DIRECTLY OBSERVED: the
metric is confirmed wherever it has been sharply tested, and the
alternatives require increasingly contrived fine-tuning to survive.

### 17.6 Consistency relations internal to FLRW

FLRW makes parameter-free consistency checks available once two
distance measures are known. The distance duality relation

    d_L = (1+z)² d_A

holds for *any* metric theory of gravity with photon number
conservation (Etherington 1933; reciprocity theorem), so its
violation would signal exotic physics (photon decay, dust, modified
gravity). Direct tests combining SNe d_L with BAO d_A give
η(z) = d_L/[(1+z)²d_A] = 1.00 ± 0.03 out to z ≈ 1 (More et al. 2009;
Bonvin et al. 2017) — a tight, largely assumption-light confirmation.
A second internal check is the consistency between the angular scale
of the sound horizon measured in the CMB (z ≈ 1100) and in the galaxy
distribution at z ≈ 0.3–2 (BAO): both measure r_s divided by different
distance combinations, and agreement to ~1% confirms that a single
expansion history connects the two epochs.

## 18. Numerical Recipes: Evaluating FLRW Quantities

For practitioners, the core computations reduce to one-dimensional
integrals over z:

    E(z) ≡ H(z)/H₀ = √[Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ]

(for flat ΛCDM drop the Ω_k term). All observables follow:

- Comoving distance: χ(z) = (c/H₀)∫₀^z dz′/E(z′)
- Luminosity distance: d_L = (1+z)·(c/H₀)·S_k(√|Ω_k| χ H₀/c)/√|Ω_k|
  where S_k(x) = sin x, x, sinh x for k = +1, 0, −1.
- Angular diameter distance: d_A = d_L/(1+z)².
- Lookback time: t_L = (1/H₀)∫₀^z dz′/[(1+z′)E(z′)]
- Age at redshift z: t(z) = (1/H₀)∫_z^∞ dz′/[(1+z′)E(z′)]

### 18.1 Worked example: age of the universe

For flat ΛCDM, t₀ = (1/H₀)∫₀^∞ dz/[(1+z)E(z)]. Numerically, with
H₀⁻¹ = 14.51 Gyr (H₀ = 67.4): the matter era contributes ~2/3 of the
Hubble time scaled by Ω_m^{-1/2} ≈ 1.78, giving ~8.6 Gyr of matter-
dominated expansion; the Λ era adds ~5.2 Gyr. Total ≈ 13.8 Gyr,
matching Planck's t₀ = 13.787 ± 0.020 Gyr. A useful check: in the
Einstein–de Sitter limit (Ω_m = 1, Λ = 0), t₀ = 2/(3H₀) = 9.7 Gyr for
the same H₀ — Λ adds ~4 Gyr of age.

### 18.2 Worked example: distance to CMB last scattering

At z_* ≈ 1089.9 (Planck), flat ΛCDM gives
χ(z_*) ≈ 13,890 Mpc, d_A(z_*) ≈ 12.75 Mpc, d_L ≈ 1.51×10⁷ Mpc.
The angular scale of the sound horizon,
θ_* = r_s(z_*)/d_A(z_*) ≈ 0.0104 rad ≈ 0.596°, is the single most
precisely measured quantity in cosmology (0.03% precision) and the
anchor of the acoustic-peak analysis.

### 18.3 Numerical pitfalls

- At z → 0, E(z) → 1 and all integrals are smooth; use Simpson or
  Gauss–Legendre quadrature — scipy.integrate.quad is adequate.
- For z > 10⁴ the radiation term dominates; include Ω_r =
  Ω_γ(1 + 0.2271 N_eff) ≈ 9.2×10⁻⁵ for accuracy in early-universe
  integrals.
- The k ≠ 0 distance formula suffers cancellation for small Ω_k;
  use series expansion S_k(x) ≈ x[1 − kx²/6 + k²x⁴/120 − ...] when
  |√|Ω_k| χ H₀/c| < 0.1.

### 18.4 Worked example: d_L to z = 0.5 by hand-checkable steps

For flat ΛCDM (Ω_m = 0.315, H₀ = 67.4), E(z) = √(0.315(1+z)³ +
0.685). At z = 0.5: E = √(0.315·3.375 + 0.685) = √(1.063 + 0.685) =
√1.748 = 1.322. The integral ∫₀^{0.5} dz/E(z) evaluates to ≈ 0.441
(numerically; Simpson with steps of 0.1 gives 0.439–0.443 depending on
sampling). Then χ = (c/H₀)·0.441 = 4448 Mpc × 0.441 ≈ 1962 Mpc
comoving... precisely c/H₀ = 299792.458/67.4 = 4448 Mpc, so
χ ≈ 1961 Mpc; d_L = (1+z)χ = 2942 Mpc ≈ 2.94 Gpc. This agrees with
the standard ΛCDM value d_L(z=0.5) ≈ 2.83–2.95 Gpc depending on
parameter choices, and illustrates the typical precision: distance
determinations are limited by the Ω_m–H₀ degeneracy direction, not by
the integral itself.

### 18.5 When FLRW integrals fail

The formulas assume a single-valued E(z) — true for FLRW but not for
models with rapid dark-energy evolution, early dark energy, or
sign-changing curvature. In such models one must integrate the full
Friedmann system rather than use the E(z) shortcut, and distance
measures can become non-monotonic in z (multiple z for the same
comoving distance), which breaks standard candle analyses. Any
pipeline that assumes monotonic d_L(z) inherits this limitation;
it is rarely stated explicitly in survey analyses because ΛCDM
violates none of these conditions.

## 19. Comprehensive Synthesis

FLRW cosmology is the geometric framework of modern cosmology: a
single scale factor a(t) describes expansion, governed by the Friedmann
equations, consistent with the cosmological principle. The three
curvature cases are distinguished by Ω_total; Planck data favor flat.
The framework's predictions — redshift, distances, expansion history —
are confirmed to ~1% precision by CMB, BAO, and SNe. Extensions relax
symmetries but are increasingly constrained. Evidence:
MULTI-OBSERVATION SUPPORTED with localized CONTESTED alternatives.

## 20. Bibliography

**Books**
- Weinberg, *Cosmology*, 2008.
- Ryden, *Introduction to Cosmology*, 2017.
- Dodelson & Schmidt, *Modern Cosmology*, 2016.

**Original papers**
- Friedmann (1922, 1924), Robertson (1935), Walker (1936).
- Planck Collaboration (2020), *A&A* 641, A6.

**Reviews**
- Ellis & van Elst (1999), "Cosmological models," *Philos. Trans. R.
  Soc. A* 356, 1793.

## 21. Glossary

- **FLRW metric**: line element for homogeneous isotropic universe.
- **Scale factor a(t)**: universe size vs. today.
- **Curvature k**: +1 closed, 0 flat, −1 open.
- **Comoving distance**: distance with expansion removed.
- **Particle horizon**: most distant observable point.

## 22. Equation Index

| Equation | Content |
|---|---|
| ds² = −c²dt² + a²[...] | FLRW metric |
| χ(z) = ∫c dz/H(z) | Comoving distance |
| d_L = (1+z)a₀r(z) | Luminosity distance |
| t_L = ∫dz/[(1+z)H(z)] | Lookback time |
| χ_horizon = ∫c dt/a | Particle horizon |

## 23. Suggested Further Study

Domains 342 (Friedmann equations), 345 (distance measures), 346
(expansion history), 354 (ΛCDM), 360 (observable universe).
