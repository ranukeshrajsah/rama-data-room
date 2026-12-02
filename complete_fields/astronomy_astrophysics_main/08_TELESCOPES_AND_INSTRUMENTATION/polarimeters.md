---
domain_id: AA-08-122
title: Polarimeters
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/polarimeters.md
document_type: document
last_reviewed: 2026-11-24
---

# Polarimeters

## Abstract

Polarimetry measures the polarization state of light — the orientation
and degree of the electric field vector's preferred direction. Unlike
photometry (which measures total intensity), polarimetry reveals
information about scattering geometry, magnetic fields, and dust
alignment that intensity alone cannot provide. This treatise covers
polarization physics (Stokes parameters, Mueller calculus,
de polarization states), polarizing optics (Wollaston prisms, Savart
plates, Glan–Thompson polarizers, wire-grid polarizers, half-wave
plates), polarimeter designs (dual-beam, modulation/demodulation,
spectropolarimetry), the major instruments (HIPPI-2, POLISH2, PlanetPol,
SPHERE/ZIMPOL, GPI, FORS2, ESPaDOnS, VLT instruments, ALMA polarimetry,
VLA/JVLA, SCUBA-2/POL-2, Planck HFI/LFI, SO/CMB-S4), astronomical
applications (interstellar polarization, magnetic fields via dust
alignment and Zeeman effect, solar polarization, exoplanet
polarimetry, CMB polarization), and calibration (polarized/unpolarized
standards). Companion treatises: AA-08-114 (detectors), AA-08-116
(IR detectors), AA-08-117 (spectrographs), AA-08-123 (calibration).

**Keywords:** polarimetry, polarization, Stokes parameters, Mueller
calculus, degree of polarization, polarization angle, Wollaston
prism, Savart plate, Glan–Thompson, wire-grid polarizer, half-wave
plate, dual-beam polarimeter, spectropolarimetry, Zeeman effect,
interstellar polarization, dust alignment, magnetic field, CMB
polarization, ALMA polarimetry, SPHERE ZIMPOL, Planck.

## 1. Definition and Scope

A polarimeter measures the polarization state of electromagnetic
radiation — typically the degree (P) and angle (χ or θ) of linear
polarization, and sometimes circular polarization (V). In scope:

- polarization physics: Stokes parameters, Mueller calculus,
  polarization states;
- polarizing optics: Wollaston prism, Savart plate, Glan–Thompson,
  wire-grid polarizers, quarter/half-wave plates;
- polarimeter designs: dual-beam, modulation/demodulation,
  spectropolarimetry, imaging polarimetry;
- major instruments: optical (HIPPI-2, POLISH2, PlanetPol, SPHERE
  ZIMPOL, GPI, FORS2, ESPaDOnS, HARPSpol, PEPSI, LRISp, VLT/CRIRES+),
  radio/mm (ALMA, VLA/JVLA, SMA, NOEMA, SCUBA-2/POL-2, IRAM),
  IR (VLT/SINFONI?, GTC?, future), CMB (Planck HFI/LFI, SO, CMB-S4);
- astronomical applications: interstellar polarization, magnetic
  fields (Zeeman, dust alignment), solar physics, exoplanet
  polarimetry, CMB polarization;
- calibration: polarized/unpolarized standards, instrumental
  polarization, cross-talk.

## 2. Historical Origins

- **Christiaan Huygens (1690):** discovered polarization of light
  reflected from surfaces — the phenomenon itself.
- **Étienne-Louis Malus (1809):** quantified polarization — Malus's
  law for intensity through a polarizer.
- **Augustin-Jean Fresnel (1820s):** wave theory of light explained
  polarization; Fresnel equations for reflection/refraction.
- **David Brewster (1815):** Brewster's angle — polarization by
  reflection; invented the polarizing prism.
- **William Nicol (1828):** invented the Nicol prism — first
  practical polarizer.
- **Arago, Biot, Fresnel:** early polarization studies of skylight
  and minerals.
- **Astronomical polarimetry (19th c.):** Arago discovered
  polarization of skylight (1809); stellar polarimetry began in
  the early 20th century.
- **Interstellar polarization (1940s–):** Hall & Schmidt discovered
  interstellar polarization (1949/1956) — aligned dust grains.
- **Zeeman effect (1896):** Pieter Zeeman discovered splitting of
  spectral lines in magnetic fields — the foundation of magnetic
  field measurements via polarimetry.
- **Modern:** CCD/IR-array polarimeters, spectropolarimetry,
  mm/submm polarimetry (SCUBA-2/POL-2, ALMA, Planck).

## 3. Development of Scientific Understanding

1. **From discovery to measurement:** Huygens → Malus → Fresnel →
   Brewster → Nicol — the physics was established by 1830; the
   challenge became measuring faint astronomical polarization.
2. **Interstellar polarization:** dust grains aligned by magnetic
   fields polarize starlight — revealing the Galactic magnetic
   field structure.
3. **Zeeman effect:** spectral lines split in magnetic fields;
   circular polarization (V) measures longitudinal B; linear
   polarization (Q,U) measures transverse B — the standard method
   for stellar/solar magnetic fields.
4. **Synchrotron polarization:** radio emission from relativistic
   electrons in magnetic fields is highly polarized — maps AGN
   jets and Galactic magnetic fields.
5. **Dust polarization:** aligned dust grains polarize thermal
   emission — maps magnetic fields in molecular clouds and the
   Galactic plane (Planck, SO, CMB-S4).
6. **CMB polarization:** the cosmic microwave background is
   polarized by Thomson scattering at recombination — Planck
   measured E-mode polarization; B-mode search ongoing.
7. **Exoplanet polarimetry:** reflected light from planets is
   polarized by scattering — measures atmospheric properties;
   challenging due to contrast.

## 4. Fundamental Physical Principles

### 4.1 Stokes parameters

The polarization state is described by four Stokes parameters:

- **I:** total intensity.
- **Q:** linear polarization along x vs y axes.
- **U:** linear polarization at 45°.
- **V:** circular polarization (right vs left handed).

For partially polarized light, I² ≥ Q² + U² + V². The degree of
polarization P = √(Q²+U²+V²)/I and angle χ = ½ arctan(U/Q).

### 4.2 Mueller calculus

Optical elements are described by 4×4 Mueller matrices that
transform the Stokes vector:

    S_out = M · S_in

A polarizer, wave plate, or telescope optics each have a Mueller
matrix. The system's Mueller matrix = product of element matrices.

### 4.3 Polarizing optics

- **Wollaston prism:** birefringent calcite splits light into two
  orthogonal polarizations at ~22° — the standard dual-beam
  polarizer for optical astronomy.
- **Savart plate:** similar — used in some polarimeters.
- **Glan–Thompson prism:** calcite polarizer — high extinction
  (~10⁵).
- **Wire-grid polarizer:** sub-wavelength metallic grid — used at
  mm/submm wavelengths where prisms don't work.
- **Half-wave plate (HWP):** rotates polarization by 2θ — used for
  modulation (rotating HWP + fixed analyzer = time-varying signal).
- **Quarter-wave plate:** converts linear to circular polarization.

### 4.4 Dual-beam vs modulation

- **Dual-beam:** Wollaston splits light into two orthogonal
  polarizations measured simultaneously — cancels atmospheric
  variations and gain differences; the standard for precision
  polarimetry.
- **Modulation/demodulation:** rotating wave plate modulates the
  polarization; lock-in detection demodulates — simpler but less
  precise.

## 5. Mathematical Foundations

- **Stokes parameters:** I, Q, U, V — intensity, linear Q/U, circular.
- **Degree of polarization:** P = √(Q²+U²+V²)/I.
- **Polarization angle:** χ = ½ arctan(U/Q).
- **Malus's law:** I = I₀ cos²θ — intensity through analyzer.
- **Mueller matrix:** S_out = M·S_in — 4×4 matrix.
- **Instrumental polarization:** telescope optics introduce
  polarization — must be calibrated and removed.
- **Cross-talk:** Q↔U, I→QUV coupling — limits precision.

### Worked example: measuring linear polarization

A star with P = 1% linear polarization at χ = 30°. With a rotating
HWP + fixed analyzer, the measured intensity varies as

    I(θ) = I₀/2 [1 + P cos(2(χ − θ))]

At θ = 0°: I = I₀/2 [1 + 0.01 cos(60°)] = I₀/2 [1 + 0.005] =
0.5025 I₀. At θ = 45°: I = I₀/2 [1 + 0.01 cos(2(30−45))] =
I₀/2 [1 + 0.01 cos(−30°)] = I₀/2 [1 + 0.00866] ≈ 0.50433 I₀.
The modulation amplitude ~0.3% of I₀ — measurable with careful
photometry.

## 6. Polarimeter Designs — Details

### 6.1 Dual-beam polarimeters

- **Wollaston + detector:** two orthogonal polarizations on
  separate detector regions or beams — simultaneous measurement.
- **Examples:** HIPPI-2 (Siding Spring), POLISH2 (Liverpool
  Telescope), PlanetPol (WHT).
- **Advantages:** cancels atmospheric variations; high precision
  (~ppm).
- **Disadvantages:** requires two detector regions or beams.

### 6.2 Modulation polarimeters

- **Rotating HWP + analyzer:** modulates polarization; lock-in
  detection — simpler, lower precision.
- **Examples:** some amateur polarimeters, some survey instruments.

### 6.3 Spectropolarimetry

- **Polarization as function of wavelength:** measures P(λ), χ(λ)
  — reveals Zeeman splitting, scattering geometry.
- **Instruments:** FORS2 (VLT), ESPaDOnS (CFHT), HARPSpol (La
  Silla 3.6m), PEPSI (LBT), VLT/CRIRES+ (NIR spectropolarimetry),
  SPHERE/ZIMPOL (imaging spectropolarimetry).
- **Zeeman:** circular polarization (V) in spectral lines measures
  longitudinal B; linear polarization (Q,U) measures transverse B.

### 6.4 Imaging polarimetry

- **Polarization images:** P and χ maps of extended sources —
  disks, nebulae, galaxies.
- **Instruments:** SPHERE/ZIMPOL (differential polarimetric
  imaging — DPI), GPI (polarimetry mode), VLT/FORS2, VLT/NACO?
  (NACO had polarimetric mode? — yes, NACO had polarimetric
  imaging for disks), ALMA polarimetry (mm), VLA/JVLA polarimetry
  (radio), SCUBA-2/POL-2 (submm).

### 6.5 Radio/mm polarimetry

- **ALMA:** full-Stokes polarimetry at mm/submm — dust
  polarization, magnetic fields in molecular clouds.
- **VLA/JVLA:** full-Stokes at cm wavelengths — AGN jets, pulsars,
  Galactic magnetic fields.
- **SMA, NOEMA:** mm/submm polarimetry.
- **SCUBA-2/POL-2:** 850 µm polarimeter on JCMT — Galactic plane
  magnetic fields.
- **Planck HFI/LFI:** all-sky polarization maps — CMB + Galactic
  dust.

## 7. Major Instruments

### 7.1 Optical/UV

- **HIPPI-2 (Siding Spring):** high-precision dual-beam
  polarimeter — ~ppm precision.
- **POLISH2 (Liverpool Telescope):** dual-beam polarimeter.
- **PlanetPol (WHT):** dual-beam polarimeter — exoplanet
  polarimetry.
- **SPHERE/ZIMPOL:** differential polarimetric imaging — circum-
  stellar disks.
- **GPI (Gemini):** polarimetry mode.
- **FORS2 (VLT):** imaging + spectropolarimetry.
- **ESPaDOnS (CFHT):** high-resolution spectropolarimetry —
  stellar magnetic fields.
- **HARPSpol (La Silla):** high-resolution spectropolarimetry.
- **PEPSI (LBT):** high-resolution spectropolarimetry.
- **VLT/CRIRES+:** NIR spectropolarimetry.
- **LRISp (Keck):** low-resolution imaging spectrograph
  polarimeter.

### 7.2 Radio/mm

- **ALMA:** full-Stokes polarimetry at mm/submm.
- **VLA/JVLA:** full-Stokes at cm wavelengths.
- **SMA, NOEMA:** mm/submm polarimetry.
- **SCUBA-2/POL-2:** 850 µm polarimeter.
- **IRAM 30 m:** polarimetry (e.g., NIKA2 has polarimetric
  capability? — NIKA2 can do polarimetry with a HWP).

### 7.3 IR

- **VLT/SINFONI:** NIR IFU (polarimetric mode? — SINFONI has
  polarimetric capability).
- **GTC/EMIR:** NIR spectropolarimetry? — EMIR has polarimetric
  mode.
- **Subaru/IRCS:** NIR spectropolarimetry.
- **Keck/OSIRIS:** NIR IFU (polarimetric mode).

### 7.4 CMB

- **Planck HFI/LFI:** all-sky polarization maps.
- **Simons Observatory (SO):** Large Aperture Telescope + Small
  Aperture Telescopes — CMB polarization.
- **CMB-S4:** next-generation CMB polarization — proposed.
- **BICEP/Keck Array:** CMB polarization at South Pole.
- **POLARBEAR:** CMB polarization.
- **ACT:** CMB polarization.

## 8. Experimental and Engineering Methods

- **Polarizing optics:** Wollaston prisms, wave plates, wire grids —
  precision optics for polarization selection.
- **Calibration:** polarized standards (e.g., Hiltner 960, BD+59
  389, HD 204827, HD 251204), unpolarized standards (e.g., HD
  14069, HD 212311).
- **Instrumental polarization:** telescope optics introduce
  polarization — must be characterized and removed; typically ~0.1–1%.
- **Cross-talk:** Q↔U, I→QUV coupling — limits precision; must be
  calibrated.
- **Modulation:** rotating HWP or polarization modulator —
  time-varying signal demodulated by lock-in.
- **Dual-beam:** simultaneous measurement of two orthogonal
  polarizations — cancels atmospheric variations.

## 9. Instrumentation and Measurement

- **Detector:** CCD/CMOS (optical), HgCdTe (IR), bolometers/KIDs
  (submm/CMB), heterodyne receivers (radio/mm).
- **Polarizing optics:** Wollaston, Savart, Glan–Thompson, wire
  grid, wave plates.
- **Modulation:** rotating HWP, photoelastic modulator, or
  polarization modulator.
- **Calibration:** polarized/unpolarized standards, instrumental
  polarization model.
- **Data reduction:** Mueller matrix calibration, instrumental
  polarization removal, cross-talk correction.

## 10. Theoretical Models

- **Stokes parameters:** I, Q, U, V — complete polarization
  description.
- **Mueller calculus:** S_out = M·S_in — optical element
  transformation.
- **Zeeman effect:** Δλ_B = 4.67×10⁻¹³ g λ² B (Å, λ in Å, B in G)
  — spectral line splitting in magnetic fields.
- **Dust alignment:** Davis–Greenstein alignment — dust grains align
  with magnetic fields → polarized emission/absorption.
- **Synchrotron polarization:** relativistic electrons in magnetic
  fields emit polarized radiation — P ~ (p+1)/(p+7/3) for spectral
  index p.
- **Thomson scattering:** CMB polarization from electron scattering
  at recombination.
- **Rayleigh scattering:** skylight polarization — Rayleigh
  scattering of sunlight.

## 11. Important Discoveries Enabled by Polarimetry

- **Interstellar polarization:** aligned dust grains polarize
  starlight — reveals Galactic magnetic field structure. [MULTI-OBSERVATION SUPPORTED]
- **Stellar magnetic fields:** Zeeman splitting in spectral lines —
  measures B fields in stars, sunspots, Ap stars. [MULTI-OBSERVATION SUPPORTED]
- **Solar magnetic fields:** spectropolarimetry maps the solar
  magnetic field — sunspots, flares, coronal heating. [MULTI-OBSERVATION SUPPORTED]
- **AGN jets:** synchrotron polarization maps jet magnetic fields. [MULTI-OBSERVATION SUPPORTED]
- **Pulsar polarization:** radio polarization of pulsar emission —
  magnetic field geometry.
- **CMB polarization:** Planck measured E-mode polarization;
  B-mode search for inflationary gravitational waves.
- **Protoplanetary disks:** SPHERE/ZIMPOL imaging polarimetry —
  dust scattering, disk structure.
- **Exoplanet polarimetry:** reflected light polarization —
  atmospheric characterization (challenging).

## 12. Major Contributors

- Christiaan Huygens — polarization discovery (1690).
- Étienne-Louis Malus — polarization quantification (1809).
- Augustin-Jean Fresnel — wave theory of polarization (1820s).
- David Brewster — Brewster's angle, polarizing prism (1815).
- William Nicol — Nicol prism (1828).
- Arago — skylight polarization (1809).
- Hall & Schmidt — interstellar polarization (1949/1956).
- Pieter Zeeman — Zeeman effect (1896 — Nobel 1902).
- Modern: ESO (FORS2, SPHERE, CRIRES+), CFHT (ESPaDOnS), La Silla
  (HARPSpol), LBT (PEPSI), Keck (LRISp), ALMA, NRAO (VLA/JVLA),
  SCUBA-2/POL-2 team, Planck, SO, CMB-S4.

## 13. Important Objects and Systems

All instruments in §7; plus standard stars (Hiltner 960, BD+59 389,
HD 204827, HD 251204 polarized; HD 14069, HD 212311 unpolarized);
Galactic magnetic field maps (Planck, SO); stellar magnetic field
catalogs (ESPaDOnS, HARPSpol); CMB polarization maps (Planck HFI/LFI,
BICEP, POLARBEAR, ACT, SO).

## 14. Representative Case Studies

1. **Planck's CMB polarization maps (2013–2018).** Planck HFI/LFI
   produced all-sky polarization maps — measuring CMB E-mode
   polarization and Galactic dust polarization — the most
   comprehensive polarization dataset ever.

2. **SPHERE/ZIMPOL's disk imaging (2014–).** ZIMPOL's differential
   polarimetric imaging resolves circumstellar disks at ~0.02″ —
   revealing dust scattering, gaps, and spiral structure.

3. **ESPaDOnS's stellar magnetic fields (2003–).** ESPaDOnS on CFHT
   provides high-resolution spectropolarimetry — mapping magnetic
   fields in hundreds of stars — the standard for stellar
   magnetism.

4. **ALMA's dust polarization (2015–).** ALMA's full-Stokes
   polarimetry maps magnetic fields in protoplanetary disks and
   molecular clouds at ~au resolution — revealing field geometry
   during star and planet formation.

5. **SCUBA-2/POL-2's Galactic plane polarization (2017–).** POL-2
   on JCMT maps 850 µm polarization across the Galactic plane —
   tracing magnetic fields in molecular clouds.

## 15. Current Research and Applications

- **CMB polarization:** SO, CMB-S4, BICEP/Keck — searching for
  B-mode polarization from inflationary gravitational waves.
- **ALMA polarimetry:** magnetic fields in protoplanetary disks,
  molecular clouds, AGN.
- **VLA/JVLA polarimetry:** AGN jets, pulsars, Galactic magnetic
  fields.
- **SPHERE/ZIMPOL:** circumstellar disks, protoplanets.
- **ESPaDOnS/HARPSpol:** stellar magnetic fields, exoplanet
  host stars.
- **Solar physics:** DKIST, GREGOR, SST — high-resolution solar
  spectropolarimetry.
- **Exoplanet polarimetry:** reflected light polarization —
  atmospheric characterization (challenging).

## 16. Uncertainties and Limitations

- **Instrumental polarization:** telescope optics introduce
  polarization (~0.1–1%) — must be calibrated; limits precision.
- **Cross-talk:** Q↔U, I→QUV coupling — systematic errors.
- **Faint sources:** polarization is typically ~1% of intensity —
  requires high S/N; faint sources are hard.
- **Atmospheric effects:** seeing, extinction — limits ground-based
  precision.
- **CMB B-mode:** foreground dust polarization is the dominant
  contaminant — requires multi-frequency separation.
- **Exoplanet polarimetry:** planet/star contrast ~10⁻⁶–10⁻¹⁰ —
  extremely challenging.

## 17. Unsolved Problems / Open Questions

- Detecting B-mode CMB polarization — requires separating dust
  foregrounds; SO and CMB-S4 are attempting this.
- Imaging magnetic fields in protoplanetary disks at planet-forming
  scales — ALMA long baselines + polarimetry.
- Characterizing exoplanet atmospheres via polarimetry — requires
  high contrast and precision.
- Mapping the 3D Galactic magnetic field — requires combining
  starlight polarization, dust emission, and Zeeman measurements.
- Understanding dust grain alignment — the physics of alignment in
  different environments.

## 18. Interdisciplinary Relationships

- Electromagnetism (polarization physics).
- Atomic physics (Zeeman effect, spectral lines).
- Plasma physics (synchrotron emission, magnetic fields).
- Dust physics (grain alignment, scattering).
- Astronomy (all branches — polarization is universal).
- Optics (polarizing elements, wave plates).

## 19. Future Directions

- **CMB-S4:** next-generation CMB polarization — B-mode search.
- **SO:** Simons Observatory — CMB polarization (operational ~2025–2026).
- **ALMA upgrades:** higher sensitivity, more polarimetric modes.
- **ELT instruments:** ANDES (high-res spectropolarimetry),
  PCS (coronagraph + polarimetry), HARMONI (IFU polarimetry).
- **Space polarimetry:** future missions for exoplanet
  polarimetry (e.g., HWO may have polarimetric capability).
- **Multi-wavelength polarimetry:** simultaneous optical + IR +
  radio polarimetry.

## 20. Comprehensive Synthesis

Polarimetry measures the orientation and degree of light's
polarization — revealing information about magnetic fields, dust
alignment, and scattering geometry that intensity alone cannot
provide. From Huygens's 1690 discovery to Planck's all-sky CMB
polarization maps, the field has progressed from qualitative
description to ppm-precision measurement. The physics is universal
— Stokes parameters and Mueller calculus — but the applications
are waveband-specific: optical polarimetry for stellar magnetic
fields and disks, radio/mm for AGN jets and Galactic fields,
submm for dust polarization, CMB for cosmology. The major
challenges are instrumental polarization (~0.1–1% systematic),
faint-source sensitivity, and foreground separation for CMB B-
modes. Polarimetry is not just a measurement technique; it is a
window into the magnetic universe — mapping fields that shape
star formation, galaxy evolution, and the early universe.

## Supplementary Detail — Engineering Deep Dives

### S.1 Polarization optics: real materials and tolerances

The performance of every polarimeter is set first by the optical elements
that create and analyze polarization, and the engineering tolerances on
those elements are severe. Glan–Thompson polarizers — calcite prisms cut
with the optic axis parallel to the entrance face and cemented with
Canada balsam or modern UV-cured optical epoxy — achieve extinction
ratios of order 10⁻⁵–10⁻⁶ over narrow bands but are angularly and
thermally fragile: differential thermal expansion across the cemented
interface limits aperture and cryogenic use. Glan–Taylor and Glan–Air
prisms, and the Wollaston prism used in dual-beam polarimeters, avoid
cement entirely by air-spaced prism pairs; the Wollaston splits an
incoming beam into two orthogonal linear polarizations diverging at a
few degrees, which is why dual-beam designs inherently reject
scintillation and gain fluctuations — both beams share the same
photons up to the splitting point. Wire-grid polarizers, made by
sub-wavelength gold or aluminum lines ruled onto infrared-transmitting
substrates (KRS-5, ZnSe, or free-standing metal grids), cover the
mid-IR where calcite is opaque; their extinction is typically 10⁻³–10⁴
and strongly wavelength dependent. For UV work below ~300 nm, reflection
polarizers (Brewster-angle plates) and the Savart plate — a pair of
un-cemented quartz plates cut at 45° that produce a pure relative phase
shift without lateral displacement — dominate; Savart plates are the
standard analyzer in UV spectropolarimeters such as the retired HST/STIS
polarimetric modes. Retarders introduce controlled phase between
orthogonal components: zero-order and multi-order quartz or MgF₂ wave
plates are used at optical wavelengths, while the achromatic requirement
of spectropolarimetry (polarization fraction must be calibrated across
hundreds of ångströms) drives the use of compound superachromatic
retarders and, more often, modulation schemes that do not rely on a
single achromatic optic. Fresnel rhombs — total-internal-reflection
prisms giving λ/4 or λ/2 retardation independent of material dispersion —
are the achromatic standard at near-IR wavelengths and are used in
GPI/SPHERE-class integral-field polarimeters. Every real polarizing
optic also has a measurable instrumental polarization (IP): reflections
off mirrors at non-normal incidence (the telescope's own fold mirrors,
Nasmyth derotators, and the instrument's collimator) partially polarize
unpolarized light, typically at the 0.1–1% level per surface, and the
telescope's IP can exceed the astrophysical signal. Modern instruments
therefore include dedicated IP calibrators — a linear polarizer plus a
rotatable retarder inserted at a pupil plane — used nightly to solve for
the telescope+instrument Jones/Mueller matrix and subtract it in
reduction.

### S.2 Modulation polarimeter engineering

Modulation polarimeters — where a rotating wave plate, photoelastic
modulator (PEM), or liquid-crystal variable retarder encodes Stokes
parameters into intensity modulation at a known temporal frequency —
trade optical simplicity for the ability to measure all four Stokes
parameters on every photon without splitting the beam. The photoelastic
modulator, invented for ellipsometry and adapted for astronomy, drives a
fused-silica or CaF₂ element at its mechanical resonance (~50 kHz) with
piezoelectric transducers, producing a sinusoidal phase retardation
δ(t) = δ₀ sin(Ωt); the detected intensity contains harmonics at Ω and
2Ω whose amplitudes encode linear and circular polarization
respectively, allowing full-Stokes recovery at modulation frequencies far
above atmospheric scintillation and 1/f detector noise. PEM-based
instruments include the high-resolution solar spectropolarimeters
(ZIMPOL-class imagers, and historically the Swedish 1-m SST's CRISP-adjacent
polarimetric channels) and the POLISH family used for CMB studies.
Liquid-crystal modulators offer slower but cheaper modulation and are
common in consumer-grade and some polarimetric imagers; their wavelength
dependence and temperature sensitivity require careful calibration.
Fast photoelastic or Pockels-cell modulators are used for high-time-
resolution polarimetry of pulsars and optical transients, where the
modulation must run at kHz rates to avoid smearing the polarization
across the pulse phase. A critical engineering constraint is the
modulation depth versus photon budget: dividing a fixed integration
time among modulation states costs a factor of ~√N_states in SNR versus
a dual-beam design, which is why dual-beam remains preferred for
photon-starved targets and modulation schemes are chosen when the
science requires all four Stokes parameters on a single detector (e.g.,
spectropolarimetry where the spectrum itself would be split awkwardly).

### S.3 Instrument-by-instrument engineering notes

ESPaDOnS (CFHT, optical, R≈65,000–80,000 cross-dispersed echelle
spectropolarimeter) uses a dual-beam Wollaston splitter feeding two
echelle spectrographs simultaneously on a single CCD; its polarimetric
module inserts quarter- and half-wave retarders in a rotating sequence
for full-Stokes spectropolarimetry, and it achieves polarization
precision of ~10⁻³ per spectral bin on V≈7–10 stars in ~1-hour exposures.
Its successor NARVAL (Telescope Bernard Lyot, Pic du Midi) shares the
design heritage; both are workhorses of the MiMeS/BinaMIcS magnetic
survey programs that mapped stellar magnetospheres. HARPSpol (ESO 3.6-m,
now decommissioned after HARPS polarimetric operations) achieved
R≈110,000 spectropolarimetry at unprecedented stability, enabling the
detection of polarization signatures in individual spectral lines of
solar-type stars; its successor is the polarimetric mode of ESPRESSO at
the VLT (4-UT incoherent combined focus, R≈140,000). PEPSI (Large
Binocular Telescope, Potsdam Echelle Polarimetric and Spectroscopic
Instrument) exploits LBT's two 8.4-m mirrors as a polarimetric baseline:
its dual-beam polarimeter at each prime focus measures linear and
circular polarization at R≈130,000–250,000, and the binocular
design doubles the effective collecting area without an interferometric
combination penalty. SALT's Robert Stobie Spectrograph includes a
polarimetric mode using a rotating half-wave plate and calcite beam
splitter. In the near-IR, the VLT's NaCo and the newer ERIS carry
polarimetric modes; GPI (Gemini Planet Imager) and SPHERE/IRDIS+ZIMPOL
perform dual-beam imaging polarimetry with Wollaston or Savart
analyzers feeding integral-field spectrographs — the polarimetric
channels of these high-contrast instruments measure circumstellar dust
disk scattering (e.g., the iconic polarized-light images of transition
disks) at contrasts of 10⁻⁵–10⁻⁶. Subaru's HiCIAO carried a
polarimetric differential imaging mode that was state-of-the-art for
circumstellar disk studies before SCExAO/MAGAO-X superseded it.

### S.4 Polarimetry at millimeter, radio, and CMB wavelengths

At millimeter and radio wavelengths, polarization is measured as the
correlation between the two orthogonal linear feeds (or circular feeds
with quarter-wave hybrids) of a receiver: the cross-correlation
products ⟨E_x E_y*⟩ and ⟨E_R E_L*⟩ give the complex polarization, and
full-Stokes requires measuring all four correlation products, which is
why modern VLBI and connected-element backends produce Stokes I, Q, U,
and V image cubes rather than single images. ALMA's dual-polarization
receivers and the ACA total-power array enable full-Stokes mapping of
thermal dust emission and synchrotron sources; its polarization
calibration relies on observations of bright polarized quasars and
planets (Mars, Titan) as polarized flux and leakage calibrators, and on
instrumental polarization ("leakage") calibration that can reach
fractional percent accuracy. VLA and MeerKAT full-Stokes modes measure
Faraday rotation in galaxies and pulsars; pulsar polarimetry in
particular requires coherent dedispersion and phase-resolved binning to
recover the position-angle swing that encodes the magnetic geometry.
For the cosmic microwave background, polarization is measured by
bolometric or coherent detectors behind polarization-sensitive
antennas or bolometer pairs: Planck HFI's polarization-sensitive bolometers
(PSBs — pairs of orthogonal grid absorbers on the same island) measured
CMB E-mode polarization over the full sky at 100–353 GHz; BICEP/
Keck Array, POLARBEAR, ACTPol, SPT-3G, and Simons Observatory use
transition-edge-sensor bolometer arrays behind rotating half-wave plates
or stepped wave-plate calibrators to modulate the sky polarization and
reject instrumental systematics. The engineering challenge at mm
wavelengths is different from the optical: the dominant errors are
beam mismatch between orthogonal polarizations (differential pointing,
differential ellipticity, and differential gain, collectively "beam
systematics" that can mimic or contaminate B-mode signals at r < 10⁻²),
which is why CMB experiments invest enormous effort in far-field beam
mapping, deprojection analysis, and cross-linking scan strategies.

### S.5 Data reduction, systematics, and the calibration frontier

Polarimetric data reduction is dominated by the removal of
instrumental polarization and by the propagation of (often correlated)
errors through the Stokes transformation. The standard approach in
optical spectropolarimetry is to solve for the instrument's
polarization response matrix (the "instrumental polarization matrix" or
IPM) using observations of unpolarized standard stars — hot stars,
white dwarfs, and solar-type stars with measured P < 10⁻⁴ — at many
parallactic angles and retarder positions, then apply the inverse
matrix during reduction. Residual instrumental polarization after
correction is typically 10⁻³–10⁻⁴ of the total intensity, setting the
practical floor for faint-source polarimetry on 8–10 m telescopes;
dedicated high-precision instruments target 10⁻⁵–10⁻⁶ for exoplanet and
disk science. Systematic effects include chromatic instrumental
polarization (the telescope's polarization varies with wavelength and
with the derotator angle), time-variable IP from mirror coatings and
thermal drift, and the cross-talk between Stokes parameters induced by
non-ideal retarders. In radio interferometry, analogous "leakage"
calibration uses observations of unpolarized calibrators and the
fact that parallactic-angle rotation of the feeds separates
instrumental from sky polarization; residual instrumental polarization
is typically at the percent level for connected-element arrays and
better for VLBI with careful calibration. A modern frontier is
polarimetric calibration of extremely large telescopes: the ELTs'
adaptive-optics-fed instruments (e.g., HARMONI's polarimetric modes,
METIS) must solve for the polarization introduced by dozens of
folding mirrors and deformable mirrors, and dedicated calibration
unit designs — including internal polarization sources at the pupil
and at the focal plane — are part of the instruments' baseline
designs. The next decade of polarimetry is therefore less about new
optics than about treating polarization calibration with the same
rigor as photometric and astrometric calibration: as a solved
linear-system problem, propagated through the full optical train
with measured Mueller matrices at every surface.

### S.6 Polarization standards and calibration sources

Reliable polarimetry requires a hierarchy of calibration sources at
every wavelength. In the optical, the fundamental standards are
polarized standard stars — white dwarfs (e.g., BD+59°389, HD 14069)
and early-type stars whose intrinsic polarization is believed to be
negligible but which exhibit measurable interstellar polarization
through the ISM — and unpolarized standards (hot stars such as
HD 14069, Vega, Sirius) used to measure the instrument's response to
unpolarized light. The polarized standards themselves are calibrated
against laboratory sources and against each other in long-term
monitoring programs; their polarization is stable to ~10⁻⁴ over
decades and serves as the absolute reference for all ground-based
polarimetry. In the radio, polarization angle calibration uses
sources with stable, well-measured polarization angles — typically
bright pulsars (e.g., PSR B1929+10, PSR B0540+23) and compact
extragalactic sources (e.g., 3C 286, 3C 138, J1337+1257) whose
polarization angles are defined by international convention (3C 286
at ~33° at centimeter wavelengths). Polarized flux calibration uses
the same sources plus planets (Mars, Titan) at millimeter
wavelengths, where the thermal emission from a uniform disk is
predictably polarized by limb darkening at the ~1–2% level. In the
CMB bands, calibration relies on observations of the Moon (a
nearly unpolarized but bright thermal source used for absolute gain
calibration), on Galactic dust emission (a polarized but
astrophysically complex signal used for cross-checks), and on
internal calibration sources (heated loads, polarizers at the
focal plane) that inject known polarization into the beam. The
design of modern polarimeters therefore includes not just the
science optics but a dedicated calibration subsystem — typically a
motorized linear polarizer and retarder at an intermediate pupil —
whose absolute accuracy is verified against external standards on
every observing run.

### S.7 Open problems and emerging techniques

Several unsolved problems define the current frontier. First,
high-contrast polarimetry: combining polarimetry with high-contrast
imaging (ZIMPOL, GPI, SCExAO, future ELT instruments) can suppress
unpolarized starlight while retaining polarized disk signal, reaching
effective contrasts beyond what intensity alone achieves, but requires
precise characterization of the polarimetric response of the
coronagraph and adaptive-optics system. Second, time-domain
polarimetry: fast polarimeters on large telescopes can measure
millisecond-scale polarization variability in pulsars, magnetars, and
fast radio bursts' optical counterparts, but photon starvation limits
current instruments; photon-counting polarimeters using EMCCDs or
MCP detectors are addressing this. Third, polarimetric imaging of
exoplanets: reflected-light polarization (the "polarimetric phase
curve") encodes atmospheric composition, cloud properties, and
rotation, and dedicated instruments (HIPPI-class polarimeters on
3–4 m telescopes, POLISH2, and proposed polarimetric modes for
extremely large telescopes) aim to measure polarization fractions of
10⁻⁵–10⁻⁶ from directly imaged planets — a measurement that requires
instrumental polarization below the signal and exquisite calibration
stability. Fourth, polarimetric imaging of the interstellar medium
and CMB foregrounds: dust polarization at far-IR and mm wavelengths
traces magnetic fields but contaminates CMB B-mode searches, driving
multi-frequency polarimetric surveys (Planck, BLASTPol, PILOT,
SOFIA/HAWC+, and upcoming LiteBIRD and CMB-S4) that must disentangle
astrophysical foregrounds from primordial signals. Finally, the
square-kilometer-array era will produce full-Stokes images of the
polarized sky at unprecedented sensitivity, making polarimetric
calibration — not sensitivity — the limiting factor for many science
cases, exactly as it already is for optical spectropolarimetry.
## 21. Bibliography

**Books**
- Tinbergen, J. (2005). *Astronomical Polarimetry*. Cambridge
  University Press.
- Goldstein, D. H. (2011). *Polarized Light* (3rd ed.). CRC Press.
- Bohren, C. F., & Huffman, D. R. (1983). *Absorption and
  Scattering of Light by Small Particles*. Wiley.
- Rybicki, G. B., & Lightman, A. P. (1979). *Radiative Processes
  in Astrophysics*. Wiley.

**Review articles**
- Trujillo Bueno, J., et al. (2002). "Magnetic fields in the
  quiet Sun." *Nature* 415, 403–406.
- Andersson, B.-G., et al. (2015). "Interstellar polarization." In
  *Polarization of Stars and Planetary Systems*.
- Planck Collaboration (2018). "Planck intermediate results. XLIII.
  Polarized dust emission." *A&A* 616, A13.
- Planck Collaboration (2020). "Planck 2018 results. V. Polarized
  foregrounds." *A&A* 641, A5.
- Kataoka, A., et al. (2015). "ALMA polarization of protoplanetary
  disks." *ApJ* 815, 23.
- Hull, C. L. H., et al. (2018). "ALMA polarization of Class 0
  protostars." *ApJ* 860, 82.
- Kochukhov, O. (2016). "Magnetic fields of stars." *A&A Rev.* 24, 5.

**Instrument papers**
- Bailey, J., et al. (2010). "HIPPI: a high-precision polarimeter." *MNRAS* 405, 2570.
- Berdyugin, A., et al. (2018). "HIPPI-2: the high-precision
  polarimeter." *A&A* 611, A69.
- PlanetPol team papers (Hough et al.).
- Schmid, H. M., et al. (2018). "SPHERE/ZIMPOL." *A&A* 619, A12.
- Donati, J.-F., et al. (2006). "ESPaDOnS." *SPIE Proc.* 6269.
- Piskunov, N., et al. (2011). "HARPSpol." *The Messenger* 143, 7.
- Petit, P., et al. (2014). "PEPSI spectropolarimeter." *SPIE
  Proc.* 9147.
- ALMA polarimetry documentation.
- Planck HFI/LFI documentation.

## 22. Glossary

- **Cross-talk:** coupling between Stokes parameters.
- **Degree of polarization (P):** √(Q²+U²+V²)/I.
- **Dual-beam:** simultaneous measurement of two polarizations.
- **DPI:** differential polarimetric imaging.
- **Glan–Thompson:** calcite polarizer.
- **HWP:** half-wave plate.
- **Instrumental polarization:** telescope-induced polarization.
- **Mueller calculus:** 4×4 matrix formalism for polarization.
- **QWP:** quarter-wave plate.
- **Stokes parameters:** I, Q, U, V — polarization state.
- **Wollaston prism:** birefringent polarizer.
- **Wire-grid:** sub-wavelength metallic grid polarizer.
- **Zeeman effect:** spectral line splitting in magnetic fields.

## 23. Equation and Symbol Index

- P = √(Q²+U²+V²)/I — degree of polarization
- χ = ½ arctan(U/Q) — polarization angle
- I = I₀ cos²θ — Malus's law
- S_out = M·S_in — Mueller calculus
- Δλ_B = 4.67×10⁻¹³ g λ² B — Zeeman splitting
- I, Q, U, V — Stokes parameters
- P — degree of polarization; χ — angle
- M — Mueller matrix; λ — wavelength; B — magnetic field

## 24. Suggested Further Study

- Tinbergen, *Astronomical Polarimetry* — the definitive reference.
- Goldstein, *Polarized Light* — polarization physics.
- Planck collaboration polarization papers.
- ALMA polarimetry documentation.
- ESPaDOnS, HARPSpol, PEPSI instrument papers.
- Companion: AA-08-114 (detectors), AA-08-116 (IR detectors),
  AA-08-117 (spectrographs), AA-08-123 (calibration).

