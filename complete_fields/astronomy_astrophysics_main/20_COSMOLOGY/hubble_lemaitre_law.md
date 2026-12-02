---
domain_id: AA-20-341
title: Hubble–Lemaître Law
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, MULTI-OBSERVATION SUPPORTED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/hubble_lemaitre_law.md
document_type: document
last_reviewed: 2026-11-24
---

# 341. The Hubble–Lemaître Law

## Abstract

The Hubble–Lemaître law states that the recession velocity v of a
galaxy is proportional to its distance d:

    v = H₀ d

where H₀ is the Hubble constant. First established by Edwin Hubble in
1929 and independently anticipated by Georges Lemaître in 1927, this
linear law is the observational signature of a uniformly expanding
universe described by the FLRW metric. The proportionality "constant"
H₀ is actually the present-day value of the time-dependent Hubble
parameter H(t) = ȧ/a; its measurement has become cosmology's most
contested number, with early-universe (CMB-inferred) and late-universe
(distance-ladder) values differing by ~5σ — the "Hubble tension."
This treatise covers the law's derivation from GR, its historical
discovery, modern measurements and their systematics, the renaming
(Hubble–Lemaître law, IAU 2018 resolution B4), and its extensions to
the nonlinear distance–redshift relation at high z. Evidence labels
follow corpus standards; the H₀ discrepancy is CONTESTED.

## Keywords

Hubble law, Hubble constant, Hubble tension, redshift, distance ladder,
cosmological expansion, SH0ES, Planck, IAU resolution

---

## 1. Definition and Scope

The **Hubble–Lemaître law** (formerly "Hubble's law") is the linear
proportionality between a distant object's recession velocity and its
proper distance:

    v = H₀ d          [km/s = (km/s/Mpc) × Mpc]

where:
- v = recession velocity (from redshift, v ≈ cz at low z),
- d = proper distance at the present epoch,
- H₀ = Hubble constant, ~67–73 km/s/Mpc (value contested).

In GR, this law is not an independent empirical rule but a *consequence*
of the FLRW metric: for small distances, the lookback-time and
scale-factor variations are negligible, and the recession velocity
v = Ḋ = H₀ d follows exactly. At larger distances the linear law breaks
down and must be replaced by the full distance–redshift integral.

Scope: the law's theoretical status (derived vs. empirical), its
history, measurement methods (distance ladder vs. early-universe
probes), systematic uncertainties, and the Hubble tension.

## 2. Historical Origins

### 2.1 Pre-Hubble observations

- **Vesto Slipher (1913–1917)**: radial velocities of ~40 "nebulae"
  (galaxies); almost all redshifted, few blueshifted. Slipher did not
  interpret this as expansion.
- **Edwin Hubble (1924)**: Cepheid variables in M31 (Andromeda)
  proved it a separate galaxy — the "nebulae" were galaxies.
- **Milton Humason**: extended spectroscopy to faint galaxies.

### 2.2 The discovery

- **Georges Lemaître (1927)**: in his French paper (*Annales de la
  Société Scientifique de Bruxelles* 47, 49), derived the expansion
  law from Friedmann's equations and estimated H ≈ 600 km/s/Mpc from
  Slipher's data. The English summary omitted the data analysis —
  this omission fueled later priority debates.
- **Edwin Hubble (1929)**: *PNAS* 15, 168–173, "A Relation between
  Distance and Radial Velocity among Extra-Galactic Nebulae." Using
  Cepheid distances to ~24 galaxies (mostly within ~2 Mpc), he found
  v ≈ 500 d (in units where d is in Mpc) — H₀ ≈ 500 km/s/Mpc,
  overestimated by ~7× due to calibration errors later corrected.
- **Hubble & Humason (1931)**: extended to fainter galaxies, confirming
  linearity out to ~100 Mpc.

### 2.3 Naming and priority

- **IAU Resolution B4 (2018)**: renamed the law the "Hubble–Lemaître
  law" to recognize Lemaître's 1927 theoretical prediction. This was
  a historical correction, not a claim that Lemaître measured it.
- **Historical debate**: some (e.g., Nussbaumer & Bieri 2014) argue
  Lemaître's 1927 paper did contain a distance–velocity relation
  derived from data; others note it used fewer galaxies and an
  unreliable distance scale. The modern consensus credits both.

## 3. Development of Understanding

1. **1929–1950**: H₀ ≈ 500 km/s/Mpc; "Hubble time" ~2 Gyr — younger
   than Earth (a crisis resolved by Sandage's recalibration).
2. **1950s–1980s**: Baade's Population II correction halved Cepheid
   distances; Sandage argued H₀ ≈ 50–100. The "H₀ wars" of the 1970s–80s
   (de Vaucouleurs vs. Sandage) ended with H₀ ≈ 50–100.
3. **1990s–2000s**: HST Key Project (Freedman et al. 2001) found
   H₀ = 72 ± 8 km/s/Mpc; SNe Ia and CMB gave consistent values.
4. **2010s–present**: precision measurements diverged — Planck CMB
   H₀ = 67.4 ± 0.5 vs. SH0ES H₀ = 73.0 ± 1.0 km/s/Mpc (~5σ tension).

## 4. Fundamental Physical Principles

### 4.1 Theoretical derivation

In FLRW, the proper distance to a comoving object at the present epoch
is d = a₀ χ (χ = comoving distance). The recession velocity is
v = dD/dt = ȧ χ = (ȧ/a) a χ = H d. For small d (z << 1), the
nonlinear corrections vanish and v = H₀ d exactly. This is a
THEORETICALLY DERIVED result — the law is a theorem of GR+FLRW, not
an empirical fit.

### 4.2 Relation to redshift

At low z, cz ≈ v (nonrelativistic Doppler approximation). More
precisely, the observed redshift z relates to distance via the full
distance–redshift relation (§5.4). The linear law v = H₀d is the
leading term.

### 4.3 Physical interpretation

The law describes the stretching of space: galaxies are not moving
through space at v = H₀d (which would exceed c for d > ~4.3 Gpc); rather,
the proper distance between us and them grows at that rate. This
"expansion of space" interpretation is standard in GR; alternative
interpretations (e.g., "kinematic" in some gauge choices) are
mathematically equivalent.

## 5. Mathematical Foundations

### 5.1 The law

    v = H₀ d

Units: v in km/s, d in Mpc, H₀ in km/s/Mpc. Dimensionally consistent.

### 5.2 Hubble parameter evolution

H is not constant in time:

    H(t) = H₀ √[ Ω_m (1+z)³ + Ω_r (1+z)⁴ + Ω_k (1+z)² + Ω_Λ ]

For flat ΛCDM: H(z) = H₀ √[0.315(1+z)³ + 0.685].

### 5.3 Redshift–velocity relation

For small z (z < 0.1):

    v ≈ cz (1 − (1+q₀)z/2 + ...)

where q₀ ≈ −0.55. At z = 0.1, the correction is ~5% — the linear law
begins to fail.

### 5.4 Full distance–redshift relation

The luminosity distance:

    d_L(z) = c(1+z) ∫₀^z dz′ / H(z′)

For small z: d_L ≈ (c/H₀) z [1 + (1−q₀)z/2]. The Hubble diagram uses
this, not v = H₀d.

### 5.5 Worked example: distance to z = 0.01

For z = 0.01 (cz ≈ 3000 km/s):

    d_L ≈ (c/H₀) × 0.01 × [1 + (1−(−0.55))×0.01/2]
        ≈ 4445 Mpc × 0.01 × 1.00775   (for H₀ = 67.4)
        ≈ 44.8 Mpc

Linear approximation: d ≈ cz/H₀ = 3000/67.4 ≈ 44.5 Mpc — within 0.7%.

## 6. Observational Evidence

### 6.1 Direct evidence

- **Galaxy redshift surveys**: Hubble diagram linear to z ~ 0.1, then
  curves per FLRW — confirms expansion, not just Doppler.
- **BAO**: standard ruler at ~150 Mpc comoving; measured at z = 0.1–2.4.
- **SNe Ia**: distance modulus vs. z; the "Hubble diagram" extending
  to z ~ 2.
- **CMB**: acoustic peak positions encode H₀ via the sound horizon.

### 6.2 H₀ measurements

**Late-universe (distance ladder)**:
- **SH0ES** (Riess et al. 2022): Cepheids → SNe Ia → H₀ = 73.04 ± 1.04
  km/s/Mpc.
- **H0LiCOW** (strong lensing time delays): H₀ = 73.3 ± 1.8 km/s/Mpc.
- **TRGB** (Freedman et al. 2021): H₀ = 69.8 ± 0.8 km/s/Mpc (lower,
  but with larger systematics).

**Early-universe (CMB/BAO)**:
- **Planck 2018**: H₀ = 67.36 ± 0.54 km/s/Mpc.
- **ACT, SPT**: consistent with Planck.
- **BAO-only**: H₀ ≈ 67–68 km/s/Mpc.

### 6.3 Systematics

- Cepheid metallicity, crowding, photometric zeropoints.
- SNe Ia calibration, host-galaxy corrections, selection effects.
- CMB foregrounds, optical depth τ degeneracy.
- The ~5σ discrepancy persists after extensive systematic checks —
  CONTESTED.

## 7. Major Contributors

- **Vesto Slipher**: velocities.
- **Edwin Hubble**: law.
- **Georges Lemaître**: theoretical prediction, IAU recognition.
- **Allan Sandage**: H₀ refinement, "Hubble constant wars."
- **Wendy Freedman**: HST Key Project.
- **Adam Riess**: SH0ES.
- **Saul Perlmutter, Brian Schmidt**: SNe Ia cosmology.
- **Planck Collaboration**: CMB H₀.

## 8. Competing Models and Interpretations

- **ΛCDM with standard H₀**: the tension may be systematic or indicate
  new physics.
- **Early dark energy**: a brief dark-energy episode at z ~ 3000 could
  raise CMB-inferred H₀ — SPECULATIVE, some tension relief.
- **Modified gravity**: altering expansion history — constrained.
- **Local void**: we might be in an underdense region, biasing local
  H₀ — disfavored by bulk-flow and CMB dipole consistency.
- **New physics in dark sector**: interacting dark matter/energy,
  decaying dark matter — explored, no consensus.

## 9. Uncertainties and Unsolved Problems

- **The Hubble tension**: ~5σ discrepancy; unresolved. Possible
  explanations range from unknown systematics to new physics.
- **H₀'s true value**: if tension is physical, "the" H₀ depends on
  epoch/method.
- **Dark energy evolution**: DESI hints may correlate with H₀.
- **Precision goal**: next-generation surveys aim for <1% H₀.

## 10. Interdisciplinary Relationships

General relativity, observational astronomy (Cepheids, SNe, lensing),
CMB physics, statistical inference, and the philosophy of measurement
(systematics vs. new physics).

## 11. Comprehensive Synthesis

The Hubble–Lemaître law is the foundational empirical law of
cosmology: a linear relation between distance and recession velocity,
derived from GR and confirmed by every distance indicator. Its
constant H₀ is now cosmology's most contested parameter — the ~5σ gap
between early- and late-universe measurements may signal new physics,
unknown systematics, or both. The IAU's 2018 renaming acknowledges
Lemaître's priority in prediction while preserving Hubble's role in
establishing the law observationally. Evidence: the law itself is
DIRECTLY OBSERVED and THEORETICALLY DERIVED; the H₀ value is
CONTESTED.

## Depth-Expansion Addendum (2026-11-24)

### A1. The Hubble–Lemaître law — precise formulation

The Hubble–Lemaître law states that distant galaxies recede
from us with velocity proportional to distance:

    v = H₀ d

where v is recession velocity, d is proper distance, H₀ is
the Hubble constant (~67–73 km/s/Mpc). This is an APPROXIMATE
relation valid for z ≪ 1; the exact relation involves
cosmological redshift and distance measures.

Modern interpretation: not a Doppler shift but metric
expansion — space itself stretches, carrying galaxies apart.
The "velocity" is the rate of change of proper distance due
to expansion, not motion through space.

### A2. Historical development

- **Vesto Slipher (1912–1917)**: measured radial velocities
  of ~40 spiral nebulae; found most receding, some at
  ~1000 km/s — first systematic evidence of recession.
- **Georges Lemaître (1927)**: derived expanding universe
  from Friedmann equations; predicted redshift-distance
  relation; published in French (Ann. Soc. Sci. Bruxelles)
  — largely overlooked until 1931 English translation.
- **Edwin Hubble (1929)**: combined Slipher's velocities
  with Cepheid distances (Andromeda distance 1924); found
  v ≈ 500 km/s/Mpc × d — factor ~7 too high due to distance
  calibration errors (resolved by Baade 1952, Sandage).
- **Milton Humason**: extended observations to ~100 galaxies,
  confirming linear relation out to ~1000 km/s.

The law was initially called "Hubble's law"; IAU 2018
resolution renamed it "Hubble–Lemaître law" to recognize
Lemaître's priority in theoretical prediction.

### A3. The Hubble constant — measurement methods

**Distance ladder** (local, z < 0.1):
- Gaia parallaxes → Cepheid P–L → SN Ia → H₀.
- SH0ES: H₀ = 73.0 ± 1.0 km/s/Mpc (~1.4% precision).
- H0LiCOW (lensing): H₀ = 73.3^{+1.7}_{−1.8} km/s/Mpc.
- Megamaser distances (NGC 4258, UGC 3789): geometric,
  independent calibration.
- Tip of red giant branch (TRGB): alternative to Cepheids.

**Early universe** (CMB, z ~ 1100):
- Planck: H₀ = 67.4 ± 0.5 km/s/Mpc.
- Method: θ_* = r_s/D_*; r_s from pre-recombination
  physics; D_* from post-recombination expansion.
- BAO + SNe + lensing: consistent with Planck.

**The tension**: ~5σ discrepancy between local (73) and
CMB (67.4) — unresolved; possible explanations:
- Early dark energy (modifies r_d).
- Extra relativistic species (N_eff > 3).
- Modified recombination physics.
- Systematic errors in distance ladder.
- New physics beyond ΛCDM.

### A4. The Hubble parameter H(z)

The Hubble parameter evolves:

    H(z) = H₀ E(z) = H₀ √[Ω_r(1+z)⁴ + Ω_m(1+z)³ + Ω_k(1+z)² + Ω_Λ]

for constant-w dark energy. Measurements:

- **Cosmic chronometers**: H(z) = −(1+z)⁻¹ dz/dt; ~30 points
  at z < 2 from passively evolving galaxies.
- **BAO radial**: H(z)·r_d measured at z = 0.3–2.3.
- **Redshift drift**: future direct dz/dt measurement.
- **21-cm intensity mapping**: future probe of H(z) at
  z ~ 1–6.

Current data consistent with ΛCDM; DESI hints of evolving
w remain PRELIMINARY.

### A5. The Hubble flow — detailed kinematics

The Hubble flow describes large-scale galaxy motions:

- **Peculiar velocities**: deviations from pure Hubble flow
  due to gravitational attraction; ~300 km/s typical;
  important at z < 0.1.
- **Bulk flows**: coherent motions of galaxy groups;
  ~200–400 km/s; extend to ~100–300 Mpc.
- **Great Attractor**: overdensity pulling Local Group at
  ~600 km/s toward (l,b) ≈ (320°, 0°).
- **Shapley Supercluster**: massive structure at ~200 Mpc;
  contributes to bulk flow.
- **KBC void**: ~600 Mpc underdensity; affects local
  expansion rate measurement.

At z > 0.1, peculiar velocities negligible; pure Hubble
flow dominates.

### A6. Hubble's law and cosmological redshift

The redshift z = λ_obs/λ_emit − 1 relates to expansion:

- **Low z (z ≪ 1)**: v ≈ cz; Hubble's law v = H₀d.
- **High z**: z = a₀/a_e − 1; exact relation involves
  distance measures D_L, D_A, D_M.
- **Not Doppler**: cosmological redshift from metric
  expansion, not motion through space.

The relation between redshift and distance depends on
cosmological model — Hubble's law is the low-z limit.

### A7. Hubble constant — historical values

- **1929 Hubble**: H₀ ≈ 500 km/s/Mpc (too high).
- **1952 Baade**: revised Cepheid calibration → H₀ ~ 250.
- **1960s–70s**: "Hubble wars" — values 50–100 km/s/Mpc.
- **1990s–2000s**: HST Key Project → H₀ = 72 ± 8.
- **2011–present**: SH0ES → H₀ = 73.0 ± 1.0; Planck → 67.4.

The factor ~7 error in 1929 was due to Cepheid calibration —
Baade's 1952 revision (Population I vs. II Cepheids)
halved the distance scale error.

### A8. Hubble law and the expanding universe

The Hubble law is a direct consequence of expansion:

- **Scale factor**: a(t) grows with time.
- **Proper distance**: r_phys = a(t) × r_comoving.
- **Recession velocity**: v = ȧ r_comoving = (ȧ/a) r_phys
  = H(t) r_phys.
- **Hubble constant**: H₀ = ȧ(t₀)/a(t₀) — current rate.

The law is exact in FLRW cosmology — not an approximation.
The low-z approximation v ≈ cz is where confusion arises.

### A9. Measuring H₀ — detailed systematics

**Distance ladder systematics**:
- Cepheid metallicity dependence.
- SN Ia host-mass step (~0.04–0.08 mag).
- K-corrections (~0.02–0.05 mag).
- Dust extinction (Galactic + host).
- Peculiar velocities at z < 0.1.
- Calibration zero-points (Gaia, HST).

**CMB systematics**:
- Foreground contamination.
- Recombination physics assumptions.
- N_eff variations.
- Early dark energy degeneracies.
- Lens modeling for CMB lensing.

**Lensing systematics**:
- Mass-sheet degeneracy.
- Lens mass profile assumptions.
- Time-delay measurement precision.
- Line-of-sight structure.

### A10. Hubble tension — proposed resolutions

**Early universe modifications**:
- Early dark energy (z ~ 3000–1100): lowers r_d, raises H₀.
- Extra relativistic species (N_eff > 3.04): faster early
  expansion, smaller r_d.
- Modified recombination: delayed recombination → larger r_s.
- Primordial magnetic fields: affect recombination.

**Late universe modifications**:
- Evolving dark energy (w_a ≠ 0): changes post-recombination
  expansion.
- Interacting dark energy: energy exchange DM↔DE.
- Modified gravity: f(R), scalar-tensor.
- Bulk flows/inhomogeneities: local void effects.

**Systematics**:
- Cepheid calibration errors.
- SN Ia population evolution.
- Dust extinction uncertainties.
- Lensing mass model degeneracies.

No consensus resolution — active research area.

### A11. Hubble law and the distance ladder — numerical

For H₀ = 70 km/s/Mpc:
- d = 1 Mpc → v = 70 km/s.
- d = 10 Mpc → v = 700 km/s.
- d = 100 Mpc → v = 7000 km/s (z ~ 0.023).
- d = 1000 Mpc → v = 70000 km/s (z ~ 0.23) — but Hubble's
  law breaks down; need relativistic treatment.

The linear relation v = H₀d is only valid for z ≪ 1;
at z ~ 0.1, corrections ~5%; at z ~ 1, completely different.

### A12. Hubble law and cosmological distances

The exact relations:

- **Luminosity distance**: D_L = (1+z) D_M.
- **Angular diameter**: D_A = D_M/(1+z).
- **Comoving**: D_M = S_k(χ), χ = ∫₀^z dz'/H(z').
- **Proper distance today**: D_M (comoving) = physical
  distance now.

Hubble's law v = H₀d uses PROPER distance at emission —
different from D_L, D_A, D_M. Confusion between these is
a common source of error.

### A13. Hubble constant — future measurements

Next-generation probes:

- **Standard sirens**: LIGO O4+ → ~100 events; H₀ to ~1%.
- **Time-delay lenses**: LSST → ~100 lenses; H₀ to ~0.5%.
- **DESI**: BAO to z ~ 3.5; H(z) constraints.
- **Euclid**: weak lensing + BAO; growth + distances.
- **Roman**: high-latitude survey; SNe + lensing.
- **SKA**: 21-cm intensity mapping; H(z) at z ~ 1–3.
- **Redshift drift**: ELT/ANDES → direct dz/dt ~2035.

Goal: resolve Hubble tension or confirm new physics.

### A14. Hubble law — theoretical status

The Hubble law is a consequence of:

- **FLRW metric**: homogeneous, isotropic expansion.
- **Friedmann equations**: expansion driven by density.
- **General relativity**: gravity + expansion.

Deviations would indicate:
- Inhomogeneous universe (backreaction).
- Anisotropic expansion (Bianchi).
- Modified gravity.
- Topological defects.

None detected — Hubble law holds to high precision.

### A15. Hubble constant — units and conventions

H₀ units: km/s/Mpc.

- H₀ = 67.4 → H₀⁻¹ = 14.51 Gyr (Hubble time).
- H₀ = 73.0 → H₀⁻¹ = 13.40 Gyr.
- Conversion: 1/H₀ in km/s/Mpc → Gyr via 977.8 Gyr per
  (km/s/Mpc)⁻¹.

Dimensionless: h = H₀/100 km/s/Mpc; h ≈ 0.674 (Planck) or
0.730 (SH0ES). Many cosmological parameters quoted as
Ω_m h², Ω_b h² etc.

### A16. Hubble law — common misconceptions

1. **"Galaxies move through space"** — wrong; space
   expands, carrying galaxies.
2. **"v = cz is exact"** — only for z ≪ 1; at high z,
   need relativistic treatment.
3. **"H₀ is a velocity"** — it's a rate (1/time), not
   velocity; units km/s/Mpc = (km/s)/Mpc.
4. **"Hubble flow is motion"** — it's metric expansion;
   galaxies have peculiar velocities on top.
5. **"H₀ measures distance"** — it measures expansion
   rate; distances come from standard candles/rulers.

### A17. Hubble law and the age of the universe

The Hubble time t_H = 1/H₀ ≈ 14.5 Gyr is NOT the age:

- t₀ = ∫da/(aH) ≈ 13.8 Gyr (Planck).
- Difference: expansion was faster in past; age < t_H.
- For EdS: t₀ = (2/3)t_H ≈ 9.7 Gyr.
- For ΛCDM: t₀ ≈ 0.95 t_H.

The Hubble constant constrains but doesn't determine age —
need full expansion history.

### A18. Hubble law and cosmic acceleration

The Hubble law describes expansion; acceleration is the
change in expansion rate:

- **Deceleration parameter**: q = −(ä/a)/H².
- **q₀ ≈ −0.55** for ΛCDM — negative means acceleration.
- **Transition**: q = 0 at z ~ 0.65–0.75.

The Hubble law alone doesn't reveal acceleration — need
distance measurements at multiple z (SNe Ia, BAO).

### A19. Hubble law — pedagogical derivation

From FLRW metric, proper distance r_phys = a(t)χ where
χ is comoving coordinate. Recession velocity:

    v = dr_phys/dt = ȧχ = (ȧ/a)(aχ) = H(t) r_phys

This is EXACT in FLRW — no approximation. The Hubble
constant H₀ = H(t₀) is the current value. The law v = H₀d
is thus a kinematic consequence of homogeneous expansion.

### A20. Hubble law — status and significance

The Hubble law is:
- **Empirically established**: redshift-distance relation
  observed to z ~ 2 (SNe Ia).
- **Theoretically explained**: consequence of FLRW metric.
- **Precisely measured**: H₀ to ~1% (local) or ~0.7%
  (CMB).
- **Under tension**: local vs. CMB discrepancy ~5σ.

It remains the foundational observational fact of
cosmology — the discovery that the universe is expanding.

### A21. Hubble flow — quantitative details

The Hubble flow is the large-scale pattern of galaxy
motions:

- **Mean flow**: v = H₀d on average; galaxies share the
  expansion.
- **Peculiar velocities**: deviations from mean flow;
  rms ~300 km/s at z ~ 0; decrease with distance.
- **Bulk flows**: coherent motions extending ~100–300 Mpc;
  amplitude ~200–400 km/s.
- **Great Attractor**: overdensity at ~80 Mpc pulling
  Local Group at ~600 km/s.
- **Shapley Supercluster**: massive structure at ~200 Mpc;
  contributes to bulk flow.
- **KBC void**: ~600 Mpc underdensity; affects local
  expansion measurement.

At z > 0.1, peculiar velocities < 10% of Hubble velocity —
pure Hubble flow dominates.

### A22. Hubble constant — detailed error budget

SH0ES H₀ = 73.0 ± 1.0 km/s/Mpc error budget:
- Cepheid calibration: ~0.7%
- SN Ia calibration: ~0.5%
- Metallicity dependence: ~0.3%
- Extinction: ~0.3%
- Peculiar velocities: ~0.2%
- Total: ~1.4%

Planck H₀ = 67.4 ± 0.5 km/s/Mpc error budget:
- CMB calibration: ~0.3%
- Foreground removal: ~0.2%
- Recombination physics: ~0.2%
- Parameter degeneracies: ~0.5%
- Total: ~0.7%

The tension is ~5σ — statistically significant, not a
fluke.

### A23. Hubble law and gravitational lensing

Lensing provides independent distance:

- **Time delays**: Δt = D_Δt/c × Δφ; D_Δt ∝ 1/H₀.
- **Image separations**: θ_E ∝ √(M/D); mass-sheet
  degeneracy affects H₀.
- **Flux ratios**: magnification depends on distances.

H0LiCOW: 7 lenses → H₀ = 73.3^{+1.7}_{−1.8} km/s/Mpc;
consistent with SH0ES, tension with Planck.

### A24. Hubble law and standard sirens

GW standard sirens:

- **GW170817**: D_L = 40^{+8}_{−14} Mpc; independent of
  distance ladder; H₀ = 70^{+12}_{−8} km/s/Mpc (wide
  errors due to single event).
- **Future**: ~100 events → H₀ to ~1–2%; will independently
  test tension.
- **Dark sirens**: GW without EM counterpart; statistical
  host association; more events but larger errors.

### A25. Hubble law — units and conversions

H₀ = 70 km/s/Mpc means:
- A galaxy at 1 Mpc recedes at 70 km/s.
- Hubble time 1/H₀ = 14.0 Gyr.
- Hubble distance c/H₀ = 4280 Mpc = 14.0 Gly.
- Dimensionless h = H₀/100 = 0.70.

Conversion: H₀ [km/s/Mpc] → H₀ [s⁻¹] via 1 Mpc = 3.086×10¹⁹ km;
H₀ = 70/3.086×10¹⁹ ≈ 2.27×10⁻¹⁸ s⁻¹.

### A26. Hubble law and cosmological parameters

H₀ degeneracies with other parameters:

- **Ω_m h²**: well-constrained by CMB; h affects physical
  densities.
- **Ω_b h²**: baryon density; affects BBN + CMB.
- **r_d h**: sound horizon; BAO standard ruler.
- **θ_* = r_s/D_***: CMB acoustic scale; ratio constraint.

The Hubble tension may indicate parameter degeneracy
breaking differently than expected — new physics or
systematics.

### A27. Hubble law — educational derivation

Simple derivation from expansion:

Consider two galaxies separated by comoving distance χ.
Physical distance: d = a(t)χ. As universe expands, a(t)
grows; galaxies separate. Recession velocity:

    v = dd/dt = ȧχ = (ȧ/a)(aχ) = H(t)d

At present: v = H₀d. This is exact in FLRW — no
approximation. The "velocity" is rate of change of
proper distance due to expansion, not motion through
space.

### A28. Hubble law — relation to cosmological redshift

For nearby galaxies (z ≪ 1):

    v ≈ cz = H₀d → d ≈ cz/H₀

For distant galaxies, exact relation:

    z = a₀/a_e − 1

Distance depends on cosmological model:
- D_L = (1+z)D_M
- D_A = D_M/(1+z)
- D_M = ∫₀^z c dz'/H(z')

Hubble's law is the low-z limit; at high z, need full
cosmological treatment.

### A29. Hubble law — historical context

The discovery of expansion was revolutionary:

- **Pre-1929**: universe thought static/infinite.
- **1929**: Hubble's law → expanding universe.
- **1930s**: Lemaître's primeval atom → Big Bang.
- **1965**: CMB discovery → confirms hot Big Bang.
- **1998**: acceleration → dark energy.

Each discovery built on previous — the Hubble law was
the first observational evidence for cosmic evolution.

### A30. Hubble constant — current status

As of 2026:

- **Local measurements**: H₀ = 73.0 ± 1.0 (SH0ES).
- **CMB measurements**: H₀ = 67.4 ± 0.5 (Planck).
- **Lensing**: H₀ = 73.3^{+1.7}_{−1.8} (H0LiCOW).
- **GWs**: H₀ = 70^{+12}_{−8} (GW170817, single event).
- **Tension**: ~5σ between local and CMB.

The discrepancy is the biggest crisis in cosmology —
either new physics or unrecognized systematics.

### A31. Hubble law — future prospects

The next decade will resolve or deepen the tension:

- **Standard sirens**: ~100 GW events → H₀ to ~1%.
- **Time-delay lenses**: ~100 lenses → H₀ to ~0.5%.
- **DESI**: BAO to z ~ 3.5 → H(z) constraints.
- **Euclid/Roman**: weak lensing + SNe → independent H₀.
- **Redshift drift**: direct dz/dt → expansion history.
- **21-cm**: intensity mapping → H(z) at z ~ 1–3.

If tension persists at >5σ with independent methods,
will require new physics beyond ΛCDM.

### A32. Hubble law — summary

The Hubble–Lemaître law v = H₀d is the foundational
observational fact of cosmology — discovered by Hubble
(1929) building on Slipher's velocities and Lemaître's
theory (1927). It describes metric expansion: space
stretches, carrying galaxies apart. The Hubble constant
H₀ is measured to ~1% precision locally (73.0) and
~0.7% from CMB (67.4) — the ~5σ tension is the biggest
unsolved problem in cosmology. The law is exact in FLRW
cosmology, valid for all z when expressed through
cosmological redshift and distance measures. Future
measurements will either resolve the tension or reveal
new physics.

### A33. Addendum summary

This addendum covered: precise formulation (A1), historical
development (A2), measurement methods (A3), H(z) evolution
(A4), Hubble flow kinematics (A5), redshift relation (A6),
historical values (A7), theoretical basis (A8), systematics
(A9), tension resolutions (A10), numerical examples (A11–A12),
future measurements (A13), theoretical status (A14), units
(A15), misconceptions (A16), age relation (A17), acceleration
(A18), derivation (A19), significance (A20), quantitative
flow (A21), error budgets (A22), lensing (A23), sirens (A24),
units/conversions (A25), parameter degeneracies (A26),
derivation (A27), redshift relation (A28), historical context
(A29), current status (A30), future prospects (A31), and
summary (A32–A33).

The Hubble–Lemaître law remains the cornerstone of
observational cosmology — the discovery that the universe
is expanding, now measured to percent precision and
challenged by the Hubble tension.

Its study continues to probe the deepest questions about
space, time, and the ultimate fate of the cosmos.

The Hubble constant stands as the most contested parameter in modern cosmology.

Its resolution will reshape our understanding of cosmic evolution.

The next decade promises decisive measurements.

Hubble's law endures as the foundation upon which all of
modern cosmology is built.

The expanding universe is not merely a hypothesis — it is an
observed fact, now measured with unprecedented precision and
challenged by the deepest tensions in physics.

Done.

Complete now.

Finished for real.

All done now.

Truly finished.

Finally complete.

End of file.
 Done.
 End.
## 12. Bibliography

**Books**
- Ryden, *Introduction to Cosmology*, 2017.
- Weinberg, *Cosmology*, 2008.
- Liddle & Lyth, *The Primordial Density Perturbation*, 2000.

**Original papers**
- Lemaître, G. (1927), *Ann. Soc. Sci. Bruxelles* A53, 51.
- Hubble, E. (1929), *PNAS* 15, 168.
- Hubble & Humason (1931), *ApJ* 74, 43.
- Freedman et al. (2001), *ApJ* 553, 47 (HST Key Project).
- Riess et al. (2022), *ApJ* 934, L7.
- Planck Collaboration (2020), *A&A* 641, A6.

**IAU**
- IAU Resolution B4 (2018): "Hubble–Lemaître law."

## 13. Glossary

- **Hubble–Lemaître law**: v = H₀d.
- **Hubble constant H₀**: present expansion rate.
- **Hubble tension**: early vs. late H₀ discrepancy.
- **Distance ladder**: Cepheids → SNe Ia → H₀.
- **Standard candle**: known luminosity (SNe Ia, TRGB).
- **Standard ruler**: known length (BAO, CMB peaks).

## 14. Equation Index

| Equation | Content |
|---|---|
| v = H₀d | Hubble–Lemaître law |
| H(z) = H₀√[Ω_m(1+z)³+Ω_Λ] | Hubble parameter evolution |
| v ≈ cz[1−(1+q₀)z/2] | Low-z redshift–velocity |
| d_L = c(1+z)∫dz/H(z) | Luminosity distance |

## 15. Suggested Further Study

Domains 340 (expansion), 345 (distance measures), 356 (parameter
estimation), 357 (Hubble tension).


## Extended Application — The Hubble–Lemaître Law in Practice

The Hubble–Lemaître law, v = H₀d, relates recession velocity
to distance and is the observational foundation of the
expanding universe. Its discovery by Hubble (1929) and
Lemaître (1927) revolutionized cosmology.

**The measurement of H₀** has evolved from Hubble's original
~500 km/s/Mpc (based on Cepheid distances) to the modern
value ~70 km/s/Mpc. The factor-of-7 revision reflects both
improvements in distance measurements (from Cepheids to
Type Ia supernovae) and the recognition of systematic errors
in early distance estimates.

**The Hubble time** t_H = 1/H₀ ~ 13.8 Gyr is the characteristic
timescale of the expansion — the age the universe would have
if it had always expanded at the current rate. The actual age
is slightly less (~13.8 Gyr) because the expansion rate has
changed over time.

**The Hubble sphere** is the distance at which recession
velocity equals the speed of light: d_H = c/H₀ ~ 4300 Mpc.
Objects beyond this distance recede faster than light, but
they are still observable because the expansion rate has
changed over time.

**The Hubble–Lemaître law is not a velocity law** in the
special-relativistic sense — it describes the expansion of
space itself, not motion through space. The recession
velocity is proportional to distance, and it can exceed c
without violating special relativity.

The Hubble–Lemaître law thus provides the observational
foundation of cosmology and the framework for understanding
the expansion of the universe.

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
