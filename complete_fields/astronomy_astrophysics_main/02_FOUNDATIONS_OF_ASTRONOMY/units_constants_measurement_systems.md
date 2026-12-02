---
domain_id: AA-02-009
title: Units, Constants, and Measurement Systems in Astronomy
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-foundations
evidence_labels: [EXPERIMENTALLY ESTABLISHED, DIRECTLY OBSERVED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/02_FOUNDATIONS_OF_ASTRONOMY/units_constants_measurement_systems.md
document_type: document
last_reviewed: 2026-11-24
---

# Units, Constants, and Measurement Systems in Astronomy

## Abstract

Astronomy measures quantities spanning more than 60 orders of
magnitude — from subatomic particles to gigaparsec distances,
from single photons to 10⁵⁷ erg supernovae. This requires a
measurement system adapted to extreme scales: the astronomical
unit for solar-system distances, the parsec for stellar and
galactic distances, the magnitude system for logarithmic
brightness, and a set of fundamental physical constants that
anchor all calculations. This treatise describes the units,
constants, and measurement conventions used throughout
astronomy, derives the key relations connecting them (magnitude
system, distance modulus, flux-luminosity), and discusses the
metrological foundations — the SI system, CODATA constants,
and the role of fundamental astronomy in defining units.

**Keywords:** astronomical units, parsec, astronomical unit,
magnitude system, Pogson's law, distance modulus, flux, luminosity,
fundamental constants, SI units, photometric systems, AB magnitude.

## 1. Definition and Scope

This treatise covers the units and constants used to quantify
astronomical measurements, the systems built on them (magnitude
system, photometric systems), and the metrological framework
(SI, CODATA, IAU resolutions). It complements
`10_astronomical_distance_scales.md` (distance measurement) and
`12_observational_uncertainty_error_analysis.md` (uncertainties).

## 2. Historical Development

- **Ancient:** angular measures (degrees, arcminutes); time
  units tied to celestial cycles.
- **17th–18th century:** introduction of physical units with
  Newtonian mechanics; the astronomical unit defined by Earth's
  orbit.
- **19th century:** magnitude system formalized (Pogson 1856);
  photography and spectroscopy require flux units.
- **20th century:** parsec defined (early 20th c.); CGS and
  later SI adopted; IAU standardizes astronomical constants.
- **Modern:** CODATA constants; Gaia-era microarcsecond
  astrometry; relativistic units for precision work.

## 3. The Astronomical Unit (au)

### 3.1 Definition

The astronomical unit is the mean distance from Earth to the Sun.
Since 2012, the IAU has defined it as exactly:

\[
1\,{\rm au} = 149\,597\,870\,700\ {\rm m}
\]

This is now a defined constant (not measured), fixing the scale
of the solar system.

### 3.2 Uses

- Solar system distances (planetary orbits, asteroid belt,
  Kuiper belt, Oort cloud).
- Parallax measurements within the solar system.
- Light-time across the solar system (~8.3 minutes per au).

## 4. The Parsec

### 4.1 Definition

The parsec (parallax of one arcsecond) is the distance at which
1 au subtends an angle of 1 arcsecond:

\[
d({\rm pc}) = \frac{1}{\varpi({\rm arcsec})}
\]

where \(\varpi\) is the annual parallax in arcseconds.

**Derivation:** For small angles, \(\tan\varpi \approx \varpi\)
(in radians). The parallax angle is \(\varpi = 1\,{\rm au}/d\)
for small angles, so \(d = 1\,{\rm au}/\varpi({\rm rad})\).
Converting: 1 arcsec = 1/206265 rad, so
\(d = 206265\,{\rm au} \times (1/\varpi({\rm arcsec}))\) —
equivalently:

\(\varpi({\rm rad}) = \varpi({\rm arcsec})/206265\), and
\(d = 1\,{\rm au}/\varpi({\rm rad}) = 206265\,{\rm au}/\varpi({\rm arcsec})\).
One parsec = 206265 au = 3.0856775814913673×10¹⁶ m ≈ 3.086×10¹⁶ m
≈ 3.26 light-years.

**Worked example:** A star with parallax \(\varpi = 0.5\) mas
(0.0005 arcsec) has \(d = 1/0.0005 = 2000\) pc.

### 4.2 Uses

- Stellar distances (nearest stars ~1 pc; most naked-eye stars
  tens of pc).
- Galactic distances (Milky Way ~8 kpc to center; disk ~15 kpc
  radius).
- Extragalactic distances (nearest galaxy ~0.78 Mpc; Virgo
  Cluster ~16 Mpc; cosmological distances Gpc).

## 5. Other Distance Units

- **Light-year (ly):** distance light travels in one year,
  \(c \times 1\,{\rm yr} = 9.4607\times10^{15}\) m ≈ 0.3066 pc.
  Popular unit; parsec preferred scientifically.
- **Kiloparsec (kpc), megaparsec (Mpc), gigaparsec (Gpc):**
  standard for galactic/extragalactic distances.
- **Redshift (z):** for cosmological distances, redshift is
  the primary observable; distance inferred via cosmological
  model.

## 6. The Magnitude System

### 6.1 Historical origin

Hipparchus (~150 BCE) classified stars into six magnitude
classes (1 = brightest). The system was formalized by Norman
Pogson (1856) who defined the scale so that a difference of 5
magnitudes corresponds to a factor of 100 in flux.

### 6.2 Pogson's law

\[
m_1 - m_2 = -2.5\log_{10}\left(\frac{F_1}{F_2}\right)
\]

where \(m\) is magnitude and \(F\) is flux. Rearranged:

\[
m_1 - m_2 = 2.5\log_{10}\left(\frac{F_2}{F_1}\right)
\]

**Derivation:** Pogson chose the 5-magnitude = 100× ratio;
solving \(100 = 10^{0.4 \times 5}\) gives the 2.5 coefficient
(since \(\log_{10}100 = 2\), and \(2/5 = 0.4\), so magnitude
difference = \(2.5\log_{10}(F_2/F_1)\)).

**Worked example:** Star A has flux 100× star B. Then
\(m_B - m_A = 2.5\log_{10}(100) = 2.5 \times 2 = 5\) magnitudes.
Star A is 5 magnitudes brighter (smaller magnitude number =
brighter).

### 6.3 Properties

- **Logarithmic:** compresses huge dynamic range.
- **Negative for bright objects:** Sun \(m = -26.74\); Sirius
  \(m = -1.46\); faintest naked-eye ~6; HST deepest ~31.
- **Additive:** magnitudes add for combined flux; total magnitude
  of multiple sources requires flux addition first.

### 6.4 Apparent vs absolute magnitude

- **Apparent magnitude (m):** as observed from Earth.
- **Absolute magnitude (M):** at 10 pc; related by distance
  modulus:

\[
m - M = 5\log_{10}\left(\frac{d}{10\,{\rm pc}}\right)
\]

**Derivation:** flux \(F = L/(4\pi d^2)\). At \(d = 10\) pc,
\(F_{10} = L/(4\pi (10\,{\rm pc})^2)\). The magnitude difference:

\(m - M = -2.5\log_{10}(F/F_{10}) = -2.5\log_{10}[(10\,{\rm pc}/d)^2]
= 5\log_{10}(d/10\,{\rm pc})\). ✓

**Worked example:** A star with \(m = 10\) at \(d = 100\) pc:
\(M = m - 5\log_{10}(100/10) = 10 - 5\log_{10}(10) = 10 - 5 = 5\).

### 6.5 Bolometric vs visual magnitude

- **Visual (V) magnitude:** in V band (~550 nm).
- **Bolometric magnitude:** total over all wavelengths;
  requires bolometric correction.

## 7. Photometric Systems

### 7.1 UBVRI system

Johnson-Cousins system: U (ultraviolet ~365 nm), B (blue
~440 nm), V (visual ~550 nm), R (red ~640 nm), I (infrared
~790 nm). Defined by standard stars.

### 7.2 Color indices

\(B - V\), \(U - B\), etc. — magnitude differences indicating
temperature and reddening.

### 7.3 AB magnitude system

The AB system defines magnitude relative to a constant flux
density: \(m_{\rm AB} = -2.5\log_{10}(F_\nu) - 48.60\), where
\(F_\nu\) is in erg s⁻¹ cm⁻² Hz⁻¹. A source with
\(F_\nu = 3631\) Jy has \(m_{\rm AB} = 0\).

**Derivation:** 3631 Jy = 3631×10⁻²³ erg s⁻¹ cm⁻² Hz⁻¹;
\(m = -2.5\log_{10}(3631\times10^{-23}) - 48.60 =
-2.5\log_{10}(3.631\times10^{-20}) - 48.60 =
-2.5(-19.44) - 48.60 = 48.60 - 48.60 = 0\). ✓

The AB system is used for modern surveys (SDSS, LSST) because
it is defined in physical flux units rather than by standard
stars.

### 7.4 Vega system

Vega-based magnitudes reference the star Vega (approximately
\(m = 0\) in all bands by definition in older systems).

## 8. Flux and Luminosity Units

- **Flux density (F_ν):** W m⁻² Hz⁻¹ or Jy (1 Jy = 10⁻²⁶
  W m⁻² Hz⁻¹).
- **Flux (F):** W m⁻² (bolometric) or in specific bands.
- **Luminosity (L):** W or erg s⁻¹; total or spectral.
- **Jansky (Jy):** standard radio flux unit.
- **Solar luminosity (L_☉):** 3.828×10²⁶ W — a standard unit
  for stellar luminosities.
- **Solar mass (M_☉):** 1.989×10³⁰ kg — standard mass unit.
- **Solar radius (R_☉):** 6.957×10⁸ m — standard radius unit.

## 9. Fundamental Physical Constants

The CODATA (2018/2022) values used in astronomy:

| Constant | Symbol | Value |
|----------|--------|-------|
| Speed of light | c | 299,792,458 m/s (exact) |
| Gravitational constant | G | 6.67430×10⁻¹¹ m³ kg⁻¹ s⁻² |
| Planck constant | h | 6.62607015×10⁻³⁴ J s (exact) |
| Reduced Planck | ℏ | 1.054571817×10⁻³⁴ J s |
| Boltzmann constant | k_B | 1.380649×10⁻²³ J/K (exact) |
| Elementary charge | e | 1.602176634×10⁻¹⁹ C (exact) |
| Electron mass | m_e | 9.1093837×10⁻³¹ kg |
| Proton mass | m_p | 1.67262192×10⁻²⁷ kg |
| Avogadro constant | N_A | 6.02214076×10²³ mol⁻¹ (exact) |
| Stefan–Boltzmann | σ | 5.670374419×10⁻⁸ W m⁻² K⁻⁴ |
| Wien displacement | b | 2.897771955×10⁻³ m K |
| Hubble constant | H₀ | ~70 km/s/Mpc (model-dependent) |

Note: c, h, k_B, e, N_A are now exact (SI redefinition 2019);
G is measured with finite precision.

### 9.1 Solar constants

- L_☉ = 3.828×10²⁶ W
- M_☉ = 1.989×10³⁰ kg
- R_☉ = 6.957×10⁸ m
- T_eff,☉ = 5772 K
- 1 au = 1.496×10¹¹ m

## 10. Measurement Systems and Conventions

### 10.1 SI units

Astronomy uses SI units for physical quantities (meters, kg,
seconds, joules) but specialized units for convenience:

- **eV:** electron volt for particle energies (1 eV = 1.602×10⁻¹⁹ J).
- **Jy:** jansky for flux density.
- **pc, kpc, Mpc:** distance units.
- **M_☉, L_☉, R_☉:** solar units.
- **mag:** magnitude for brightness.
- **arcsec, mas, μas:** angular units.

### 10.2 Angular units

- **Degree (°):** 1/360 of circle.
- **Arcminute (′):** 1/60 degree.
- **Arcsecond (″):** 1/3600 degree = 4.848×10⁻⁶ rad.
- **Milliarcsecond (mas), microarcsecond (μas):** precision astrometry.
- **Radian:** SI unit; 1 rad = 206265 arcsec.

### 10.3 Spectral units

- **Wavelength:** m, nm, Å (1 Å = 10⁻¹⁰ m).
- **Frequency:** Hz, kHz, MHz, GHz.
- **Energy:** eV, keV, MeV, GeV.
- **Wavenumber:** cm⁻¹.

## 11. Fundamental Equations Connecting Units

### 11.1 Flux–luminosity–distance

\[
F = \frac{L}{4\pi d^2}
\]

Connects flux (observed), luminosity (intrinsic), distance.
For flux density: \(F_\nu = L_\nu/(4\pi d^2)\).

### 11.2 Distance modulus

\[
m - M = 5\log_{10}(d/10\,{\rm pc})
\]

Connects apparent magnitude, absolute magnitude, distance.

### 11.3 Parallax–distance

\[
d({\rm pc}) = 1/\varpi({\rm arcsec})
\]

Connects parallax angle and distance.

### 11.4 Magnitude–flux

\[
m_1 - m_2 = 2.5\log_{10}(F_2/F_1)
\]

Connects magnitude difference and flux ratio.

## 12. Measurement Precision and Uncertainty

- **Photon noise:** fundamental limit for faint sources;
  SNR = √N for N photons.
- **Systematic errors:** often dominate; calibration,
  atmospheric effects, instrument response.
- **Astrometric precision:** Gaia ~20 μas for bright stars;
  VLBI ~0.02 mas for quasars.
- **Photometric precision:** millimagnitude for bright stars;
  percent-level for faint.
- **Spectroscopic precision:** radial velocity ~1 m/s (HARPS)
  to km/s for faint.

See `12_observational_uncertainty_error_analysis.md` for
detailed uncertainty treatment.

## 13. Current Research

- **Gaia**: microarcsecond astrometry redefining distance
  scale.
- **Fundamental constants**: improving G measurement;
  tests of constant variation.
- **Photometric calibration**: standardizing surveys;
  AB system adoption.
- **Relativistic units**: TDB, TCB for precision work.
- **SI redefinition**: 2019 fixed constants; future optical
  clocks may redefine the second.

## 14. Uncertainties and Limitations

- **G uncertainty**: ~22 ppm — limits precision mass
  measurements.
- **H₀ uncertainty**: model-dependent; the Hubble tension
  (~5σ discrepancy) is unresolved.
- **Magnitude zero points**: survey calibration uncertainties.
- **Parallax zero-point offsets**: Gaia DR3 has known
  systematic offsets at ~10 μas level.
- **Bolometric corrections**: model-dependent for many stars.

## 15. Unsolved Problems

- The Hubble constant tension (early vs late universe
  measurements).
- Improving G to parts-per-billion precision.
- Whether fundamental constants vary (constraints improving).
- Precise bolometric corrections for diverse stellar types.

## 16. Interdisciplinary Relationships

- **Metrology**: SI system, CODATA, fundamental constants.
- **Physics**: all physical laws expressed in these units.
- **Engineering**: detector calibration, instrumentation.
- **Data science**: unit handling in large surveys.

## 17. Future Directions

- Improved fundamental constant measurements.
- Standardized photometric systems for LSST, Euclid, Roman.
- Precise distance ladder for H₀ resolution.
- Optical clock redefinition of the second.
- Automated unit handling in astronomical software.

## 18. Comprehensive Synthesis

Astronomy's measurement system is a layered structure: SI
units for physics, astronomical units (au, pc) for distances,
magnitudes for brightness, and solar units for stellar
properties. The magnitude system — logarithmic, additive,
calibrated by standard stars — is astronomy's unique
contribution to measurement. The fundamental constants
(anchor points for all calculations) are increasingly precise,
with some now exact by SI definition. Modern precision
astrophysics demands careful attention to units, calibrations,
and uncertainties — the foundation on which all quantitative
astronomical results rest.

## 19. Worked Examples in Unit Conversion

### 19.1 Combining magnitudes

Two stars have magnitudes \(m_1 = 5.0\) and \(m_2 = 6.0\).
What is the combined magnitude? Magnitudes do not add —
fluxes do.

Set \(F_1 = 10^{-0.4 m_1}\) and \(F_2 = 10^{-0.4 m_2}\)
(arbitrary normalization). Then
\[
F_{\rm tot} = 10^{-2.0} + 10^{-2.4} = 0.01000 + 0.00398
= 0.01398,
\]
\[
m_{\rm tot} = -2.5\log_{10}(0.01398) = -2.5(-1.854) = 4.636.
\]

The combined magnitude (4.64) is brighter than either
component — as expected. A common error is averaging
magnitudes arithmetically (5.5), which is wrong (WORKED
EXAMPLE).

### 19.2 Flux–luminosity–distance chain

A galaxy has luminosity \(L = 10^{10} L_\odot\) at distance
\(d = 100\) Mpc. Its flux is

\[
F = \frac{L}{4\pi d^2} = \frac{10^{10} \times 3.828\times10^{26}
\ {\rm W}}{4\pi (100 \times 3.086\times10^{22}\ {\rm m})^2}
\approx \frac{3.828\times10^{36}}{4\pi \times 9.52\times10^{45}}
\approx 3.2\times10^{-11}\ {\rm W\,m^{-2}}.
\]

Bolometric magnitude: \(m_{\rm bol} = M_{\rm bol,\odot} +
5\log_{10}(d/10\ {\rm pc})\) with \(M_{\rm bol,\odot} = 4.74\):
\[
m_{\rm bol} = 4.74 + 5\log_{10}(10^8/10) = 4.74 + 5 \times 7
= 39.74.
\]

The flux corresponds to \(m \approx -2.5\log_{10}(3.2\times10^{-11}
/ 2.52\times10^{-8}) \approx -2.5\log_{10}(1.27\times10^{-3})
\approx -2.5(-2.90) \approx 7.26\) — in a specific band the
apparent magnitude is far brighter than bolometric because
most flux is outside that band (WORKED EXAMPLE; illustrative
values).

### 19.3 Angular diameter and physical scale

At distance \(d\), a physical size \(s\) subtends angle
\(\theta = s/d\) radians (small-angle). For a galaxy of
size 30 kpc at 100 Mpc:
\[
\theta = 30\times10^3 / 100\times10^6 = 3\times10^{-4}\
{\rm rad} = 3\times10^{-4} \times 206265'' \approx 62''.
\]

Conversely, a 1″ feature at 100 Mpc is
\(1/206265 \times 100\) Mpc \(\approx 485\) pc — the
standard "1″ ≈ 500 pc at 100 Mpc" rule of thumb
(WORKED EXAMPLE).

### 19.4 Unit consistency check

Verify \(F = L/(4\pi d^2)\) dimensionally: \([L] = {\rm W}\),
\([d^2] = {\rm m}^2\), so \([F] = {\rm W\,m^{-2}}\). ✓
For flux density \(F_\nu\): \([L_\nu] = {\rm W\,Hz^{-1}}\),
dividing by m² gives \({\rm W\,m^{-2}\,Hz^{-1}}\). ✓ All
astronomical flux relations are dimensionally consistent
when SI units are used throughout.

## 20. Extinction, Reddening, and Magnitude Corrections

Interstellar dust dims and reddens starlight. The extinction
\(A_\lambda\) is wavelength-dependent; the reddening
\(E(B-V) = A_B - A_V\) measures the color excess.

### 20.1 Extinction law

A common parameterization (Cardelli, Clayton & Mathis 1989;
Fitzpatrick 1999):

\[
A_\lambda / A_V = a(x) + b(x)/R_V, \quad x = 1/\lambda\
{\rm [\mu m^{-1}]},
\]

with \(R_V = A_V/E(B-V) \approx 3.1\) for diffuse Galactic
dust. This is an empirical relation — different environments
have different \(R_V\) (dense molecular clouds up to ~5).

### 20.2 Worked example: dereddening a star

A star has observed \(V = 12.0\), \(B - V = 1.2\). Its
intrinsic color for its spectral type is \((B-V)_0 = 0.6\).
Then
\[
E(B-V) = (B-V) - (B-V)_0 = 1.2 - 0.6 = 0.6\ {\rm mag},
\]
\[
A_V = R_V \times E(B-V) = 3.1 \times 0.6 = 1.86\ {\rm mag}.
\]

Dereddened magnitude: \(V_0 = V - A_V = 12.0 - 1.86 = 10.14\).
The distance modulus then uses \(V_0\), not \(V\) — failing
to deredden overestimates distance by
\(10^{A_V/5} = 10^{0.372} \approx 2.36×\) (WORKED EXAMPLE).

### 20.3 K-correction

For high-redshift sources, the observed band samples a
different rest-frame wavelength than the same band at
\(z=0\). The K-correction:

\[
m_{\rm obs} = M + 5\log_{10}(d_L/10\ {\rm pc}) + K(z),
\]

where \(K(z)\) depends on the spectral energy distribution and
cosmology. For a flat-spectrum source \(K \approx 0\); for a
stellar SED it can be several tenths of a magnitude at
\(z \sim 1\) and >1 mag at \(z \sim 6\) (THEORETICALLY
DERIVED; model-dependent — a major uncertainty for
distant-galaxy photometry).

## 21. Solar and Stellar Units in Practice

### 21.1 Why solar units persist

Despite SI being the base system, solar units are
indispensable because:

- Stellar parameters span orders of magnitude; ratios to
  solar values are more intuitive.
- Solar values are precisely measured (especially L_☉ and
  R_☉ from Gaia and helioseismology).
- Many scaling relations are naturally expressed in solar
  units (mass–luminosity, mass–radius).

### 21.2 Conversion worked example

A star has \(M = 2.0 M_\odot\), \(L = 40 L_\odot\),
\(R = 4.5 R_\odot\). In SI:

- \(M = 2.0 \times 1.989\times10^{30} = 3.978\times10^{30}\
  {\rm kg}\)
- \(L = 40 \times 3.828\times10^{26} = 1.531\times10^{28}\
  {\rm W}\)
- \(R = 4.5 \times 6.957\times10^8 = 3.131\times10^9\ {\rm m}\)

Check consistency: \(L = 4\pi R^2 \sigma T_{\rm eff}^4\) gives
\(T_{\rm eff} = [L/(4\pi R^2 \sigma)]^{1/4}
= [1.531\times10^{28}/(4\pi \times (3.131\times10^9)^2
\times 5.670\times10^{-8})]^{1/4} \approx 7030\ {\rm K}\)
— consistent with an A-type star (WORKED EXAMPLE;
illustrative parameters).

### 21.3 Stellar parameter interdependencies

Stellar mass, radius, luminosity, and temperature are not
independent — they are linked by stellar structure. Reporting
them as independent measurements ignores correlations that
must be propagated into derived quantities (e.g., exoplanet
occurrence rates depend on stellar radii for transit depths;
errors in \(R_\star\) translate directly into planet radii:
\(R_p/R_\star = \sqrt{\delta}\) where \(\delta\) is transit
depth — a 5% error in stellar radius gives a 5% error in
planet radius).

## 22. Constants in Precision Astronomy

### 22.1 Which constants matter where

- **c (exact):** defines the meter; light-travel-time and
  redshift relations.
- **G (22 ppm uncertainty):** limits precision mass
  measurements; important for stellar structure and
  cosmology but not for most observational astronomy.
- **h, k_B, e, N_A (exact post-2019):** particle physics and
  detector calibration.
- **σ_SB, b_Wien (measured):** blackbody fitting, stellar
  temperatures.
- **H₀ (~1–2% uncertainty, model-dependent):** cosmological
  distances; the Hubble tension makes this the most
  consequential uncertain "constant" in modern astronomy.

### 22.2 The H₀ problem as a units problem

H₀ sets the absolute scale of cosmological distances. The
~5σ discrepancy between Planck CMB inference (~67.4
km/s/Mpc) and SH0ES Cepheid+SNe Ia measurement (~73.0
km/s/Mpc) is not a units error — it is either new physics or
unidentified systematics. Its resolution will redefine the
distance scale for all extragalactic astronomy (CONTESTED;
see Department 40 Cosmology for details).

### 22.3 Astronomical constants beyond CODATA

IAU resolutions define additional constants:

- **Nominal solar parameters:** \(L_\odot = 3.828\times10^{26}\
  {\rm W}\), \(M_\odot = 1.98847\times10^{30}\ {\rm kg}\) (or
  GM_\odot = 1.3271244×10²⁰ m³/s²), \(R_\odot^{\rm N} =
  6.957\times10^8\ {\rm m}\).
- **Gaussian gravitational constant:** historically defined
  the au via Earth's orbit; now the au is exact and G is
  measured.
- **J2000 reference values:** epoch constants for
  precession/nutation series.

These nominal values are conventions, not measurements —
using them consistently avoids mixing incompatible
realizations of "solar" units.

## 23. Worked Examples: Photometric Systems in Practice

### 23.1 Vega vs AB magnitudes

The two systems differ in their zero-point definition:

- **Vega system:** Vega has magnitude 0 in all bands by
  definition (approximately — actual Vega magnitudes are
  not exactly 0 in all systems).
- **AB system:** a source with constant flux density
  \(F_\nu = 3631\) Jy has \(m_{\rm AB} = 0\) in all bands.

For a typical galaxy SED, the difference between Vega and
AB magnitudes is band-dependent: roughly 0.0 in V, ~0.3 in
B, ~0.6 in U, and negative in some IR bands. When comparing
photometry from different surveys, the system must be
known — mixing AB and Vega magnitudes without conversion
introduces systematic errors of several tenths of a
magnitude (WORKED EXAMPLE; standard practice in survey
photometry).

### 23.2 Color indices and temperature

For a blackbody, the color index relates to temperature via
the Planck function. For main-sequence stars, the
empirical calibration (e.g., for \(B-V\)):

- \(B-V = 0.0\): A0V star, \(T_{\rm eff} \approx 9500\) K
- \(B-V = 0.6\): G0V star, \(T_{\rm eff} \approx 6000\) K
- \(B-V = 1.0\): K0V star, \(T_{\rm eff} \approx 5200\) K
- \(B-V = 1.5\): M0V star, \(T_{\rm eff} \approx 3800\) K

(approximate values from standard calibrations; exact values
depend on metallicity and surface gravity).

### 23.3 Surface brightness

Surface brightness is flux per unit angular area, typically
in mag/arcsec². It is distance-independent for resolved
objects (both flux and area scale as \(1/d^2\)). For an
exponential disk galaxy with central surface brightness
\(\mu_0 = 21\) mag/arcsec² in V, the surface brightness at
one scale length \(h\) is \(\mu = \mu_0 + 1.086\) mag/arcsec²
— the factor 1.086 = 2.5/ln(10) comes from the magnitude
definition (WORKED EXAMPLE; standard result for exponential
profiles).

### 23.4 Extinction corrections in practice

For precise photometry, extinction must be corrected for
each observation. The standard approach:

1. Measure the airmass \(X = \sec z\) (for plane-parallel
   atmosphere; more accurate: \(X = 1/(\cos z + 0.025\exp(-11\cos z))\)).
2. Apply extinction: \(m_0 = m - k X\), where \(k\) is the
   extinction coefficient in mag/airmass for that band.
3. For absolute calibration, observe standard stars at
   similar airmass or use nightly extinction monitoring.

Typical extinction coefficients: \(k_V \approx 0.15\)
mag/airmass, \(k_B \approx 0.25\), \(k_U \approx 0.4\) —
highly site- and night-dependent (WORKED EXAMPLE;
standard practice).

## 24. The Magnitude System: Extensions and Subtleties

### 24.1 Integrated vs point-source magnitudes

For extended sources (galaxies, nebulae), the "magnitude"
depends on the aperture used. Isophotal magnitudes measure
flux above a surface-brightness threshold; Petrosian
magnitudes use a radius defined by the surface-brightness
profile; Kron magnitudes use a scaled aperture. Different
choices give different total magnitudes for the same object
— a systematic that must be matched when comparing surveys
(THEORETICALLY DERIVED; standard in survey photometry).

### 24.2 Bolometric corrections

To compare across wavelengths or with theory, observed
magnitudes are converted to bolometric magnitudes via
bolometric corrections \(BC = m_{\rm bol} - m_{\rm band}\).
For the Sun, \(BC_V \approx -0.07\); for hot stars \(BC_V\)
can be several magnitudes (negative — most flux is outside
the V band); for cool stars \(BC_V\) is positive (most flux
is in the infrared). Bolometric corrections are
model-dependent — a significant uncertainty for stellar
energy budgets (MULTI-OBSERVATION SUPPORTED; see e.g.,
Flower 1996 calibration).

### 24.3 The distance modulus in practice

The distance modulus \(m - M = 5\log_{10}(d/10\ {\rm pc})\)
requires both apparent and absolute magnitudes in the same
photometric system and band. For extragalactic work, the
"distance modulus" is often quoted in a specific band
(e.g., \(m_V - M_V\)) with extinction and K-correction
applied. For cosmological distances, the luminosity
distance replaces the Euclidean \(d\) — the formula becomes
\(m - M = 5\log_{10}(d_L/10\ {\rm pc})\) where \(d_L\) is the
luminosity distance (WORKED EXAMPLE; see distance-scales
treatise for details).

### 24.4 Photometric redshifts

For galaxies too faint for spectroscopy, photometric
redshifts estimate \(z\) from broad-band colors. The method
compares observed colors to template SEDs at different
redshifts. Typical precision: \(\sigma_z/(1+z) \sim 0.03\)
for good photometry — much worse than spectroscopic
redshifts (\(\sigma_z \sim 0.001\)) but applicable to
millions of galaxies (EXPERIMENTALLY ESTABLISHED; standard
in weak-lensing and large-scale-structure surveys).

## 25. Dimensional Analysis in Astronomy: Worked Examples

### 25.1 Checking equations dimensionally

Every equation in astronomy can be checked by dimensional
analysis — a powerful tool for catching errors and building
intuition.

**Example: free-fall time.** The dynamical time for a
self-gravitating system:

\[
t_{\rm ff} = \sqrt{\frac{3\pi}{32 G \rho}}
\]

Dimensions: \(G\) has units m³ kg⁻¹ s⁻², \(\rho\) has kg m⁻³.
\(G\rho\) has units s⁻² → \(1/\sqrt{G\rho}\) has units s. ✓

**Worked example:** For the Sun's mean density
\(\rho = 1410\) kg/m³:
\(t_{\rm ff} = \sqrt{3\pi/(32 \times 6.674\times10^{-11}
\times 1410)} = \sqrt{9.42/(3.01\times10^{-6})} =
\sqrt{3.13\times10^6} \approx 1770\) s ≈ 30 min.
The Sun's actual age (4.6 Gyr) vastly exceeds its free-fall
time — it is supported by thermal pressure, not gravity
alone (WORKED EXAMPLE).

### 25.2 Scaling relations

Dimensional analysis reveals scaling laws without solving
equations:

- **Blackbody flux:** \(F = \sigma T^4\) — Stefan–Boltzmann.
  Doubling temperature → 16× flux.
- **Kepler's third law:** \(P^2 \propto a^3/M\) — from
  balancing gravity and centripetal acceleration.
- **Jeans length:** \(\lambda_J \propto \sqrt{T/\rho}\) —
  the scale above which gravity overcomes pressure.

These relations let astronomers estimate quantities to
order-of-magnitude accuracy instantly — an essential skill
in a field spanning 60 orders of magnitude.

### 25.3 Common unit pitfalls

- **Per unit frequency vs wavelength:** \(F_\nu\) and
  \(F_\lambda\) are related by \(F_\nu = F_\lambda \lambda^2/c\);
  confusing them introduces factor-of-\(\nu^2\) errors.
- **Per unit solid angle:** surface brightness in
  mag/arcsec² vs mag/deg² differ by a factor of
  \(3600^2 = 1.3\times10^7\) — a classic source of
  catalog errors.
- **Arcsec vs arcmin vs degree:** a factor of 60 or 3600 —
  easy to confuse in hand calculations.
- **Jy vs Jy/beam:** flux density per beam vs total flux —
  different for resolved sources.

### 25.4 The cgs vs SI tension

Astronomy historically uses cgs units (ergs, cm, Gauss)
while physics uses SI (joules, meters, tesla). Conversions
are straightforward but errors are common — always check
which system a formula expects. Modern practice increasingly
uses SI throughout, but older literature and some software
still use cgs (MULTI-OBSERVATION SUPPORTED; a persistent
source of confusion for students).

## 26. Astronomical Constants: A Deeper Look

### 26.1 The Gaussian gravitational constant

Historically, the astronomical unit was defined via the
Gaussian gravitational constant \(k\), chosen so that
Kepler's third law gives the au directly:

\[
k^2 = G(M_\odot + M_\oplus) \approx 0.01720209895^2\
{\rm au}^3/{\rm day}^2.
\]

Since 2012, the au is defined exactly (149,597,870,700 m)
and \(k\) is derived rather than defined. The constant
survives in ephemeris work because it makes Kepler's law
numerically convenient (THEORETICALLY DERIVED; historical
practice).

### 26.2 Solar mass parameters

For orbital mechanics, the relevant quantity is often
\(GM\) (the gravitational parameter), not \(M\) itself:

- \(GM_\odot = 1.3271244\times10^{20}\ {\rm m}^3/{\rm s}^2\)
  (IAU 2015 nominal value).
- \(GM_\oplus = 3.986004418\times10^{14}\ {\rm m}^3/{\rm s}^2\).

Using \(GM\) avoids the uncertainty in \(G\) — a standard
trick in celestial mechanics. For example, Earth's orbital
velocity is \(v = \sqrt{GM_\odot/a} = \sqrt{1.327\times10^{20}/
1.496\times10^{11}} \approx 29.8\) km/s (WORKED EXAMPLE;
exact value ~29.78 km/s).

### 26.3 Constants that are exact vs measured

Post-2019 SI definitions made several constants exact:

- **c** = 299,792,458 m/s (defines the meter).
- **h** = 6.62607015×10⁻³⁴ J·s (defines the joule via kg).
- **k_B** = 1.380649×10⁻²³ J/K (defines the kelvin).
- **e** = 1.602176634×10⁻¹⁹ C (defines the ampere).
- **N_A** = 6.02214076×10²³ mol⁻¹.

Constants still measured with finite uncertainty:

- **G**: ~22 ppm (limits precision mass measurements).
- **m_e, m_p**: ~0.1–1 ppb.
- **σ_SB**: ~0.02 ppm.
- **H₀**: ~1–2% (and model-dependent — the Hubble tension).

### 26.4 The Hubble constant as a "constant"

H₀ is called a "constant" but is actually the current value
of a time-dependent expansion rate \(H(t)\). In \(\Lambda\)CDM,
\(H(z) = H_0\sqrt{\Omega_m(1+z)^3 + \Omega_\Lambda}\). Its
value depends on cosmological model and data combination —
there is no single "true" H₀ until the Hubble tension is
resolved (CONTESTED; see distance-scales treatise).

### 26.5 Constants in the distant past/future

Some "constants" may not be constant:

- **Fine-structure constant \(\alpha\)**: quasar absorption
  spectra constrain \(|\Delta\alpha/\alpha| < 10^{-6}\) over
  ~10 Gyr — consistent with constancy but improving
  (OBSERVATIONALLY INFERRED; some claims of variation are
  CONTESTED).
- **Electron-proton mass ratio \(\mu\)**: similar constraints.
- **Newton's G**: possible time variation constrained to
  \(<10^{-12}\)/yr by lunar laser ranging and pulsar timing
  (MULTI-OBSERVATION SUPPORTED).

Whether fundamental constants are truly constant is a
foundational physics question that astronomy tests better
than any laboratory (EXPERIMENTALLY ESTABLISHED
methodology).

## 27. Bibliography

### Books

- Urban, S., & Seidelmann, P. K. (eds.). *Explanatory Supplement
  to the Astronomical Almanac*. 3rd ed., 2013 — constants and
  units.
- Cox, A. N. (ed.). *Allen's Astrophysical Quantities*. 4th ed.,
  Springer, 2000 — standard reference for constants.
- Karttunen, H., et al. *Fundamental Astronomy*. 6th ed.,
  Springer, 2017.
- Lang, K. R. *Astrophysical Data*. Springer — comprehensive
  data compilation.

### Review articles

- CODATA adjustments of fundamental constants (regular
  publications in *Reviews of Modern Physics* and *Metrologia*).
- IAU resolutions on astronomical constants (various years).

### Web resources

- NIST CODATA (physics.nist.gov/constants); IAU; USNO;
  NASA ADS.

## 28. Glossary

- **Astronomical unit (au):** mean Earth–Sun distance,
  149,597,870,700 m (exact).
- **Parsec (pc):** distance at which 1 au subtends 1 arcsec.
- **Light-year (ly):** distance light travels in one year.
- **Magnitude (m):** logarithmic brightness scale.
- **Pogson's law:** m₁ − m₂ = 2.5 log₁₀(F₂/F₁).
- **Distance modulus:** m − M = 5 log₁₀(d/10 pc).
- **Flux density:** F_ν in W m⁻² Hz⁻¹ or Jy.
- **Jansky (Jy):** 10⁻²⁶ W m⁻² Hz⁻¹.
- **AB magnitude:** magnitude in physical flux units.
- **Solar units:** M_☉, L_☉, R_☉ as standard units.
- **CODATA:** Committee on Data for Science and Technology
  constants.
- **Bolometric magnitude:** total brightness over all
  wavelengths.

## 29. Equation and Symbol Index

- Parsec definition: d(pc) = 1/ϖ(arcsec).
- Pogson's law: m₁ − m₂ = 2.5 log₁₀(F₂/F₁).
- Distance modulus: m − M = 5 log₁₀(d/10 pc).
- Flux–luminosity: F = L/(4πd²).
- AB magnitude: m_AB = −2.5 log₁₀(F_ν) − 48.60.
- Solar constants: L_☉, M_☉, R_☉ values.
- Fundamental constants table (§9).

## 30. Suggested Further Study

1. `10_astronomical_distance_scales.md` — distance measurement.
2. `12_observational_uncertainty_error_analysis.md` —
   uncertainties.
3. Allen's Astrophysical Quantities; Urban & Seidelmann.
4. Department 31 (Astronomical Constants) for the dedicated
   constants archive.

## Extended Application — The Parsec and the Magnitude System in Practice

Two unit conventions deserve worked illustration because they
pervade every quantitative result in astronomy.

**The parsec.** One parsec is the distance at which 1 au subtends
an angle of one arcsecond:

  d [pc] = 1 / π [arcsec]

where π is the annual parallax. The numerical relation follows
from the definition: 1 pc = 206,264.806 au = 3.0856776 × 10^16 m
= 3.26156 light-years. The utility of the parsec is that it
converts a directly measurable angle (parallax) into a distance
without further conversion. Gaia DR3 measures parallaxes for
nearly 1.5 billion stars; for a star with π = 10 mas, d = 100 pc,
with fractional distance uncertainty σ_d/d ≈ σ_π/π for small
parallax errors — but this linear approximation fails badly near
the detection limit, where σ_π/π approaches unity and the
posterior distance distribution becomes strongly asymmetric.
Rigorous work therefore uses the full likelihood (e.g., the
Bailer–Jones et al. geometric distances), not the naive
inversion.

**The magnitude system.** A difference of 5 magnitudes
corresponds to a flux ratio of exactly 100:

  m1 − m2 = −2.5 log10(F1/F2)

so one magnitude is a factor 10^0.4 ≈ 2.512 in flux. The Sun's
apparent visual magnitude is −26.74; the faintest stars
 detectable by Gaia are ~G = 21 mag, a flux ratio of
10^(0.4·(21+26.74)) ≈ 6 × 10^19. Absolute magnitude M is defined
at 10 pc: M = m − 5 log10(d/10 pc). The distance modulus
m − M = 5 log10(d) − 5 (d in pc) is the workhorse relation of
the extragalactic distance ladder, and its systematic errors —
reddening, metallicity dependence of standard candles, crowding
— dominate the uncertainty in Hubble-constant measurements.
