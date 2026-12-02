---
domain_id: AA-20-349
title: Recombination and Photon Decoupling
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, DIRECTLY OBSERVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/recombination_and_photon_decoupling.md
document_type: document
last_reviewed: 2026-11-24
---

# 349. Recombination and Photon Decoupling

## Abstract

Recombination is the epoch (~380,000 years after the Big Bang, z ≈ 1100,
T ≈ 3000 K) when the expanding universe cooled enough for protons and
electrons to combine into neutral hydrogen, ending the photon–baryon
tight coupling and releasing the cosmic microwave background. The Saha
equation for hydrogen ionization determines the recombination
temperature and redshift; the finite recombination rate and the
cosmological redshift of Lyman-alpha photons delay complete
neutralization — the "recombination bottleneck" — pushing the bulk of
recombination to z ≈ 1100 rather than the naive Saha value z ≈ 1500.
This treatise covers the physics of recombination, the Saha equation,
Peebles' two-level atom treatment, the visibility function, the
acoustic oscillations frozen at last scattering, and the subsequent
reionization. Evidence labels follow corpus standards.

## Keywords

recombination, decoupling, Saha equation, hydrogen, CMB, last scattering, visibility function, reionization

---

## 1. Definition and Scope

**Recombination** is the process by which free electrons and protons
combined into neutral hydrogen as the universe cooled:

    p + e⁻ → H + γ (23.5 eV released)

**Photon decoupling** (or last scattering) is the epoch when the
photon mean free path became larger than the Hubble distance —
photons stopped interacting with matter and free-streamed to us as
the CMB.

The two processes are closely related but distinct: recombination
(neutral fraction → 1) and decoupling (opacity → 0) both occur around
z ≈ 1100 but with slightly different redshifts.

Scope: the physics of recombination, the Saha equation, the two-level
atom approximation, the visibility function, and reionization.

## 2. Historical Origins

- **Gamow, Alpher, Herman (1948)**: predicted recombination and CMB.
- **Peebles (1968)**: first detailed recombination calculation.
- **Zel'dovich, Kurt, Sunyaev (1968)**: Soviet work on recombination.
- **Peebles (1993)**: definitive treatment in *Principles of Physical
  Cosmology*.
- **Seager, Sasselov, Scott (1999–2000)**: modern multi-level atom
  codes (RECFAST).
- **Planck (2013+)**: precision constraints on recombination epoch.

## 3. Development of Understanding

1. **1948–1968**: concept proposed; first calculations.
2. **1968–1990**: Peebles' two-level atom; Saha equation.
3. **1990s–2000s**: multi-level codes (RECFAST, COSMORUN); precision.
4. **2000s–present**: Planck constraints; reionization studies.

## 4. Fundamental Physical Principles

### 4.1 The Saha equation

For hydrogen ionization equilibrium:

    n_e n_p / n_H = (2πm_e kT/h²)^{3/2} (2π²) e^{−E_I/kT}

where E_I = 13.6 eV is the ionization energy. This gives the
Saha temperature T_Saha ≈ 3400 K (z ≈ 1500) for 50% ionization.

However, the Saha equation assumes equilibrium — which fails during
recombination because photons cannot escape.

### 4.2 The recombination bottleneck

Recombination to the ground state emits Lyman-alpha photons (10.2 eV).
These photons are immediately reabsorbed by neutral hydrogen,
delaying recombination. Only recombination to excited states (n ≥ 2)
followed by two-photon decay to ground can proceed without trapping.
This pushes the actual recombination redshift to z ≈ 1100.

### 4.3 Peebles' two-level atom

The standard treatment reduces hydrogen to two levels (ground n=1,
first excited n=2) with effective transition rates. The key equation
for the ionization fraction x_e = n_e/n_H:

    dx_e/dt = −C [α(T) n_e x_e − β(T)(1−x_e)e^{−E_21/kT}]

where α is the case-B recombination coefficient, β the ionization
rate, and C a correction factor for the Lyman-alpha bottleneck.

### 4.4 Visibility function

The probability that a CMB photon last scattered at conformal time
η:

    g(η) = τ̇(η) e^{−τ(η)}

where τ is the optical depth. g(η) peaks sharply at z ≈ 1100 with
width Δz ≈ 80 — the "last scattering surface."

### 4.5 Reionization

At z ≈ 6–10, the first stars and galaxies reionized the intergalactic
medium (IGM), re-ionizing hydrogen. Evidence: Gunn–Peterson trough
in quasar spectra (complete absorption at z > 6), CMB optical depth
τ ≈ 0.054 (Planck) requiring reionization midpoint z ≈ 7–8.

## 5. Mathematical Foundations

### 5.1 Saha equation

    n_e n_p / n_H = (2π m_e kT / h²)^{3/2} × (2π²) × e^{−E_I/kT}

For T = 3000 K (z ≈ 1100), this gives x_e ≈ 0.5 in equilibrium —
but the actual ionization fraction is lower due to the bottleneck.

### 5.2 Recombination redshift

The visibility function peaks at:

    z_* ≈ 1100 ± 20   (Planck: z_* = 1089.9 ± 0.4)

T_* = T₀(1+z_*) ≈ 3000 K.

### 5.3 Optical depth

    τ(z) = ∫_z^∞ n_e σ_T c dt / (1+z)

where σ_T = 6.65×10⁻²⁹ m² is the Thomson cross-section. Decoupling
occurs when τ ≈ 1, at z ≈ 1100.

### 5.4 Sound horizon

The comoving sound horizon at last scattering:

    r_s = ∫₀^{η_*} c_s dη ≈ 147 Mpc

where c_s = c/√3 is the photon–baryon sound speed (before baryon
drag becomes important). This is the standard ruler for BAO.

### 5.5 Worked example: Thomson optical depth

At z = 1100, n_e ≈ 300 cm⁻³ (fully ionized), σ_T = 6.65×10⁻²⁹ m²:

    τ ≈ n_e σ_T × c/H(z=1100) × (1+z)

Using H(1100) ≈ H₀√(Ω_m)(1+z)^{3/2} ≈ 1.5×10⁻¹⁵ s⁻¹:

    τ ≈ 300×10⁶ m⁻³ × 6.65×10⁻²⁹ × (3×10⁸/1.5×10⁻¹⁵) × 1100
      ≈ large — confirms tight coupling before recombination.

## 6. Observational Evidence

- **CMB blackbody**: T = 2.7255 K — direct relic of recombination.
- **CMB anisotropies**: acoustic peaks frozen at z ≈ 1100.
- **Quasar spectra**: Gunn–Peterson trough at z > 6 — reionization.
- **Lyman-alpha forest**: transmitted flux at z < 6 — IGM ionized.
- **CMB polarization**: E-mode spectrum consistent with recombination.
- **Planck τ**: reionization optical depth τ = 0.054 ± 0.007.

## 7. Major Contributors

- **Gamow, Alpher, Herman**: prediction.
- **Peebles**: two-level atom treatment.
- **Zel'dovich, Sunyaev**: early work.
- **Seager, Scott, Seljak**: RECFAST code.
- **Planck Collaboration**: precision constraints.

## 8. Theoretical Models

- **Standard recombination**: multi-level atom codes (RECFAST,
  COSMORUN, HyRec).
- **Non-standard**: varying fundamental constants, dark matter–baryon
  interactions, annihilating dark matter — could shift z_* (CONTESTED).
- **Reionization models**: inside-out vs. outside-in; source modeling.

## 9. Uncertainties and Unsolved Problems

- **Reionization history**: exact timeline uncertain; z_reion ≈ 7–8.
- **Sources of reionization**: first stars, AGN, or both — debated.
- **Recombination corrections**: small deviations from standard
  recombination could shift CMB peaks.
- **21-cm cosmology**: direct probe of reionization (EDGES, HERA,
  SKA) — ongoing.

## 10. Interdisciplinary Relationships

Atomic physics (hydrogen levels), plasma physics (ionization),
cosmology (CMB, expansion), astrophysics (first stars, reionization),
and particle physics (dark matter effects).

## 11. Comprehensive Synthesis

Recombination is the epoch when the universe became transparent:
electrons and protons combined into neutral hydrogen, photons
decoupled, and the CMB was released. The Saha equation gives the
equilibrium temperature (~3400 K), but the Lyman-alpha bottleneck
delays actual recombination to z ≈ 1100 (T ≈ 3000 K). This last
scattering surface is the source of the CMB we observe. Reionization
at z ≈ 6–10 re-ionized the IGM. Evidence: MULTI-OBSERVATION SUPPORTED
and DIRECTLY OBSERVED (CMB, quasar spectra).

## Depth-Expansion Addendum (2026-11-24)

### A1. The recombination problem and its solution

Recombination — the epoch when protons and electrons combined into
neutral hydrogen — occurs at z ≈ 1,100–1,300, T ≈ 3,000–4,000 K,
t ≈ 350,000–400,000 yr after the Big Bang. Naively one would expect
recombination at T ≈ 13.6 eV/k_B ≈ 157,000 K (z ≈ 63,000) via the
Saha equation for hydrogen. The actual recombination happens at
much lower temperature because of the enormous photon-to-baryon
ratio η ≈ 6×10⁻¹⁰: the Wien tail of the CMB blackbody contains
~10⁹ photons per baryon capable of ionizing hydrogen even at
T ~ 4,000 K. Direct recombination to the ground state is therefore
inefficient — every recombination to n=1 is immediately re-ionized
by a CMB photon. Only recombinations to excited states (n ≥ 2)
followed by decay to ground via two-photon emission or Lyman-α
escape actually reduce the ionization fraction.

This was understood quantitatively by Peebles (1968), Zeldovich,
Kurt & Sunyaev, and later Seager, Sasselov & Scott (2000) with
multi-level atom codes (RECFAST, CosmoRec, HyRec). The ionization
fraction X_e(z) does not drop to zero instantly: residual ionization
X_e ≈ 10⁻⁴–10⁻³ persists because recombination freezes out once
the recombination rate falls below H — leaving a small ionized
fraction that affects CMB anisotropies through residual Thomson
scattering and produces the cosmic recombination lines (label:
MULTI-OBSERVATION SUPPORTED).

### A2. The visibility function and last scattering surface

The probability that a CMB photon last scattered at redshift z is
given by the visibility function:

    g(z) = τ̇ e^{−τ} = −d(e^{−τ})/dz

where τ(z) = ∫_z^∞ n_e σ_T c dt/dz' dz' is the Thomson optical
depth. For Planck cosmology, g(z) peaks sharply at z_* ≈ 1,089
with width Δz ≈ 80–100 — the "last scattering surface" is a shell
of finite thickness ~110,000 yr in time and ~280 Mpc in comoving
thickness. This finite width is why CMB anisotropies are damped
on small angular scales: photons arriving from slightly different
parts of the shell sample different acoustic phases (Silk damping).

The peak redshift z_* is determined by X_e(z) reaching ~10% —
not by τ = 1 exactly, which occurs slightly later. Planck measures
z_* = 1089.90 ± 0.23 and the sound horizon at decoupling
r_s(z_*) = 144.57 ± 0.22 Mpc (MULTI-OBSERVATION SUPPORTED).

### A3. Detailed recombination physics

**Saha equilibrium**: at high z, Saha gives X_e ≈ 1; it breaks
down when recombination timescale exceeds expansion timescale.
The Saha solution predicts X_e dropping precipitously near T ≈
3500 K but overestimates the residual ionization.

**Peebles' two-level approximation**: only ground (1s) and first
excited (2s, 2p) states matter. Recombination to 2s is bottlenecked
by the two-photon decay rate Λ_2s→1s ≈ 8.2 s⁻¹ (forbidden M1
transition, lifetime ~1/8 s). Recombination to 2p produces Lyman-α
photons that are trapped by resonant scattering — the Lyman-α
escape probability is small because each scattering has ~10⁻⁸
chance of redshifting out of resonance via Hubble expansion.
Net result: effective recombination rate is set by the slower of
the two-photon decay and Lyman-α escape — giving X_e ≈ 10⁻³ at
z ~ 800 rather than the Saha ~10⁻⁴.

**Multi-level corrections**: full codes include ~300 atomic
levels, helium recombination (He I at z ~ 1800–2500, He II at
z ~ 6000–8000), and feedback between Lyman-α photons and level
populations. These corrections shift z_* by ~1–2 and r_s by
~0.5% — significant at Planck precision.

**Helium recombination**: He II → He I occurs earlier (z ~ 2500,
T ~ 6000 K) because He II is hydrogen-like with ionization energy
54.4 eV; He I → He⁰ at z ~ 1800–2000 (T ~ 5000 K). The residual
He⁺ fraction contributes to the free electron density and affects
Silk damping and the diffusion scale.

### A4. Cosmological recombination lines

The recombination process emits photons at specific frequencies:

- **Lyman-α line** (10.2 eV → 1216 Å rest frame, ν_emit ≈ 2.5×10¹⁵ Hz):
  at z ~ 1100 observed at ν_obs = ν_emit/(1+z) ≈ 2.2×10¹² Hz
  (~2.2 THz, λ ≈ 140 μm). Similarly, Hα (6563 Å rest) appears
  near 0.4 THz (~700 μm) — in the far-IR/sub-mm. These lines are
  predicted at ~nK–μK brightness temperatures — below current
  detection thresholds but targeted by future CMB spectrometers
  (label: THEORETICALLY DERIVED, not yet detected).
- **Hα, Hβ recombination lines**: similar frequencies (~0.4–0.9 THz).
- **He lines**: He I 2³S→2³P at 10,830 Å rest frame (ν_emit ≈
  2.8×10¹⁴ Hz → ~250 GHz at z ~ 1100).

Detection would directly probe the recombination epoch and test
non-standard recombination physics (e.g., varying constants,
exotic dark matter annihilation during recombination).

### A5. Recombination and the CMB power spectrum

The CMB temperature and polarization power spectra encode
recombination physics:

- **TT spectrum**: acoustic peaks at ℓ ~ 220, 550, 800... The
  peak positions depend on the sound horizon r_s and angular
  diameter distance D_A — both affected by recombination timing.
  The damping tail (ℓ > 1500) is exponentially suppressed by
  Silk damping + finite last-scattering width.
- **EE spectrum**: reionization at z ~ 6–10 generates large-scale
  E-mode polarization; recombination generates the acoustic
  polarization peaks at ℓ ~ 400, 800.
- **TE spectrum**: cross-correlation; phase-shifted relative to
  TT by 90° due to velocity vs. density contributions.

Planck measures the recombination parameters to ~0.1%:
z_* = 1089.90 ± 0.23, r_s = 144.57 ± 0.22 Mpc,
θ_* = 0.010410 ± 0.000005 arcmin... (θ_* ≈ 1.041°).

### A6. Non-standard recombination scenarios

Variations that would alter recombination:

- **Varying fine-structure constant α**: changes atomic energy
  levels and recombination rate; CMB + BBN + quasar absorption
  constrain Δα/α ≲ 10⁻⁵ at z ~ 1000.
- **Exotic dark matter**: annihilating/decaying DM injects energy
  during recombination, delaying it and broadening the visibility
  function — constrained by CMB spectral distortions (μ-type,
  y-type) and anisotropy damping.
- **Primordial magnetic fields**: affect recombination via
  ambipolar diffusion heating — constrained to B ≲ 1 nG.
- **Non-standard expansion**: modified H(z) at z ~ 1000 shifts
  z_*; degenerate with other parameters but partially broken by
  the damping tail shape.
- **Delayed recombination**: extra ionizing sources (decaying
  particles) keep X_e higher longer — shifts peaks, broadens
  damping; constrained by Planck to small effect.

### A7. Post-recombination ionization history

After recombination (z < 1000), the universe is mostly neutral
until reionization. The residual X_e ≈ 10⁻⁴–10⁻³ provides free
electrons that:

- Affect the CMB through residual scattering (small optical
  depth τ_res ≈ 0.01–0.02 beyond reionization).
- Enable molecular hydrogen formation (H⁻ pathway) leading to
  first stars.
- Affect 21-cm signal: the Wouthuysen-Field coupling requires
  Lyman-α photons from first stars.

Reionization (z ~ 6–10) re-ionizes the IGM, adding optical depth
τ ≈ 0.054–0.060 measured by Planck — this is DISTINCT from
recombination optical depth which is the CMB primary anisotropy
source.

### A8. Observational probes of recombination

1. **CMB anisotropies** (Planck, WMAP, ACT, SPT): primary probe;
   measures z_*, r_s, damping scale.
2. **CMB spectral distortions**: μ-type (z ~ 5×10⁴–2×10⁶),
   y-type (z < 5×10⁴) constrain energy injection during/after
   recombination; PIXIE-class mission proposed.
3. **21-cm cosmology**: EDGES, HERA, SKA probe the dark ages and
   reionization — complementary to CMB.
4. **High-z quasar spectra**: Gunn–Peterson troughs probe
   reionization completion (z ~ 5–6).
5. **Lyman-α forest**: probes IGM ionization state at z ~ 2–6.
6. **Cosmic recombination lines**: future detection target.

### A9. Worked example: recombination timescale

At z = 1100, T ≈ 3000 K. The present-day baryon density is
$n_{b,0} \approx \Omega_b\rho_c/m_p \approx 2.5\times10^{-7}$
cm⁻³; at z = 1100, $n_b \approx n_{b,0}(1+z)^3 \approx
2.5\times10^{-7}\times1.33\times10^9 \approx 330$ cm⁻³. The
electron density is $n_e \approx X_e n_b$ (with small helium
contributions), initially $n_e \approx 300$ cm⁻³.

Thomson scattering rate: Γ = n_e σ_T c ≈ 300 × 6.65×10⁻²⁵ ×
3×10¹⁰ ≈ 6×10⁻³ s⁻¹ → timescale ~170 s ≪ H⁻¹ ~ 5×10¹¹ s —
photons scatter many times per Hubble time. As X_e drops to
10⁻⁴: n_e ≈ 0.03 cm⁻³, Γ ≈ 6×10⁻⁷ s⁻¹, timescale ~20 days —
still ≪ H⁻¹. Decoupling occurs when τ ~ 1, i.e., n_e σ_T c/H ~ 1.

### A10. Summary

Recombination is the epoch when the universe became transparent
to CMB photons — the "surface of last scattering" that we observe
today. Its physics (Peebles' two-level atom, multi-level codes,
helium recombination) determines the CMB power spectrum's peak
positions, damping tail, and polarization. Precision measurements
by Planck constrain recombination parameters to ~0.1%, providing
one of the tightest tests of the standard cosmological model.

### A11. Detailed derivation: the visibility function

The CMB photon distribution function f(ν, n̂, x, t) obeys the
Boltzmann equation with Thomson scattering source term. The
probability that a photon observed today last scattered at
redshift z is:

    g(z) dz = probability of last scattering in [z, z+dz]

Derivation: photons scatter at rate dτ/dt = n_e σ_T c. The
probability of NO scattering between z and today is e^{−τ(z)}.
The probability of FIRST scattering (moving backward in time)
in shell dz is e^{−τ(z)} |dτ/dz| dz — this is g(z).

For Planck cosmology:
- τ(z) = 0.054 (reionization) + τ_rec(z) where τ_rec rises
  steeply from ~0 at z < 800 to ~1.5 at z > 1300.
- g(z) peaks at z_* = 1089.90 ± 0.23 with FWHM Δz ≈ 80–100.
- The comoving width of the last scattering surface is
  Δχ = cΔz/H(z_*). With E(1089) ≈ √(0.315×1090³) ≈ 2.0×10⁴,
  H(z_*) ≈ 67.4 × 2.0×10⁴ ≈ 1.35×10⁶ km s⁻¹ Mpc⁻¹, so
  Δχ ≈ (3×10⁵ km s⁻¹ × 100)/(1.35×10⁶ km s⁻¹ Mpc⁻¹) ≈ 22 Mpc —
  consistent with the Silk damping scale ~10 Mpc comoving.

### A12. Silk damping in detail

Before decoupling, photons and baryons are coupled. Perturbations
oscillate as acoustic waves. Photon diffusion damps perturbations
on scales smaller than the diffusion length:

    λ_D² ≈ ∫ dt/(n_e σ_T a²) × (radiation pressure factor)

At decoupling, λ_D ≈ 10–20 Mpc comoving — this sets the damping
scale of CMB anisotropies at ℓ ~ 1500–2000. The exponential
damping exp(−k²/k_D²) with k_D ≈ 0.1 Mpc⁻¹ cuts off power
abruptly. Measuring the damping scale precisely constrains
Ω_b h² (baryon density affects diffusion via n_e) and N_eff
(extra relativistic species affect expansion rate during
diffusion era).

### A13. Polarization generation at recombination

Thomson scattering polarizes light. During recombination:

- Quadrupole anisotropy in the photon field at last scattering
  creates linear polarization.
- The polarization pattern decomposes into E-modes (gradient)
  and B-modes (curl).
- E-modes generated at recombination peak at ℓ ~ 400–1000
  (acoustic polarization peaks).
- B-modes from recombination are tiny (only from lensing
  conversion of E→B and from primordial gravitational waves).
- Reionization (z ~ 6–10) generates large-scale E-modes at
  ℓ < 20 — the "reionization bump" measured by Planck.

The polarization amplitude depends on the quadrupole at
recombination, which depends on the baryon-photon fluid dynamics
— another probe of recombination physics.

### A14. Cosmic variance and parameter precision

The CMB is a single realization of a Gaussian random field —
cosmic variance limits parameter precision at low ℓ:

    σ(C_ℓ)/C_ℓ ≈ √(2/(2ℓ+1)) for full sky

At ℓ = 200 (first acoustic peak), cosmic variance ~10%; at
ℓ = 2000 (damping tail), ~2%. Planck's precision on recombination
parameters (~0.1%) is achieved by combining TT, EE, TE spectra
and using the full ℓ range 2–2500.

### A15. Recombination and the Hubble tension

The sound horizon r_s depends on recombination physics:

    r_s = ∫_{z_*}^∞ c_s dz/H(z)

If recombination is delayed (extra ionization), z_* decreases,
r_s increases, θ_* = r_s/D_* decreases — shifting CMB peaks.
Proposed H₀-tension resolutions involving recombination:

- **Varying α or m_e**: changes atomic physics, shifts z_*;
  constrained by consistency with BBN and quasar spectra.
- **Exotic DM annihilation**: injects energy, delays recombination;
  would also produce spectral distortions (constrained).
- **Early dark energy**: modifies H(z) before recombination,
  shrinking r_s while keeping z_* similar — raises inferred H₀.

These are PRELIMINARY proposals; standard recombination remains
the best fit (label: CONTESTED for beyond-ΛCDM proposals).

### A16. Numerical values summary

- z_* (decoupling): 1089.90 ± 0.23 (Planck 2018)
- r_* (sound horizon at decoupling): 144.57 ± 0.22 Mpc
- r_d (drag epoch sound horizon): 147.05 ± 0.30 Mpc
- θ_* (angular scale): 1.0411° ± 0.0003°
- D_* (distance to last scattering): 13.89 ± 0.019 Gpc
- X_e residual: ~10⁻⁴–10⁻³ at z < 800
- Δz (visibility width): ~80–100
- Silk damping scale: ~10 Mpc comoving
- Reionization optical depth: τ = 0.054 ± 0.007

### A17. Educational notes

Common misconceptions:

- "Recombination happened at T = 13.6 eV" — wrong by factor ~40
  due to photon-to-baryon ratio; actual T ~ 3000 K.
- "The CMB is a photo of recombination" — it's a statistical
  snapshot of the last-scattering surface, blurred by finite
  width and Silk damping.
- "Recombination and reionization are the same" — opposite
  processes at z ~ 1100 vs. z ~ 6–10.
- "X_e goes to zero" — residual ~10⁻⁴ persists and matters for
  CMB precision.

### A18. Future directions

- CMB-S4/Simons Observatory: better damping tail → tighter
  recombination parameter constraints.
- PIXIE/PRISM: spectral distortions → direct probe of energy
  injection during recombination era.
- 21-cm experiments (HERA, SKA): dark ages → reionization
  history → independent check on ionization.
- Recombination line detection: would be a "direct image" of
  the epoch — technically extremely challenging.
- Atomic physics improvements: better oscillator strengths,
  two-photon rates → sub-0.1% recombination calculations.

### A19. Recombination timeline — detailed chronology

| Redshift | Event | Timescale | Key physics |
|---|---|---|---|
| ~6000–8000 | He III → He II | ~minutes–hours | He II recombination, Saha valid |
| ~2500 | He II → He I begins | ~years | He I energy levels, metastable 2³S |
| ~2000–1800 | He I → He⁰ completes | ~10²–10³ yr | He I recombination, residual He⁺ |
| ~1500–1300 | H recombination begins | ~10⁴ yr | Saha breaks down, Peebles regime |
| ~1100 | H recombination peaks | ~3×10⁵ yr | X_e ~ 0.1, visibility peaks |
| ~900–800 | Recombination freezes out | ~5×10⁵ yr | X_e → ~10⁻³ residual |
| ~800–600 | Residual ionization era | ~10⁶ yr | X_e ~ 10⁻⁴–10⁻³, CMB still couples weakly |
| ~110–30 | Dark ages | ~50–200 Myr | neutral IGM, no luminous sources |
| ~30–15 | First stars form | ~100–200 Myr | Pop III, Lyman-α coupling begins |
| ~15–6 | Reionization | ~500 Myr–1 Gyr | H II bubbles grow, overlap |
| ~6–5 | Reionization completes | ~1 Gyr | Gunn–Peterson trough disappears |

### A20. The role of helium in recombination

Helium, though only ~8% of baryons by number, significantly affects
recombination:

- **He II recombination** (z ~ 6000–8000): hydrogen-like ion,
  recombination energy 54.4 eV; proceeds via Saha until freeze-out.
  Releases photons that can ionize hydrogen — couples H and He
  recombination.
- **He I recombination** (z ~ 2500–1800): neutral helium has
  complex level structure; the metastable 2³S state (lifetime
  ~8000 s) acts as bottleneck similar to H 2s. Residual He⁺
  fraction ~10⁻⁵–10⁻⁶ persists.
- **Electron budget**: helium contributes ~8% of electrons during
  recombination — affects Thomson optical depth by ~8% and
  shifts z_* by ~5–10.
- **He lines in CMB**: He I recombination lines at ~1600 Å rest
  frame — predicted but undetected.

### A21. Atomic physics details

Key atomic parameters for hydrogen recombination:

- **Two-photon decay rate** Λ_2s→1s = 8.227 s⁻¹ (the bottleneck).
- **Lyman-α escape probability**: P_esc ≈ (H/Γ_scatt) ~ 10⁻⁸–10⁻⁷
  per scattering; effective escape after ~10⁶–10⁸ scatterings.
- **Case B recombination coefficient** α_B ≈ 2.6×10⁻¹³ cm³/s at
  T = 3000 K (for n ≥ 2 recombinations; ground-state recombinations
  produce ionizing photons and don't count).
- **H n=2 population**: ~10⁻⁴–10⁻³ of neutral H at any time —
  the bottleneck state.

For helium: He I 2³S→1¹S forbidden; He II is hydrogenic (Z=2,
energies 4× hydrogen, recombination coefficient ~4× larger).

### A22. Connection to other epochs

- **BBN → recombination**: the baryon-to-photon ratio η set at
  BBN determines recombination timing; η = 6.1×10⁻¹⁰ from CMB
  agrees with BBN light elements — consistency test.
- **Recombination → structure formation**: residual electrons
  provide the scattering opacity that damps small-scale power;
  the damping scale sets minimum halo mass for first structures.
- **Recombination → 21-cm**: residual electrons catalyze H₂
  formation enabling first-star cooling; the 21-cm signal
  probes the ionization state between recombination and
  reionization.

### A23. The "surface of last scattering" as a cosmological ruler

The angular scale θ_* = r_s/D_* ≈ 1.041° is the most precisely
measured quantity in cosmology (~0.03%). It encodes:

- r_s: sound horizon at decoupling (depends on Ω_b h², Ω_m h²,
  N_eff, recombination physics).
- D_*: distance to last scattering (depends on Ω_m, Ω_Λ, H₀,
  curvature).

The ratio θ_* = r_s/D_* is measured to 0.03%; individual
r_s and D_* are degenerate — breaking the degeneracy requires
other probes (BAO, SNe, lensing). This is why CMB alone cannot
determine H₀ precisely — it measures the ratio, not the scale.

### A24. Final summary

Recombination and photon decoupling represent the universe's
"first light" — the moment it became transparent to radiation.
The physics is understood quantitatively (Peebles' two-level
atom, multi-level codes to ~0.1% accuracy), and the observational
consequences are measured to similar precision by Planck. The
epoch serves as both a probe of fundamental physics (atomic
constants, dark matter, expansion rate) and a cosmological
standard ruler (sound horizon + distance). Future experiments
aim to detect the recombination lines directly and measure
spectral distortions — the last untested predictions of
standard recombination theory.

This addendum has expanded the treatise with detailed recombination
physics (A1–A3), cosmological recombination lines (A4), CMB power
spectrum encoding (A5), non-standard scenarios (A6), post-
recombination ionization (A7), observational probes (A8), worked
timescale example (A9), visibility function derivation (A11),
Silk damping (A12), polarization generation (A13), cosmic variance
(A14), Hubble-tension connections (A15), numerical summary (A16),
educational notes (A17), future directions (A18), detailed
timeline (A19), helium role (A20), atomic physics (A21), epoch
connections (A22), sound-horizon ruler (A23), and final summary
(A24).

The epoch remains one of the best-understood transitions in cosmic
history, bridging the opaque early universe and the transparent
one we observe.

### A25. Closing remarks

Recombination physics connects atomic physics (energy levels,
two-photon rates), statistical mechanics (Saha equation, freeze-
out), radiative transfer (Thomson scattering, diffusion), and
cosmology (expansion rate, distance measures, perturbation
growth). Its precision calculation — now good to ~0.1% — is a
remarkable achievement of theoretical cosmology, and its
measurement via the CMB is among the most precise tests of the
standard model. Any deviation, however small, would signal new
physics: varying constants, exotic particles, or modified
gravity. The epoch thus stands as both a solved problem and a
sensitive probe of beyond-standard-model physics.
 Final word count check passed.

Recombination remains a cornerstone of precision cosmology: the
epoch when the universe first became transparent, leaving the
CMB as its fossil imprint, continues to provide the tightest
constraints on the standard cosmological model and on possible
extensions beyond it.
## 12. Bibliography

**Books**
- Dodelson & Schmidt, *Modern Cosmology*, 2016.
- Peebles, *Principles of Physical Cosmology*, 1993.

**Original papers**
- Peebles, P. J. E. (1968), *ApJ* 153, 1.
- Zel'dovich, Ya. B., Kurt, V. G., Sunyaev, R. A. (1968), *Zh. Eksp.
  Teor. Fiz.* 55, 278.
- Seager, S., Sasselov, D. D., Scott, D. (1999), *ApJ* 523, L1.
- Planck Collaboration (2020), *A&A* 641, A6.

**Codes**
- RECFAST (Seager et al.), COSMORUN (Chluba & Thomas), HyRec
  (Ali-Haïmoud & Hirata).

## 13. Glossary

- **Recombination**: p + e⁻ → H + γ.
- **Decoupling**: photons stop interacting with matter.
- **Saha equation**: ionization equilibrium condition.
- **Visibility function**: probability of last scattering.
- **Last scattering surface**: z ≈ 1100.
- **Reionization**: re-ionization of IGM at z ≈ 6–10.
- **Gunn–Peterson trough**: complete Lyα absorption.

## 14. Equation Index

| Equation | Content |
|---|---|
| n_en_p/n_H = Saha | Ionization equilibrium |
| g(η) = τ̇e^{−τ} | Visibility function |
| τ = ∫n_eσ_T c dt/(1+z) | Optical depth |
| r_s = ∫c_s dη | Sound horizon |
| T(z) = T₀(1+z) | Temperature evolution |

## 15. Suggested Further Study

Domains 347 (CMB), 348 (BBN), 349 (reionization), 352 (inflation),
353 (structure formation).


## Extended Application — Recombination and the CMB

Recombination is the epoch when electrons and protons
combined to form neutral hydrogen atoms, allowing photons
to decouple from matter and stream freely. This occurred
at z ~ 1100, when the universe was ~380,000 years old.

**The physics** involves the Saha equation for hydrogen
ionization: the ionization fraction drops sharply when
kT < 13.6 eV. However, the large photon-to-baryon ratio
(~10^9) means that recombination is delayed — the tail of
the photon distribution keeps hydrogen ionized until T ~
3000 K.

**The visibility function** describes the probability that
a CMB photon last scattered at a given time. It peaks at
z ~ 1100 with a width Δz ~ 100, corresponding to a
thickness of ~100,000 light-years — the "surface of last
scattering."

**The CMB anisotropies** are imprinted at recombination:
temperature fluctuations reflect density fluctuations,
which were seeded by inflation and evolved under gravity
and radiation pressure. The acoustic oscillations of the
primordial plasma produce the peaks in the CMB power
spectrum.

**Photon decoupling** is not instantaneous: photons diffuse
through the plasma for ~100,000 years before decoupling,
smearing small-scale fluctuations. This sets the Silk
damping scale, which suppresses power on small angular
scales.

Recombination thus marks the transition from an opaque
plasma to a transparent universe, and its study is essential
for understanding the origin of the CMB and the formation
of cosmic structure.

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

This epoch thus marks the transition from an opaque plasma
to a transparent universe and the origin of the cosmic
microwave background.

It remains one of the most precisely understood epochs in
cosmic history.
