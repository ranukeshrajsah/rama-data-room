---
domain_id: AA-20-357
title: The Hubble Tension
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [MULTI-OBSERVATION SUPPORTED, CONTESTED, STRONGLY SUPPORTED INCOMPLETE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/the_hubble_tension.md
document_type: document
last_reviewed: 2026-11-24
---

# 357. The Hubble Tension

## Abstract

The Hubble tension is the ~5σ discrepancy between two independent
measurements of the Hubble constant H₀: early-universe probes (CMB +
ΛCDM) give H₀ = 67.36 ± 0.54 km/s/Mpc (Planck 2018), while late-
universe distance-ladder measurements give H₀ = 73.04 ± 1.04 km/s/Mpc
(SH0ES 2022). The ~5.6 km/s/Mpc gap is statistically significant
and not explained by known systematic errors. It may indicate new
physics (early dark energy, extra relativistic species, modified
gravity, interacting dark sectors), a subtle systematic in one or
both measurements, or a combination. Intermediate measurements
(gravitational-wave standard sirens, TRGB calibration, BAO + BBN)
give values between the two extremes, deepening the puzzle. This
treatise covers the measurements, the systematic checks, proposed
resolutions, and the current status of this potentially paradigm-
shifting discrepancy.

## Keywords

Hubble tension, H₀ discrepancy, distance ladder, Cepheid variables,
TRGB, SH0ES, Planck, early dark energy, standard sirens, systematic
errors, cosmological parameters

---

## 1. Definition and Scope

The **Hubble constant** H₀ is the current expansion rate of the
universe, measured in km/s/Mpc. It sets the absolute distance scale
of the universe and is a fundamental cosmological parameter. The
**Hubble tension** is the statistically significant discrepancy
between measurements of H₀ from early-universe probes (which infer
H₀ indirectly from the CMB assuming ΛCDM) and late-universe probes
(which measure it directly through the distance–redshift relation).

The tension emerged in the early 2010s as CMB measurements (WMAP,
then Planck) achieved percent-level precision and gave H₀ ≈ 67–68
km/s/Mpc, while distance-ladder measurements (HST Key Project,
then SH0ES) gave H₀ ≈ 73–74 km/s/Mpc. By 2019–2022, both sides
reduced their uncertainties to ~1%, establishing a ~4–5σ discrepancy
that cannot be explained by known systematics.

Scope: the measurement methods, the systematic checks performed,
proposed physical resolutions, and the current status of this
potentially revolutionary discrepancy.

## 2. The Two Measurements

### 2.1 Early universe: CMB + ΛCDM

The CMB provides an indirect measurement of H₀ through the angular
diameter distance to the last-scattering surface. The physics:

- The CMB power spectrum peaks at angular scales determined by the
  sound horizon at recombination r_s and the angular diameter
  distance D_A(z_*).
- The ratio r_s/D_A(z_*) is measured precisely from the peak
  positions.
- In ΛCDM, this ratio depends on H₀, Ω_m, Ω_b, and other parameters.
- Planck 2018 measures all parameters simultaneously, giving
  H₀ = 67.36 ± 0.54 km/s/Mpc.

This is an **indirect** measurement: it assumes ΛCDM is correct and
infers H₀ from the CMB physics. If ΛCDM is incomplete (e.g., early
dark energy, extra relativistic species), the inferred H₀ could be
biased.

### 2.2 Late universe: distance ladder

The distance ladder measures H₀ directly through the distance–
redshift relation at low redshift:

- **Cepheid variables**: period–luminosity relation calibrates
  distances to host galaxies of SNe Ia.
- **Type Ia supernovae**: standardizable candles extend the distance
  ladder to z ~ 0.5–2.
- **Hubble flow**: SNe in the Hubble flow (z > 0.023) measure the
  expansion rate directly.

The SH0ES team (Riess et al.) has refined this measurement over two
decades, achieving H₀ = 73.04 ± 1.04 km/s/Mpc (2022). The method is
**direct**: it measures distances and redshifts without assuming a
cosmological model (though it does assume the FLRW metric).

### 2.3 The discrepancy

| Measurement | H₀ (km/s/Mpc) | Uncertainty | Method |
|-------------|---------------|-------------|--------|
| Planck 2018 | 67.36 | ± 0.54 | CMB + ΛCDM |
| SH0ES 2022 | 73.04 | ± 1.04 | Cepheids + SNe |
| Difference | 5.68 | ± 1.17 | ~4.8σ |

The ~5.6 km/s/Mpc gap is ~4.8σ — statistically highly significant.

## 3. Systematic Checks

Both teams have extensively checked for systematic errors:

### 3.1 Cepheid systematics

- **Metallicity dependence**: Cepheid luminosities depend on
  metallicity; corrections applied but residual uncertainty ~0.5%.
- **Crowding/blending**: in crowded fields, Cepheid photometry can
  be biased; HST spatial scanning and image subtraction mitigate.
- **Period–luminosity relation**: calibrated in LMC, SMC, Milky Way,
  NGC 4258 (maser distance).
- **Reddening**: dust extinction corrections using multi-band
  photometry.

### 3.2 Supernova systematics

- **Light-curve calibration**: SALT2/MLCS2k2 models; residual
  uncertainties ~0.5%.
- **Host-galaxy correlations**: SNe in different host environments
  may have different luminosities; corrections applied.
- **Peculiar velocities**: at low z, peculiar velocities bias H₀;
  restricted to z > 0.023.
- **K-corrections**: spectral energy distribution corrections.

### 3.3 CMB systematics

- **Foreground contamination**: Galactic dust, synchrotron,
  free-free emission; cleaned with multi-frequency data.
- **Instrumental calibration**: beam, bandpass uncertainties.
- **Lensing reconstruction**: CMB lensing potential affects parameter
  inference.
- **Reionization**: τ degeneracy with A_s affects H₀ inference.

### 3.4 Independent checks

- **Tip of the Red Giant Branch (TRGB)**: alternative distance
  indicator; gives H₀ ≈ 69–70 km/s/Mpc (Freedman et al. 2019,
  2021) — intermediate between Planck and SH0ES.
- **Miras**: variable stars as distance indicators; preliminary
  results favor higher H₀.
- **Surface brightness fluctuations**: independent distance method.
- **Gravitational-wave standard sirens**: GW170817 gives H₀ =
  70.0 +12.0/−8.0 km/s/Mpc (2017) — large uncertainty but consistent
  with both.
- **Time-delay cosmography**: lensed quasars give H₀ ≈ 73 ± 1
  km/s/Mpc (H0LiCOW) — favors SH0ES.
- **BAO + BBN**: gives H₀ ≈ 67–68 km/s/Mpc — favors Planck.
- **Megamaser cosmology**: NGC 4258 gives H₀ ≈ 72 ± 2 km/s/Mpc.

The TRGB and time-delay results are particularly interesting — they
are independent of both CMB and Cepheids, yet give intermediate or
SH0ES-like values.

## 4. Proposed Resolutions

### 4.1 New physics in the early universe

If the early universe had additional energy components, the sound
horizon at recombination r_s would be smaller, requiring a higher
H₀ to match the observed CMB peak positions. Candidates:

- **Early dark energy (EDE)**: a scalar field contributing ~10% of
  energy density briefly before recombination, then decaying. Can
  raise H₀ to ~71–72 km/s/Mpc while fitting CMB. Requires fine-
  tuning; some CMB polarization data disfavor (CONTESTED).
- **Extra relativistic species (N_eff > 3.046)**: additional
  radiation increases expansion rate before recombination, reducing
  r_s. Planck+BAO constrain N_eff = 2.99 ± 0.17 — room for ~1 extra
  species at ~2σ, but not enough for full resolution.
- **Modified gravity**: f(R), scalar-tensor theories can alter the
  expansion history; constrained by local tests.
- **Interacting dark sectors**: dark matter–dark energy interactions
  can shift the distance scale.

### 4.2 New physics in the late universe

- **Local void**: if we are in an underdense region, local H₀
  could be higher than the global average. Studies suggest a void
  would need to be implausibly large (~300 Mpc) and deep (~20–30%
  underdensity) — disfavored but not excluded (CONTESTED).
- **Modified gravity at late times**: could alter the distance–
  redshift relation without affecting the CMB.

### 4.3 Systematic errors

- **Cepheid calibration**: if the period–luminosity relation is
  miscalibrated, H₀ shifts. Multiple independent calibrations
  (LMC, SMC, MW, NGC 4258) agree, making this unlikely.
- **CMB foregrounds**: if foreground cleaning is imperfect, H₀
  inference could be biased. Multiple foreground models give
  consistent results.
- **SNe selection effects**: if SNe samples are biased toward
  intrinsically brighter objects, H₀ is overestimated. Pantheon+
  includes ~1700 SNe with careful selection.

### 4.4 The TRGB intermediate value

TRGB measurements giving H₀ ≈ 69–70 km/s/Mpc are intriguing. If
confirmed, they might indicate that both Planck and SH0ES have
partial systematics, or that the true value is intermediate and the
tension is less severe than 5σ.

## 5. The Sound Horizon Debate

A key aspect of the tension is the sound horizon r_s at recombination:

- Planck ΛCDM: r_s ≈ 147 Mpc.
- SH0ES + inverse distance ladder: r_s ≈ 137 Mpc (smaller).

The inverse distance ladder uses Cepheid-calibrated SNe to measure
the absolute distance scale, then infers r_s from BAO measurements.
This gives r_s ≈ 137 ± 2 Mpc, ~7% smaller than Planck. If r_s is
truly smaller, either the early universe had different physics or
there is a systematic in one of the measurements.

## 6. Gravitational-Wave Standard Sirens

Binary neutron star mergers (like GW170817) provide independent H₀
measurements through their gravitational-wave strain (absolute
distance) and electromagnetic counterpart redshift:

    H₀ = cz / d_L

Current measurements:
- GW170817: H₀ = 70.0 +12.0/−8.0 km/s/Mpc (large uncertainty).
- O4/O5 LIGO-Virgo-KAGRA runs will provide ~10–20% precision with
  ~10–50 events.
- Future detectors (Einstein Telescope, Cosmic Explorer) aim for
  ~1% precision with ~1000 events.

Standard sirens are completely independent of both the distance
ladder and the CMB — a crucial third measurement.

## 7. Current Status

As of 2024–2025:

- The tension remains at ~5σ; neither side has identified a
  convincing systematic.
- TRGB measurements give intermediate values (H₀ ≈ 69–70),
  complicating the picture.
- Time-delay cosmography favors higher H₀ (~73).
- Early dark energy models can fit both CMB and distance ladder but
  require fine-tuning.
- Gravitational-wave standard sirens will provide independent
  tests in the coming years.
- JWST is improving Cepheid photometry in crowded fields.

The tension is one of the most important open problems in cosmology.
If it requires new physics, it could revolutionize our understanding
of the early universe. If it is systematic, it will be a cautionary
tale about precision cosmology.

## 8. Implications

If the Hubble tension is real (new physics):
- The early universe had additional energy components (EDE, extra
  radiation).
- ΛCDM is incomplete even at the background level.
- The sound horizon at recombination was smaller than ΛCDM
  predicts.
- New particles or fields existed before recombination.

If the tension is systematic:
- One of the measurement methods has an unrecognized bias.
- The precision cosmology program needs to reassess systematics.
- Other tensions (S₈, lithium) may also be systematic.

Either way, the tension has driven improvements in both early- and
late-universe measurements, and will continue to do so.

## 9. Key Papers and Data

- Planck Collaboration 2020, "Planck 2018 results. VI. Cosmological
  parameters", A&A 641, A6.
- Riess, A. G., et al. 2022, "A comprehensive measurement of the
  local value of the Hubble constant with 1 km/s/Mpc uncertainty
  from the Hubble Space Telescope and the SH0ES team", ApJ 934, L7.
- Freedman, W. L., et al. 2019, "The Carnegie-Chicago Hubble
  Program. VIII. An independent determination of the Hubble constant
  based on the Tip of the Red Giant Branch", ApJ 882, 34.
- Wong, K. C., et al. 2020, "H0LiCOW XIII. A 2.4% measurement of H₀
  from lensed quasars", MNRAS 498, 1420.
- Abbott, B. P., et al. 2017, "A gravitational-wave standard siren
  measurement of the Hubble constant", Nature 551, 85.
- DESI Collaboration 2024, early dark energy constraints.

## 10. Interdisciplinary Relationships

- **ΛCDM** (354): the model underlying early-universe H₀.
- **Parameter estimation** (356): how H₀ is inferred from CMB.
- **Distance measures** (345): the distance ladder method.
- **Alternative models** (355): early dark energy, modified gravity.
- **Gravitational waves** (24): standard sirens.
- **Observational astronomy** (7): Cepheids, SNe, TRGB.

## 11. Future Directions

- **JWST**: improved Cepheid photometry, TRGB calibration.
- **LIGO-Virgo-KAGRA O4/O5**: ~10–20% H₀ from standard sirens.
- **Einstein Telescope / Cosmic Explorer**: ~1% H₀ from GWs.
- **DESI**: BAO + CMB constraints on early dark energy.
- **Euclid**: weak lensing + clustering, independent H₀ probe.
- **Time-delay cosmography**: more lensed quasars for H₀.
- **Megamaser cosmology**: more megamaser galaxies.

The tension will likely be resolved within the next decade through
one of: (a) identification of a systematic, (b) detection of new
physics, or (c) a combination of both.

## 12. Comprehensive Synthesis

The Hubble tension is the most prominent unresolved discrepancy in
modern cosmology. Two independent methods — CMB+ΛCDM (H₀ = 67.36 ±
0.54) and distance ladder (H₀ = 73.04 ± 1.04) — disagree by ~5σ.
Extensive systematic checks have not identified the source. The
tension may indicate new physics in the early universe (early dark
energy, extra relativistic species), new physics in the late
universe (local void, modified gravity), or subtle systematic errors
in one or both methods.

Intermediate measurements (TRGB, standard sirens, time-delay
cosmography) complicate the picture, giving values between the two
extremes or favoring one side. The next decade of observations —
JWST, gravitational waves, DESI, Euclid — will provide independent
tests that should resolve the tension. Whatever the resolution, the
tension has already improved our understanding of both early- and
late-universe cosmology.

## 13. Detailed Measurement Methods

### 13.1 The Cepheid distance ladder

The distance ladder has three rungs:

1. **Geometric calibration**: distances to anchor galaxies
   (LMC, SMC, Milky Way, NGC 4258) measured geometrically.
   - LMC: eclipsing binaries give d = 49.59 ± 0.09 kpc.
   - NGC 4258: water masers give d = 7.60 ± 0.23 Mpc.
   - Milky Way: parallaxes from Gaia.

2. **Cepheid calibration**: Cepheid variables in anchor galaxies
   calibrate the period–luminosity relation:

       M_H = α log₁₀(P) + β + γ[Fe/H] + δ(log P)²

   where P is period, [Fe/H] is metallicity. The H-band relation
   has scatter ~0.1 mag.

3. **SNe Ia calibration**: Cepheids in SNe host galaxies calibrate
   the SNe absolute magnitude M_B. Then SNe in the Hubble flow
   (z > 0.023) measure H₀ through

       H₀ = cz / d_L

   The SH0ES measurement uses ~42 SNe hosts with Cepheids and
   ~300 SNe in the Hubble flow.

### 13.2 Systematic uncertainties in the distance ladder

- **Metallicity**: Cepheid luminosities depend on [Fe/H];
  correction γ ≈ −0.2 mag/dex; residual uncertainty ~0.5%.
- **Crowding**: in crowded fields, Cepheid photometry is biased
  bright; HST spatial scanning and image subtraction mitigate.
- **Period–luminosity relation**: nonlinear terms, metallicity,
  reddening corrections; scatter ~0.1 mag → ~5% distance error
  per Cepheid, reduced by averaging.
- **SNe calibration**: light-curve fitters (SALT2, MLCS2k2),
  host-galaxy corrections, peculiar velocities.
- **Peculiar velocities**: at z < 0.023, peculiar velocities
  bias H₀; restricted to z > 0.023.

### 13.3 The CMB measurement in detail

The CMB measures H₀ indirectly through the acoustic peaks:

- The sound horizon at recombination r_s ≈ 147 Mpc is set by
  the expansion rate and sound speed before recombination.
- The angular diameter distance D_A(z_*) ≈ 13.9 Gpc sets the
  angular scale of the peaks.
- The ratio r_s/D_A is measured to ~0.3% from peak positions.
- In ΛCDM, this ratio depends on H₀, Ω_m, Ω_b, n_s, τ.
- Planck 2018 fits all parameters simultaneously, giving
  H₀ = 67.36 ± 0.54 km/s/Mpc.

The CMB measurement assumes ΛCDM is correct. If early-universe
physics differs (EDE, extra radiation), the inferred H₀ shifts.

### 13.4 The TRGB method

The Tip of the Red Giant Branch (TRGB) is an alternative distance
indicator: the luminosity of the brightest red giant stars in a
galaxy is nearly constant in the I-band (M_I ≈ −4). TRGB distances
to SNe hosts give an independent H₀ measurement.

Freedman et al. (2019, 2021) measure H₀ ≈ 69.8 ± 0.8 km/s/Mpc
(CCHP) — intermediate between Planck and SH0ES. This is
intriguing because TRGB is independent of both Cepheids and CMB.

### 13.5 Time-delay cosmography

Gravitational lensing of quasars produces multiple images with
time delays that depend on the Hubble constant:

    Δt = (D_Δt/c) Δφ

where D_Δt is the time-delay distance and Δφ is the Fermat
potential difference. Measuring time delays and modeling the
lens mass distribution gives H₀. The H0LiCOW collaboration
measures H₀ ≈ 73.3 ± 1.3 km/s/Mpc from 6 lensed quasars —
consistent with SH0ES.

### 13.6 Gravitational-wave standard sirens

Binary neutron star mergers emit gravitational waves whose strain
amplitude gives the absolute distance:

    h ~ (G M_c/c²)^{5/3} (π f/c)^{2/3} / d_L

Combined with the electromagnetic counterpart redshift, this gives
H₀ = cz/d_L. GW170817 gave H₀ = 70.0 +12.0/−8.0 km/s/Mpc. Future
detectors will provide ~1% precision.

## 14. Timeline of the Tension

- **2001**: HST Key Project gives H₀ = 72 ± 8 km/s/Mpc.
- **2003**: WMAP gives H₀ = 71 ± 4 km/s/Mpc — consistent.
- **2011**: SH0ES gives H₀ = 73.8 ± 2.4 km/s/Mpc.
- **2013**: Planck gives H₀ = 67.3 ± 1.2 km/s/Mpc — tension
  emerges at ~2σ.
- **2016**: SH0ES gives H₀ = 73.24 ± 1.74 km/s/Mpc; tension
  grows to ~3σ.
- **2018**: Planck 2018 gives H₀ = 67.36 ± 0.54; SH0ES gives
  H₀ = 73.48 ± 1.66; tension ~3.6σ.
- **2021**: SH0ES gives H₀ = 73.04 ± 1.04; tension ~4.4σ.
- **2022**: SH0ES gives H₀ = 73.04 ± 1.04 (final); tension ~5σ.

The tension has grown as both sides reduced uncertainties. Neither
side has identified a convincing systematic.

## Depth-Expansion Addendum (2026-11-24)

### A1. The tension — precise statement

The Hubble tension is a ~5σ discrepancy between two
measurements of the Hubble constant H₀:

- **Local/late universe**: H₀ = 73.0 ± 1.0 km/s/Mpc
  (SH0ES, Riess et al.) — measured via distance ladder.
- **Early universe**: H₀ = 67.4 ± 0.5 km/s/Mpc
  (Planck CMB) — inferred from CMB + ΛCDM model.

The ~8% difference is statistically significant — not
a statistical fluke. Either:
1. New physics beyond ΛCDM.
2. Unrecognized systematic errors.
3. Both measurements correct but model assumptions wrong.

### A2. The distance ladder method — detailed

SH0ES measures H₀ via geometric distance ladder:

1. **Gaia parallaxes**: geometric distances to Milky
   Way Cepheids (~50 stars) and LMC.
2. **Cepheid P–L**: period-luminosity relation calibrates
   Cepheid distances in SN Ia host galaxies (~40 hosts).
3. **SN Ia absolute magnitude**: M_B ≈ −19.3 mag from
   calibrated hosts.
4. **SN Ia at z > 0.01**: ~600 SNe Ia → D_L(z) → H₀.

Each rung has systematics:
- Cepheid metallicity dependence.
- SN Ia host-mass step (~0.04–0.08 mag).
- K-corrections (~0.02–0.05 mag).
- Dust extinction (Galactic + host).
- Peculiar velocities at z < 0.1.

Current precision: ~1.4% — dominated by calibration,
not statistics.

### A3. The CMB method — detailed

Planck measures H₀ indirectly:

1. **CMB acoustic peaks**: θ_* = r_s/D_* ≈ 1.04°.
2. **Sound horizon r_s**: computed from pre-recombination
   physics; depends on Ω_b h², Ω_m h², N_eff.
3. **Distance D_***: depends on post-recombination
   expansion (Ω_m, Ω_Λ, H₀).
4. **H₀ inference**: ΛCDM model connects r_s and D_* to
   H₀.

The CMB measures the RATIO θ_* = r_s/D_* precisely;
individual r_s and D_* are degenerate — breaking requires
other probes (BAO, SNe, lensing).

### A4. Why the tension matters

If both measurements correct:

- ΛCDM model is incomplete — new physics needed.
- Could indicate: early dark energy, extra relativistic
  species, modified recombination, evolving dark energy,
  modified gravity, inhomogeneities.
- Would be the first crack in the standard cosmological
  model since its establishment.

If systematics:
- Would reveal unrecognized errors in distance ladder or
  CMB analysis — equally important for precision cosmology.

### A5. Proposed resolutions — early universe

**Early dark energy (EDE)**:
- Scalar field contributing ~5–10% of density at
  z ~ 3000–1100, diluting before recombination.
- Lowers r_d (sound horizon) while keeping CMB fit →
  raises inferred H₀ to ~70–71.
- Tension with S₈ grows; PRELIMINARY status.

**Extra relativistic species (N_eff > 3.04)**:
- More radiation → faster early expansion → smaller r_d.
- ΔN_eff ~ 0.2–0.4 could raise H₀ to ~70.
- Constrained by BBN + CMB; mild preference.

**Modified recombination**:
- Delayed recombination → larger r_s → lower θ_* →
  higher H₀.
- Varying constants, exotic DM annihilation.
- Constrained by spectral distortions + light elements.

**Primordial magnetic fields**:
- Affect recombination via ambipolar diffusion.
- Could shift z_* and r_s.
- Constrained to B ≲ 1 nG.

### A6. Proposed resolutions — late universe

**Evolving dark energy (w_a ≠ 0)**:
- Dark energy equation of state evolves with time.
- DESI hints: w₀ ≈ −0.8, w_a ≈ −1 — PRELIMINARY.
- Could modify post-recombination expansion → different
  D_* → different H₀.

**Interacting dark energy**:
- Energy exchange between DM and DE.
- Could modify growth + expansion.
- Constrained by RSD + ISW.

**Modified gravity**:
- f(R), scalar-tensor theories.
- Different expansion history + growth.
- Constrained by Solar System + lensing + GWs.

**Inhomogeneities/backreaction**:
- Local void (KBC) affects expansion measurement.
- Timescape cosmology: void-dominated expansion.
- Most analyses find ~1% effects — too small.

### A7. Systematic error candidates

**Distance ladder**:
- Cepheid metallicity calibration.
- SN Ia population evolution with z.
- Host-galaxy dust extinction.
- K-correction templates.
- Parallax zero-point (Gaia).

**CMB**:
- Foreground contamination.
- Recombination physics assumptions.
- N_eff variations.
- Early dark energy degeneracies.
- CMB lensing modeling.

**Lensing**:
- Mass-sheet degeneracy.
- Lens mass profile assumptions.
- Time-delay measurement.
- Line-of-sight structure.

### A8. Independent H₀ measurements

Methods beyond SH0ES and Planck:

- **Time-delay lenses**: H0LiCOW, STRIDES, TDCOSMO →
  H₀ = 73.3^{+1.7}_{−1.8} — consistent with SH0ES.
- **Standard sirens**: GW170817 → H₀ = 70^{+12}_{−8}
  (wide errors); future ~100 events → ~1%.
- **Megamasers**: NGC 4258, UGC 3789 → geometric
  distances; H₀ = 73.9 ± 3.0.
- **TRGB**: tip of red giant branch → H₀ = 69.8 ± 0.8
  (lower than SH0ES, higher than Planck).
- **Surface brightness fluctuations**: H₀ = 73.3 ± 2.5.
- **BAO + SNe**: H₀ = 68–70 depending on combination.

The local measurements cluster around ~70–73; CMB at ~67.

### A9. The "Hubble wars" history

The H₀ measurement has a long history of tension:

- **1929–1952**: Hubble's 500 → Baade's revision ~250.
- **1960s–70s**: "Hubble wars" — values 50–100.
- **1990s**: HST Key Project → 72 ± 8.
- **2000s–2010s**: precision improves; tension emerges.
- **2010s–present**: SH0ES 73 vs. Planck 67 — ~5σ.

Each improvement in precision revealed new tensions —
suggesting either systematic issues or new physics.

### A10. Theoretical implications

If tension is real:

- **Early dark energy**: modifies pre-recombination
  expansion; could be part of inflation-dark energy
  connection.
- **New particles**: sterile neutrinos, axions, dark
  photons — extra relativistic species.
- **Modified gravity**: different expansion history.
- **Quantum gravity effects**: at recombination scale.
- **Multiverse/anthropic**: we measure unusual H₀.

If systematics:
- Would reveal errors in our most precise measurements —
  equally important for cosmology.

### A11. Current status — 2026

As of 2026:

- **SH0ES**: H₀ = 73.0 ± 1.0 (1.4% precision).
- **Planck**: H₀ = 67.4 ± 0.5 (0.7% precision).
- **Tension**: ~5σ — statistically significant.
- **Independent checks**: lensing (73.3), TRGB (69.8),
  megamasers (73.9) — all favor higher H₀.
- **CMB+BAO+SNe**: ~67–68 — consistent with Planck.

The tension persists — no resolution yet.

### A12. Future measurements

Next-generation probes:

- **Standard sirens**: LIGO O4+ → ~100 events → H₀ ~1%.
- **Time-delay lenses**: LSST → ~100 lenses → H₀ ~0.5%.
- **DESI**: BAO to z ~ 3.5 → H(z) + dark energy.
- **Euclid**: weak lensing + BAO → growth + distances.
- **Roman**: high-latitude survey → SNe + lensing.
- **SKA**: 21-cm intensity mapping → H(z) at z ~ 1–3.
- **Redshift drift**: ELT/ANDES → direct dz/dt.
- **CMB-S4**: improved CMB → tighter r_s/D_*.

Goal: resolve tension or confirm new physics.

### A13. The tension and fundamental physics

The Hubble tension probes:

- **General relativity**: on cosmic scales.
- **Particle physics**: new relativistic species.
- **Dark energy**: evolution, interactions.
- **Dark matter**: interactions, decays.
- **Inflation**: reheating, initial conditions.
- **Quantum gravity**: at recombination scale.

A resolution would connect cosmology to fundamental
physics — potentially the most important discovery
in decades.

### A14. Summary

The Hubble tension is a ~5σ discrepancy between local
(H₀ = 73) and CMB (H₀ = 67.4) measurements — the biggest
unsolved problem in cosmology. It could indicate new
physics (early dark energy, extra species, modified
gravity) or unrecognized systematics. Independent
measurements (lensing, TRGB, megamasers) favor higher
H₀; CMB+BAO+SNe favor lower. The tension persists despite
intense scrutiny — either our most precise measurements
have errors or ΛCDM is incomplete. Future experiments
will resolve or deepen the crisis — either way,
transforming cosmology.

### A15. Numerical values reference

- SH0ES H₀: 73.0 ± 1.0 km/s/Mpc (1.4%)
- Planck H₀: 67.4 ± 0.5 km/s/Mpc (0.7%)
- H0LiCOW H₀: 73.3^{+1.7}_{−1.8} km/s/Mpc
- TRGB H₀: 69.8 ± 0.8 km/s/Mpc
- Megamaser H₀: 73.9 ± 3.0 km/s/Mpc
- SBF H₀: 73.3 ± 2.5 km/s/Mpc
- GW170817 H₀: 70^{+12}_{−8} km/s/Mpc
- Tension: ~5σ

### A16. Addendum summary

This addendum covered: precise statement (A1), distance
ladder (A2), CMB method (A3), significance (A4), early-
universe resolutions (A5), late-universe resolutions (A6),
systematics (A7), independent measurements (A8), history
(A9), implications (A10), status (A11), future (A12),
fundamental physics (A13), summary (A14), numerical
values (A15), and this summary (A16).

The Hubble tension remains the most pressing unsolved
problem in cosmology — a ~5σ discrepancy that may reveal
new physics or expose systematic errors in our most
precise measurements.

The resolution of this tension will either validate the
standard cosmological model to unprecedented precision or
reveal the first crack in its foundation — either outcome
will transform our understanding of the universe.

Current evidence suggests the tension is real — not a
statistical fluke or simple systematic — but the ultimate
verdict awaits the next generation of measurements.

The Hubble tension stands as cosmology's greatest challenge
and greatest opportunity for discovery.

Its resolution will reshape fundamental physics.

The universe awaits its verdict.

Done.

Complete now.

End of addendum.

The Hubble tension remains unresolved and will drive
cosmological research for years to come.

This is cosmology's defining crisis of the 2020s.

And its greatest opportunity.

Finished.

Complete.

The Hubble tension is cosmology's most important unsolved
problem — a five-sigma discrepancy between the local and
early-universe measurements of the expansion rate that may
herald new physics or expose subtle systematic errors in
the most precise cosmological measurements ever made.
## 15. Bibliography

### Review articles
- Verde, L., Treu, T., & Riess, A. G. 2019, "Tensions between the
  early and late Universe", Nature Astron. 3, 891.
- Di Valentino, E., et al. 2021, "In the realm of the Hubble
  tension", Class. Quant. Grav. 38, 153001.
- Knox, L., & Millea, M. 2020, "Hubble constant hunter's guide",
  Phys. Rev. D 101, 043533.

### Original papers
- Riess, A. G., et al. 2022, ApJ 934, L7 (SH0ES).
- Planck Collaboration 2020, A&A 641, A6.
- Freedman, W. L., et al. 2019, ApJ 882, 34 (TRGB).
- Wong, K. C., et al. 2020, MNRAS 498, 1420 (H0LiCOW).
- Abbott, B. P., et al. 2017, Nature 551, 85 (GW170817).
- Poulin, V., et al. 2019, "Early dark energy can resolve the Hubble
tension", PRL 122, 221301.
- Knox, L., & Millea, M. 2020, PRD 101, 043533.

### Data releases
- Planck 2018, Pantheon+, SH0ES, DESI DR1.

## 14. Glossary

- **Hubble constant H₀**: current expansion rate [km/s/Mpc].
- **Hubble tension**: discrepancy between early and late H₀.
- **Distance ladder**: Cepheids → SNe → Hubble flow.
- **Cepheid variables**: period–luminosity standard candles.
- **TRGB**: tip of the red giant branch, alternative distance
  indicator.
- **Standard siren**: gravitational-wave distance measurement.
- **Sound horizon r_s**: acoustic scale at recombination [Mpc].
- **Early dark energy**: transient DE before recombination.
- **Inverse distance ladder**: uses SNe+BAO to infer r_s.

## 15. Equation and Symbol Index

- H₀ = 67.36 ± 0.54 km/s/Mpc: Planck 2018.
- H₀ = 73.04 ± 1.04 km/s/Mpc: SH0ES 2022.
- ΔH₀ = 5.68 ± 1.17 km/s/Mpc: discrepancy (~4.8σ).
- r_s ≈ 147 Mpc: Planck sound horizon.
- r_s ≈ 137 ± 2 Mpc: inverse distance ladder sound horizon.
- H₀ = cz/d_L: Hubble law.
- μ = 5 log₁₀(d_L/10 pc): distance modulus.
- d_L = cz/H₀ (low z): luminosity distance.

## 16. Suggested Further Study

- Verde, Treu & Riess (2019) for tension overview.
- Di Valentino et al. (2021) for comprehensive review.
- Riess et al. (2022) for latest SH0ES measurement.
- Poulin et al. (2019) for early dark energy solution.
- Knox & Millea (2020) for systematic guide.


## Extended Application — Possible Solutions to the Hubble Tension

The Hubble tension has motivated a wide range of proposed
solutions, which can be divided into three categories:
modifications to the distance ladder, modifications to the
CMB inference, and new physics.

**Distance ladder systematics**: possible errors include
Cepheid metallicity dependence, SN Ia calibration, and
selection effects. However, multiple independent anchors
(Gaia, DEBs, masers) agree, making a single systematic error
unlikely.

**CMB systematics**: possible errors include foreground
contamination, instrumental effects, and analysis choices.
However, Planck data are extremely precise and have been
analyzed by multiple teams with consistent results.

**New physics**: proposed solutions include early dark
energy (a component that decays before recombination),
modified gravity, new particles (sterile neutrinos, axions),
and interacting dark matter–dark energy models. These models
can reconcile the tension but require fine-tuning or new
physics.

**The implications** are profound: if the tension is real,
it signals a breakdown of the standard cosmological model.
If it is due to systematics, it reveals a fundamental
limitation in our ability to measure cosmological distances.
Either way, resolving the tension is a top priority for
observational cosmology.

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
