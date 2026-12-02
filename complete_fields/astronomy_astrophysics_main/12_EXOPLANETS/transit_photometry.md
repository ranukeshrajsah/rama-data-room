---
domain_id: AA-12-190
title: Transit Photometry — Theory and Practice of Exoplanet Transit Detection
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: subagent-exoplanets
keywords: [transit photometry, transit depth, limb darkening, Kepler, TESS, transit surveys, planet radius, occurrence rates]
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/12_EXOPLANETS/transit_photometry.md
document_type: document
last_reviewed: 2026-11-24
---

# Transit Photometry — Theory and Practice of Exoplanet Transit Detection

## Abstract

Transit photometry detects exoplanets by measuring the periodic fractional dimming of a star as a planet crosses its disk. It is the most productive discovery method: Kepler and K2 plus TESS have delivered the overwhelming majority of known planets. This treatise develops the physics of the transit signal — transit depth, duration, ingress/egress shape, limb darkening, transit probability — with full derivations and worked numerical examples; describes the data pipeline from raw photometry to vetted candidates; catalogs the major surveys and instruments; and discusses biases, false positives, and the statistical framework used to infer planet occurrence rates. Companion equations for radial velocity, timing variations, and atmospheric spectroscopy appear in related treatises.

## 1. Definition and Scope

A transit occurs when a planet passes between its host star and the observer, blocking a fraction of the stellar disk. Transit photometry measures the resulting flux drop as a function of time. This treatise covers the geometric and photometric theory, the observational signatures (primary transit, secondary eclipse, phase curve), the instrument-level requirements, the vetting of candidates against false positives, and the occurrence-rate statistics that emerge from surveys. It does not cover atmospheric spectroscopy in detail (see AA-12-195) or TTV dynamics (AA-12-194), though both are touched upon where relevant.

## 2. Historical Origins

The geometric possibility of planetary transits was recognized early — a Jupiter at 1 AU transits a Sun-like star with probability ~0.5%, lasting ~13 hours. The first transiting exoplanet, HD 209458 b, was announced in November 1999 by Charbonneau et al. (2000, ApJ 529, L45) and Henry et al. (2000, ApJ 529, L41) as a ~1.3% dip every 3.52 days around a V ≈ 7.7 star — proving that transits of extrasolar planets were observable. The earlier claimed transit of the (later-disconfirmed) planet around 51 Pegasi by Henry et al. (1997) and Schneider et al. (1998) highlighted the need for rigorous vetting.

The field then exploded:

- **Ground-based surveys (2003–present):** SuperWASP (Wide Angle Search for Planets, UK consortium, began operations 2004), HATNet/HATSouth (Hungarian Automated Telescope network, Bakos et al. 2004), TrES, XO, KELT, NGTS, MEarth, SPECULOOS — collectively found hundreds of hot Jupiters and nearby small planets.
- **Kepler (2009–2018):** the first space mission dedicated to transit detection; ~2,700 confirmed planets plus ~3,000 candidates.
- **K2 (2014–2018):** ecliptic-plane repurposing after wheel failures.
- **TESS (2018–present):** all-sky survey of bright stars.
- **CHEOPS (2019–present, ESA):** precision follow-up of known systems.
- **PLATO (planned ~2026):** long-duration photometry of bright nearby stars.

## 3. Fundamental Physical Principles

### 3.1 Geometry and transit probability

For a circular orbit of radius a around a star of radius R_*, a planet of radius R_p transits only if the impact parameter satisfies

b ≡ a cos i / R_* ≤ 1 + R_p/R_* ≈ 1

where i is the orbital inclination measured from the plane of the sky (i = 90° is edge-on). For a ≪ R_* and isotropic orbital orientations, the transit probability is

P_tr ≈ R_*/a  (exact: (R_* + R_p)/a · (1 + e sin ω)/(1 − e²) for eccentric orbits)

Derivation: isotropic inclinations imply cos i uniformly distributed in [0,1]; the geometric cross-section for transit is a band of half-width (R_* + R_p) on the sky, so P = (R_* + R_p)/a.

Worked example: Earth at 1 AU around the Sun (R_* = R_⊙ = 6.957×10⁸ m; a = 1 AU = 1.496×10¹¹ m): P_tr = 6.957×10⁸ / 1.496×10¹¹ = 0.00465 ≈ 0.47% — roughly 1 in 215 Sun-like stars shows a transit of an Earth-analog. For a hot Jupiter at 0.05 AU: P ≈ 10.9%, explaining why ground surveys found hot Jupiters first.

### 3.2 Transit duration

The total transit duration (first to fourth contact) for a circular orbit:

T_tot = (P/π) · arcsin[ √((R_* + R_p)² − (a cos i)²) / (a sin i) ]

For b ≪ 1 and R_p ≪ R_* this reduces to T_tot ≈ (P R_*)/(π a) = (R_* P)/(π a). More precisely, the full duration scales as

T_14 ≈ 13 hr · (P/1 yr)^{1/3} · (R_*/R_⊙) · (M_*/M_⊙)^{-1/3} · √(1 − b²)

Worked example: a Jupiter-radius planet at P = 3.5 days around a Sun-like star: a ≈ 0.046 AU; T_14 ≈ (P R_*)/(π a) = (3.5×86400 s × 6.957×10⁸ m)/(π × 6.9×10⁹ m) ≈ 9,600 s ≈ 2.7 hr — matching HD 209458 b's observed ~3 hr duration.

### 3.3 Transit depth and shape

The fractional flux decrement during full transit:

δ = (R_p/R_*)²

This is exact for a uniformly bright stellar disk and small planet; real stellar disks are limb-darkened, so the observed depth depends on wavelength and impact parameter. The transit light curve has four contacts: T1 (first contact, planet's limb touches stellar limb), T2 (second contact, planet fully inside), T3 (third contact, planet begins to exit), T4 (fourth contact). The ingress/egress duration τ relates to R_p/a:

τ/T_tot ≈ (R_p/R_*) · (√(1 − b²))⁻¹ · (1/√(1 − (a cos i / R_*)²)) — approximately τ ≈ T_tot (R_p/R_*)/√(1−b²) for small planets.

Worked example: Earth transiting the Sun gives δ = (R_⊕/R_⊙)² = (6371/695700)² = 8.4×10⁻⁵ = 84 ppm — detectable only from space or with mmag-class ground photometry on bright stars. A Neptune (R ≈ 4 R_⊕) gives δ ≈ 1,300 ppm; a Jupiter (R ≈ 11 R_⊕) gives δ ≈ 1.1%.

### 3.4 Limb darkening

Stellar intensity decreases toward the limb: I(μ) = I_0 · Σ u_k(1 − μ)^{k} where μ = cos θ is the cosine of the angle between the line of sight and the surface normal. The linear law I(μ)/I(0) = 1 − u(1 − μ) with u ≈ 0.3–0.6 for Sun-like stars is most common. Limb darkening makes transit bottoms slightly rounded and deeper than the naive (R_p/R_*)² at the disk center; precise light-curve fitting must include limb-darkening coefficients, ideally wavelength-dependent (quadratic or four-parameter laws). This is a primary source of degeneracy between R_p and limb-darkening in low-precision data.

### 3.5 Secondary eclipse and phase curve

If the orbit is inclined enough, the planet also passes behind the star (secondary eclipse), producing a smaller dip δ_sec = δ · (F_p/F_*) where F_p is the planet's thermal/emitted flux. Phase-curve photometry (e.g., Kepler-7b, Kepler-10b; HAT-P-7b) measures the planet's brightness as a function of orbital phase, revealing day–night temperature contrasts and, sometimes, atmospheric inhomogeneity. The eclipse depth gives the planet's brightness temperature.

### 3.6 Transit timing and duration variations

Deviations from a strictly periodic ephemeris (transit timing variations, TTVs) reveal additional planets via gravitational perturbations; deviations in duration/impact parameter reveal orbital precession. See AA-12-194 for the full treatment. TTVs have been used to measure masses of non-transiting and transiting companions (e.g., Kepler-138 d/g, TRAPPIST-1 masses) and to discover planets that do not transit (e.g., Kepler-88 c inferred via TTVs of Kepler-88 b).

### 3.7 Transit probability and geometric corrections

For eccentric orbits, P_tr = (R_*/a)·(1 + e sin ω)/(1 − e²), where ω is the argument of periastron. Eccentric hot Jupiters can have enhanced or suppressed transit probabilities. Rossiter–McLaughlin measurements of the stellar line-profile distortion during transit yield the sky-projected spin–orbit angle λ, diagnosing migration history (see AA-12-204).

## 4. Observational Requirements

### 4.1 Photometric precision

To detect an Earth-size transit around a Sun-like star (84 ppm) at ≥5σ requires per-point precision ≲ 30 ppm with many transits co-added — achievable from space (Kepler ~20–30 ppm on V≈12–15 G dwarfs; TESS ~60 ppm on V≈10–12 stars per 2-min cadence; CHEOPS ~20 ppm on V<12 stars) but very difficult from the ground. Ground surveys reach ~1–10 mmag (1,000–10,000 ppm) per point on V<13 stars, sufficient for Jupiter and Neptune radii around bright stars and Earth radii only around the smallest M dwarfs (e.g., SPECULOOS, TRAPPIST).

### 4.2 Cadence and baseline

The transit duration sets the required cadence: a 2-hour transit needs sampling at ≲10 min to resolve ingress/egress; TESS uses 2-min (and 20-s fast) cadence for selected targets plus 30-min full-frame images. The baseline must exceed several orbital periods; Kepler's 4-year stare enabled detection of planets with P up to ~2 years and multiple transits for robust vetting.

### 4.3 Stellar noise

Stellar variability (starspots, granulation, flares, pulsations) is the dominant noise source for small-planet detection around active stars. Techniques: cotrending basis vectors (Kepler), Gaussian-process detrending, ensemble photometry (SysRem, TFA), and selection of quiet stars. M dwarfs are photometrically active but offer deeper fractional transits — a trade-off exploited by MEarth and SPECULOOS.

### 4.4 Crowding and blending

Unresolved background eclipsing binaries (BEBs) and bound companions can mimic transits. Mitigations: high spatial resolution follow-up imaging, centroid-motion tests, spectroscopy for SB2 signatures, and statistical vetting (e.g., Kepler's "vetting" pipeline). TESS's large pixels (21″) make crowding severe in the Galactic plane; most TOIs require ground-based or speckle-imaging follow-up (ExoFOP).

## 5. Data Pipeline and Candidate Vetting

The standard pipeline (Kepler/TESS heritage):

1. **Aperture photometry** — sum pixels in an optimal aperture; correct for spacecraft systematics (pointing, thermal, momentum dumps) using cotrending vectors or Gaussian processes.
2. **Transit search** — Box Least Squares (BLS; Kovács et al. 2002), wavelet-based matched filters (TERRA), or deep-learning classifiers (e.g., AstroNet, ExoMiner for Kepler; triage of TESS TOIs).
3. **Vetting** — check for odd/even transit depth differences (eclipsing binary signature), centroid offsets (background source), secondary eclipses at phase 0.5, TTVs, and consistency with a planetary radius distribution.
4. **Validation** — statistical validation (e.g., vespa; Morton 2015) computes the false-positive probability from the local stellar population and transit morphology; some candidates reach >99% planet probability without radial-velocity confirmation ("validated" rather than "confirmed" planets).
5. **Confirmation** — RV mass measurement or dynamical confirmation (TTVs) elevates a candidate to a confirmed planet.

False-positive sources include: eclipsing binaries (most common), background eclipsing binaries, hierarchical triples, stellar variability mimicking transits, instrumental artifacts, and instrumental "rolling-band" noise in TESS.

## 6. Major Surveys and Instruments

| Mission/Survey | Years | Sky coverage | Cadence | Precision | Key results |
|---|---|---|---|---|---|
| Kepler | 2009–2013 (primary) | 105 deg² fixed | 29.4 min / 1 min | ~20–30 ppm | ~2,700 planets |
| K2 | 2014–2018 | ~20 ecliptic fields | 30 min / 1 min | ~50–100 ppm | ~500 planets |
| TESS | 2018– | 85% of sky | 2 min / 20 s / 30 min FFI | ~60 ppm (V~10–12) | thousands of TOIs |
| CHEOPS | 2019– | targeted | up to 1 min | ~20 ppm | refined radii, phase curves |
| PLATO | ~2026– | large fractions | 25 s / 2.5 min | ~27 ppm | bright-star HZ planets |
| SuperWASP | 2004– | both hemispheres | ~10 min | ~5–10 mmag | ~200 hot Jupiters |
| HATNet/HATSouth | 2003– | wide fields | ~5 min | ~5 mmag | ~200 planets |
| NGTS | 2015– | Chile, S. Africa | ~13 s | sub-mmag | Neptunes around M dwarfs |
| MEarth | 2008– | M dwarfs | ~10 s | ~2–3 mmag | GJ 1214 b etc. |
| SPECULOOS | 2019– | ultracool dwarfs | ~1 min | ~1 mmag | TRAPPIST-1 follow-up |

## 7. Statistical Inference: Occurrence Rates

The detection probability of a planet of radius R_p and period P depends on transit probability P_tr, geometric transit duration, survey completeness, and pipeline detection efficiency η_det. The intrinsic occurrence rate f (planets per star per bin) is inferred by inverting

dN_obs/dR dP = f(R,P) · P_tr(R,P) · η_det(R,P) · η_geo

where η_geo accounts for window function (fraction of orbit covered) and η_det is the pipeline completeness. Kepler's high completeness down to ~1 R_earth at P < 300 d enabled the first robust measurement that ~50% of G dwarfs host planets between 0.75–2.5 R_earth with P < 400 d (Petigura, Howard & Marcy 2013; Fressin et al. 2013; Hsu et al. 2019). The "eta-Earth" — the occurrence of Earth-size planets in the habitable zone — remains uncertain at the factor-of-2 level (STRONGLY SUPPORTED INCOMPLETE): different analyses of Kepler data yield η⊕ ≈ 0.1–0.5 depending on stellar-type cuts and HZ definitions.

Key results: the radius valley at ~1.8–2.0 R_earth separating rocky super-Earths from volatile-rich sub-Neptunes (Fulton et al. 2017); the period–radius distribution showing a dearth of short-period Neptunes (the "Neptune desert"); and the strong dependence of small-planet occurrence on stellar mass and metallicity.

## 8. Confirmed Example Systems

- **HD 209458 b** (Osiris): first transiting planet; atmosphere detected via Na I (Charbonneau et al. 2002); transmission spectra reveal H₂O, TiO/VO claims (some CONTESTED); also first measured Rossiter–McLaughlin effect.
- **Kepler-10b:** first rocky exoplanet with measured mass (~4.6 M_earth, ~1.4 R_earth); density ~8.8 g cm⁻³ (Batalha et al. 2011).
- **Kepler-11:** six-planet compact system with transit-timing-derived masses (Lissauer et al. 2011).
- **Kepler-16 (Tatooine):** first circumbinary planet; transits of a binary produce complex light curves (Doyle et al. 2011).
- **TRAPPIST-1:** seven Earth-size planets around an M8V dwarf; three in the habitable zone; masses from TTVs (Gillon et al. 2017; Grimm et al. 2018).
- **Kepler-186f:** first Earth-radius planet in the HZ of another star (Quintana et al. 2014).
- **K2-18 b:** sub-Neptune with candidate CH₄/CO₂ and possible DMS claims (Madhusudhan et al. 2023 — PRELIMINARY/CONTESTED).
- **WASP-39 b:** JWST transmission spectrum with clear CO₂, SO₂, H₂O detections (Ahrer et al. 2023; JWST ERS).

## 9. Biases and Limitations

- **Geometric bias:** only ~0.5% of Earth analogs transit; transit surveys preferentially find close-in planets.
- **Stellar radius dependence:** transit depth ∝ (R_p/R_*)² favors small stars — M dwarfs dominate the terrestrial-planet census.
- **Period bias:** window functions and the requirement of ≥3 transits limit sensitivity to long periods.
- **Radius–mass degeneracy:** transit photometry alone yields R_p; mass requires RV or TTVs.
- **False positives:** eclipsing binaries remain the dominant contaminant, especially in crowded fields.
- **Stellar activity:** starspot crossings can mimic or distort transits; flares can corrupt photometry.

## 10. Current Research and Future Directions

- **PLATO** will target bright (V < 11) nearby stars with 27-ppm precision over 2–3 years, optimized for HZ terrestrial planets amenable to atmospheric follow-up.
- **Roman Space Telescope** microlensing will complement transit demographics at wider separations.
- **CHEOPS and JWST** refine radii and obtain phase curves/emission spectra of the brightest transiting systems.
- **Ground-based surveys** (NGTS, SPECULOOS, MEarth, ATLAS/ASAS-SN for bright-star transits) continue to find nearby small planets.
- **Occurrence-rate refinements:** Gaia DR3/DR4 stellar parameters, improved stellar models, and homogeneous planet catalogs are reducing systematic errors in η⊕.

## 11. Unsolved Problems

- The true occurrence rate of Earth-size planets in the HZ around Sun-like stars (eta-Earth) — UNKNOWN at factor-of-2 precision.
- The relative roles of photoevaporation, core-powered mass loss, and formation location in shaping the radius valley (CONTESTED).
- Whether the radius valley is a true bimodality or a smooth distribution (CONTESTED).
- The frequency of exomoons and Trojan companions via TTVs (PRELIMINARY detections only).

## 12. Interdisciplinary Relationships

Transit photometry connects to stellar astrophysics (stellar radii, limb darkening, activity), celestial mechanics (orbital dynamics, TTVs), planetary interiors (mass–radius relations), atmospheric science (transmission spectroscopy), and statistics (hierarchical occurrence-rate inference). The method's geometric nature makes it uniquely powerful for population studies.

## 13. Transit Light-Curve Modeling in Detail

### 13.1 The Mandel–Agol model

The standard analytic model for transit light curves is Mandel & Agol (2002), which computes the flux during transit for a uniformly bright or limb-darkened stellar disk occulted by a spherical planet. The model uses elliptic integrals to compute the overlap area between the planet and stellar disks. Key parameters: R_p/R_*, b (impact parameter), u_1, u_2 (quadratic limb-darkening coefficients), and orbital elements (P, T_0, a/R_*, i, e, ω).

### 13.2 Limb-darkening laws

Common limb-darkening parameterizations:

- **Linear:** I(μ)/I(0) = 1 − u(1 − μ), with u ≈ 0.3–0.6 for Sun-like stars.
- **Quadratic:** I(μ)/I(0) = 1 − u_1(1 − μ) − u_2(1 − μ)², with u_1 ≈ 0.2–0.4, u_2 ≈ 0.1–0.3.
- **Four-parameter (Claret):** I(μ)/I(0) = 1 − Σ_{k=1}^{4} a_k (1 − μ^{k/2}), most flexible.
- **Nonlinear:** I(μ)/I(0) = 1 − Σ c_k (1 − μ)^k.

Limb-darkening coefficients depend on wavelength, stellar temperature, surface gravity, and metallicity; they can be computed from stellar atmosphere models (ATLAS, PHOENIX) or fit empirically.

### 13.3 Transit timing and duration variations

Deviations from a strictly periodic ephemeris reveal additional planets:

- **TTVs:** timing deviations of minutes to hours caused by gravitational perturbations (see AA-12-194).
- **TDVs:** duration variations caused by changes in impact parameter due to orbital precession or perturbations.
- **TDVs from moons:** a large moon can produce timing variations of ~minutes; none confirmed yet.

### 13.4 Rossiter–McLaughlin effect

During transit, the planet blocks part of the rotating stellar disk, causing an anomalous RV shift. The amplitude and shape of the RM effect constrain the sky-projected spin–orbit angle λ. For HD 209458 b, λ ≈ −4.7° (aligned); for HAT-P-7 b, λ ≈ 180° (retrograde). The RM effect is a key diagnostic of migration history.

### 13.5 Secondary eclipse and phase curve

If the orbit is inclined enough, the planet passes behind the star (secondary eclipse), producing a smaller dip δ_sec = δ · (F_p/F_*). Phase-curve photometry measures the planet's brightness as a function of orbital phase, revealing day–night temperature contrasts and atmospheric inhomogeneity. JWST phase-curve spectroscopy (e.g., WASP-121 b) provides 3D atmospheric maps.

## 14. Transit Survey Instruments in Detail

### 14.1 Kepler

- **Telescope:** 0.95-m Schmidt telescope with 42 CCDs (105 deg² field).
- **Cadence:** 29.4 min (long cadence) and 1 min (short cadence for selected targets).
- **Precision:** ~20–30 ppm on V ≈ 12–15 G dwarfs.
- **Baseline:** 4 years (2009–2013) for primary mission; K2 extended to 2018.
- **Key results:** ~2,700 planets, radius valley, eta-Earth, resonant chains.

### 14.2 TESS

- **Telescope:** 4 × 10.5-cm cameras with 16.8-megapixel CCDs (24°×24° field each).
- **Cadence:** 2 min (selected targets), 20 s (fast cadence), 30 min (full-frame images).
- **Precision:** ~60 ppm on V ≈ 10–12 stars.
- **Coverage:** ~85% of sky in 26 sectors (~27 days each).
- **Key results:** thousands of TOIs, bright nearby planets for JWST.

### 14.3 CHEOPS

- **Telescope:** 30-cm ESA mission.
- **Precision:** ~20 ppm on V < 12 stars.
- **Purpose:** precision follow-up of known transiting planets; radius refinement; phase curves.

### 14.4 Ground-based surveys

- **SuperWASP:** 8 × 200-mm lenses, ~10-min cadence, ~5–10 mmag precision.
- **HATNet/HATSouth:** 11-cm telescopes, ~5-min cadence, ~5 mmag precision.
- **NGTS:** 12 × 20-cm telescopes, ~13-s cadence, sub-mmag precision.
- **MEarth:** 40-cm telescopes, ~10-s cadence, ~2–3 mmag precision on M dwarfs.
- **SPECULOOS:** 1-m telescopes, ~1-min cadence, ~1 mmag precision on ultracool dwarfs.

## 15. False Positives and Vetting in Detail

### 15.1 False-positive taxonomy

- **Eclipsing binaries (EBs):** stellar companions eclipse each other, producing transit-like dips. Distinguished by odd/even depth differences, secondary eclipses, and RV variations.
- **Background eclipsing binaries (BEBs):** an unrelated EB in the same aperture; distinguished by centroid motion and high-resolution imaging.
- **Hierarchical triples:** a bound EB companion produces transits of the EB, not a planet; distinguished by spectroscopy and imaging.
- **Stellar variability:** starspot crossings, pulsations, and flares can mimic transits.
- **Instrumental artifacts:** detector effects, scattered light, cosmic rays.

### 15.2 Vetting tests

- **Odd/even test:** compare transit depths of odd and even transits; EBs show depth differences.
- **Centroid test:** check if transit centroid shifts toward a background source.
- **Secondary eclipse test:** search for eclipses at phase 0.5; EBs show them.
- **Spectroscopic test:** check for RV variations or SB2 signatures.
- **Imaging test:** high-resolution imaging to rule out nearby companions.
- **Statistical validation:** vespa computes false-positive probability.

### 15.3 Validation vs. confirmation

- **Confirmed planets:** RV mass measurement or dynamical confirmation (TTVs).
- **Validated planets:** statistical false-positive probability <1% without RV.
- **Candidates:** periodic signals requiring follow-up.

## 16. Occurrence-Rate Inference in Detail

### 16.1 The occurrence-rate equation

The observed number of planets in a bin (dR, dP) is:

dN_obs/dR dP = f(R,P) · P_tr(R,P) · η_det(R,P) · η_geo

where f is the intrinsic occurrence rate (planets per star per unit parameter space), P_tr is transit probability, η_det is pipeline completeness, and η_geo is the geometric/window function.

### 16.2 Detection completeness

Pipeline completeness η_det depends on:
- Transit depth (signal-to-noise)
- Transit duration (number of in-transit points)
- Stellar noise (variability, crowding)
- Pipeline algorithm (BLS sensitivity)

Completeness is typically estimated by injecting synthetic transits into real light curves and measuring recovery rates.

### 16.3 Window function

The window function η_geo accounts for:
- Observing baseline (fraction of orbit covered)
- Cadence gaps (momentum dumps, data downlinks)
- Requirement of ≥3 transits for detection

### 16.4 Stellar parameter uncertainties

Stellar radii and masses are uncertain; errors propagate into planet radii and masses. Gaia DR3/DR4 provides improved stellar parameters, reducing systematic errors in occurrence rates.

## 17. Landmark Transit Detections and Systems

### 17.1 HD 209458 b (Osiris)

The first transiting exoplanet (Charbonneau et al. 2000; Henry et al. 2000). A hot Jupiter (M ≈ 0.69 M_J, R ≈ 1.35 R_J, P = 3.52 d) around a bright G0V star. It enabled: the first precise radius measurement, the first atmospheric detection (Na I, 2002), the first detection of atmospheric escape (Lyα, 2003), and the first Rossiter–McLaughlin measurement (Queloz et al. 2000). It remains the benchmark system for atmospheric physics.

### 17.2 Kepler-10 b

The first rocky exoplanet with a measured mass (Batalha et al. 2011). R ≈ 1.4 R_⊕, M ≈ 4.6 M_⊕, P = 0.84 d, density ~8.8 g/cm³ — indicating an iron-rich composition. It proved that rocky exoplanets exist and can be characterized.

### 17.3 Kepler-11

Six transiting planets in a compact system (Lissauer et al. 2011). TTVs measured masses and densities, revealing planets with unusually low densities (0.3–1.7 g/cm³) suggesting extended H/He envelopes or water worlds. The system demonstrated that compact multi-planet systems are common.

### 17.4 Kepler-16 (Tatooine)

The first circumbinary planet (Doyle et al. 2011). A Saturn-mass planet (M ≈ 0.33 M_J, R ≈ 0.75 R_J, P = 229 d) orbiting a binary of two low-mass stars. Its transit produces a complex light curve with periodic eclipses of the binary.

### 17.5 TRAPPIST-1

Seven Earth-size rocky planets around an M8V dwarf (Gillon et al. 2017). All planets have R ≈ 0.9–1.1 R_⊕ and masses ~0.8–1.6 M_⊕ (Grimm et al. 2018). Three planets (e, f, g) lie in the habitable zone. TTVs constrain masses and densities; the system is in a resonant chain.

### 17.6 Kepler-186f

The first Earth-size planet in the habitable zone of another star (Quintana et al. 2014). R ≈ 1.1 R_⊕, P = 130 d, around a K1V dwarf. It receives ~30% of Earth's stellar flux — near the outer edge of the HZ.

### 17.7 K2-18 b

A sub-Neptune (R ≈ 2.6 R_⊕, M ≈ 8.6 M_⊕, P = 33 d) in the HZ of an M dwarf. JWST detected CH₄ and CO₂; a DMS (dimethyl sulfide) claim was CONTESTED. It is a prime target for atmospheric characterization.

### 17.8 WASP-39 b

A hot Saturn (M ≈ 0.28 M_J, R ≈ 1.27 R_J, P = 4.06 d) around a G8V star. JWST NIRSpec revealed CO₂, SO₂, H₂O, and Na/K — the first detection of photochemistry (SO₂) in an exoplanet atmosphere (Ahrer et al. 2023; Rustamkulov et al. 2023).

## 28. Transit Survey Completeness and False-Positive Rates

### 28.1 Detection completeness

Transit surveys do not detect all transiting planets; completeness depends on: (i) transit probability (R_star/a); (ii) transit depth (R_p/R_star)^2 vs. photometric noise; (iii) number of transits observed (period must be short enough); (iv) duty cycle and gaps in observations. [MULTI-OBSERVATION SUPPORTED] For Kepler, the completeness for Earth-size planets in the habitable zone is ~10-20% for Sun-like stars; for larger planets at shorter periods it approaches 100%. The detection efficiency function is computed via injection-recovery tests: artificial transits are injected into real light curves and the recovery rate is measured. [DIRECTLY OBSERVED]

### 28.2 False-positive rates

Transit candidates are vetted against astrophysical false positives: (i) eclipsing binaries (EBs) with similar eclipse depths; (ii) blended eclipsing binaries (BEBs) where a background EB contaminates the target's light curve; (iii) stellar variability mimicking transits; (iv) instrumental artifacts. [MULTI-OBSERVATION SUPPORTED] For Kepler, the false-positive rate for small planet candidates is ~10-30% after vetting; for larger planets it is <5%. The vetting process includes: (i) centroid analysis (does the transit signal come from the target star?); (ii) odd-even transit depth comparison (EBs often have different primary/secondary eclipse depths); (iii) secondary eclipse search (planets have thermal emission eclipses, EBs have stellar eclipses); (iv) spectroscopic follow-up for stellar companions; (v) high-resolution imaging for blended companions. [MULTI-OBSERVATION SUPPORTED]

### 28.3 Statistical validation

For faint stars or small planets where RV follow-up is impractical, statistical validation (e.g., Morton 2012; Rowe et al. 2014) computes the probability that a candidate is a planet vs. a false positive based on the observed properties and prior occurrence rates. [THEORETICALLY DERIVED] This approach enabled Kepler to confirm hundreds of small planets without individual RV measurements. The validation depends on accurate priors for planet occurrence and false-positive rates, which are derived from the survey itself. [MULTI-OBSERVATION SUPPORTED]

## 29. Transit Photometry of Specific Planet Types

### 29.1 Hot Jupiters

Hot Jupiters produce deep transits (1-2% for Jupiter-size) with short durations (~2-4 hr) and frequent transits (P ~ 1-10 d). [DIRECTLY OBSERVED] Their light curves are well-described by simple analytic models; limb darkening is measurable and constrains stellar atmosphere models. The large signal-to-noise enables precise measurement of transit timing, duration, and depth variations that probe atmospheric dynamics, oblateness, and rings. [MULTI-OBSERVATION SUPPORTED]

### 29.2 Super-Earths and sub-Neptunes

Super-Earths and sub-Neptunes have transit depths ~100-1000 ppm, requiring high photometric precision for detection. [MULTI-OBSERVATION SUPPORTED] Kepler achieved ~10-50 ppm precision for bright stars over 30-min integrations; TESS achieves ~100-1000 ppm for bright stars over 2-min integrations. The detection of Earth-size planets requires either very bright stars or space-based photometry with long baselines. [MULTI-OBSERVATION SUPPORTED]

### 29.3 Habitable-zone planets

Habitable-zone planets have longer periods (P ~ 100-400 d) and fewer transits, making detection harder. [MULTI-OBSERVATION SUPPORTED] Kepler's 4-year baseline detected ~50-100 habitable-zone candidates; TESS's 27-day sectors detect mostly shorter-period planets. PLATO's long stare fields (2-3 years) will improve detection of habitable-zone planets around bright stars. [PLANNED]

## 30. Summary of Expansion Additions (2026-11-24 depth-expansion pass)

This expansion added: (i) transit survey completeness and false-positive rates; (ii) statistical validation methods; (iii) transit photometry characteristics for hot Jupiters, super-Earths, and habitable-zone planets. No existing content was rewritten.

## 31. Limb Darkening and Transit Shape Detail

### 31.1 The limb-darkening law

Stellar intensity decreases toward the limb; the limb-darkening law parameterizes this as I(mu)/I(1) = 1 - u1(1-mu) - u2(1-mu)^2 for the quadratic law, where mu = cos(theta) is the angle between the line of sight and the surface normal. [THEORETICALLY DERIVED] For transit fitting, limb darkening affects the transit shape: stronger limb darkening produces a more V-shaped transit for grazing geometries and affects the inferred planet radius by ~1-3%. [MULTI-OBSERVATION SUPPORTED] The coefficients u1, u2 are typically fixed from stellar atmosphere models (e.g., Claret & Bloemen 2011) or fitted when the signal-to-noise is sufficient. [MULTI-OBSERVATION SUPPORTED]

### 31.2 Gravity darkening and oblateness

For rapidly rotating stars, gravity darkening makes the equator brighter than the poles; for oblate stars, the transit chord crosses different surface brightness. [PRELIMINARY] These effects are measurable for the fastest rotators (e.g., Altair, Regulus) and can bias planet radius estimates if unmodeled. For most exoplanet hosts, gravity darkening is negligible compared to limb darkening. [MULTI-OBSERVATION SUPPORTED]

### 31.3 Starspot crossings

When a transiting planet crosses a starspot, the transit depth temporarily increases because the planet blocks a darker region. [DIRECTLY OBSERVED] Starspot crossings have been detected for several systems (e.g., HAT-P-11 b, WASP-52 b) and provide constraints on stellar rotation, spot properties, and the planet's orbital inclination. The timing and amplitude of spot crossings can also reveal the planet's spin-orbit alignment independently of the Rossiter-McLaughlin effect. [MULTI-OBSERVATION SUPPORTED]
## 18. Bibliography

### Reviews
- Winn, J. N. 2010, "Exoplanet Transits and Occultations," in Exoplanets (ed. Seager), arXiv:1001.2010
- Seager, S., & Mallén-Ornelas, G. 2003, ApJ, 585, 1038 — transit geometry derivations
- Heller, R. 2019, "Exoplanet Detection Methods," arXiv:1903.12524

### Original papers
- Charbonneau, D., et al. 2000, ApJ, 529, L45 — first exoplanet transit
- Henry, G. N., et al. 2000, ApJ, 529, L41 — independent confirmation
- Kovács, G., et al. 2002, A&A, 391, 369 — BLS algorithm
- Borucki, W. J., et al. 2010, Science, 327, 977 — Kepler-10b
- Howell, S. B., et al. 2014, PASP, 126, 398 — K2
- Ricker, G. R., et al. 2015, JATIS, 1, 014003 — TESS
- Fulton, B. J., et al. 2017, AJ, 154, 109 — radius valley
- Petigura, E. A., Howard, A. W., & Marcy, G. W. 2013, PNAS, 110, 19273 — eta-Earth
- Hsu, D. C., et al. 2019, AJ, 158, 109 — Kepler occurrence rates
- Gillon, M., et al. 2017, Nature, 542, 456 — TRAPPIST-1
- Ahrer, E.-M., et al. 2023, Nature, 614, 653 — WASP-39 b SO₂ detection

### Data releases
- Kepler DR25; TESS TOI lists; ExoFOP-TESS; NASA Exoplanet Archive

## 19. Glossary

- **Transit depth:** fractional flux decrease, δ = (R_p/R_*)².
- **Impact parameter:** b = a cos i / R_*, the projected separation at mid-transit in stellar radii.
- **Ingress/egress:** portions of transit where planet partially overlaps stellar disk.
- **Limb darkening:** decrease of stellar surface brightness toward the limb.
- **Secondary eclipse:** planet passing behind star; depth ∝ planet/star flux ratio.
- **BLS:** Box Least Squares, the standard transit-detection periodogram.
- **Vetting:** process of ruling out false positives (eclipsing binaries, blends).
- **Validation:** statistical confirmation without RV mass.

## 20. Equation and Symbol Index

- P_tr = R_*/a — transit probability
- δ = (R_p/R_*)² — transit depth
- T_14, T_23 — total and full transit durations
- b = a cos i / R_* — impact parameter
- u — limb-darkening coefficient
- τ — ingress/egress duration
- F_p/F_* — planet/star flux ratio (secondary eclipse)

## 21. Suggested Further Study

- Seager & Mallén-Ornelas (2003) for full transit light-curve derivations.
- Winn (2010) for a comprehensive review.
- Exoplanet Archive tutorials on occurrence-rate calculation and vetting.

