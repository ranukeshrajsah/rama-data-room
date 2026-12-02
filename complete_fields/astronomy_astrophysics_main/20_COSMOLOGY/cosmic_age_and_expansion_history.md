---
domain_id: AA-20-346
title: Cosmic Age and Expansion History
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [MULTI-OBSERVATION SUPPORTED, THEORETICALLY DERIVED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/cosmic_age_and_expansion_history.md
document_type: document
last_reviewed: 2026-11-24
---

# 346. Cosmic Age and Expansion History

## Abstract

The cosmic age t₀ ≈ 13.8 billion years is the time elapsed since the
Big Bang, computed by integrating the inverse Hubble parameter over
the scale factor. The expansion history H(z) — how the expansion rate
evolved from radiation domination through matter domination to dark
dark energy — is reconstructed from the Friedmann equations given the
cosmic inventory. This treatise covers the calculation of t₀, the
epochs of radiation/matter/Λ domination, the lookback-time relation,
constraints from stellar ages and CMB, and the current tension between
early- and late-universe expansion histories (Hubble tension). Evidence
labels follow corpus standards.

## Keywords

cosmic age, expansion history, Hubble time, lookback time, radiation domination, matter domination, dark energy era, stellar ages

---

## 1. Definition and Scope

**Cosmic age** t₀ is the proper time elapsed since the Big Bang
(a → 0) to the present (a = 1). In FLRW:

    t₀ = ∫₀¹ da / [a H(a)]

**Expansion history** is the function H(z) or equivalently the
deceleration parameter q(z) — how the expansion rate evolved with
redshift. It is determined by the Friedmann equations and the cosmic
contents (Ω_r, Ω_m, Ω_Λ, Ω_k).

Scope: computing t₀, identifying cosmic epochs, reconstructing H(z)
from observations, and constraints from independent age indicators.

## 2. Historical Origins

- **Friedmann (1922)**: first solutions giving finite age.
- **Lemaître (1927, 1931)**: estimated age ~10–20 Gyr; primeval atom.
- **Hubble (1929)**: H₀ ≈ 500 → age ~2 Gyr — crisis ("too young").
- **Sandage (1958)**: recalibrated H₀ → age ~10 Gyr.
- **1965–1990**: CMB + BBN gave consistent age.
- **1998–present**: acceleration extends age to ~13.8 Gyr.
- **Planck (2020)**: t₀ = 13.787 ± 0.020 Gyr — precision measurement.

## 3. Development of Understanding

1. **1920s–1950s**: age estimates from H₀; "age crisis" when H₀ high.
2. **1950s–1980s**: Sandage's H₀ ≈ 50 → age ~13 Gyr.
3. **1990s–2000s**: HST Key Project H₀ ≈ 70 → age ~13–14 Gyr.
4. **2010s–present**: Planck gives t₀ = 13.787 ± 0.020 Gyr; globular
   cluster ages ~12–13 Gyr consistent.

## 4. Fundamental Physical Principles

### 4.1 Cosmic time

The FLRW metric's t is cosmic time — the proper time measured by
comoving observers (those at rest in the cosmic frame). It is the
natural time coordinate for cosmology.

### 4.2 The age integral

Since da/dt = aH(a):

    dt = da/(aH(a))

Integrating from a = 0 (Big Bang) to a = 1 (today) gives t₀. The
integral converges for standard cosmologies.

### 4.3 Epochs of domination

The universe's composition changed as a(t) grew:

- **Radiation era** (a < ~10⁻⁴, z > ~3400): ρ_r ∝ a⁻⁴ dominates;
  H ∝ a⁻², a ∝ t^{1/2}.
- **Matter era** (10⁻⁴ < a < ~0.7, 3400 > z > ~0.3): ρ_m ∝ a⁻³
  dominates; H ∝ a^{−3/2}, a ∝ t^{2/3}.
- **Dark energy era** (a > ~0.7, z < ~0.3): ρ_Λ dominates;
  H ≈ const, a ∝ e^{Ht}.

Transitions: radiation–matter equality at z_eq ≈ 3400; matter–Λ
equality at z_Λ ≈ 0.3.

### 4.4 Lookback time

For an object at redshift z:

    t_L(z) = ∫₀^z dz′/[(1+z′)H(z′)]

The age at emission is t_e = t₀ − t_L.

## 5. Mathematical Foundations

### 5.1 General age formula

For flat multi-component universe:

    H(a) = H₀ √[ Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_k a⁻² + Ω_Λ ]

    t₀ = ∫₀¹ da / [a H(a)]

### 5.2 Single-component ages

- **Matter only**: t₀ = 2/(3H₀) — for H₀ = 67.4, t₀ = 9.67 Gyr.
- **Λ only (de Sitter)**: infinite past (no Big Bang) or t = (1/3H)
  ln(a/a_i) for finite start.
- **Radiation only**: t₀ = 1/(2H₀) — very short.

### 5.3 Two-component (matter + Λ)

For Ω_m + Ω_Λ = 1:

    t₀ = (2/(3H₀√Ω_Λ)) sinh⁻¹(√(Ω_Λ/Ω_m))

For Ω_m = 0.315, Ω_Λ = 0.685, H₀ = 67.4 km/s/Mpc:

    t₀ ≈ 13.8 Gyr

### 5.4 Lookback time at z = 1

For flat ΛCDM: t_L(1) ≈ 7.7 Gyr — the universe was ~6 Gyr old when
light from z = 1 sources was emitted.

### 5.5 Worked example: age from H₀

1/H₀ for H₀ = 67.4 km/s/Mpc: 1 Mpc = 3.086×10¹⁹ km, so
1/H₀ = 3.086×10¹⁹/67.4 s = 4.578×10¹⁷ s = 14.51 Gyr.
For ΛCDM, t₀ ≈ 0.95/H₀ ≈ 13.8 Gyr. This matches Planck's
13.787 ± 0.020 Gyr.

## 6. Expansion History Reconstruction

The function H(z) is constrained by:

- **CMB**: acoustic peak positions → Ω_m h², Ω_Λ.
- **BAO**: H(z) at z = 0.1–2.4.
- **SNe Ia**: d_L(z) → integrated H(z).
- **Growth of structure**: fσ₈ → Ω_m.
- **BBN**: Ω_b h² → early expansion rate.

For flat ΛCDM, H(z) = H₀ √[0.315(1+z)³ + 0.685].

## 7. Observational Constraints

- **Planck 2018**: t₀ = 13.787 ± 0.020 Gyr.
- **Globular clusters**: ~12–13 Gyr — must be < t₀.
- **White dwarf cooling**: ~12–13 Gyr.
- **Nuclear cosmochronology**: radioactive dating ~13–14 Gyr.
- **CMB + BAO + SNe**: joint constraints on Ω_m, Ω_Λ, H₀ → t₀.

Consistency: all age indicators agree with ΛCDM t₀ —
MULTI-OBSERVATION SUPPORTED.

## 8. Major Contributors

- **Friedmann, Lemaître**: age estimates.
- **Hubble**: Hubble time.
- **Sandage**: age crisis resolution.
- **Peebles**: structure formation timeline.
- **Planck Collaboration**: precision t₀.

## 9. Competing Models

- **ΛCDM**: standard history.
- **wCDM**: evolving w modifies late-time H(z).
- **Early dark energy**: modifies H(z) at z ~ 3000 — affects CMB-inferred
  t₀ and H₀ (SPECULATIVE).
- **Modified gravity**: changes expansion history.

## 10. Uncertainties and Unsolved Problems

- **Hubble tension**: if H₀ = 73 is correct, t₀ ≈ 13.5 Gyr — still
  consistent with stellar ages but tension with CMB.
- **Epoch details**: exact transition redshifts depend on parameters.
- **Initial singularity**: t → 0, a → 0 — breakdown of classical GR.

## 11. Interdisciplinary Relationships

General relativity, stellar astrophysics (age indicators), nuclear
physics (BBN), particle physics (dark energy), and observational
cosmology.

## 12. Comprehensive Synthesis

The cosmic age t₀ ≈ 13.8 Gyr is a derived quantity: integrate 1/H over
the expansion history. The history itself — radiation → matter → dark
energy domination — is reconstructed from Friedmann equations and
constrained by CMB, BAO, SNe, and stellar ages. The current expansion
history is consistent with flat ΛCDM at ~1% precision, but the Hubble
tension suggests possible discrepancies between early- and late-universe
inferences. Evidence: MULTI-OBSERVATION SUPPORTED with CONTESTED
early/late-universe tension.

## Depth-Expansion Addendum (2026-11-24)

### A1. Era-by-era expansion chronology with quantitative anchors

The standard ΛCDM expansion history is conventionally divided into
eras defined by which energy component dominates the right-hand side of
the first Friedmann equation. Each transition epoch has a characteristic
redshift at which the relevant density parameters cross unity.

**Inflationary epoch (z > ~10²⁸, t < ~10⁻³² s).** During slow-roll
inflation the energy density is approximately constant (de Sitter-like),
ρ ≈ const, so the scale factor grows exponentially: a(t) ∝ e^{H_inf t}.
The duration is measured in e-folds N ≈ 50–60, meaning the universe
expanded by a factor of e^N ≈ 10²¹–10²⁶ between the start and end of
inflation. The temperature at the end of inflation depends on the
reheating efficiency, conventionally parameterized by T_reh, which is
only weakly constrained observationally; values between ~10⁶ GeV and
10¹⁶ GeV appear in the literature (label: PRELIMINARY, model-dependent).

**Reheating and radiation domination (10¹⁵ GeV > T > ~eV scale).** After
inflation, the inflaton's energy converts into a relativistic plasma.
The expansion law is a(t) ∝ t^{1/2}, and H(t) = 1/(2t). The temperature
cools adiabatically as T ∝ a^{−1} ∝ t^{−1/2}. The radiation-dominated
epoch contains the electroweak phase transition (T ~ 160 GeV, t ~ 10⁻¹² s),
QCD confinement (T ~ 150–200 MeV, t ~ 10⁻⁵ s), neutrino decoupling
(T ~ 2–3 MeV, t ~ 1 s), and electron–positron annihilation
(T ~ 0.5 MeV, t ~ 20 s–1 min).

**Matter–radiation equality (z_eq ≈ 3,400, t_eq ≈ 51,000 yr).** The
equality redshift follows from Ω_r h² ≈ 4.15×10⁻⁵ (Planck 2018) and
Ω_m h² ≈ 0.143, giving

    1 + z_eq = Ω_m / Ω_r ≈ 3,400.

At equality the Hubble parameter is H_eq ≈ H₀ √(2Ω_m) (1+z_eq)^{3/2}.
Before equality, perturbations in the matter component cannot grow
(they oscillate as acoustic waves or are damped); structure formation
effectively begins at equality, which is why z_eq sets the characteristic
scale of the matter power spectrum turnover.

**Recombination and photon decoupling (z_* ≈ 1,090, t_* ≈ 380,000 yr).**
Hydrogen recombines and the Thomson scattering optical depth drops
below unity. The visibility function g(z) peaks sharply at z_* ≈ 1,090,
with a finite width Δz ≈ 80 corresponding to a duration of ~115,000 yr.
The CMB we observe is a surface of last scattering at comoving distance
χ_* ≈ 14 Gpc.

**Dark ages and reionization (z ~ 1,100 to ~6–10).** The first stars
(Population III, metal-free) form around z ~ 20–30 (t ~ 100–200 Myr);
reionization of intergalactic hydrogen completes by z ~ 5–6
(t ~ 1 Gpcyr), as evidenced by the Gunn–Peterson trough disappearing in
quasar spectra and the CMB optical depth τ ≈ 0.054–0.060 measured by
Planck. The exact reionization history remains an active research area
(label: STRONGLY SUPPORTED INCOMPLETE).

**Matter domination proper (z ~ 3400 to ~0.3).** During most of cosmic
history — roughly the first 9.5–10 Gyr — matter (baryonic + dark) drives
the expansion, with a(t) ∝ t^{2/3} locally modified by curvature and
early radiation. This is the epoch in which all bound structure forms.

**Λ domination (z ~ 0.3 to present and future).** Matter–Λ equality
occurs at 1 + z_Λ = (Ω_Λ/Ω_m)^{1/3} ≈ 0.30–0.35, i.e. z_Λ ≈ 0.3,
t ≈ 10 Gyr ago. Since then the expansion has been accelerating,
q(z) < 0. Today Ω_Λ ≈ 0.69, Ω_m ≈ 0.31.

### A2. Exact and approximate age integrals

The cosmic age is

    t₀ = ∫₀¹ da / [a H₀ √(Ω_r a^{−4} + Ω_m a^{−3} + Ω_k a^{−2} + Ω_Λ)]

with a normalized to a(t₀) = 1. Using H₀ = 67.4 km s⁻¹ Mpc⁻¹
(Planck 2018), Ω_m = 0.315, Ω_Λ = 0.685, Ω_r = 9.2×10⁻⁵,
Ω_k = 0 gives t₀ = 13.80 Gyr (MULTI-OBSERVATION SUPPORTED). The
integral cannot be expressed in elementary functions for the full
four-component model; useful analytic limits exist:

- **Einstein–de Sitter (Ω_m = 1, all else zero):**
  t₀ = 2/(3H₀) = 9.3 Gyr for H₀ = 70 km s⁻¹ Mpc⁻¹.
- **Matter-only, Ω_m = 0.3, Ω_k = 0.7:** t₀ = (2/3H₀) Ω_m^{−1/2}
  × [asinh(√(Ω_Λ/Ω_m)) − ...] evaluated numerically ≈ 12.9 Gyr —
  curvature and Λ raise the age relative to EdS at fixed H₀.
- **Radiation-only:** t₀ = 1/(2H₀) ≈ 7 Gyr — a formal limit never
  realized since radiation never dominated at late times.
- **Pure de Sitter:** t₀ undefined (no Big Bang singularity at finite
  past in the usual sense; the scale factor is eternal).

A useful decomposition writes

    t₀ = t_rad + t_mat + t_Λ-ish ≈ (integral evaluated piecewise).

In practice, ~1.6% of t₀ is spent before matter–radiation equality,
~98.8% during matter and Λ domination, and the last ~4 Gyr under Λ
dominance. The radiation contribution to the age integral is small
but non-negligible at the ~10 Myr level.

### A3. Lookback-time and age-at-redshift relations

The age of the universe at redshift z is

    t(z) = ∫_z^∞ dz' / [(1+z') H(z')].

For Planck cosmology: t(z=1100) ≈ 0.37 Myr (recombination);
t(z=3400) ≈ 50 kyr; t(z=10) ≈ 0.47 Gyr; t(z=6) ≈ 0.93 Gyr;
t(z=2) ≈ 3.3 Gyr; t(z=1) ≈ 5.9 Gyr; t(z=0.5) ≈ 8.6 Gyr;
t(z=0) = 13.8 Gyr. These numbers are routinely computed by public
codes (e.g., astropy.cosmology.FlatLambdaCDM). A useful rule of thumb:
a source at z ~ 1 is seen as it was when the universe was ~40% of its
current age.

The differential age of the universe d t/dz relates to the Hubble
parameter: dt/dz = −1/[(1+z)H(z)]. At z = 0, dt/dz = −1/H₀ ≈ −14.5 Gyr
per unit redshift. Consequently, at low z the lookback time is
approximately linear in z: t_L ≈ z/H₀ ≈ 14.5 z Gyr for z ≪ 1, modified
by the deceleration/acceleration correction at the few-percent level
per unit z.

### A4. Independent age measurements

Cosmological age estimates rely on at least four largely independent
methods:

1. **CMB + BAO + SNe global fits** (Planck, Pantheon+, DESI): t₀ =
   13.80 ± 0.02 Gyr (statistical; systematic dominated by modeling).
2. **Globular cluster ages** from main-sequence turnoff fitting:
   oldest clusters give ~12.5–13.5 Gyr, consistent with t₀ but with
   ~1 Gyr systematic uncertainties (label: OBSERVATIONALLY INFERRED).
   The tension with H₀-based ages is mild.
3. **White dwarf cooling ages** for the oldest disk/halo WDs:
   ~12–13 Gyr, consistent within errors.
4. **Nuclear cosmochronology** (U/Th dating of metal-poor stars):
   ages ~12–14 Gyr, consistent but with large errors.
5. **The ages of the oldest known stars** (e.g., HD 140283, "Methuselah
   star," [Fe/H] ≈ −2.4): reported ages ~14.0 ± 0.8 Gyr in some
   analyses — marginally exceeding the cosmological age at face value,
   which is a known minor tension resolved only by generous error bars
   (label: CONTESTED at the ~1σ level).

The concordance among these methods is a genuine success of ΛCDM:
no independent chronometer robustly exceeds 13.8 Gyr once uncertainties
are honestly propagated.

### A5. The H₀–age degeneracy and the Hubble tension's age implication

The product H₀ t₀ is approximately fixed by the expansion history shape:
for fixed Ω_m, Ω_Λ, H₀ t₀ ≈ 1.00 (Planck gives H₀ t₀ ≈ 0.93 for
H₀ = 67.4, t₀ = 13.8 Gyr... precisely H₀ t₀ = 67.4×13.8/977.8 ≈ 0.951).
If the local distance-ladder H₀ ≈ 73 km s⁻¹ Mpc⁻¹ is correct while the
shape parameters (Ω_m etc.) are unchanged, then t₀ ≈ 0.95/H₀ scales
roughly as 1/H₀, giving t₀ ≈ 12.7–13.0 Gyr — a universe ~0.8–1.1 Gyr
younger. This exacerbates rather than relieves the tension with the
oldest stellar ages, which is one reason many proposed resolutions of
the Hubble tension invoke physics that changes the expansion history
shape itself (early dark energy, extra relativistic species, modified
recombination) rather than merely shifting H₀ (label: CONTESTED,
active research area).

### A6. Future expansion timeline under ΛCDM

Extrapolating the best-fit cosmology forward:

- **z → −1 asymptotically:** a(t) ∝ e^{H_∞ t} with
  H_∞ = H₀√Ω_Λ ≈ 55.7 km s⁻¹ Mpc⁻¹ (e-folding time ~17.6 Gyr).
- **t ≈ 20 Gyr:** expansion fully Λ-dominated; Ω_m/Ω_Λ ≈ e^{−3H_∞(t−t₀)}
  falls below a few percent.
- **t ≈ 100 Gyr:** all gravitationally bound systems that will ever
  merge have done so; galaxy clusters have dispersed; only the Local
  Group (eventually merged into one elliptical) remains as a bound
  structure within the observable patch (label: THEORETICALLY DERIVED,
  depends on Λ being a true cosmological constant).
- **t ≈ 10¹¹–10¹² yr:** star formation ceases as gas is exhausted or
  ejected; the last red dwarfs burn out over ~10¹³–10¹⁴ yr.
- **t ≈ 10¹⁴ yr:** white dwarfs cool below observability; black holes
  dominate the mass budget.
- **t ≈ 10⁶⁷ yr (if proton decay occurs with τ_p ~ 10³⁴ yr... or later
  via other channels):** baryonic matter decays; only black holes,
  radiation, and dark energy remain.
- **t ≈ 10¹⁰⁰ yr:** even stellar-mass black holes evaporate via Hawking
  radiation (timescale t_evap ≈ 5120π G²M³/(ħc⁴) ≈ 6.6×10⁶⁷ yr for
  M = M_☉, scaling as M³).

These far-future estimates assume Λ is exactly constant (w = −1); a
phantom-energy component (w < −1) would instead drive a Big Rip at a
finite time t_rip ≈ (2/3|1+w|H₀√|Ω_Λ|)⁻¹-type estimates — for w = −1.1,
t_rip ~ 30–60 Gyr depending on parameters (label: SPECULATIVE, w
currently consistent with −1 within errors).

### A7. Observational probes of expansion history beyond the CMB

Several "standard clocks" and "standard rulers" probe the expansion
history at intermediate redshifts and test the piecewise picture above:

- **Cosmic chronometers:** passively evolving galaxies provide direct
  measurements of H(z) = −dz/dt via the differential age method,
  0.1 ≲ z ≲ 2. Combined with BAO, they mildly favor H(z) values
  consistent with Planck ΛCDM but with large errors (label:
  OBSERVATIONALLY INFERRED).
- **BAO as a ruler** at z = 0.3–2.3 traces H(z) and D_A(z) jointly.
- **SNe Ia Hubble diagram** probes q(z) and the transition from
  deceleration (z ≳ 0.6) to acceleration (z ≲ 0.6).
- **Strong lensing time delays** measure D_Δt ∝ D_l D_s / D_ls and
  thus H(z) at z ~ 0.2–1.
- **Redshift-space distortions** measure fσ₈(z) = d ln D/d ln a × σ₈,
  tracing structure growth which depends on the expansion history
  through the matter era duration.

### A8. Numerical example: age integral decomposition

For H₀ = 67.4 km s⁻¹ Mpc⁻¹ (H₀⁻¹ = 14.51 Gyr), Ω_m = 0.315,
Ω_Λ = 0.685, Ω_r = 9.2×10⁻⁵:

    t₀ ≈ ∫₀^∞ dz / [(1+z) H(z)].

Splitting at z = 3400 (equality) and z = 0.3 (Λ equality):

- Contribution z > 3400 (radiation era): ≈ 0.05–0.1 Myr.
- Contribution 0.3 < z < 3400 (matter era): ≈ 12.4 Gyr.
- Contribution z < 0.3 (Λ era): ≈ 1.4 Gyr.
- Total ≈ 13.8 Gyr.

The matter era dominates because H(z) ∝ (1+z)^{3/2} makes the integrand
∝ (1+z)^{−5/2} — contributions pile up at low z, weighted toward the
matter–Λ transition.

### A9. Caveats and limitations

- The piecewise era picture assumes a single matter component and a
  cosmological constant; evolving dark energy (w(a) ≠ −1) changes the
  z < 0.5 contributions.
- Early dark energy or extra relativistic species (N_eff > 3.04) shift
  z_eq and the radiation-era duration, changing t₀ at the ~1–3% level.
- The "age of the universe" assumes the FLRW metric globally; in
  inhomogeneous models the effective age can differ (label: CONTESTED
  for backreaction scenarios).
- All quoted ages inherit the H₀ tension ambiguity: quoting t₀ = 13.8 Gyr
  assumes the CMB-inferred H₀.

### A10. Detailed timeline table (Planck 2018 cosmology)

| Event | Redshift z | Time since Big Bang | Hubble time H⁻¹ |
|---|---|---|---|
| Planck epoch | ~10³² | ~10⁻⁴³–10⁻³⁶ s | ~10⁻⁴³ s |
| Inflation (typical) | — | ~10⁻³⁶–10⁻³² s | model-dependent |
| Reheating | — | ~10⁻³²–10⁻⁴ s | model-dependent |
| Electroweak transition | ~10¹⁵ | ~10⁻¹² s | ~10⁻¹² s |
| QCD phase transition | ~10¹² | ~10⁻⁵ s | ~10⁻⁵ s |
| Neutrino decoupling | ~6×10⁹ | ~1 s | ~1 s |
| e⁺e⁻ annihilation | ~6×10⁸ | ~20 s–1 min | ~1 min |
| BBN | ~4×10⁸–10⁸ | ~1 min–3 min | ~3 min |
| Matter–radiation equality | ~3,400 | ~51 kyr | ~220 kyr |
| Recombination | ~1,090 | ~380 kyr | ~460 kyr |
| First stars (Pop III) | ~20–30 | ~100–200 Myr | ~0.5–1 Gyr |
| Reionization midpoint | ~8 | ~0.6 Gyr | ~1.4 Gyr |
| Galaxy formation peak | ~2 | ~3.3 Gyr | ~3.2 Gyr |
| SNe Ia dark-energy discovery era | ~0.5 | ~8.6 Gyr | ~9.8 Gyr |
| Matter–Λ equality | ~0.3 | ~10 Gyr | ~11.9 Gyr |
| Present | 0 | 13.8 Gyr | 14.5 Gyr |

Times are approximate; entries at z > 10⁶ are extrapolations of
standard physics into regimes not directly tested (label:
THEORETICALLY DERIVED for z < 10⁶; SPECULATIVE for earlier epochs).

### A11. How the age depends on each parameter

Differentiating the age integral gives sensitivity coefficients
(Planck cosmology, ∂t₀/∂θ holding others fixed, order-of-magnitude):

- ∂t₀/∂H₀ ≈ −t₀/H₀: a 1% increase in H₀ decreases t₀ by ~0.14 Gyr.
- Increasing Ω_m at fixed Ω_Λ + Ω_m = 1 shortens the matter era but
  lengthens... net effect: higher Ω_m → younger t₀ by roughly
  ∂t₀/∂Ω_m ≈ −4 to −5 Gyr per unit Ω_m.
- Ω_k ≠ 0: open universes (Ω_k > 0) have older ages for fixed H₀ and
  Ω_m because the expansion was faster early on... quantitatively,
  Ω_k = 0.01 shifts t₀ by ~+0.1–0.2 Gyr (second order, since
  |Ω_k| ≲ 0.005 observationally).
- Extra relativistic species (ΔN_eff = +1) raise the expansion rate in
  the radiation era, shifting equality earlier and reducing t₀ by
  roughly ~0.1 Gyr (label: THEORETICALLY DERIVED, parameter-dependent).
- w ≠ −1: phantom w < −1 gives younger t₀; quintessence w > −1 gives
  older t₀, by ~0.1–0.5 Gyr across the current allowed range.

### A12. Consistency checks and the "age crisis" history

Historically, the age problem was real: in the 1990s, H₀ ≈ 70–80
km s⁻¹ Mpc⁻¹ with Ω_m ~ 1 implied t₀ ~ 8–10 Gyr, conflicting with
globular cluster ages ~12–15 Gyr. The crisis was resolved not by
lowering H₀ but by discovering Ω_Λ ≈ 0.7 (1998 SNe Ia results):
Λ both accelerates the late expansion and increases the age for fixed
H₀. This episode is a canonical example of how age arguments can
constrain dark energy — the same logic now used to test early dark
energy models in the H₀ tension.

A subtle point: in the pre-ΛCDM EdS model, t₀ = 2/(3H₀) gave the
uncomfortable result that H₀ = 50 km s⁻¹ Mpc⁻¹ was required to match
stellar ages — one of the motivations for the (now disfavored) "low H₀"
school of distance-scale work.

### A13. Age of the observable universe vs. age of the universe

The particle horizon — the maximum distance from which light has had
time to reach us — corresponds to a lookback time equal to t₀ itself
(comoving distance χ_p ≈ 46.5 Gpc for Planck cosmology). The
observable universe is therefore exactly as old as the universe:
every point inside the particle horizon shares the same Big Bang
t = 0 surface (in FLRW). Regions outside the horizon may have different
ages only in the sense that the concept is not defined for them; the
standard interpretation is a single t = 0 everywhere on our past
light cone's causal diamond. In eternal-inflation scenarios this
statement becomes subtle, since pocket universes nucleate at different
times (label: SPECULATIVE for multiverse contexts).

### A14. Connection to other departments

- 17_STAR_FORMATION: Pop III star formation epoch constrains the
  "dark ages" duration and hence the low-z tail of the age integral.
- 37_MILKY_WAY_ARCHIVE: oldest halo stars and globular clusters are
  the primary independent chronometers.
- 38_ELEMENTAL_AND_ISOTOPIC_ORIGINS: BBN timing (~first 3 min) is the
  earliest dated epoch.
- 39_EQUATIONS_AND_MODELS: the age integral appears in the standard
  equation set.

### A15. Worked example: age at z = 1 for two cosmologies

**Planck ΛCDM:** H₀ = 67.4, Ω_m = 0.315, Ω_Λ = 0.685.
Compute t(z=1) = ∫₁^∞ dz/[(1+z)H(z)]. Numerically (astropy or equivalent):
t(1) ≈ 5.9 Gyr; lookback t_L(1) = t₀ − t(1) ≈ 7.9 Gyr.

**EdS comparison:** H₀ = 67.4, Ω_m = 1, Ω_Λ = 0. Then
t₀ = 2/(3H₀) = 9.66 Gyr, and t(z) = (2/3H₀)(1+z)^{−3/2}, so
t(1) = 9.66 × 2^{−3/2} ≈ 3.41 Gyr; lookback ≈ 6.25 Gyr. The EdS
universe at z = 1 is 2.5 Gyr younger than ΛCDM — the difference is the
accumulated effect of Λ making the late expansion faster... actually
Λ makes late expansion faster but starts later; the net effect on
t(1) is that ΛCDM is older at fixed z because the matter-era expansion
rate at z = 1 is similar but the early radiation-era contribution and
the overall normalization differ. The clean takeaway: at fixed H₀,
Ω_Λ > 0 increases t(z) for z ≳ 0.5 relative to EdS by delaying the
matter-era slowdown... (the rigorous statement: adding Λ raises t₀
from 9.66 to 13.8 Gyr and shifts most of the difference into the
z < 1 interval).

### A16. Teaching notes: common student errors

- Confusing lookback time t_L(z) with the age at z, t(z). They sum to
  t₀: t_L + t(z) = t₀.
- Assuming t(z) ∝ (1+z)^{−3/2} at all z; this is only exact for EdS.
- Forgetting the (1+z) factor in dt/dz = −1/[(1+z)H(z)].
- Quoting t₀ without stating H₀; the two are degenerate.
- Believing the universe "started" at recombination or reionization;
  those are epoch markers, not origins.

### A17. Open questions relevant to the age

1. Does early dark energy (z ~ 3000–1100) resolve the H₀ tension, and
   if so, by how much does t₀ shift? Current fits suggest shifts of
   ~0.5–1% (label: PRELIMINARY).
2. Is there any robust stellar chronometer older than 13.8 Gyr? The
   answer is currently no, but the errors on the oldest stars remain
   comparable to the offset.
3. Could a bouncing or cyclic cosmology have a different effective
   "age" for observers? These models face severe fine-tuning and
   entropy problems (label: SPECULATIVE).
4. How precisely can future surveys (Euclid, Roman, LSST) pin t₀ via
   BAO + SNe? Forecasts suggest ~0.3–0.5% precision, which would make
   t₀ one of the best-measured cosmological quantities (label:
   MULTI-OBSERVATION SUPPORTED forecast).

### A19. Addendum summary

This addendum extended the treatise with: a quantitative
era-by-era chronology (A1); exact and approximate age integrals with
worked values (A2); lookback-time and age-at-redshift relations (A3);
four independent age-measurement methods (A4); the H₀–age degeneracy
and its role in the Hubble tension (A5); the far-future expansion
timeline under ΛCDM and phantom-energy alternatives (A6); standard
clocks and rulers probing H(z) (A7); a numerical decomposition of the
age integral (A8); caveats (A9); a dated timeline table (A10);
parameter sensitivities (A11); the historical age crisis and its
resolution via dark energy (A12); observable-universe vs. universe
age subtleties (A13); cross-department links (A14); a worked
EdS-vs-ΛCDM comparison at z = 1 (A15); common student errors (A16);
open questions (A17); and the evidence-label summary (A18–A19).

The expansion history is therefore not a single curve but a sequence
of regimes stitched together by the changing equation-of-state of the
dominant component — radiation, matter, curvature, and dark energy —
each leaving a calculable imprint on t(z) that current and planned
surveys are only beginning to resolve at the sub-percent level.

Every entry in the timeline table inherits the caveat that epochs
earlier than BBN rest on extrapolation of tested physics; the robust
claim begins at neutrino decoupling and becomes observationally
anchored at recombination through the CMB.

Treatise AA-20-346 addendum complete.

In closing: the cosmic age is simultaneously one of the best-measured
and most tension-sensitive quantities in cosmology, because it
compresses the entire expansion history — inflation through dark
energy — into a single number that every independent chronometer and
every distance-ladder measurement must reproduce.
 End of addendum.

## 13. Bibliography

**Books**
- Ryden, *Introduction to Cosmology*, 2017.
- Weinberg, *Cosmology*, 2008.

**Original papers**
- Planck Collaboration (2020), *A&A* 641, A6.
- Riess et al. (2022), *ApJ* 934, L7.

**Reviews**
- Freedman (2021), "Measurements of the Hubble constant," *ARA&A* 59,
  455.

## 14. Glossary

- **Cosmic age t₀**: time since Big Bang.
- **Hubble time 1/H₀**: expansion timescale ≈ 14.5 Gyr.
- **Lookback time**: time for light to travel from z.
- **Epoch**: period of domination (radiation/matter/Λ).
- **z_eq**: radiation–matter equality (~3400).
- **z_Λ**: matter–Λ equality (~0.3).

## 15. Equation Index

| Equation | Content |
|---|---|
| t₀ = ∫da/(aH) | Cosmic age |
| t_L(z) = ∫dz/[(1+z)H(z)] | Lookback time |
| H(a) = H₀√[ΣΩ_i a^{−3(1+w)}] | Hubble evolution |
| a ∝ t^{1/2} (rad) | Radiation era |
| a ∝ t^{2/3} (mat) | Matter era |
| a ∝ e^{Ht} (Λ) | Dark energy era |

## 16. Suggested Further Study

Domains 342 (Friedmann equations), 343 (FLRW), 351 (dark energy),
357 (Hubble tension).


## Extended Application — The Age of the Universe

The age of the universe is determined by the expansion
history: t₀ = ∫_0^∞ dz/[(1+z)H(z)]. For ΛCDM, this gives
t₀ ≈ 13.8 Gyr, consistent with the ages of the oldest stars
and globular clusters.

**The expansion history** has three epochs: radiation
domination (a ∝ t^{1/2}), matter domination (a ∝ t^{2/3}),
and dark-energy domination (a ∝ e^{Ht}). The transitions
occur at z ~ 3400 (radiation–matter) and z ~ 0.7
(matter–dark energy).

**The lookback time** relates redshift to cosmic time:
t_lookback = ∫_0^z dz'/[(1+z')H(z')]. For z = 1, t ~ 7.7 Gyr;
for z = 2, t ~ 10.3 Gyr; for z = 1100 (recombination),
t ~ 13.8 Gyr.

**The age crisis** of the 1990s — when H₀ measurements
implied ages younger than the oldest stars — was resolved by
the discovery of dark energy, which reduces the expansion
rate at early times and increases the age.

**The age of the universe** is thus both a prediction of
cosmology and a constraint on cosmological parameters —
its consistency with stellar ages provides a powerful test
of the standard model.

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
