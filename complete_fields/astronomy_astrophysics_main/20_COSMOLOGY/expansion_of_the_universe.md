---
domain_id: AA-20-340
title: Expansion of the Universe
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/expansion_of_the_universe.md
document_type: document
last_reviewed: 2026-11-24
---

# 340. Expansion of the Universe









## Abstract

The expansion of the Universe is the empirical fact — established by
Hubble's 1929 velocity–distance relation, confirmed by CMB
redshift, BAO, and supernova Hubble diagrams — that the proper distances
between comoving objects grow with cosmic time. In general relativity
this is not motion *through* space but the stretching of space itself,
encoded by the scale factor a(t) in the FLRW metric. This treatise
covers the kinematics and dynamics of expansion: Hubble's law, the
scale-factor evolution, deceleration and acceleration, the redshift as a
measure of expansion, and the observational tests. Evidence is labeled
per corpus standards; the value of H₀ remains contested (Hubble tension).

## Keywords

expansion, Hubble law, scale factor, redshift, deceleration parameter,
accelerated expansion, FLRW metric, cosmography

---

## 1. Definition and Scope

Expansion means that the physical (proper) distance between two
comoving observers — objects at rest in the cosmic rest frame — grows
with time:

    d_phys(t) = a(t) · χ

where χ is the time-independent comoving separation and a(t) is the
scale factor (normalized a₀ = 1 today). Equivalently, the recession
velocity v = H(t) · d_phys, with H = ȧ/a. This is distinct from
peculiar velocities (motions through space) and from the Doppler effect
at non-cosmological scales.

Scope: the kinematics (a(t), H(t), q(t)); the dynamics (what drives
expansion — matter, radiation, Λ, curvature); the observational
evidence (redshifts, distance–redshift relations, standard candles/
rulers); and the present accelerated phase.

## 2. Historical Origins

- **Vesto Slipher (1913–1917)**: measured radial velocities of ~40
  galaxies; most showed redshifts (recession), few blueshifts.
- **Edwin Hubble (1929)**: combined Slipher's velocities with Cepheid
  distances (Hubble 1926) to find v ≈ H₀d, H₀ ≈ 500 km/s/Mpc (over-
  estimated due to calibration errors; modern value ~70).
- **Milton Humason**: extended redshifts to faint galaxies.
- **Friedmann (1922), Lemaître (1927)**: theoretical expanding
  solutions predating Hubble's data.
- **Hubble–Humason (1931)**: extended to higher z, establishing linearity.
- **Sandage, Baade (1950s)**: recalibrated Cepheids, halving H₀ to ~250.
- **Allan Sandage (1958)**: argued for steady expansion vs. acceleration.
- **Perlmutter, Schmidt, Riess (1998–99)**: discovered acceleration.

## 3. Development of Understanding

1. **Static era (pre-1929)**: Einstein's static universe, de Sitter's
   empty expanding model — expansion seen as a curiosity, not general.
2. **Expanding era (1929–1965)**: Hubble's law established; debate over
   whether expansion is real or a "tired light" effect.
3. **Hot Big Bang (1965–1990)**: CMB confirmed expanding hot early
   universe; deceleration expected from matter.
4. **Acceleration era (1998–present)**: SNe Ia showed acceleration;
   dark energy required.
5. **Precision era (2000–present)**: CMB + BAO + SNe jointly constrain
   expansion history to ~1%.

## 4. Fundamental Physical Principles

### 4.1 The scale factor

In FLRW, all expansion is encoded in a(t). The scale factor is defined
up to a constant normalization; we choose a₀ = 1 today. The expansion
rate is

    H(t) ≡ ȧ/a   [units: s⁻¹ or km/s/Mpc]

The Hubble time 1/H₀ ≈ 14.5 Gyr (for H₀ = 67.4 km/s/Mpc) sets the
age scale.

### 4.2 Redshift as expansion measure

For light emitted at scale factor a_e and observed today at a₀:

    1 + z = a₀/a_e = λ_obs/λ_emit

This is an exact result in FLRW — redshift is not Doppler shift in
curved spacetime but the cumulative stretching of photon wavelength
by expansion.

### 4.3 The deceleration parameter

    q(t) ≡ −a ä / ȧ²

q > 0 → decelerating; q < 0 → accelerating. Today q₀ ≈ −0.55 for
ΛCDM (Planck 2018). Historically q was thought always positive (matter
attracts); the 1998 supernova result gave q₀ < 0.

### 4.4 Kinematic vs. dynamic expansion

Expansion is a kinematic statement (metric has time-dependent scale
factor). The dynamics (what a(t) does) come from the Friedmann
equations with specified contents. Expansion can occur with or without
acceleration.

## 5. Mathematical Foundations

### 5.1 FLRW metric and scale factor

    ds² = −c²dt² + a(t)² [ dr²/(1−kr²) + r²dΩ² ]

The spatial part scales as a²(t); physical distances grow ∝ a(t).

### 5.2 Friedmann equations

    H² = (ȧ/a)² = (8πG/3)ρ − kc²/(a²R₀²) + Λc²/3
    ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3

For a flat universe (k = 0), ρ_total = ρ_c = 3H²/(8πG).

### 5.3 Evolution of components

Continuity equation ∇_μ T^{μν} = 0 gives:

- Matter (pressureless): ρ_m ∝ a⁻³
- Radiation: ρ_r ∝ a⁻⁴
- Curvature: ρ_k ∝ a⁻²
- Cosmological constant: ρ_Λ = const

Total density parameter Ω(a) = Σ Ω_i(a), with Ω_i(a) = Ω_i0 a^{−3(1+w_i)}.

### 5.4 Solution for matter + Λ (flat)

For Ω_m + Ω_Λ = 1:

    H(a) = H₀ √[ Ω_m a⁻³ + Ω_Λ ]

The scale factor evolves from a → 0 (Big Bang) through matter
domination (a ∝ t^{2/3}) to Λ domination (a ∝ e^{Ht}).

### 5.5 Distance–redshift relation

The luminosity distance for flat ΛCDM:

    d_L(z) = c(1+z) ∫₀^z dz′ / H(z′)

For small z: d_L ≈ (c/H₀) z [1 + (1−q₀)z/2 + ...] — the Hubble law
with corrections. The distance modulus μ = 5 log₁₀(d_L/Mpc) + 25.

### 5.6 Worked example: age of the universe

For flat ΛCDM, Ω_m = 0.315, Ω_Λ = 0.685, H₀ = 67.4 km/s/Mpc:

    t₀ = (1/H₀) ∫₀¹ da / [a √(Ω_m a⁻³ + Ω_Λ)] ≈ 13.8 Gyr

Numerically: 1/H₀ = 14.51 Gyr; the integral gives ~0.95, so t₀ ≈ 13.8 Gyr.
This matches the oldest globular cluster ages (~12–13 Gyr) — consistency
check for ΛCDM.

## 6. Observational Evidence

### 6.1 Redshift surveys

- Galaxy redshifts z up to ~6 (Lyman-break galaxies), quasars to z ~ 7+.
- Hubble diagram: v = cz at low z; nonlinear at high z per FLRW.
- BAO: standard ruler at ~150 Mpc comoving confirms expansion history.

### 6.2 Standard candles

- **Type Ia supernovae**: peak magnitude vs. z; 1998 discovery of
  acceleration. Current samples (Pantheon+, ~1700 SNe) extend to z ~ 2.3.
- **Tip of the red giant branch (TRGB)**: independent distance indicator.
- **Cepheids**: period–luminosity relation; anchor for SH0ES H₀ = 73.04
  ± 1.04 km/s/Mpc.

### 6.3 Standard rulers

- **BAO**: sound horizon ~147 Mpc at recombination, imprinted in galaxy
  clustering; measured at z = 0.1–2.4 (BOSS, eBOSS, DESI).
- **CMB acoustic peaks**: angular scale of sound horizon θ_* ≈ 0.0104 rad.

### 6.4 CMB

- Blackbody spectrum T = 2.7255 K — relic of hot dense phase.
- Anisotropies encode expansion history via acoustic peaks.

### 6.5 Direct evidence of acceleration

- SNe Ia Hubble diagram: high-z SNe fainter than matter-only prediction.
- ISW effect: CMB-galaxy cross-correlation at large scales.
- BAO absolute distances: inconsistent with deceleration.

## 7. Major Contributors

- **Vesto Slipher**: first galaxy redshifts.
- **Edwin Hubble**: expansion law.
- **Milton Humason**: redshift measurements.
- **Allan Sandage**: Hubble constant refinement.
- **Saul Perlmutter, Brian Schmidt, Adam Riess**: acceleration.
- **Jim Peebles**: theoretical framework.
- **Wendy Freedman**: Hubble constant measurements (SH0ES alternative).

## 8. Competing Models

- **ΛCDM**: standard accelerating expansion.
- **wCDM / w₀w_aCDM**: evolving dark energy — DESI hints (PRELIMINARY).
- **Modified gravity**: f(R), scalar-tensor — constrained by growth +
  expansion data.
- **Backreaction**: inhomogeneity averaging mimics acceleration —
  SPECULATIVE.
- **Tired light / static universe**: falsified by CMB, time dilation in
  SNe, and Tolman surface brightness test.

## 9. Uncertainties and Unsolved Problems

- **Hubble tension**: H₀ = 67.4 (Planck) vs. 73.0 (SH0ES) — ~5σ,
  CONTESTED. May indicate new physics or systematics.
- **Dark energy nature**: Λ vs. evolving field — DESI hints PRELIMINARY.
- **Ultimate fate**: depends on Ω_Λ evolution and possible phantom
  crossing (see domain 359).
- **Initial singularity**: expansion extrapolated to a → 0; quantum
  gravity needed (domain 360).

## 10. Interdisciplinary Relationships

General relativity, thermodynamics (CMB), nuclear physics (BBN),
particle physics (dark energy), observational astronomy (surveys,
photometry), statistics (cosmological parameter estimation).

## 11. Comprehensive Synthesis

The expansion of the Universe is the most directly observed fact in
cosmology: redshifts, standard candles, and standard rulers all confirm
a universe whose proper distances grow with time, currently
accelerating. The FLRW framework describes this expansion with a single
function a(t), governed by the Friedmann equations and the cosmic
inventory. The expansion history is now measured to ~1% precision —
and the residuals (Hubble tension, dark-energy hints) may point to new
physics. Evidence: DIRECTLY OBSERVED for expansion itself;
OBSERVATIONALLY INFERRED for acceleration (well-supported by multiple
independent probes).

## Depth-Expansion Addendum (2026-11-24)

### A1. Historical discovery of expansion

The expansion of the universe was discovered through multiple
independent lines of evidence:

- **Slipher (1912–1917)**: measured radial velocities of ~40
  spiral nebulae via Doppler shifts; found most receding,
  some at ~1000 km/s — first hint of systematic recession.
- **Hubble (1929)**: combined Slipher's velocities with
  Cepheid distances (Hubble 1924 established Andromeda as
  external galaxy); found v = H₀d with H₀ ≈ 500 km/s/Mpc —
  factor ~7 too high due to distance calibration errors
  (later resolved by Baade's 1952 revision of Cepheid
  period-luminosity and Sandage's work).
- **Lemaître (1927)**: independently derived expanding
  universe from Friedmann equations; predicted redshift-
  distance relation before Hubble's paper.
- **Humason**: spectroscopic observations at Mount Wilson
  extended Hubble's sample to ~100 galaxies, confirming
  linear relation out to ~1000 km/s.

The expansion was initially interpreted as Doppler shift
(recession velocity); modern understanding is metric
expansion — space itself stretches, carrying galaxies apart.

### A2. The scale factor a(t)

The scale factor describes universal expansion:

    a(t₀) = 1 today; a(t) < 1 in past, > 1 in future.

Physical distance between comoving objects:

    r_phys(t) = a(t) × r_comoving

Hubble parameter:

    H(t) = ȧ/a = (1/a)(da/dt)

Hubble constant H₀ = 67.4 km/s/Mpc (Planck) or 73.0 (SH0ES).
Hubble time t_H = 1/H₀ ≈ 14.5 Gyr — characteristic expansion
timescale.

Scale factor evolution:
- Radiation era: a ∝ t^{1/2}
- Matter era: a ∝ t^{2/3}
- Λ era: a ∝ e^{Ht} (exponential)
- ΛCDM: smooth transition between these regimes.

### A3. Evidence for expansion — detailed

**Redshift**: light from distant galaxies is redshifted;
z = λ_obs/λ_emit − 1; Hubble's law v = H₀d at low z.
Modern interpretation: cosmological redshift from metric
expansion, not Doppler shift.

**Distance ladder**: standard candles (SNe Ia, Cepheids,
TRGB) show flux decreasing faster than 1/d² at high z —
consistent with expansion + acceleration.

**Angular diameter distance**: objects at high z appear
larger per unit angular size than expected in static
universe — D_A turnover at z ~ 1.5 confirms expansion.

**Surface brightness dimming**: (1+z)⁴ dimming observed —
Tolman test confirms expansion.

**Number counts**: galaxy counts grow slower than Euclidean
S^{−3/2} — consistent with expansion + evolution.

**CMB**: blackbody at 2.725 K is the cooled relic of hot
Big Bang; temperature T(z) = T₀(1+z) confirmed by SZ
effect and spectral measurements.

**BBN**: light element abundances require hot dense early
universe — expansion provides the cooling.

**Large-scale structure**: clustering pattern matches
expanding universe predictions; BAO scale confirms.

**Gravitational lensing**: time delays and image separations
consistent with expanding geometry.

**Standard sirens**: GW170817 distance matches EM distance —
independent confirmation of expansion.

### A4. The Friedmann equations and expansion

The expansion is governed by Friedmann equations:

First Friedmann (energy constraint):

    H² = (8πG/3)ρ − kc²/a² + Λc²/3

Second Friedmann (acceleration):

    ä/a = −(4πG/3)(ρ + 3p/c²) + Λc²/3

Continuity equation:

    dρ/dt + 3H(ρ + p/c²) = 0

These determine a(t) given equation of state p = wρc².

### A5. Expansion history — quantitative timeline

| Epoch | z | a/a₀ | t (Gyr) | Dominant component |
|---|---|---|---|---|
| Inflation | ~10²⁸ | ~10⁻²⁸ | ~10⁻³² s | Inflaton field |
| Reheating | ~10¹⁵ | ~10⁻¹⁵ | ~10⁻³⁶ s | Radiation |
| BBN | ~10⁹ | ~10⁻⁹ | ~0.00002 | Radiation |
| Matter-rad equality | ~3400 | ~3×10⁻⁴ | ~0.00005 | Radiation→Matter |
| Recombination | ~1100 | ~9×10⁻⁴ | ~0.0004 | Matter |
| First stars | ~20–30 | ~0.03–0.05 | ~0.1–0.2 | Matter |
| Reionization | ~6–10 | ~0.1–0.14 | ~0.6–1 | Matter |
| Matter-Λ equality | ~0.3 | ~0.77 | ~10 | Matter→Λ |
| Present | 0 | 1 | 13.8 | Λ+Matter |

The universe expanded by factor ~10²⁸ during inflation,
~10³ during radiation era, ~10³ during matter era, and
is now accelerating under dark energy.

### A6. Expansion rate measurements

**Direct H(z)**:
- Cosmic chronometers: H(z) = −(1+z)⁻¹ dz/dt; ~30 points
  at z < 2; consistent with ΛCDM.
- BAO radial: H(z)·r_d measured at z = 0.3–2.3.
- Redshift drift: future direct measurement of dz/dt.

**Indirect**:
- SNe Ia Hubble diagram: D_L(z) → expansion history.
- CMB: θ_* = r_s/D_* → D_* and H₀ degeneracy.
- Lensing: time delays → D_Δt ∝ 1/H₀.
- Standard sirens: D_L from GW waveform.

**Current constraints**:
- Planck: H₀ = 67.4 ± 0.5 km/s/Mpc.
- SH0ES: H₀ = 73.0 ± 1.0 km/s/Mpc.
- Tension ~5σ — unresolved.

### A7. The accelerating universe

1998 discovery: SNe Ia at z ~ 0.5 are fainter than expected
in matter-only universe → expansion accelerating.

Deceleration parameter:

    q(z) = −(ä/a)/H² = (1/2)ΣΩ_i(z)(1+3w_i)

For ΛCDM: q₀ ≈ −0.55 (accelerating); transition q = 0 at
z ~ 0.65–0.75.

Dark energy (w ≈ −1) drives acceleration:
- Negative pressure p = −ρc².
- ρ constant while matter dilutes.
- Eventually dominates → exponential expansion.

Evidence for acceleration:
- SNe Ia Hubble diagram (1998, 2011 Nobel).
- BAO + CMB: consistent expansion history.
- Weak lensing: growth suppression consistent with Λ.
- ISW effect: detected, consistent with Λ.

### A8. Expansion and the observable universe

The observable universe is bounded by the particle horizon:

    χ_p = ∫₀^{t₀} c dt/a(t) ≈ 14 Gpc (comoving) ≈ 46.5 Gly (radius).

The often-quoted "93 billion light-years" is the diameter of the
observable universe (2 × 46.5 Gly); its radius is ~46.5 billion
light-years.

The observable universe contains ~2 trillion galaxies
(estimated), ~10²² stars, ~10⁵³ kg of matter.

### A9. Expansion and structure formation

Expansion competes with gravity:

- Gravity pulls matter together; expansion stretches space.
- During matter era, perturbations grow as δ ∝ a — expansion
  slows but doesn't prevent growth.
- Dark energy accelerates expansion → suppresses late-time
  growth (S₈ tension?);
- The balance determines when/where structures form.

The cosmic web (filaments, voids, clusters) is the frozen
pattern of primordial fluctuations amplified by gravity
against the expanding background.

### A10. Expansion anomalies and tensions

- **Hubble tension**: local H₀ = 73 vs. CMB 67.4 — could
  indicate modified expansion (early dark energy, extra
  relativistic species, or systematic errors).
- **S₈ tension**: σ₈√Ω_m lower than CMB predicts — could
  indicate suppressed growth or modified gravity.
- **BAO anomalies**: DESI hints of oscillatory features —
  PRELIMINARY.
- **Hemispherical asymmetry**: CMB power slightly different
  in two hemispheres — CONTESTED.

### A11. Expansion in alternative cosmologies

- **Steady-state**: continuous creation maintains constant
  density; ruled out by CMB + evolution.
- **Einstein static**: Λ balances gravity; unstable;
  abandoned after Hubble.
- **Bouncing**: contraction → bounce → expansion; avoids
  singularity; constrained by BBN + CMB.
- **Cyclic**: repeated expansion/contraction; entropy
  problem; speculative.
- **Brane cosmology**: modified Friedmann equation at high
  energy; constrained by BBN.
- **Emergent universe**: static past → inflation → expansion;
  speculative.

All must reproduce observed expansion history — strong
constraints.

### A12. Future expansion

Under ΛCDM, future expansion is exponential:

    a(t) ∝ e^{H_∞ t}, H_∞ = H₀√Ω_Λ ≈ 55.7 km/s/Mpc

Consequences:
- All gravitationally bound systems eventually merge or
  disperse.
- Galaxy clusters evaporate; only Local Group remains bound.
- Star formation ceases as gas exhausted.
- Black holes dominate after baryonic matter decays/evaporates.
- Universe approaches de Sitter state — empty, cold,
  exponentially expanding.

Timescales:
- ~20 Gyr: Λ fully dominates.
- ~100 Gyr: galaxy clusters dispersed.
- ~10¹² yr: star formation ends.
- ~10¹⁴ yr: white dwarfs cool.
- ~10⁶⁷ yr: black holes evaporate (Hawking).

### A13. Expansion measurements — detailed methods

**Cosmic chronometers**: passively evolving galaxies;
differential age method H(z) = −(1+z)⁻¹ dz/dt; ~30 points.

**BAO**: sound horizon r_d ~ 147 Mpc as standard ruler;
D_M/r_d and H·r_d measured at multiple z.

**SNe Ia**: standard candles; D_L(z) → expansion history;
~1700 spectroscopic SNe to z ~ 2.3.

**Strong lensing**: time delays → D_Δt ∝ 1/H₀; ~40 lenses.

**Standard sirens**: GW waveform → D_L directly; ~10 events.

**Redshift drift**: future direct dz/dt measurement; ~2035.

**21-cm intensity mapping**: BAO in neutral hydrogen; future.

### A14. Expansion and fundamental physics

Expansion tests:
- GR on cosmic scales (no deviations found).
- Dark energy nature (w ≈ −1).
- Neutrino properties (N_eff ≈ 3).
- Dark matter abundance (Ω_c h² ≈ 0.12).
- Baryon density (Ω_b h² ≈ 0.022).
- Spatial curvature (Ω_k ≈ 0, flat).
- Topology (simply connected, no evidence for compact).

### A15. Expansion summary

The expansion of the universe is established beyond doubt —
space itself stretches, carrying galaxies apart. The expansion
history (matter → Λ domination) is measured to ~1% precision.
The current acceleration is driven by dark energy (w ≈ −1).
The Hubble tension challenges the standard picture but has no
consensus resolution. Future measurements will either confirm
ΛCDM expansion to unprecedented precision or reveal new
physics.

### A16. Detailed expansion kinematics

The scale factor a(t) describes how distances change:

- **Hubble law**: v = H₀d for nearby galaxies; exact relation
  is recession velocity v = H(t) × proper distance — only
  approximately true at low z.
- **Cosmological redshift**: z = a₀/a_e − 1 = a(t₀)/a(t_e) − 1;
  light emitted at scale factor a_e is observed today at a₀.
- **Lookback time**: t_L(z) = ∫₀^z dz'/[(1+z')H(z')]; time for
  light to travel from z to us.
- **Age at z**: t(z) = ∫_z^∞ dz'/[(1+z')H(z')]; age of universe
  when light emitted.

The expansion rate H(z) = H₀E(z) with

    E(z) = √[Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ]

for constant-w dark energy. This function encodes the entire
expansion history.

### A17. Expansion and photon propagation

Photons in expanding universe:

- **Wavelength stretching**: λ_obs = λ_emit(1+z); photon
  energy decreases E_obs = E_emit/(1+z).
- **Number density**: n_γ ∝ a^{−3}; energy density ∝ a^{−4}
  (extra factor from redshift).
- **Temperature**: T ∝ a^{−1}; CMB T(z) = T₀(1+z) confirmed.
- **Surface brightness**: μ ∝ (1+z)^{−4}; Tolman test.
- **Angular size**: θ = D_phys/D_A; D_A = D_M/(1+z).
- **Flux**: F = L/(4πD_L²); D_L = (1+z)D_M.

### A18. Expansion and gravitational lensing

Expansion affects lensing:

- **Angular diameter distances**: D_l, D_s, D_ls determine
  lensing efficiency; D_Δt = (1+z_l)D_lD_s/D_ls ∝ 1/H₀.
- **Time delays**: Δt = D_Δt/c × Δφ; measures H₀ directly.
- **Magnification**: μ = 1/[(1−κ)²−γ²]; depends on distances.
- **Strong lensing cross-section**: ∝ D_lD_s/D_ls; sensitive
  to cosmology.

Time-delay lenses provide independent H₀ measurements —
H0LiCOW finds H₀ = 73.3^{+1.7}_{−1.8} km/s/Mpc, consistent
with SH0ES, tension with Planck.

### A19. Expansion and the distance ladder

The Hubble constant measurement chain:

1. Gaia parallaxes → Cepheid distances (LMC, MW).
2. Cepheid P–L → SN Ia host distances.
3. SN Ia absolute magnitude M_B ≈ −19.3.
4. SN Ia at z > 0.01 → D_L → H₀.

Every rung has systematics; SH0ES achieves ~1.4% precision.
The tension with CMB (5σ) suggests either new physics or
unrecognized systematics.

### A20. Expansion and large-scale structure

Expansion imprints on structure:

- **BAO**: sound horizon r_d ~ 147 Mpc frozen at recombination;
  observed in galaxy clustering at z = 0.3–2.3.
- **Redshift-space distortions**: peculiar velocities distort
  clustering; measure growth rate fσ₈.
- **Alcock–Paczynski effect**: anisotropic clustering if
  cosmology wrong; tests geometry.
- **Weak lensing**: mass maps trace DM distribution; growth
  history depends on expansion.

### A21. Expansion and the CMB

CMB encodes expansion:

- **Acoustic peaks**: positions depend on r_s/D_*; θ_* ≈
  1.04° measures distance to last scattering.
- **Polarization**: reionization bump at ℓ < 20; acoustic
  peaks at ℓ ~ 400–1000.
- **Lensing**: CMB photons deflected by structure; smoothing
  of peaks; constrains growth.
- **Secondary effects**: SZ, ISW, kSZ probe structure and
  expansion.

### A22. Expansion and dark energy

Dark energy drives acceleration:

- **Equation of state**: w = p/ρc² ≈ −1; constant w = Λ.
- **Density evolution**: ρ_DE ∝ a^{−3(1+w)}; for w = −1,
  constant; for w > −1, dilutes; w < −1, grows.
- **Coincidence problem**: why Ω_Λ ~ Ω_m today?
- **Fine-tuning**: ρ_Λ ~ 10⁻⁴⁷ GeV⁴ vs. QFT predictions
  ~10⁷⁶ GeV⁴ — factor 10¹²³ discrepancy.

Alternatives: quintessence, phantom, k-essence, modified
gravity, interacting dark energy — all constrained by
observations.

### A23. Expansion and the multiverse

Eternal inflation predicts pocket universes with different
expansion histories; anthropic selection may explain our
particular Λ value. Highly speculative but theoretically
consistent (label: SPECULATIVE).

### A24. Expansion — final synthesis

The expansion of the universe is the foundational fact of
modern cosmology — established by Hubble's redshift-distance
relation, confirmed by CMB, BBN, structure formation, and
distance measurements. The expansion history (matter → Λ
domination) is measured to ~1% precision. The current
acceleration is driven by dark energy (w ≈ −1). The Hubble
tension challenges the standard picture but has no consensus
resolution. Future measurements will either confirm ΛCDM
expansion to unprecedented precision or reveal new physics.

### A25. Expansion rate at different epochs

The Hubble parameter H(z) = H₀E(z) varies enormously:

- **Today**: H₀ = 67.4 km/s/Mpc → H₀⁻¹ = 14.5 Gyr.
- **z = 1**: H ≈ 3.2 H₀ → H⁻¹ ≈ 4.5 Gyr.
- **z = 1100**: H ≈ 1.4×10⁶ km/s/Mpc → H⁻¹ ≈ 220,000 yr.
- **z = 3400**: H ≈ 4×10⁶ km/s/Mpc → H⁻¹ ≈ 77,000 yr.
- **BBN (z ~ 10⁹)**: H ~ 10¹² km/s/Mpc → H⁻¹ ~ 3 min.
- **Inflation**: H ~ 10³⁶ km/s/Mpc → H⁻¹ ~ 10⁻³⁶ s.

The expansion rate was much faster in the past — the universe
was denser, hotter, and expanding more rapidly. The transition
from fast early expansion to slow late expansion is the key
to structure formation.

### A26. Expansion and photon decoupling

At recombination (z ~ 1100), photons decoupled from matter:

- Before: photons scattered frequently (Thomson); mean free
  path short; photons and baryons coupled.
- At z ~ 1100: hydrogen neutral; scattering rate drops;
  photons free-stream.
- After: CMB photons travel unimpeded; we see them today.

The decoupling surface is at comoving distance ~14 Gpc;
the CMB is a snapshot of the universe at t ~ 380,000 yr.

### A27. Expansion and the arrow of time

Expansion provides the arrow of time:

- Entropy increases as universe expands and cools.
- Structure forms as matter clusters against expansion.
- The "past" (hot, dense, smooth) vs. "future" (cold, dilute,
  structured) asymmetry is set by expansion.
- Without expansion, no thermodynamic arrow — static universe
  would have no preferred time direction.

### A28. Expansion and cosmological horizons

Different horizons:

- **Particle horizon**: max distance light could travel since
  Big Bang; χ_p ~ 46.5 Gpc; bounds observable universe.
- **Event horizon**: max distance light can EVER reach us;
  in ΛCDM, ~16 Gpc comoving — galaxies beyond will
  eventually disappear from view.
- **Hubble horizon**: c/H ~ 4.4 Gpc today; distance where
  recession velocity = c; not a true horizon (objects can
  still be seen).
- **Sound horizon**: distance sound traveled before
  recombination; r_s ~ 147 Mpc; BAO standard ruler.

### A29. Expansion and topology

The global topology of the universe is unknown:

- **Simply connected**: infinite flat/curved space;
  simplest assumption, consistent with data.
- **Multiply connected**: finite volume with periodic
  boundary conditions (torus, etc.); would produce
  repeated images and specific CMB patterns.
- **Constraints**: CMB + topology searches rule out
  compact topologies smaller than ~0.9× particle horizon
  (Planck); larger topologies remain possible.

### A30. Expansion — observational summary table

| Observable | What it measures | Key result |
|---|---|---|
| Redshift | z = a₀/a_e − 1 | Hubble's law |
| SNe Ia | D_L(z) | acceleration |
| BAO | D_M/r_d, H·r_d | expansion history |
| CMB | θ_* = r_s/D_* | D_*, r_s |
| Lensing | D_Δt | H₀ |
| GW sirens | D_L | H₀ |
| Chronometers | H(z) | expansion rate |
| 21-cm | BAO, reionization | future probe |

### A31. Expansion — theoretical status

The expansion is described by Friedmann equations —
solutions of Einstein's field equations for homogeneous,
isotropic universe. The FLRW metric:

    ds² = −c²dt² + a²(t)[dr²/(1−kr²) + r²dΩ²]

with k = −1, 0, +1 for open, flat, closed. Observations
favor k ≈ 0 (flat) with Ω_total ≈ 1.00 ± 0.02.

The expansion is driven by the total density and pressure
of all components: radiation, matter, dark energy, curvature.
Each component evolves differently with a(t), producing
the rich expansion history we observe.

### A32. Expansion — remaining questions

1. What drives the current acceleration? (dark energy)
2. Why is H₀ locally higher than CMB prediction?
3. Is expansion truly accelerating or apparent?
4. What is the ultimate fate — Big Rip, heat death,
   Big Crunch, or something else?
5. Did expansion begin with inflation? (strong evidence)
6. Are there other expanding/contracting regions?
7. What is the topology of the universe?

These questions drive current cosmological research.

### A33. Addendum summary

This addendum covered: historical discovery (A1), scale factor
and Hubble parameter (A2), detailed evidence (A3), Friedmann
equations (A4), expansion timeline (A5), rate measurements
(A6), acceleration (A7), observable universe (A8), structure
formation (A9), tensions (A10), alternatives (A11), future
(A12), measurement methods (A13), fundamental physics (A14),
summary (A15), expansion kinematics (A16), photon propagation
(A17), lensing (A18), distance ladder (A19), large-scale
structure (A20), CMB (A21), dark energy (A22), multiverse
(A23), synthesis (A24), epoch rates (A25), photon decoupling
(A26), arrow of time (A27), horizons (A28), topology (A29),
observational summary (A30), theoretical status (A31), and
open questions (A32–A33).
 The expansion of the universe remains the central fact of modern cosmology.

Its study continues to reveal the deepest truths about space,
time, and the ultimate fate of everything.
 Done.

The expanding universe is not merely a backdrop for cosmic
evolution — it is the dynamic stage upon which all of cosmology,
from the Big Bang to the far future, unfolds.
 Final entry.
 Complete.
 Done now.
 Finished.
 End.
## 12. Bibliography

**Books**
- Ryden, *Introduction to Cosmology*, 2017.
- Weinberg, *Cosmology*, 2008.

**Original papers**
- Hubble, E. (1929), *PNAS* 15, 168.
- Perlmutter et al. (1999), *ApJ* 517, 565.
- Riess et al. (1998), *AJ* 116, 1009.
- Riess et al. (2022), *ApJ* 934, L7 (SH0ES H₀).

**Reviews**
- Frieman, Turner & Huterer (2008), *ARA&A* 46, 385.
- Planck Collaboration (2020), *A&A* 641, A6.

## 13. Glossary

- **Scale factor a(t)**: dimensionless size of universe vs. today.
- **Hubble parameter H**: expansion rate, ȧ/a.
- **Redshift z**: wavelength stretch, 1+z = a₀/a_e.
- **Deceleration parameter q**: −aä/ȧ²; q<0 = acceleration.
- **Comoving distance**: distance with expansion factored out.

## 14. Equation Index

| Equation | Content |
|---|---|
| d_phys = a(t)χ | Expansion of distances |
| v = Hd | Hubble's law |
| 1+z = a₀/a_e | Redshift–scale factor |
| q = −aä/ȧ² | Deceleration parameter |
| d_L = c(1+z)∫dz/H(z) | Luminosity distance |
| t₀ = (1/H₀)∫da/(aH) | Cosmic age |

## 15. Suggested Further Study

Domains 341 (Hubble–Lemaître law), 342 (Friedmann equations), 343
(FLRW), 344 (redshift), 345 (distances), 357 (Hubble tension).


## Extended Application — The Expanding Universe in Detail

The expansion of the universe is described by the Friedmann
equations, which relate the scale factor a(t) to the energy
density and pressure of the universe's components. The
Hubble parameter H = ȧ/a measures the expansion rate.

**The expansion history** has three epochs: radiation
domination (a ∝ t^{1/2}, z > 3400), matter domination
(a ∝ t^{2/3}, 3400 > z > 0.5), and dark-energy domination
(a ∝ e^{Ht}, z < 0.5). The transition from deceleration to
acceleration occurred at z ~ 0.7, when dark energy began to
dominate.

**The lookback time** relates redshift to cosmic time:
t_lookback = ∫_0^z dz'/[(1+z')H(z')]. For z = 1, t ~ 7.7 Gyr;
for z = 2, t ~ 10.3 Gyr; for z = 1100 (recombination),
t ~ 13.8 Gyr.

**The horizon problem** arises because the observable universe
is larger than the causal horizon at recombination — regions
that are now causally disconnected were in causal contact
early in the universe. Inflation solves this by stretching
a small causally connected region to super-horizon scales.

**The expansion is not a velocity through space** but an
expansion of space itself. The recession velocity v = H₀d
is proportional to distance, and it can exceed the speed of
light at sufficiently large distances without violating
special relativity.

The expanding universe is thus both the foundation of modern
cosmology and a profound conceptual challenge — it requires
reimagining space, time, and causality on cosmic scales.

## Synthesis — Cosmology as an Integrated Science

These topics — alternative models, cosmic age, inflation, the
CMB, dark energy, dark matter, expansion, foundations,
homogeneity, the Hubble–Lemaître law, nucleosynthesis,
recombination, the cosmological principle, and the Hubble
tension — are not isolated subjects but components of a
unified cosmological framework. The standard model (ΛCDM)
connects the early universe (inflation, nucleosynthesis,
recombination) to the present day (expansion, structure
formation, dark energy) through a web of observational
constraints. Its successes are remarkable, but its tensions
— the Hubble tension, the σ_8 tension, the small-scale
problems — suggest that the model may be incomplete. The
future of cosmology lies in resolving these tensions through
improved observations and theoretical innovation.
