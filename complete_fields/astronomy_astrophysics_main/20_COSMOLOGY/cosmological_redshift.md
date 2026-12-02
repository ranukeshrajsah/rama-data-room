---
domain_id: AA-20-344
title: Cosmological Redshift
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-12-01
author_agent: devin-subagent
evidence_labels: [DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/cosmological_redshift.md
document_type: document
last_reviewed: 2026-12-01
---

# 344. Cosmological Redshift

## Abstract

Cosmological redshift is the stretching of photon wavelengths by the
expansion of space between emission and observation. In the FLRW
framework it is an exact kinematic effect — distinct from Doppler shift
and gravitational redshift — quantified by 1 + z = a₀/a_e, where a_e is
the scale factor at emission. It is the primary observable encoding the
distance and epoch of every distant source: galaxies, quasars, the CMB
(z ≈ 1100), and the Lyman-alpha forest. This treatise derives the
redshift from null geodesics, distinguishes it from Doppler and
gravitational redshifts, covers its measurement (spectroscopy), its use
as a distance indicator, the cosmological redshift drift (Sandage–Loeb
effect), and higher-order effects (Rees–Sciama, integrated Sachs–Wolfe).
Evidence labels follow corpus standards.

## Keywords

redshift, cosmological redshift, scale factor, Doppler shift, gravitational redshift, Lyman-alpha, CMB redshift, redshift drift

---

## 1. Definition and Scope

**Cosmological redshift** z is defined by the fractional change in
photon wavelength (or frequency) between emission and observation:

    1 + z ≡ λ_obs/λ_emit = ν_emit/ν_obs = a₀/a_e

where a_e is the scale factor at emission and a₀ = 1 today. It is an
exact result in any FLRW universe — not an approximation.

Scope: the physical mechanism (stretching of space), derivation from
the metric, distinction from other redshift types, measurement
techniques, applications (distance, lookback time, source epoch), and
higher-order effects.

## 2. Historical Origins

- **Vesto Slipher (1912–1917)**: first galaxy redshifts; M31 blueshifted
  (approaching), most others redshifted.
- **Edwin Hubble (1929)**: redshift–distance relation → expansion.
- **Georges Lemaître (1927)**: theoretical interpretation as expansion.
- **Herman Bondi, Thomas Gold (1948)**: kinematic interpretation.
- **Modern understanding**: GR interpretation — photon wavelength
  stretches with space.

## 3. Development of Understanding

1. **1912–1929**: redshifts measured; interpreted as Doppler velocities.
2. **1929–1940s**: Hubble's law → expansion; debate over "tired light"
   vs. expansion.
3. **1940s–1965**: GR interpretation established; CMB predicted at
   z ~ 1000.
4. **1965–present**: CMB discovered at z ≈ 1100; redshift becomes the
   standard cosmological coordinate.
5. **1990s–present**: high-z galaxies (z > 10), quasars (z > 7),
   Lyman-alpha forest (z ~ 2–6) mapped.

## 4. Fundamental Physical Principles

### 4.1 Derivation from null geodesics

For a photon traveling along a radial null geodesic (ds² = 0) in FLRW:

    ds² = −c²dt² + a²(t)dr²/(1−kr²) = 0
    → c dt/a(t) = dr/√(1−kr²)   (for radial motion)

The comoving distance traveled:

    χ = ∫_{t_e}^{t₀} c dt/a(t)

The photon's wavelength stretches with the scale factor because the
metric's spatial part ∝ a²(t). More rigorously, the null condition gives
a conserved quantity along the geodesic leading to:

    λ ∝ a(t)   →   1 + z = a₀/a_e

### 4.2 Distinction from Doppler shift

At low z, the cosmological redshift is approximately Doppler:
v ≈ cz. But at high z the two diverge:

- **Doppler**: special-relativistic, 1+z_D = √[(1+β)/(1−β)].
- **Cosmological**: 1+z_cos = a₀/a_e — can exceed any Doppler value;
  for z ~ 1100 (CMB), no finite Doppler velocity produces it.

The correct interpretation is metric expansion, not motion through
space.

### 4.3 Distinction from gravitational redshift

Gravitational redshift occurs in static or stationary spacetimes
(climbing out of a potential well). Cosmological redshift occurs in
time-dependent spacetimes. In FLRW, the "gravitational" and "kinematic"
contributions mix; the invariant statement is λ ∝ a(t).

### 4.4 Physical picture

A photon emitted with wavelength λ_e travels through expanding space;
each unit of its wavelength is stretched by the same factor as all
other lengths: λ_obs/λ_e = a₀/a_e. This is analogous to stretching a
rubber band with marks — the marks' separation grows proportionally.

## 5. Mathematical Foundations

### 5.1 Basic relation

    1 + z = a₀/a_e = λ_obs/λ_emit

### 5.2 Redshift–time relation

The scale factor at emission is related to cosmic time t_e by solving
the Friedmann equations. For flat ΛCDM:

    t_e = ∫_{a_e}^{a₀} da/(aH(a))

### 5.3 Distance–redshift relation

The comoving distance to a source at redshift z:

    χ(z) = ∫₀^z c dz′/H(z′)

For flat universe, this equals the radial coordinate r.

### 5.4 Lookback time

    t_L(z) = ∫₀^z dz′/[(1+z′)H(z′)]

### 5.5 Angular diameter distance

    d_A(z) = a₀ r(z)/(1+z)   [for k=0, r=χ]

### 5.6 Luminosity distance

    d_L(z) = (1+z)² d_A(z) = (1+z) a₀ r(z)

### 5.7 Worked example: CMB redshift

The CMB was emitted at recombination, z ≈ 1100 (a_e ≈ 9.1×10⁻⁴).
The observed blackbody T₀ = 2.7255 K corresponds to emission
temperature T_e = T₀(1+z) ≈ 3000 K — matching hydrogen recombination.
The lookback time is ~13.8 Gyr — essentially the age of the universe.

## 6. Types of Redshift

| Type | Mechanism | Formula | Context |
|------|-----------|---------|---------|
| Cosmological | Expansion | 1+z = a₀/a_e | Distant galaxies, CMB |
| Doppler | Relative motion | 1+z_D = √[(1+β)/(1−β)] | Nearby galaxies, stars |
| Gravitational | Potential well | 1+z_g = √[(1−2GM/rc²)⁻¹] | Compact objects |
| Rees–Sciama | Time-varying potential | Integrated effect | Large-scale structure |
| ISW | Gravitational potential decay | Integrated effect | Dark energy era |

In practice, observed redshifts combine these; cosmological dominates
for z > ~0.01.

## 7. Observational Evidence

- **Galaxy redshifts**: z from 0.001 (Virgo) to >10 (GN-z11, JADES).
- **Quasar redshifts**: z up to ~7.6 (ULAS J1342+0928).
- **CMB**: z ≈ 1100, T = 2.7255 K blackbody.
- **Lyman-alpha forest**: z ~ 2–6 absorption features.
- **GRB afterglows**: z up to ~9 (GRB 090423).
- **JWST**: galaxies at z > 10, challenging formation models.

## 8. Major Contributors

- **Vesto Slipher**: first redshifts.
- **Edwin Hubble**: expansion law.
- **Georges Lemaître**: theoretical framework.
- **Penzias & Wilson**: CMB discovery.
- **Modern surveys**: SDSS, DESI, JWST, ALMA.

## 9. Measurement Techniques

- **Spectroscopy**: identify spectral lines, measure Δλ/λ.
- **Photometric redshifts**: broadband SED fitting (less precise,
  σ_z ~ 0.03(1+z)).
- **Lyman-alpha break**: dropout technique for high-z galaxies.
- **Emission lines**: Hα, [OIII], Lyα for precise z.
- **21-cm line**: neutral hydrogen redshifted to radio.

## 10. Higher-Order Effects

- **Redshift drift (Sandage–Loeb effect)**: dz/dt_obs = H₀(1+z) − H(z).
  Directly measures expansion history; requires ~20-year baseline with
  extremely stable spectrographs (ELT/ANDES, CODEX). PRELIMINARY.
- **Rees–Sciama effect**: nonlinear ISW from evolving potentials.
- **Integrated Sachs–Wolfe**: CMB-galaxy cross-correlation probes
  dark energy.
- **Peculiar velocity contamination**: local motions add to z;
  corrected via velocity field models.

## 11. Competing Models

- **ΛCDM**: standard cosmological redshift.
- **Tired light**: alternative redshift mechanism — falsified by
  surface brightness dimming (Tolman test), time dilation in SNe,
  and CMB blackbody.
- **Variable constants**: if α or other constants vary, redshift
  interpretation changes — strongly constrained.

## 12. Uncertainties and Unsolved Problems

- **High-z galaxies**: JWST finds more bright galaxies at z > 10 than
  ΛCDM predicts — tension (CONTESTED).
- **Redshift drift**: not yet measured; future test of expansion.
- **Peculiar velocities**: contamination at low z.
- **Lyman-alpha forest**: probes reionization and IGM.

## 13. Interdisciplinary Relationships

General relativity, observational astronomy (spectroscopy, photometry),
cosmology (distance measures, expansion history), and atomic physics
(spectral lines).

## 14. Rigorous Derivation: Photon Wavevector and Conserved Quantities

### 14.1 Geodesic equation approach

The cleanest derivation uses the geodesic equation for a photon's
4-momentum p^μ = dx^μ/dλ (λ an affine parameter). In FLRW, the metric
does not depend on the spatial coordinates, so the spatial components
of p^μ obey

    dp^i/dλ + Γ^i_{μν} p^μ p^ν = 0.

For a radial photon the only nonzero relevant Christoffel symbol is
Γ^i_{0j} = (ȧ/a)δ^i_j, which gives a covariant momentum conservation
law: the combination p_i = g_{ij}p^j = a²(t)·(dr/dλ) is conserved
along the ray. The null condition p_μp^μ = 0 together with the
time component yields the invariant statement that the physical
frequency measured by a comoving observer is

    ω_obs = −p_μ u^μ = p⁰ (c=1 units) ∝ 1/a(t).

Since frequency and wavelength are inverse, λ ∝ a(t) — the exact
result. The derivation shows redshift is a statement about the
projection of the photon 4-momentum onto the observer's 4-velocity;
it does not require any approximation about velocities.

### 14.2 Conformal-time picture

In conformal time η (dt = a dη), the FLRW metric becomes

    ds² = a²(η)[−dη² + dΣ_k²],

which is manifestly conformal to a static space. Null geodesics are
straight lines in (η, χ) coordinates: photons travel at coordinate
speed 1 in conformal time. The physical wavelength at conformal time
η is λ_phys = a(η)·λ_comoving — every wavelength stretches with a(η).
Redshift is then simply the ratio of scale factors between the two
conformal times of emission and observation. This picture makes
manifest that cosmological redshift is kinematic, not dynamical:
there is no force, no scattering, no energy loss — only the changing
relation between conformal and proper time.

### 14.3 Comparison with Doppler in the local limit

For a source at small distance with small peculiar velocity, expand
1 + z = a₀/a_e about the emission time. Writing a_e = a₀(1 − H₀t_L)
to first order gives z ≈ H₀t_L ≈ H₀d/c, recovering the Hubble law,
with peculiar velocity adding v_p/c. The Doppler formula
1 + z_D = √[(1+β)/(1−β)] ≈ 1 + β + β²/2
agrees to first order but diverges at second order: the cosmological
result has no upper bound and the mapping between z and velocity
becomes multivalued if one insists on a Doppler interpretation.
This is why modern astronomy quotes z, never "recession velocity,"
beyond the local volume.

## 15. Redshift as a Coordinate: Relations Between z, Time, and Distance

### 15.1 The redshift–time map

Because 1 + z = a₀/a_e, redshift is a monotonic function of emission
epoch in any monotonic-a universe. Inverting gives the emission time

    t_e(z) = t₀ − ∫₀^z dz′/[(1+z′)H(z′)].

For flat ΛCDM (H₀ = 67.4, Ω_m = 0.315): t_e(z=1) ≈ 5.9 Gyr after the
big bang; t_e(z=2) ≈ 3.3 Gyr; t_e(z=1100) ≈ 380,000 yr. The map is
the fundamental tool of "redshift archaeology": every high-z object
is a fossil of its epoch.

### 15.2 Redshift and distance are not the same

A common misconception: z is not a distance. Two objects at the same
z have the same lookback time but different distances depending on
curvature and the expansion history; conversely, a source's distance
at fixed z differs between cosmologies. In ΛCDM, d_L(z) is monotonic
in z, but in exotic models (early dark energy, phantom crossing) it
need not be — the redshift remains a clean time coordinate even when
the distance interpretation breaks down.

### 15.3 Worked example: converting a galaxy redshift to physical quantities

Take a galaxy at z = 0.5 in flat ΛCDM: lookback time

    t_L = ∫₀^{0.5} dz/[(1+z)H(z)] ≈ 5.0 Gyr,

so the light we see was emitted when the universe was ~8.8 Gyr old.
Comoving distance χ ≈ 1960 Mpc; luminosity distance d_L = (1+z)χ ≈
2940 Mpc. The angular diameter distance d_A = χ/(1+z) ≈ 1307 Mpc —
note d_A < χ because angular sizes are reduced by the (1+z) factor
twice (once from geometric projection onto the past light cone and
once from the (1+z)² surface-brightness/area factors); equivalently
the standard expression d_A = d_L/(1+z)² gives 2940/2.25 = 1307 Mpc.
A 10 kpc physical
structure subtends θ = 10 kpc/d_A ≈ 1.57 arcsec — resolvable by
HST/JWST, which is why strong lensing arcs at z ~ 1–2 are so
informative.

## 16. The Full Redshift Budget: Separating Contributions

Observed redshift is a sum (to first order) of several contributions:

    1 + z_obs ≈ (1 + z_cos)(1 + z_pec)(1 + z_grav)(1 + z_ISW),

which to first order in the small contributions gives
z_obs ≈ z_cos + z_pec + z_grav + higher-order terms,
valid for small contributions. In practice:

- **Peculiar velocity**: for a galaxy with line-of-sight peculiar
  velocity v_p, 1 + z_pec = √[(1+β)/(1−β)] ≈ 1 + v_p/c. Typical
  cluster velocity dispersions σ ~ 1000 km/s give Δz ~ 0.003 —
  negligible at z > 0.1 but dominant at z < 0.01. This is why
  "cosmological redshift" is only cleanly separable for z ≳ 0.02.
- **Gravitational redshift**: photons climbing out of a cluster
  potential well are redshifted by Δz ≈ ΔΦ/c² ~ 10⁻⁵–10⁻⁴ for
  massive clusters (e.g., ~200–300 km/s equivalent for Coma-like
  potentials). Measurable in stacked cluster spectra (Wojtak et al.
  2011) and in the "gravitational redshift" test of modified
  gravity.
- **Integrated Sachs–Wolfe**: time-varying potentials along the
  line of sight add ΔT/T ~ ∫(Φ̇ + Ψ̇)dt/c²; significant only when
  potentials decay — i.e., in the dark-energy era (late ISW) or
  during radiation/matter transitions (early ISW, subdominant).
- **Rees–Sciama**: nonlinear extension of ISW from evolving
  collapsed structures; ~10⁻⁶–10⁻⁵ level anisotropies.

The decomposition matters for precision cosmology: peculiar
velocities contaminate the low-z distance ladder (one contributor
to the Hubble tension debate), while gravitational redshifts bias
cluster-based H(z) measurements at the few-percent level.

## 17. Redshift Surveys and Large-Scale Structure

### 17.1 Redshift as the third coordinate

Galaxy surveys map the 3D universe using (RA, Dec, z). The resulting
"redshift-space" positions differ from real-space positions because
line-of-sight peculiar velocities add to the cosmological redshift —
the **redshift-space distortion** effect. On large scales, coherent
infall toward overdensities squashes structures along the line of
sight (the Kaiser effect); on small scales, virialized motions smear
them ("fingers of God"). Both are measured routinely and used to
constrain the growth rate f = dlnD/dlna.

### 17.2 Survey milestones

- **CfA redshift survey (1980s)**: first large redshift maps;
  revealed the "Great Wall" and slice-of-the-universe structures.
- **2dFGRS (2001)**: ~250,000 galaxy redshifts; measured Ω_m from
  clustering.
- **SDSS (2000–present)**: ~4 million spectra; the definitive
  low-z large-scale structure dataset; luminous red galaxy samples
  to z ~ 0.5.
- **BOSS/eBOSS (2014–2021)**: ~2 million LRG and quasar redshifts;
  BAO measurements at z ~ 0.3–2.3.
- **DESI (2024–)**: ~40 million galaxies and quasars to z ~ 1.6;
  first results show the largest BAO dataset ever.
- **Lyman-alpha forest (SDSS, eBOSS)**: absorption spectra of
  z ~ 2–4 quasars probe the IGM density field at z ~ 2–3.5 with
  effective spectral resolution of ~100 km/s per pixel.

### 17.3 Redshift-space cosmology precision

The state of the art converts redshift surveys into constraints on
Ω_m, H(z), and growth via the full-shape correlation function or
power spectrum. DESI's 2024 BAO-only analysis reaches ~0.5–1%
precision on the distance scale at z ~ 0.7–1.5; full-shape analyses
reach ~2% on fσ₈. These measurements assume the redshift–distance
relation of the fiducial cosmology and iterate — a reminder that z
itself is exact but its interpretation is model-dependent.

## 18. Cosmological Redshift in Extreme Regimes

### 18.1 The recombination redshift

z_* ≈ 1089.9 (Planck 2018) marks the epoch when the CMB photons
last scattered. At that epoch T ≈ 2970 K (T₀(1+z_*)) — cool enough
for hydrogen to recombine. The CMB's near-perfect blackbody is the
most extreme cosmological-redshift object: every photon has been
stretched by a factor ~1090, and the spectrum retains its Planck
shape because expansion is adiabatic (Tolman 1930 theorem). Any
non-adiabatic process — e.g., energy injection from decaying
particles — would distort the spectrum; FIRAS limits such
distortions to |y| < 1.5×10⁻⁶ and |μ| < 9×10⁻⁵, powerfully
constraining early-universe physics (e.g., ruling out most
"early dark energy" models that would inject energy at z ~ 10⁴–10⁵
— though some are still viable).

### 18.2 Reionization redshift

The first stars and quasars reionized the intergalactic hydrogen at
z ~ 6–10 (ending by z ~ 5.5 per Gunn–Peterson troughs and Lyα
forest transmission; beginning perhaps z ~ 15). The redshift of
reionization is measured indirectly: the Lyα forest optical depth,
the CMB optical depth τ = 0.054 ± 0.007 (Planck) implying
z_reion ≈ 7.7 ± 0.7, and 21-cm experiments (EDGES, HERA, SKA pathfinders)
probing the neutral fraction directly. The redshift window z ~ 6–15
is the current frontier of observational cosmology — the "cosmic
dawn" era that JWST and 21-cm arrays are mapping.

### 18.3 Primordial nucleosynthesis redshift

BBN occurred at z ~ 10⁹–10¹⁰ (T ~ 0.1–1 MeV, t ~ 1 s–3 min). No
photons from that era survive as a clean signal (neutrinos decoupled
earlier at z ~ 10¹⁰, T ~ 1 MeV), but the *redshift* of BBN is
inferred from the light-element abundances and the expansion rate
at that epoch — a consistency check on the Friedmann equations at
the earliest directly testable time.

### 18.5 The 21-cm window: redshift where light cannot go

After recombination the universe was neutral; the first stars
reionized it. The redshifted 21-cm line of neutral hydrogen is the
only signal that can probe the *dark ages* (z ~ 30–200) and cosmic
dawn (z ~ 15–30) directly, because no optical/UV photons propagate
through neutral gas — the Gunn–Peterson trough shows that even a
small neutral fraction produces complete absorption blueward of
Lyα. The 21-cm brightness temperature relative to the CMB is

    δT_b ≈ 27 x_HI (1 + δ) [1 − T_γ/T_S] √[(1+z)/10] mK

where x_HI is the neutral fraction, δ the density contrast, and
T_S the spin temperature. During the dark ages T_S → T_γ and the
signal vanishes; once the first stars couple the spin temperature
to the gas via Lyα pumping (the Wouthuysen–Field effect), δT_b can
reach tens of mK in absorption (T_S < T_γ) then emission
(T_S > T_γ) as X-ray heating raises T_S above T_γ. Experiments
(EDGES claimed an absorption feature at z ~ 17 in 2018 —
CONTESTED, likely foregrounds; SARAS, REACH, HERA, SKA-low) are
attempting to detect this signal; no confirmed detection exists
yet. A confirmed 21-cm power spectrum at z ~ 15–25 would measure
the timing and morphology of reionization and provide an
independent redshift axis completely free of galaxy selection
effects.

### 18.6 Maximum observable redshift

The cosmic microwave background at z ≈ 1100 is the most distant
*electromagnetic* signal — nothing thermal from earlier survives as
photons (the universe was opaque). The cosmic neutrino background
(relic neutrinos at z ~ 10¹⁰) and the stochastic gravitational-wave
background from inflation (z ~ 10²⁹–10³⁰) are earlier in principle
but undetected. JWST's z > 10 galaxies probe the epoch of first
light (z ~ 15–30), and 21-cm cosmology aims at z ~ 20–30 (cosmic
dawn) — the practical frontier for "direct" high-z observation.

## 19. Redshift Drift: A Direct Test of Expansion

### 19.1 The Sandage–Loeb effect

The cosmological redshift of a source is not constant in time: as
the universe expands, the ratio a₀/a_e changes. For an observer
watching a source for a time Δt_obs, the redshift changes by

    dz/dt_obs = H₀(1+z) − H(z).

This is the **Sandage–Loeb effect** (Sandage 1962; Loeb 1998) — a
direct, model-dependent measurement of H(z) that requires no
distance ladder. The signal is tiny: for a source at z = 1 in
ΛCDM, H(z=1) ≈ 67.4·E(1) with E(1) ≈ 1.32, so H(1) ≈ 89 km/s/Mpc,
and H₀(1+z) = 134.8 km/s/Mpc, giving dz/dt ≈ 45.8 km/s/Mpc. In
velocity units this corresponds to ~1.5 cm/s/yr — requiring
spectroscopic stability of ~10 cm/s over decades, achievable only
with next-generation ELT instruments (ANDES) or CODEX-class
spectrographs.

### 19.2 What it measures

Unlike distance measures, the drift is a *kinematic* probe: it
directly samples H(z) − H₀(1+z), the difference between the local
and source-epoch expansion rates. It is immune to the distance
ladder and to the dark-energy degeneracy in a different way —
it measures the *derivative* of the expansion history rather than
its integral. Forecasts suggest a 20-year campaign on ~100 quasars
could measure dz/dt to ~1–3% at z ~ 1–4, providing an independent
check of ΛCDM and a test of early dark energy models.

### 19.3 Other temporal probes

- **Angular diameter distance drift**: d_A(z) changes with time as
  the universe expands; measurable in principle with astrometric
  missions (Gaia successors) — even smaller signal than redshift
  drift.
- **Surface brightness evolution**: I_ν ∝ (1+z)⁻³ means the same
  galaxy appears dimmer at higher z even after K-correction;
  measurable statistically in deep surveys.
- **Time dilation of supernovae**: SNe Ia light curves are stretched
  by (1+z) — a DIRECTLY OBSERVED confirmation of expansion (not
  just redshift) that tired-light models cannot reproduce.

## 20. Photometric and Spectroscopic Redshift Measurement

### 20.1 Spectroscopic redshifts

The gold standard: identify at least one rest-frame spectral feature
(emission line, absorption line, break) and measure its observed
wavelength. Precision depends on line strength and spectrograph
resolution: for bright galaxies with multiple lines, σ_z ~ 10⁻⁴–10⁻³;
for faint high-z sources with a single Lyα line, σ_z ~ 10⁻³–10⁻².
Systematics include sky-line confusion, line misidentification (a
single line could be Lyα, [OII], or Hα — resolved by line ratios or
photometric priors), and the fact that the *measured* quantity is
always a wavelength ratio λ_obs/λ_rest for the strongest line, so
calibration of the rest wavelength is part of the error budget.

Key spectroscopic surveys and their redshift precision:

- **SDSS/BOSS/eBOSS**: R ~ 2000 spectroscopy; σ_z ~ 0.0005 for
  emission-line galaxies; LRGs σ_z ~ 0.0003 via 4000 Å break.
- **DESI**: R ~ 2000–5000; aims for σ_z ~ 0.0005 over 40M objects.
- **VLT/MUSE, Keck/KCWI**: integral-field spectroscopy; 3D redshift
  cubes for high-z galaxies and Lyα halos.
- **JWST/NIRSpec**: rest-frame optical/UV lines at z > 7; has
  confirmed spectroscopic redshifts for galaxies at z ~ 10–13
  (e.g., JADES-GS-z13-0 at z ≈ 13.2, GN-z11 at z ≈ 10.6).

### 20.2 Photometric redshifts

For the billions of sources too faint for spectroscopy, redshifts
are estimated by fitting broadband photometry (typically 5–40 bands
from UV to IR) to template SEDs or machine-learned mappings. The
method exploits the fact that galaxy SEDs have distinctive breaks
(Lyman break at 912 Å, Balmer/4000 Å break) that shift through the
observed bands as z increases.

- **Accuracy**: σ_z/(1+z) ~ 0.02–0.05 for good photometry; much
  worse for faint or unusual SEDs.
- **Systematics**: template mismatch, dust reddening degeneracies,
  emission-line contamination, catastrophic outliers (wrong
  template family) at the ~1–5% level.
- **Calibration**: photometric redshifts are calibrated against
  spectroscopic subsamples; the calibration itself is a research
  problem for surveys like Rubin/LSST and Euclid.
- **Use**: cosmic shear and galaxy clustering analyses use
  photometric redshifts in tomographic bins; the redshift
  distributions n_i(z) are inferred statistically rather than
  per-object.

### 20.3 The Lyman-alpha dropout technique

At z > 6, the Lyman-alpha forest and Lyman-limit absorption by the
intergalactic medium suppress all flux blueward of Lyα (1216 Å).
A galaxy at z = 7 has this break shifted to ~9700 Å — detectable as
a sudden dropout between adjacent filters. This is how JWST finds
z > 10 candidates: a source detected in F200W but absent in F115W
implies z > ~7.5. Spectroscopic confirmation is still required for
definitive redshifts; photometric candidates have a non-trivial
contamination rate from low-z interlopers and brown dwarfs.

### 20.4 21-cm redshift

Neutral hydrogen's hyperfine line at 1420 MHz is redshifted to
observable radio frequencies: at z = 1 it's 710 MHz, at z = 10 it's
129 MHz. 21-cm intensity mapping and galaxy surveys (e.g., CHIME,
HERA, SKA pathfinders) probe the post-reionization and reionization
eras where optical spectroscopy fails entirely.

## 21. Redshift in Alternative Cosmologies and Tired-Light Models

### 21.1 Tired light: the historical alternative

Before GR, "tired light" proposed that photons lose energy
proportionally to distance traveled (z ∝ d). It was falsified by
multiple independent tests:

- **Surface brightness dimming**: expansion predicts I ∝ (1+z)⁻³
  (Tolman test); tired light predicts (1+z)⁻¹. Observations of high-z
  galaxies and clusters confirm the expansion prediction.
- **Time dilation**: SNe Ia light curves stretch by (1+z); tired
  light predicts no dilation. Observed dilation matches expansion.
- **CMB blackbody**: a thermal spectrum at z ~ 1100 observed today
  as an exact Planck spectrum requires adiabatic expansion; tired
  light cannot produce this from non-thermal emission.
- **Angular size turnover**: d_A(z) peaks and declines; tired light
  predicts monotonic increase.
- **Olbers' paradox**: expansion + redshift resolves it naturally;
  tired light requires additional absorption mechanisms.

Tired light is not a viable cosmology but remains a useful foil:
every redshift test is designed to distinguish it from expansion.

### 21.2 Steady-state cosmology

Bondi, Gold & Hoyle (1948) proposed continuous creation of matter
to maintain constant density in an expanding universe. It predicted
a constant CMB temperature (no hot Big Bang) and no evolution of
source populations — both falsified by the CMB discovery and by
galaxy evolution. Redshift in steady-state is still cosmological
(λ ∝ a), but the expansion history differs (a ∝ e^{Ht} always).

### 21.3 Inhomogeneous models

Lemaître–Tolman–Bondi void models place us near the center of a
large underdense region, mimicking acceleration without dark energy.
Redshift in LTB is still determined by the local scale factor along
the line of sight, but it is not a single-valued function of
comoving distance — it depends on the radial position and the
local expansion rate. These models are increasingly constrained by
the full
sky distribution of SNe, BAO, and the kinematic Sunyaev–Zel'dovich
effect, but they illustrate how redshift alone cannot distinguish
geometry from dynamics without additional assumptions.

### 21.4 Variable constants and varying speed of light

If the fine-structure constant α or other constants varied with
time, the mapping between observed wavelength and redshift would
change (spectral lines would shift for reasons other than expansion).
Constraints from quasar absorption systems (Webb et al. 1999–2011,
subsequently contested) and from the consistency of atomic clocks
limit |Δα/α| < ~10⁻⁵ over cosmic time. Varying-speed-of-light models
(Moffat, Albrecht–Magueijo) modify the redshift–distance relation
at early times but are constrained by CMB and BBN. These remain
SPECULATIVE extensions, not established physics.

## 22. Redshift and the Geometry of the Past Light Cone

### 22.1 The light cone in (t, χ) coordinates

In conformal coordinates the past light cone of an observer at
(t₀, χ = 0) is the null surface χ = η₀ − η (for k = 0; more generally
χ = ∫dη). Every point on this cone corresponds to a unique emission
epoch t_e and redshift z = a₀/a(t_e) − 1. The redshift is therefore
a *coordinate along the light cone*, not a spatial coordinate: two
sources at the same z are at the same conformal time separation but
can be at different angular positions and different comoving
distances if curvature is nonzero.

### 22.2 Volume element and survey depth

The comoving volume element per unit redshift per steradian is

    dV_c/dz/dΩ = (c/H₀)³ χ²(z)/E(z)   (flat universe),

for flat ΛCDM. This peaks around z ≈ 1.5–2 — the "sweet spot" where
galaxy surveys get the most volume per redshift interval — which is
why BAO measurements are most powerful there. At high z the volume
element declines because χ(z) saturates (the particle horizon) while
E(z) grows as (1+z)^{3/2}.

### 22.3 Redshift and cosmic variance

The finite volume surveyed at each z limits how precisely clustering
statistics can be measured: cosmic variance σ² ~ 1/N_modes where
N_modes is the number of independent Fourier modes in the survey
volume. At low z (z < 0.5) even all-sky surveys have few modes on
large scales, so measurements of Ω_m and σ₈ from local surveys are
cosmic-variance limited. At high z the volume is large but galaxy
density is low, so shot noise dominates. The optimal redshift for
BAO is z ~ 0.5–1.5 where the product of volume and tracer density
peaks — another reason DESI targets that range.

### 22.4 Redshift as a fossil record

Because z maps uniquely to t_e, the distribution of objects in z
encodes the star-formation history, AGN activity, and structure
growth of the universe. The cosmic star-formation rate density peaks
at z ≈ 2 (the "cosmic noon"), declines toward both higher and lower
z, and is measured by integrating the observed galaxy luminosity
functions over redshift bins. Similarly, the quasar luminosity
function peaks at z ≈ 2–3. These are not just distance measures —
they are the timeline of cosmic history, and their shape is a direct
test of galaxy formation models.

### 22.5 Redshift and the horizon problem

The horizon problem — why causally disconnected regions have the
same CMB temperature — is a statement about the redshift coordinate:
at z = 1100 the comoving distance between two points separated by
more than ~2° on the sky exceeds the particle horizon at that epoch,
yet their CMB temperatures agree to ~10⁻⁵. In terms of z this means
the observable universe at recombination consisted of ~10⁴
causally disconnected patches, all with identical properties.
Inflation solves this by postulating that these patches were once
inside a single causal region before being stretched apart — the
redshift z = 1100 is then not just a distance marker but evidence
for physics at z ~ 10²⁵–10³⁰ that no electromagnetic observation can
reach directly.

## 23. Comprehensive Synthesis

Cosmological redshift is the primary observable of modern cosmology:
an exact consequence of expanding space, measured precisely for sources
from the local universe to z ≈ 1100 (CMB). It encodes distance, lookback
time, and source epoch, serving as the coordinate system for cosmic
history. Its distinction from Doppler and gravitational redshift is
conceptual but crucial — it reflects metric expansion, not motion.
Evidence: DIRECTLY OBSERVED and THEORETICALLY DERIVED; applications
in distance measurement are MULTI-OBSERVATION SUPPORTED.

## 24. Bibliography

**Books**
- Ryden, *Introduction to Cosmology*, 2017.
- Weinberg, *Cosmology*, 2008.
- Dodelson & Schmidt, *Modern Cosmology*, 2016.

**Original papers**
- Slipher, V. M. (1917), *PNAS* 3, 38.
- Hubble, E. (1929), *PNAS* 15, 168.
- Penzias & Wilson (1965), *ApJ* 142, 419.

**Reviews**
- Hogg, D. W. (1999), "Distance measures in cosmology," *astro-ph/9905116*.

## 25. Glossary

- **Cosmological redshift**: wavelength stretch by expansion.
- **Scale factor a(t)**: universe size vs. today.
- **Doppler redshift**: special-relativistic motion.
- **Gravitational redshift**: potential well escape.
- **Lyman-alpha forest**: absorption lines from neutral H.
- **Redshift drift**: time variation of z — expansion probe.

## 26. Equation Index

| Equation | Content |
|---|---|
| 1+z = a₀/a_e | Redshift–scale factor |
| χ(z) = ∫c dz/H(z) | Comoving distance |
| d_A = a₀r/(1+z) | Angular diameter distance |
| d_L = (1+z)²d_A | Luminosity distance |
| t_L = ∫dz/[(1+z)H(z)] | Lookback time |

## 27. Suggested Further Study

Domains 340 (expansion), 345 (distance measures), 346 (expansion
history), 360 (observable universe).
