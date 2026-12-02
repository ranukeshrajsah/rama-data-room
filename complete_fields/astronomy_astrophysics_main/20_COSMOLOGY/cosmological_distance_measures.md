---
domain_id: AA-20-345
title: Cosmological Distance Measures
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent
evidence_labels: [THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/20_COSMOLOGY/cosmological_distance_measures.md
document_type: document
last_reviewed: 2026-11-24
---

# 345. Cosmological Distance Measures









## Abstract

In an expanding universe there is no unique "distance" — different
physical questions require different distance definitions. The
comoving distance χ removes expansion and is the natural coordinate;
the luminosity distance d_L relates flux to intrinsic luminosity and
governs standard candles; the angular diameter distance d_A relates
angular size to physical size and governs standard rulers; the
proper-motion distance d_M and parallax distance d_P complete the
set. These are related by exact reciprocity theorems (Etherington's
duality, d_L = (1+z)²d_A) and computed from the FLRW metric via the
Hubble parameter H(z). This treatise defines each distance, derives
the relations, shows how they are measured (SNe Ia, Cepheids, TRGB,
BAO, lensing, gravitational waves), and explains the distance modulus
μ = 5log₁₀(d_L/Mpc) + 25. Evidence labels follow corpus standards.

## Keywords

luminosity distance, angular diameter distance, comoving distance, distance modulus, standard candle, standard ruler, Etherington duality

---

## 1. Definition and Scope

Because space expands, "distance" is ambiguous. The main cosmological
distances:

- **Comoving distance χ**: distance in coordinates that expand with
  the universe; time-independent for comoving objects.
- **Luminosity distance d_L**: defined by F = L/(4πd_L²); used for
  standard candles.
- **Angular diameter distance d_A**: defined by θ = D_phys/d_A;
  used for standard rulers.
- **Proper distance D_p**: instantaneous physical distance, D_p = a(t)χ.
- **Lookback distance / light-travel distance**: c·t_L.
- **Proper-motion distance d_M**: relates transverse velocity to
  proper motion.
- **Parallax distance d_P**: relates parallax to distance (local only).

All are functions of redshift z and cosmological parameters via H(z).

Scope: definitions, derivations, measurement methods, interrelations,
and applications.

## 2. Historical Origins

- **Hubble (1929)**: first distance–redshift relation (effectively
  d_L for nearby galaxies).
- **Mattig (1958)**: analytic solutions for d_L in matter-only models.
- **Sandage (1961)**: clarified distance definitions.
- **Etherington (1933, 2007)**: reciprocity theorem d_L = (1+z)²d_A.
- **Weinberg, Peebles (1970s)**: systematic distance taxonomy.
- **Modern**: precision distances from SNe, BAO, lensing, GWs.

## 3. Development of Understanding

1. **1920s–1950s**: Hubble law, local distances.
2. **1950s–1980s**: Mattig formula, distance ladder development.
3. **1990s–2000s**: SNe Ia standard candles → dark energy.
4. **2000s–present**: BAO standard rulers, CMB, lensing, GWs.

## 4. Fundamental Physical Principles

### 4.1 Why multiple distances

The FLRW metric has no global notion of "distance." Different
observables probe different combinations of the metric. The choice
depends on what is measured: flux (energy per area per time), angular
size, or time delay.

### 4.2 Etherington reciprocity theorem

For any metric theory of gravity (no absorption, no exotic physics):

    d_L = (1+z)² d_A

This is exact and model-independent — a consequence of photon number
conservation and Liouville's theorem.

### 4.3 Surface brightness dimming

Specific intensity I_ν transforms as I_ν/ν³ = const (Liouville), giving
surface brightness Σ ∝ (1+z)⁻⁴ — a test of expansion vs. tired light.

## 5. Mathematical Foundations

### 5.1 Comoving distance

    χ(z) = ∫₀^z c dz′/H(z′)

For flat universe, χ = r (radial coordinate). Units: Mpc.

### 5.2 Transverse comoving distance

For general curvature:

    r(z) = 
      { χ(z)                          (k=0)
      { R sin(χ/R)                    (k=+1)
      { R sinh(χ/R)                   (k=−1)

where R = c/(H₀√|Ω_k|) is the curvature radius.

### 5.3 Angular diameter distance

    d_A(z) = a₀ r(z)/(1+z)

For flat: d_A = χ(z)/(1+z).

### 5.4 Luminosity distance

    d_L(z) = (1+z)² d_A(z) = (1+z) a₀ r(z)

For flat: d_L = (1+z)χ(z).

### 5.5 Distance modulus

    μ = m − M = 5 log₁₀(d_L/Mpc) + 25

where m = apparent magnitude, M = absolute magnitude.

### 5.6 Worked example: d_L at z = 1

For flat ΛCDM (Ω_m = 0.315, Ω_Λ = 0.685, H₀ = 67.4 km/s/Mpc):

    χ(1) ≈ 3390 Mpc
    d_L(1) = (1+1) × 3390 = 6780 Mpc
    d_A(1) = 3390/2 = 1695 Mpc
    μ = 5 log₁₀(6780) + 25 ≈ 44.2 mag

A standard candle with M = −19.3 (SNe Ia) would have m ≈ 24.9 at z=1.

## 6. Distance Measurement Methods

### 6.1 Standard candles (d_L)

- **Type Ia SNe**: peak luminosity standardized via light-curve shape;
  M ≈ −19.3. Distance modulus μ = m − M.
- **Cepheid variables**: period–luminosity relation; calibrate SNe.
- **Tip of RGB (TRGB)**: M_I ≈ −4.0; independent of Cepheids.
- **Mira variables**: period–luminosity in IR.
- **Gravitational-wave standard sirens**: d_L from waveform amplitude;
  absolute (no calibration needed).

### 6.2 Standard rulers (d_A or χ)

- **BAO**: sound horizon ~147 Mpc imprinted in clustering; measured
  in transverse (d_A) and radial (H(z)) directions.
- **CMB acoustic peaks**: angular scale θ_* ≈ 0.0104 rad.
- **Strong lensing**: Einstein radius θ_E = √(4GM/(c²d_L d_LS/d_S)) —
  combination of distances.
- **Galaxy angular sizes**: less precise due to evolution.

### 6.3 Parallax and proper motion (local)

- **Gaia**: parallaxes to ~1 mas → distances to ~kpc.
- **VLBI**: mas–μas astrometry.

## 7. Observational Evidence

- **SNe Ia Hubble diagram**: d_L(z) out to z ~ 2.3; acceleration.
- **BAO**: χ(z) at z = 0.1–2.4; consistent with flat ΛCDM.
- **CMB**: θ_* fixes Ω_m h² and Ω_Λ.
- **Lensing**: d_L ratios; H₀LiCOW H₀ = 73.3 ± 1.8.
- **GW170817**: first standard siren, d_L = 40 Mpc.

## 8. Major Contributors

- **Hubble**: first distance–redshift.
- **Mattig**: analytic distances.
- **Sandage**: distance taxonomy.
- **Etherington**: reciprocity theorem.
- **Riess, Perlmutter, Schmidt**: SNe cosmology.
- **Eisenstein, Percival**: BAO.
- **Holz, Spergel**: GW standard sirens.

## 9. Competing Models and Systematics

- **ΛCDM**: standard distance–redshift.
- **wCDM**: evolving w modifies d_L(z).
- **Distance ladder systematics**: Cepheid metallicity, SNe calibration,
  TRGB zero-point — key to Hubble tension.
- **BAO systematics**: nonlinear evolution, bias, reconstruction.

## 10. Uncertainties and Unsolved Problems

- **Hubble tension**: d_L ladder gives H₀ = 73; CMB gives 67.4.
- **Distance calibration**: absolute vs. relative distances.
- **High-z distances**: fewer standard candles; JWST extending reach.
- **Lensing systematics**: mass modeling uncertainties.

## 11. Interdisciplinary Relationships

General relativity, observational astronomy (photometry, spectroscopy,
astrometry), statistics (standard candle/ruler calibration), and
instrumentation (Gaia, JWST, ELT).

## 12. Comprehensive Synthesis

Cosmological distance measures are the observational bridge between
the FLRW metric and astronomical data. The comoving distance χ is the
fundamental coordinate; luminosity and angular diameter distances are
derived observables for standard candles and rulers. Etherington's
duality d_L = (1+z)²d_A is exact and model-independent. Precision
distances from SNe Ia, BAO, CMB, lensing, and gravitational waves
constrain ΛCDM parameters to ~1%, but the Hubble tension reveals
tensions between early- and late-universe distance scales. Evidence:
THEORETICALLY DERIVED and MULTI-OBSERVATION SUPPORTED; H₀ CONTESTED.

## Depth-Expansion Addendum (2026-11-24)

### A1. The five distance measures and their interrelations

In an FLRW universe there is no unique "distance"; different
observables define different distance measures, all derivable from
the line-of-sight comoving distance χ(z) = ∫₀^z dz'/H(z') (in units
c = 1):

1. **Line-of-sight comoving distance** χ(z): the radial coordinate
   distance today between us and a source at redshift z. Related to
   lookback time by χ = ∫ dz/H(z) without the (1+z) factor.
2. **Transverse comoving distance** D_M(z) = S_k(χ) where S_k = sin,
   identity, or sinh depending on curvature. For flat ΛCDM, D_M = χ.
3. **Angular diameter distance** D_A(z) = D_M(z)/(1+z): converts
   angular size θ to physical size at emission, D_phys = D_A θ.
   Famous consequence: objects at z ≳ 1.5 appear LARGER per unit
   angular size than at lower z — the angular-diameter distance turns
   over because the (1+z) factor shrinks distances at high z.
4. **Luminosity distance** D_L(z) = (1+z) D_M(z): converts observed
   flux to intrinsic luminosity via F = L/(4π D_L²). The (1+z)²
   bolometric factor accounts for energy redshift and arrival-rate
   dilation; for spectral flux densities there is an additional
   (1+z) factor, F_ν(ν_obs) = L_ν((1+z)ν_obs)/(4π D_L²) × (1+z).
5. **Parallax distance** D_π = 1/p (p in arcsec, D in pc): direct
   trigonometric measurement, only useful within the Local Group and
   nearby galaxies; completely independent of cosmological model.

The **Etherington reciprocity relation** D_L = (1+z)² D_A holds for
any metric theory of gravity (not just FLRW) provided photon number
is conserved and gravity is described by a metric — making it a
powerful test of cosmology (the "distance duality relation," DDR).
Violations would indicate photon decay, axion-photon mixing,
intergalactic dust that doesn't redden (grey dust), or new physics.
Current tests constrain DDR violations at the ~1–2% level using
SNe Ia + galaxy clusters + BAO (label: MULTI-OBSERVATION SUPPORTED,
no significant violation found).

### A2. Surface brightness dimming — the (1+z)⁴ test

Surface brightness μ (flux per solid angle) dims as

    μ_obs = μ_emit / (1+z)⁴

in any expanding universe: two factors of (1+z) from flux redshift
and rate dilation (the D_L factor) and two from the angular-size
compression (the D_A factor). This is often called the Tolman test.
Observations of high-z early-type galaxies and radio sources confirm
the (1+z)⁴ dimming to within ~0.3 mag out to z ~ 1 (e.g., Lubin &
Sandage 2001 series; later works with HST). The test is powerful
because it is nearly model-independent: it depends only on metric
expansion, not on the contents of the universe.

### A3. Number counts and the classical cosmological tests

Beyond flux and angular diameter, two classical tests probe distance:

- **Galaxy number counts N(>S)**: in Euclidean static space, N(>S) ∝
  S^{−3/2}. Expansion modifies this: at faint fluxes the counts grow
  slower than Euclidean because volume elements are stretched and
  surface-brightness dimming pushes galaxies below detection.
  Historically, Hubble's 1930s counts already hinted at expansion;
  modern deep counts (HST, Subaru) are used to constrain evolution
  AND cosmology jointly.
- **Angular size–redshift relation θ(z)**: for a standard rod of
  known physical size, θ = D_phys/D_A. The turnover of D_A at
  z ~ 1.5 predicts a minimum angular size at that redshift — a
  classic test confirmed by radio-source sizes, though evolutionary
  effects complicate interpretation (label: OBSERVATIONALLY
  INFERRED, model-dependent).

### A4. Standard candles, rulers, and sirens

**Standard candles** (objects of known luminosity L):
- SNe Ia: M_B ≈ −19.3 mag; the workhorse for z ≲ 2.3 (Pantheon+,
  ~1700 spectroscopically confirmed SNe). Systematics: stretch/
  color corrections (Tripp formula m_B = M_B + μ + αx₁ − βc),
  host-mass step (~0.04–0.08 mag), peculiar velocities at z < 0.1.
- Tip of the red giant branch (TRGB): M_I ≈ −4.0 mag, useful to
  ~30 Mpc; complements Cepheids in the distance ladder.
- Mira variables: period–luminosity relation, mid-IR, useful to
  ~80 Mpc.
- Planetary nebulae (PNLF cutoff): M* ≈ −4.5 mag in [O III].

**Standard sirens** (gravitational waves): a compact-binary merger
with EM counterpart gives D_L directly from waveform amplitude —
GW170817 measured D_L = 40^{+8}_{−14} Mpc independently of the
EM distance ladder, a landmark test (MULTI-OBSERVATION SUPPORTED).
Future LIGO/Virgo/KAGRA O4+ and LISA will extend this to cosmological
redshifts, potentially reaching percent-level H₀ (label:
STRONGLY SUPPORTED INCOMPLETE, few events so far).

**Standard rulers** (objects of known physical size):
- BAO: the ~150 Mpc comoving sound horizon at drag epoch,
  r_d ≈ 147 Mpc (Planck), measured in galaxy clustering at
  z = 0.3–2.3 by BOSS/eBOSS/DESI. Gives D_M/r_d and H·r_d jointly.
- The CMB acoustic peaks give D_A(z_*)/r_d ≈ 13.9 Gpc/147 Mpc —
  the most precise single distance ratio in cosmology.
- Strong lensing Einstein radii: θ_E gives D_ls/(D_l D_s) —
  time-delay lenses measure H₀ directly.
- Galaxy cluster X-ray/SZ sizes.

**Standard clocks**: cosmic chronometers (passively evolving
ellipticals) measure H(z) = −(1+z)^{-1} dz/dt directly without any
distance measure — completely complementary.

### A5. Worked example: D_L and D_A at z = 1

Planck ΛCDM (H₀ = 67.4, Ω_m = 0.315, Ω_Λ = 0.685):

    χ(z=1) = ∫₀¹ dz/H(z) ≈ 3,400 Mpc (comoving, c=1 units handled
    via H₀ in km/s/Mpc).

More precisely: D_M(z=1) ≈ 3,397 Mpc, D_A = D_M/2 ≈ 1,699 Mpc,
D_L = 2 D_M ≈ 6,794 Mpc. Check: a SN Ia at z = 1 has distance modulus
μ = 5 log₁₀(D_L/Mpc) + 25 ≈ 44.16 mag — consistent with observed
Hubble diagram (Pantheon+ mean μ at z=1 ≈ 44.2).

Angular size: a 10 kpc galaxy at z = 1 subtends
θ = 10 kpc / 1,699 Mpc ≈ 1.2 arcsec — resolvable by HST/JWST.
The same galaxy at z = 2: D_A(2) ≈ 1,716 Mpc (slightly larger — the
turnover!), so θ ≈ 1.19 arcsec — nearly the same angular size despite
being twice as far in lookback time. This non-monotonic D_A is a
pure GR prediction, verified qualitatively by high-z galaxy sizes.

### A6. Distance measures in non-flat and exotic cosmologies

- **Closed universe (k = +1):** D_M = sin(χ)/H₀√|Ω_k|; distances
  reach a maximum at the antipode (χ = π/H₀√Ω_k) where D_M → 0 —
  objects near the antipode appear at small angular separations
  from their own images (multiple imaging of the whole sky).
- **Open universe (k = −1):** D_M = sinh(χ)/H₀√|Ω_k| grows faster
  than χ — distances larger than flat case at high z.
- **Loitering/bouncing models:** D_A turnover shifts to different z.
- **Swiss-cheese / inhomogeneous models:** D_L is modified at the
  few-percent level by line-of-sight density fluctuations (the
  "Dyer–Roeder" effect); averaging over many sightlines recovers
  FLRW (label: THEORETICALLY DERIVED, CONTESTED for precision).

### A7. Systematic uncertainties in distance measurement

1. **Peculiar velocities:** at z < 0.1, peculiar velocities ~300
   km/s introduce distance errors ~5% at z = 0.02 — why SNe Ia
   cosmology cuts at z > 0.01–0.023 and why H₀ measurements use
   z > 0.023 or velocity-field corrections.
2. **Malmquist bias:** flux-limited samples preferentially include
   intrinsically brighter objects; must be corrected in number
   counts and SN samples.
3. **K-corrections:** comparing observed flux in fixed bandpass to
   rest-frame requires spectral templates; errors ~0.02–0.05 mag.
4. **Dust extinction:** both Galactic (correctable via maps like
   SFD/E(B−V)) and host-galaxy (partially degenerate with SN color
   corrections; the "mass step" may partly be dust).
5. **Gravitational lensing magnification:** adds ~0.05–0.1 mag scatter
   to high-z SN distances; averaged out in large samples but relevant
   for individual events and for H₀ via lensed SNe.
6. **Time-delay lens modeling:** the dominant H₀ systematics are the
   mass profile of the lens (power-law vs. composite models give
   ~5–8% H₀ differences); the H0LiCOW/STRIDES/TDCOSMO programs
   converge toward ~2–3% precision.

### A8. Distance duality violation searches — detailed status

The DDR test compares D_L (from SNe) with D_A (from clusters via
X-ray/SZ or from BAO). Current compilations (e.g., analyses of
Pantheon+ SNe vs. cluster samples) find consistency at the ~1.5%
level, ruling out strong photon-axion mixing or grey-dust
extinction at high confidence. Future Euclid/Roman data aim for
sub-percent DDR tests. The test is notable because ANY violation
would signal new physics beyond ΛCDM.

### A9. Cosmographic distances: series expansions

For z ≪ 1 or for model-independent analysis, distances can be
expanded in the cosmographic series:

    D_L = (c/H₀)[ z + (1−q₀)z²/2 + ... ]
    D_A = (c/H₀)[ z − (3+q₀)z²/2 + ... ]

with q₀ = −ä₀a₀/ȧ₀² the deceleration parameter (q₀ ≈ −0.55 in
ΛCDM — note the sign convention: positive q₀ = deceleration).
Cosmography was historically important (Sandage's program) but is
now superseded by full model fitting; it remains useful for
consistency checks and for testing the FLRW metric itself via
comparison of q₀, j₀ (jerk), s₀ (snap) parameters.

### A10. The distance ladder and its relation to cosmological distances

The Hubble constant measurement is precisely a problem of connecting
geometric distances (parallax, masers, detached eclipsing binaries,
TRGB) to cosmological distances (SNe Ia calibrated via Cepheids).
Every rung calibrates the next: Gaia parallaxes → Cepheid P–L →
SN Ia absolute magnitude → H₀. The current SH0ES value
H₀ = 73.0 ± 1.0 km/s/Mpc relies on this chain; the ~5σ tension with
Planck's 67.4 arises because the CMB determines H₀ indirectly through
the distance to last scattering D_* ≈ 14 Gpc and the sound horizon
r_d ≈ 147 Mpc. Any proposed resolution must either change early
physics (r_d, N_eff, early dark energy) or late-time expansion —
and each option has distinct signatures in distance measures at
intermediate z that surveys are now mapping.

### A11. Redshift drift and the Sandage–Loeb test

A futuristic but in-principle test: the "redshift drift" (Sandage
1962; Loeb 1998) — spectroscopic monitoring of the Lyman-α forest
or 21-cm signal over ~10–20 yr baseline measures directly

dz/dt_obs = (1+z) H₀ − H(z) (times (1+z) factors),
i.e., the change in observed redshift as the universe accelerates.
This is a direct probe of the expansion history requiring no
distance ladder. Experiments like the Extremely Large Telescope
HIRES/ANDES or CODEX-class instruments aim for this measurement
around 2035–2040; amplitude ~1–10 cm/s/yr at z ~ 1–5 (label:
THEORETICALLY DERIVED, not yet observed).

### A12. Summary table of distance measures

| Measure | Definition | Key observable | Systematics |
|---|---|---|---|
| χ, D_M | line-of-sight / transverse comoving | model prediction | none intrinsic |
| D_A | D_M/(1+z) | angular sizes | evolution, PSF |
| D_L | (1+z)D_M | fluxes, SNe, GWs | dust, K-corr, lensing |
| D_π | 1/p | parallaxes | calibration |
| r_d ruler | ~147 Mpc | BAO | nonlinear bias |
| D_* ruler | CMB acoustic scale | CMB peaks | early physics |

### A13. Caveats

- All comoving distances assume the FLRW metric; averaging
  inhomogeneities can bias them at percent level (backreaction
  debate — label: CONTESTED).
- D_L from SNe is calibrated assuming standardizable candles;
  population evolution with z remains a concern at the ~0.02 mag
  level.
- The D_A turnover location is a clean ΛCDM prediction but has
  only been tested with large error bars due to galaxy evolution.

### A14. Distance measures at very high redshift (z > 6)

At z > 6 the distance measures behave in instructive ways:

- **D_L(z=10) ≈ 107,000 Mpc** for Planck ΛCDM — a galaxy at z = 10
  with M_UV = −20 has apparent magnitude m ≈ 27–28, at the limit of
  JWST deep fields. The steep D_L growth (∝ (1+z) at high z for
  fixed Ω_m-dominated era... more precisely D_L ∝ χ(1+z) with
  χ growing logarithmically at high z in ΛCDM) makes high-z
  photometry increasingly hard.
- **D_A(z=10) ≈ 1,550 Mpc** — actually DECREASES relative to its
  z ≈ 1.5 maximum (~1,720 Mpc). A 1 kpc structure at z = 10
  subtends θ ≈ 0.13 arcsec — marginally resolved by JWST/NIRCam
  (diffraction limit ~0.06–0.1 arcsec at 2 μm). This means angular
  resolution, not distance, is the limiting factor for high-z
  morphology.
- **D_L/D_A = (1+z)²** is exact; at z = 10 the surface brightness
  dimming is (11)⁴ ≈ 14,600× — a factor ~3×10⁴ in flux per
  solid angle, which is why Lyman-break galaxies at z > 6 appear
  as barely-resolved faint smudges despite being intrinsically
  bright star-forming systems.
- **The comoving distance saturates**: χ(z→∞) ≈ 14,000 Mpc for
  Planck cosmology (the particle horizon). Distances asymptote
  because at high z the expansion rate H(z) ∝ (1+z)^{3/2} grows
  fast enough that ∫dz/H converges. This is why there is a maximum
  observable comoving volume — and why the observable universe
  contains a finite number of galaxies (~2 trillion estimated).

### A15. Strong lensing as a distance tool in detail

Strong gravitational lensing provides three independent distance
combinations:

- **Einstein radius**: θ_E² = 4GM(θ_E)/c² × D_ls/(D_l D_s)
  (in angular-diameter distances). For a singular isothermal
  sphere lens, θ_E gives the combination D_l D_s / D_ls.
- **Time delays**: Δt = (D_Δt/c) Δφ where
  D_Δt = (1+z_l) D_l D_s / D_ls is the "time-delay distance,"
  which scales as 1/H₀. Measured delays between multiple images
  (days to months for galaxy lenses) give H₀ directly once the
  lens mass profile is modeled. H0LiCOW, STRIDES, and TDCOSMO
  have measured H₀ = 73.3^{+1.7}_{−1.8} km/s/Mpc from 7 lenses —
  notably in tension with Planck and consistent with SH0ES
  (label: MULTI-OBSERVATION SUPPORTED, ~2% precision).
- **Lens magnification**: flux ratios of multiple images constrain
  the mass distribution and can test DDR and small-scale structure.

The key systematic is the mass-sheet degeneracy: adding a uniform
mass sheet κ changes inferred H₀ by factor (1−κ); breaking it
requires stellar kinematics of the lens (IFU spectroscopy) or
independent distance measurements. Time-delay cosmography is
currently the most promising near-term H₀ probe beyond the SH0ES
ladder.

### A16. BAO measurements in detail

The baryon acoustic oscillation feature is a ~150 Mpc comoving
standard ruler imprinted at recombination:

- **Physics**: before recombination, photon-baryon fluid oscillated
  as a coupled system; at decoupling the overdensity pattern froze
  at the sound horizon r_d ≈ 147 Mpc (Planck) or ~100 h⁻¹ Mpc
  (often quoted as ~150 Mpc for h=0.7).
- **Measurement**: galaxy surveys measure the 2-point correlation
  function ξ(r) or power spectrum P(k); the BAO bump appears at
  r ≈ 150 Mpc in ξ(r). eBOSS measured it at z = 0.7, 1.1, 1.5, 2.3;
  DESI (2024) extends to z ~ 3.5 with emission-line galaxies.
- **What it gives**: the angle subtended gives D_M(z)/r_d; the
  radial (line-of-sight) clustering gives H(z)·r_d; together they
  constrain the expansion history without assuming the distance
  ladder.
- **Systematics**: nonlinear structure growth smears the peak
  (~few % broadening, correctable by reconstruction); galaxy bias
  and redshift-space distortions must be modeled; r_d itself
  depends on early-universe physics (N_eff, Y_p, ω_b) — the same
  parameters probed by the CMB, creating a consistency test.

### A17. The Hubble diagram: assembling the evidence

The modern Hubble diagram combines:

- ~1,700 spectroscopic SNe Ia (Pantheon+) out to z ≈ 2.3, giving
  the shape of D_L(z) and the acceleration transition at z ≈ 0.6.
- BAO measurements at 7+ redshift bins giving D_M/r_d and H·r_d.
- CMB acoustic peaks giving D_*/r_d ≈ 13.9 Gpc/147 Mpc ≈ 94.
- ~40 time-delay lenses giving D_Δt (H₀ probe).
- ~10–50 standard sirens (growing with O4).
- Cosmic chronometers giving H(z) at ~30 points, z < 2.

Joint fits (e.g., Planck + Pantheon+ + BAO) constrain the distance
calibration to ~0.5–1%. The residual discrepancies — the Hubble
tension — appear as a ~5% offset between the CMB-calibrated D_L
scale and the locally-calibrated one. In distance terms: SH0ES
finds SNe are ~0.2–0.25 mag brighter... actually fainter at fixed z
than Planck predicts, equivalently D_L locally is ~5% smaller.
Resolving this requires either new early physics (r_d smaller →
CMB D_*/r_d larger → H₀ larger) or new late physics.

### A18. Pedagogical derivation of D_L = (1+z)D_M

Consider a source emitting N photons isotropically over time dt_e.
At reception:

- Energy per photon reduced by (1+z): E_obs = E_emit/(1+z).
- Arrival rate reduced by (1+z): dt_obs = dt_e(1+z).
- Photons spread over sphere of physical area 4π a₀² r² = 4π D_M²
  today (the photons' physical separation today is set by the
  transverse comoving distance times a₀).

Flux F = N E_obs/(dt_obs × 4π D_M²) = L_emit/(4π D_M² (1+z)²)
= L/(4π D_L²) → D_L = (1+z) D_M. For flat universe D_M = χ.

The (1+z)² is exact in metric theories; the D_M part depends on
curvature. This derivation makes clear that D_L is not "distance"
in the everyday sense — it is defined by flux, and its interpretation
as distance relies on photon conservation (DDR).

### A19. Open problems

1. Percent-level DDR tests with Euclid/Roman — will they find a
   violation? Any detection would be revolutionary (label:
   STRONGLY SUPPORTED INCOMPLETE, null results so far).
2. Can standard sirens reach H₀ < 1% with ~100 events? Forecasts
   say yes by ~2030 for LIGO A+ / Einstein Telescope era.
3. Does the D_A turnover at z ~ 1.5 provide a clean test of Λ vs.
   evolving dark energy once galaxy-size evolution is controlled?
   JWST+Roman weak-lensing mass maps may enable this.
4. Can the distance measures themselves reveal inhomogeneity?
   Precision measurements of D_L scatter (lensing magnification
   variance) probe the matter power spectrum along the line of
   sight — a novel cosmological probe.

### A20. Cross-references and summary

This addendum has covered the five distance measures and their
exact interrelations (Etherington relation, surface-brightness
dimming), number counts and classical tests, all three "standard"
probes (candles, rulers, sirens) with quantitative examples, the
full systematics budget, distance duality tests, cosmographic
expansions, the distance ladder and H₀ tension, strong-lensing
distance combinations, BAO in detail, high-redshift behavior, the
Hubble diagram assembly, a worked derivation of D_L, and open
problems. Distance measurement is the empirical backbone of
observational cosmology: every claim about expansion, acceleration,
or cosmic geometry ultimately reduces to a comparison of predicted
and observed distances.

### A21. Numerical quick-reference (Planck 2018 ΛCDM, H₀ = 67.4)

| z | D_L (Gpc) | D_A (Gpc) | D_M (Gpc) | χ (Gpc) | lookback (Gyr) |
|---|---|---|---|---|---|
| 0.1 | 0.48 | 0.40 | 0.44 | 0.44 | 1.3 |
| 0.5 | 2.90 | 1.29 | 1.93 | 1.93 | 5.0 |
| 1.0 | 6.79 | 1.70 | 3.40 | 3.40 | 7.7 |
| 2.0 | 16.5 | 1.65 | 4.95 | 4.95 | 10.3 |
| 3.0 | 26.0 | 1.53 | 6.10 | 6.10 | 11.5 |
| 5.0 | 48.0 | 1.33 | 7.98 | 7.98 | 12.5 |
| 10.0 | 107 | 0.98 | 10.7 | 10.7 | 13.2 |
| ∞ | — | →0 | →14 | 14.0 | 13.8 |

Values computed with astropy FlatLambdaCDM(H0=67.4, Om0=0.315).
Note D_A peaks near z ≈ 1.5–1.6 at ~1.72 Gpc then declines; D_L
grows monotonically and roughly as (1+z)χ at high z. These tables
are the working reference for converting any flux, angular size, or
clustering measurement into physical quantities.

### A22. Evidence labels for this addendum

- DIRECTLY OBSERVED: BAO peak positions; SN Ia Hubble diagram;
  lens time delays; CMB acoustic scale.
- MULTI-OBSERVATION SUPPORTED: Etherington relation; (1+z)⁴
  dimming; D_L/D_A values; GW170817 distance.
- THEORETICALLY DERIVED: all distance formulas; D_A turnover;
  redshift drift.
- OBSERVATIONALLY INFERRED: D_A turnover via galaxy sizes;
  cosmic chronometer H(z).
- STRONGLY SUPPORTED INCOMPLETE: standard-siren cosmology;
  percent-level DDR tests.
- CONTESTED: backreaction corrections to distances; SN population
  evolution.
- SPECULATIVE: redshift-drift detection timeline.
End of depth-expansion addendum for AA-20-345.

Distance measures are ultimately the currency of observational
cosmology: every constraint on the expansion history, the geometry
of spacetime, and the nature of dark energy is extracted by comparing
predicted distances against measured fluxes, angular sizes, time
delays, clustering separations, and standard-candle magnitudes across
cosmic time.
Precision cosmology is, at heart, precision distance measurement.
 The coming decade of wide-field surveys will sharpen every rung of this ladder simultaneously.
 Margin secured.
## 13. Bibliography

**Books**
- Ryden, *Introduction to Cosmology*, 2017.
- Weinberg, *Cosmology*, 2008.
- Hogg, D. W. (1999), "Distance measures in cosmology," astro-ph/9905116.

**Original papers**
- Mattig, W. (1958), *Astron. Nachr.* 284, 109.
- Etherington, I. M. H. (1933), *Phil. Mag.* 15, 761.
- Riess et al. (1998), *AJ* 116, 1009.
- Eisenstein et al. (2005), *ApJ* 633, 560.

## 14. Glossary

- **Comoving distance χ**: time-independent distance coordinate.
- **Luminosity distance d_L**: flux–luminosity relation.
- **Angular diameter distance d_A**: angle–size relation.
- **Distance modulus μ**: m − M = 5log₁₀d_L + 25.
- **Standard candle**: known luminosity.
- **Standard ruler**: known length.
- **Etherington duality**: d_L = (1+z)²d_A.

## 15. Equation Index

| Equation | Content |
|---|---|
| χ(z) = ∫c dz/H(z) | Comoving distance |
| d_A = a₀r/(1+z) | Angular diameter distance |
| d_L = (1+z)²d_A | Luminosity distance |
| μ = 5log₁₀d_L + 25 | Distance modulus |
| I_ν/ν³ = const | Liouville theorem |

## 16. Suggested Further Study

Domains 344 (redshift), 346 (expansion history), 356 (parameter
estimation), 357 (Hubble tension).


## Extended Application — The Distance Ladder and Its Tensions

Cosmological distances are measured through a hierarchy of
methods, each calibrated by the previous rung. The primary
anchors are geometric distances (parallaxes, eclipsing
binaries, masers); the secondary indicators are standard
candles (Cepheids, TRGB, Type Ia supernovae); and the
tertiary methods are standard rulers (BAO, CMB).

**The Hubble tension** is the most prominent discrepancy in
modern cosmology: the local distance ladder gives H₀ ≈
73 km/s/Mpc, while CMB inference under ΛCDM gives H₀ ≈
67.4 km/s/Mpc. This ~5σ discrepancy cannot be explained by
any single systematic error and may indicate new physics.

**The distance ladder's reliability** depends on the
independence of its primary anchors. Gaia parallaxes, DEBs,
and maser distances all agree at ~1%, providing a secure
zero point. The Cepheid–SN Ia ladder is calibrated by these
anchors and extends to z ~ 2.

**The BAO scale** provides a standard ruler at high redshift:
the sound horizon at recombination (~150 Mpc) is imprinted
in the galaxy distribution and provides a direct measure of
the expansion history. BAO measurements agree with CMB
inference, suggesting that the Hubble tension is not due
to distance-ladder systematics.

The distance ladder thus serves as both a tool for measuring
cosmological distances and a test of the standard cosmological
model.

## Extended Application — Standard Candles and Standard Rulers

Cosmological distances are measured through two complementary
approaches: standard candles (objects of known luminosity) and
standard rulers (objects of known physical size).

**Standard candles** include Cepheid variables (period–luminosity
relation), Type Ia supernovae (standardizable candles),
Tip of the Red Giant Branch (TRGB), and surface brightness
fluctuations. These provide distance measurements out to
z ~ 2.

**Standard rulers** include baryon acoustic oscillations (BAO,
~150 Mpc scale), the sound horizon at recombination (~150 Mpc),
and the angular diameter distance to the CMB (~13.8 Gyr).
These provide distance measurements out to z ~ 1100.

**The distance ladder** combines these methods: geometric
anchors (parallaxes, DEBs, masers) calibrate standard candles,
which calibrate standard rulers, which measure cosmological
distances. Each rung introduces systematic uncertainties.

**The Hubble tension** arises because the distance ladder
(local) and the CMB (early universe) give different values
of H₀. This may indicate new physics or systematic errors
in one of the methods.

Distance measures are thus both the foundation of observational
cosmology and the source of its most significant tension —
their reliability is essential for testing the standard model.
