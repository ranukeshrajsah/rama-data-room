---
domain_id: AA-08-118
title: Interferometric Instruments
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/interferometric_instruments.md
document_type: document
last_reviewed: 2026-11-24
---

# Interferometric Instruments


## Abstract

Interferometry combines signals from two or more apertures separated
by a baseline B to achieve angular resolution λ/B — far exceeding what
a single aperture of diameter D can deliver (θ = λ/D). In astronomy,
interferometry spans radio (aperture synthesis, VLBI, EHT), optical/
infrared (connected-element interferometry — CHARA, VLTI, LBT, NPOI),
submm/mm (ALMA, SMA, NOEMA, EHT), and proposed space interferometers
(LISA for gravitational waves, optical interferometry concepts like
LIFE). This treatise covers the physics of interference (coherence,
fringes, visibility, closure phase), connected-element optical/IR
interferometry (beam transport, delay lines, fringe tracking,
combination), radio aperture synthesis (Earth-rotation filling,
calibration, imaging), VLBI (global baselines, space VLBI, EHT),
nulling interferometry for exoplanets, intensity interferometry, and
the major facilities and instruments — including the Event Horizon
Telescope's black-hole images. Companion treatises:
AA-08-111 (radio telescopes), AA-08-110 (reflecting telescopes),
AA-08-119 (adaptive optics), AA-08-126 (future technologies).

**Keywords:** interferometry, aperture synthesis, VLBI, visibility,
closure phase, fringe tracking, delay line, beam combiner, connected
element, optical interferometry, CHARA, VLTI, GRAVITY, EHT, ALMA,
nulling interferometry, intensity interferometry, LISA, space
interferometry, image reconstruction, CLEAN, self-calibration.

## 1. Definition and Scope

Astronomical interferometry measures the mutual coherence of light
(or radio waves) arriving at spatially separated apertures to recover
angular information at resolution λ/B. In scope:

- physics: coherence, fringes, complex visibility, closure phase,
  (u,v) coverage;
- radio interferometry: aperture synthesis, Earth-rotation filling,
  calibration, imaging;
- VLBI: global and space baselines;
- optical/IR interferometry: connected elements, delay lines,
  beam transport, fringe tracking, combination;
- nulling interferometry for exoplanet detection;
- intensity interferometry (Hanbury Brown–Twiss);
- image reconstruction and calibration;
- major facilities: VLA, VLBA, ALMA, SMA, NOEMA, EHT, CHARA, VLTI,
  LBT, NPOI, IOTA, PTI;
- proposed: ngVLA, SKA-VLBI, LISA, optical space interferometers.

## 2. Historical Origins

- **Young's double-slit experiment (1801):** first demonstration of
  optical interference — the foundation.
- **Michelson stellar interferometer (1890s):** Albert Michelson
  mounted a beam-splitting interferometer on the 100-inch Hooker
  telescope and measured the diameter of Betelgeuse (~0.05″) in
  1920/1921 — the first stellar interferometric measurement.
- **Hanbury Brown–Twiss intensity interferometer (1950s):** Robert
  Hanbury Brown and Richard Twiss measured Sirius's diameter using
  intensity correlations (not amplitude) — insensitive to atmospheric
  phase noise; Narrabri interferometer (Australia) measured ~30 stars.
- **Radio interferometry:** Ryle's aperture synthesis (Nobel 1974
  with Hewish) — arrays of radio telescopes synthesize a large
  aperture; the VLA (1980) and VLBA (1993) became standard.
- **VLBI:** first fringes on quasar 3C 279 (1967); global VLBI
  networks achieved mas resolution; RadioAstron (2011–2019) reached
  ~7 µas.
- **Optical interferometry revival (1970s–):** COAST, IOTA, NPOI,
  PTI, CHARA — connected-element interferometry with modern detectors.
- **VLTI (1998–):** four 8.2 m UTs + four 1.8 m ATs on Paranal —
  the world's most powerful optical/IR interferometer.
- **EHT (2017):** first black-hole image (M87*, 2019); Sgr A* (2022)
  — global mm-VLBI at 230 GHz.

## 3. Development of Scientific Understanding

1. **From amplitude to intensity:** Michelson measured fringe
   visibility (amplitude); Hanbury Brown–Twiss measured intensity
   correlations — insensitive to phase noise, enabling stellar
   diameters before adaptive optics.
2. **Aperture synthesis:** Ryle showed that Earth's rotation fills
   the (u,v) plane — a moving baseline synthesizes a large aperture.
3. **VLBI:** extending baselines to Earth diameter and beyond
   (space VLBI) achieved mas–µas resolution.
4. **Optical interferometry:** atmospheric turbulence destroys
   phase coherence on timescales of ms — requiring fast detectors,
   fringe tracking, or intensity interferometry.
5. **Adaptive optics + interferometry:** AO stabilizes the wavefront
   feeding each telescope; fringe trackers correct residual piston.
6. **Nulling interferometry:** Bracewell (1978) proposed destructive
   interference to suppress starlight for exoplanet detection —
   realized in instruments like the Palomar Nuller, Keck Nuller,
   and proposed for space missions.
7. **Imaging interferometry:** closure phase (immune to atmospheric
   phase errors) enables image reconstruction from sparse (u,v)
   coverage — the basis of EHT imaging.
8. **Space interferometry:** proposed LISA (GW), optical interfer-
   ometers (LIFE, Darwin concepts), and lunar far-side radio arrays.

## 4. Fundamental Physical Principles

### 4.1 Interference and coherence

Two apertures separated by baseline vector **B** receive signals with
a geometric delay τ_g = **B**·**s**/c (s = source direction unit
vector). When combined coherently, the signals interfere:

    I = I₁ + I₂ + 2√(I₁I₂) V cos(2πντ_g + φ)

where V is the fringe visibility (0–1) — the normalized modulus of the
complex visibility.

### 4.2 Complex visibility and (u,v) coverage

The complex visibility measured at baseline (u,v) is the Fourier
transform of the sky brightness distribution I(l,m):

    V(u,v) = ∬ I(l,m) e^{−2πi(ul+vm)} dl dm / ∬ I(l,m) dl dm

(u,v) are spatial frequencies in wavelengths: u = B_x/λ, v = B_y/λ.
Earth rotation moves the baseline → fills an elliptical track in
(u,v) → aperture synthesis.

### 4.3 Closure phase

For three telescopes A, B, C, the closure phase is

    Φ_closure = φ_AB + φ_BC + φ_CA

— the sum of baseline phases around a triangle. Atmospheric phase
errors cancel in the closure phase → enables image reconstruction
without absolute phase calibration. Essential for optical interfer-
ometry and EHT imaging.

### 4.4 Resolution

The interferometer's angular resolution is set by the longest
baseline:

    θ ≈ λ/B   (fringe spacing)

For VLA B ~ 36 km at 21 cm: θ ≈ 1.4″. For VLBI B ~ 10⁴ km at 1.3 mm
(EHT): θ ≈ 25 µas. For CHARA B ~ 330 m at 2.2 µm: θ ≈ 1.4 mas.

### 4.5 Visibility and source structure

For a uniform disk of angular diameter θ, the visibility is

    V = 2J₁(πBθ/λ)/(πBθ/λ)

— the first zero occurs at Bθ/λ ≈ 1.22, giving the resolution limit.
For a binary, V oscillates with baseline — measuring V vs B gives
the separation and flux ratio.

## 5. Mathematical Foundations

- **Geometric delay:** τ_g = **B**·**s**/c (s).
- **Fringe phase:** φ = 2πντ_g = 2πB·s/λ (rad).
- **Complex visibility:** V(u,v) = FT{I(l,m)} (normalized).
- **Closure phase:** Φ = φ_AB + φ_BC + φ_CA — atmospheric errors cancel.
- **Visibility of uniform disk:** V = 2J₁(x)/x, x = πBθ/λ.
- **Synthesized beam:** inverse FT of (u,v) coverage — the dirty
  beam; image = dirty map ⊛ true sky; CLEAN deconvolves.
- **Fringe spacing:** θ = λ/B (rad).

### Worked example: CHARA resolution

CHARA: 6×1 m telescopes, longest baseline ~330 m. At λ = 2.2 µm
(K band): θ = λ/B = 2.2e-6/330 ≈ 6.7e-9 rad ≈ 1.4 mas. This
resolves stellar surfaces, binary orbits, and circumstellar disks
at milliarcsecond scales — far beyond any single telescope.

## 6. Interferometer Types — Details

### 6.1 Radio interferometers

- **Connected-element:** dishes linked by cables/fiber — VLA (27×25 m,
  reconfigurable A/B/C/D), ATCA (6×22 m), ASKAP (36×12 m), MeerKAT
  (64×13.5 m), ALMA (66×12 m + ACA), SMA (8×6 m), NOEMA (12×15 m).
- **VLBI:** telescopes not physically connected — record signals
  with atomic clocks, correlate offline — VLBA (10×25 m, ~8000 km),
  EVN, LBA, GMRT-VLBI, EHT.
- **Space VLBI:** RadioAstron (10 m, ~350,000 km baseline), VSOP/
  HALCA (8 m).
- **Phased array:** LOFAR (~20,000 dipoles), MWA (256 tiles), SKA-Low
  (131,072 dipoles), SKA-Mid (197×15 m).

### 6.2 Optical/IR interferometers

- **CHARA Array:** 6×1 m telescopes, Mt Wilson, baselines up to 330 m
  — the highest-resolution optical interferometer.
- **VLTI:** 4×8.2 m UTs + 4×1.8 m ATs, Paranal, baselines up to 130 m
  (UTs) / 200 m (ATs) — instruments: AMBER, PIONIER, GRAVITY,
  MATISSE, VEGA.
- **LBTI:** two 8.4 m mirrors on LBT — nulling interferometry for
  exozodiacal dust and exoplanets.
- **NPOI:** 6×40 cm telescopes, Green Bank — optical interferometry.
- **PTI:** 3×40 cm, Palatron — retired.
- **IOTA:** 3×45 cm, Mt Hopkins — retired.
- **MROI:** 6×8.4 m proposed (Magdalena Ridge Observatory Interferometer)
  — PRELIMINARY.
- **GI2T:** 2×1.5 m, Plateau de Calern — retired.

### 6.3 Submm/mm interferometers

- **ALMA:** 66×12 m + 7×7 m ACA, Chajnantor — the most powerful
  submm interferometer; baselines up to 16 km.
- **SMA:** 8×6 m, Mauna Kea — submm interferometer.
- **NOEMA:** 12×15 m, Plateau de Bure — mm interferometer.
- **EHT:** global mm-VLBI at 230 GHz (1.3 mm) — baselines ~10,000 km.
- **ngEHT:** next-generation EHT — more dishes, higher frequencies.

### 6.4 Proposed space interferometers

- **LISA:** 3 spacecraft, ~2.5 million km triangle, heliocentric —
  gravitational-wave interferometer (mHz band); launch ~2035.
- **LIFE:** Large Interferometer For Exoplanets — ESA M-class
  concept for mid-IR nulling interferometry; SPECULATIVE.
- **Darwin:** ESA exoplanet nulling interferometer — cancelled;
  concept revived in LIFE.
- **TPF-I/TPF-C:** NASA Terrestrial Planet Finder concepts — cancelled.
- **SIM Lite:** NASA Space Interferometry Mission — cancelled.
- **PRIMA:** ESA far-IR interferometer concept — SPECULATIVE.
- **Lunar far-side radio interferometer:** FARSIDE/DAPPER concepts —
  SPECULATIVE.

## 7. Experimental and Engineering Methods

### 7.1 Radio interferometry

- **Correlation:** FX or XF correlators multiply signals from all
  antenna pairs with geometric delays; output = complex visibilities.
- **Calibration:** bandpass, flux (3C286, 3C48, planets), phase
  (nearby calibrators), polarization.
- **Imaging:** grid visibilities → FFT → dirty image → CLEAN/MEM/
  multi-scale deconvolution → restored image.
- **Self-calibration:** iterate between model and data to solve for
  antenna-based gains.

### 7.2 Optical/IR interferometry

- **Beam transport:** light from each telescope is transported to a
  central combiner via vacuum pipes or fibers — must preserve
  coherence (path length stability to ~λ).
- **Delay lines:** motorized mirrors adjust path length to compensate
  for geometric delay as Earth rotates — must track to ~λ accuracy.
- **Fringe tracking:** fast measurement and correction of residual
  piston (atmospheric + instrumental) — required for coherent
  combination.
- **Beam combination:** pairwise (AMBER, PIONIER) or multi-beam
  (GRAVITY, MIRI/MATISSE) — measures visibilities and closure phases.
- **AO integration:** each telescope uses AO to stabilize the
  wavefront; the interferometer combines AO-corrected beams.
- **Nulling:** destructive interference suppresses starlight by
  ~10³–10⁵ — enables exoplanet/disk detection.

### 7.3 VLBI

- **Recording:** signals recorded with hydrogen maser clocks;
  Mark5/DBBC recorders.
- **Correlation:** FX correlators at correlator centers (EVN,
  NRAO, MPIfR).
- **Calibration:** geodetic delays, tropospheric/ionospheric models,
  fringe fitting.
- **Space VLBI:** space telescope records independently; correlated
  with ground telescopes.

## 8. Instrumentation and Measurement

- **Detectors:** radio — cryogenic receivers, digital backends;
  optical — fast CCDs/CMOS, photon-counting detectors (for faint
  sources).
- **Beam combiners:** integrated optics (GRAVITY uses integrated
  optics for 4-telescope combination), bulk optics, fiber combiners.
- **Delay lines:** precision mirror stages with nm accuracy.
- **Fringe trackers:** real-time wavefront/piston sensors.
- **Correlators:** FX/GPU correlators for radio; optical correlators
  are simpler (real-time combination).
- **Data:** UVFITS/MS (radio), FITS/OIFITS (optical), HDF5.

## 9. Theoretical Models

- **Van Cittert–Zernike theorem:** measured visibilities are the
  Fourier transform of sky brightness.
- **Aperture synthesis:** Earth rotation fills (u,v); image =
  inverse FT of calibrated visibilities.
- **Closure phase:** eliminates atmospheric phase errors → image
  reconstruction.
- **Fringe tracking:** real-time piston correction; residual phase
  noise sets coherence time.
- **Nulling:** destructive interference of starlight; leakage and
  null depth set exoplanet detectability.
- **Image reconstruction:** CLEAN, MEM, self-calibration, sparse
  modeling, regularized maximum likelihood.

## 10. Important Discoveries Enabled by Interferometry

- **Stellar diameters:** Michelson (Betelgeuse 1920), Hanbury
  Brown–Twiss (Sirius, ~30 stars). [DIRECTLY OBSERVED]
- **Radio sources:** quasars, AGN jets, supernova remnants, HI
  mapping. [MULTI-OBSERVATION SUPPORTED]
- **Pulsars:** Hewish's interferometer array (Nobel 1974). [DIRECTLY OBSERVED]
- **CMB anisotropies:** interferometers (CBI, VSA, SPT, ACT) measured
  CMB power spectrum. [MULTI-OBSERVATION SUPPORTED]
- **Black holes:** EHT images of M87* (2019) and Sgr A* (2022) —
  first direct images of event horizons.
- **Exoplanets:** direct imaging (Beta Pictoris b, HR 8799 planets),
  astrometric orbits (GRAVITY).
- **Stellar surfaces:** CHARA images of starspots, limb darkening,
  binaries.
- **AGN structure:** VLBI images of jets at microarcsecond scales.

## 11. Major Contributors

- Albert Michelson — first stellar interferometer.
- Robert Hanbury Brown & Richard Twiss — intensity interferometry.
- Martin Ryle — aperture synthesis (Nobel 1974).
- Roger Bracewell — nulling interferometry concept (1978).
- Modern: NRAO (VLA, VLBA), ALMA partnership, ESO VLTI team,
  CHARA consortium, LBTI team, EHT collaboration, ngVLA project.

## 12. Important Objects and Systems

All facilities in §6; plus the EHT array (ALMA, APEX, JCMT, LMT,
IRAM 30 m, SMA, SMT, SPT, Kitt Peak, IRAM NOEMA, Greenland Telescope,
APEX, LMT, plus VLBA stations); GRAVITY (VLTI); MATISSE (VLTI MIR);
PIONIER (VLTI H-band); AMBER (VLTI); CHARA instruments (MIRC-X,
CLIMB, VEGA, SPICA); LBTI (nulling + imaging); NPOI; MROI (proposed);
LISA (proposed GW); LIFE (proposed optical interferometer).

## 13. Representative Case Studies

1. **EHT's first black-hole image (2017–2019).** The Event Horizon
   Telescope combined 8 radio observatories across the globe at
   230 GHz (1.3 mm) with ~10,000 km baselines — achieving ~25 µas
   resolution. The first image of M87*'s event horizon (2019) and
   Sgr A* (2022) — a landmark in interferometric imaging.

2. **GRAVITY's exoplanet astrometry (2016–).** GRAVITY on VLTI
   combines the four UTs in the K band — achieving ~2 mas resolution.
   It measured the orbit of Beta Pictoris b and detected the
   gravitational redshift of S2 around Sgr A* (2020) — testing
   general relativity.

3. **CHARA's stellar imaging (2002–).** CHARA's six 1-m telescopes
   with baselines to 330 m resolve stellar surfaces — imaging
   starspots on Betelgeuse, measuring binary orbits, and studying
   circumstellar environments.

4. **VLA's aperture synthesis (1980–).** The VLA's 27 dishes in
   reconfigurable arrays synthesize apertures up to 36 km — the
   workhorse of radio astronomy for 40+ years, producing thousands
   of images of galaxies, AGN, and star-forming regions.

5. **LBTI's nulling interferometry (2010–).** LBTI combines the two
   8.4 m LBT mirrors with a nulling beam combiner — suppressing
   starlight by ~10⁴ to detect exozodiacal dust and young giant
   planets.

## 14. Current Research and Applications

- **EHT/ngEHT:** black-hole imaging, jet physics, accretion flows;
  ngEHT will add dishes and higher frequencies.
- **VLTI/GRAVITY+:** exoplanet astrometry, AGN structure, stellar
  surfaces; GRAVITY+ upgrade (with AO feed) extends to fainter
  targets.
- **CHARA:** stellar imaging, binaries, circumstellar disks.
- **ALMA:** submm imaging of protoplanetary disks, star formation,
  high-z galaxies — the most powerful submm interferometer.
- **VLA/VLBA:** radio astronomy workhorse — surveys, pulsars, AGN.
- **SKA (under construction):** SKA-Low + SKA-Mid will be the largest
  radio interferometer ever.
- **LISA (planned ~2035):** space-based gravitational-wave
  interferometer — the first of its kind.
- **Optical space interferometry:** LIFE concept (SPECULATIVE),
  Darwin revival, lunar far-side arrays (SPECULATIVE).

## 15. Uncertainties and Limitations

- **Optical interferometry:** atmospheric turbulence limits coherence
  time to ms; AO + fringe tracking mitigate but don't eliminate.
  Sparse (u,v) coverage requires image reconstruction assumptions.
- **VLBI:** tropospheric/ionospheric phase noise limits coherence;
  space VLBI helps but has limited sensitivity.
- **Sensitivity:** interferometers have lower surface-brightness
  sensitivity than single dishes — resolved-out extended emission is
  lost ("missing short spacings").
- **Calibration:** complex gains must be calibrated; self-calibration
  assumes a point-source model.
- **Image fidelity:** sparse (u,v) coverage → ambiguous images;
  regularization required.
- **Optical interferometry sensitivity:** limited by atmospheric
  coherence and detector speed — faint sources are hard.

## 16. Unsolved Problems / Open Questions

- Direct imaging of Earth-like exoplanets requires ~10⁻¹⁰ contrast —
  beyond current nulling interferometers; space interferometry or
  starshades needed.
- Imaging protoplanetary disks at the resolution of planet formation
  — requires ALMA long baselines or optical interferometry.
- Black-hole imaging at higher frequencies and better fidelity —
  ngEHT and space VLBI.
- Stellar surface imaging at the highest resolution — CHARA upgrades,
  MROI.
- Gravitational-wave interferometry in space — LISA will open the
  mHz band; decihertz concepts (DECIGO, TianQin, Taiji) are proposed.
- Formation-flying interferometers — technically very hard.

## 17. Interdisciplinary Relationships

- Electromagnetism (interference, coherence, diffraction).
- Fourier optics (visibility = FT of sky brightness).
- Signal processing (correlation, calibration, imaging).
- Control engineering (fringe tracking, delay lines, AO).
- Radio engineering (receivers, correlators, VLBI).
- Astronomy (all wavebands — interferometry is universal).

## 18. Future Directions

- **EHT/ngEHT:** next-generation Event Horizon Telescope — more
  dishes, higher frequencies, better images.
- **SKA-VLBI:** SKA dishes as VLBI stations — global baselines.
- **GRAVITY+:** upgraded VLTI instrument with AO feed.
- **MROI:** proposed 6×8.4 m interferometer on Magdalena Ridge.
- **LISA:** space gravitational-wave interferometer (~2035).
- **LIFE/Darwin revival:** space optical interferometer for
  exoplanet characterization (SPECULATIVE).
- **Lunar far-side radio array:** FARSIDE/DAPPER concepts for
  cosmic-dawn observations (SPECULATIVE).
- **Decihertz GW:** DECIGO, TianQin, Taiji — proposed space GW
  interferometers.

## 19. Comprehensive Synthesis

Interferometry is the technique that broke the single-aperture
diffraction barrier — combining signals from separated telescopes
to achieve resolution λ/B limited only by the baseline, not the
dish size. From Michelson's first stellar diameter measurement to
the Event Horizon Telescope's black-hole images, interferometry has
enabled discoveries impossible with any single telescope: stellar
surfaces, black-hole event horizons, AGN jets at microarcsecond
scales, protoplanetary disks, and the search for Earth-like
exoplanets. The physics is universal — coherent combination of
signals — but the engineering is waveband-specific: radio arrays
with correlators, optical interferometers with delay lines and
fringe trackers, VLBI with atomic clocks, and space interferometers
with formation flying. The next decade will see EHT/ngEHT imaging
more black holes, GRAVITY+ characterizing exoplanets, ALMA resolving
planet formation, SKA opening the radio sky, and LISA opening the
gravitational-wave spectrum. Interferometry is not just a technique;
it is a fundamental mode of astronomical observation.

## Supplementary Detail — Engineering Deep Dives

### S.1 Optical/IR interferometer instrument engineering

The engineering of optical and infrared interferometers is
dominated by the need to maintain optical path stability
at the nanometer level over baselines of tens to hundreds
of meters, despite atmospheric turbulence, thermal expansion,
and mechanical vibration. The CHARA Array — six 1-m
telescopes on Mount Wilson with baselines up to 330 m —
uses evacuated or nitrogen-filled delay lines to compensate
for the optical path difference between telescopes, and
active metrology systems (laser interferometers and
corner-cube retroreflectors) to measure and correct the
path length to ~10 nm precision. The VLTI — four 8.2-m
Unit Telescopes and four 1.8-m Auxiliary Telescopes on
Paranal with baselines up to 200 m — uses a more complex
system: the light from each telescope is transported to
the interferometric laboratory by a system of mirrors
and relay optics, and the optical path difference is
compensated by delay lines with ~100 μm travel range;
the delay lines must maintain their position to ~10 nm
over the course of an observation, which requires active
control and thermal stabilization. The instruments that
combine the beams are equally complex: the AMBER instrument
(combining three telescopes) uses integrated optics (IO)
beam combiners that are lithographically patterned on
silicon or InP substrates to combine the beams with
micron-level precision; the PIONIER instrument uses a
four-telescope combiner with a single-mode fiber injection
system; GRAVITY combines four telescopes with a beam
combiner that feeds a K-band spectrograph at R ≈ 4,000;
and MATISSE combines four telescopes across L/M/N bands
with a multi-baseline combiner and a cryogenic spectrograph.
The engineering of optical interferometers also includes
the calibration of atmospheric turbulence: the interferometer
measures the coherence of the light, which is degraded by
turbulence on timescales of ~milliseconds; the instruments
use rapid modulation (chopping or phase modulation) to
measure the fringe visibility before the turbulence decorrelates
the signal, and they use adaptive optics or tip-tilt
correction to stabilize the beam on the combiner.

### S.2 Radio interferometer array engineering

The engineering of radio interferometer arrays — from the
VLA's 27 antennas to ALMA's 66 antennas to the SKA's
thousands of antennas — is a study in scaling up aperture
synthesis while maintaining calibration precision. The
VLA (Karl G. Jansky Very Large Array) consists of 27
25-m parabolic dishes arranged in a Y-shaped configuration
with four configurations (A, B, C, D) that provide baselines
from ~0.6 km to ~36 km; the dishes are moved between
configurations every ~4 months to sample different
(u,v) coverages, and each configuration provides a
different angular resolution and surface-brightness
sensitivity. The ALMA array consists of 50 12-m antennas
in the main array and 12-m + 7-m antennas in the Atacama
Compact Array (ACA); the antennas are transported between
stations to reconfigure the array, and the array can
operate in different configurations (compact, extended,
and very extended) to optimize for different angular
scales. The engineering of array reconfiguration is
complex: each antenna weighs ~100 tonnes and must be
moved by specialized transporters with micron-level
precision to maintain the required baseline accuracy;
the ALMA transporters use a system of wheels and rails
to move the antennas between stations, and the positions
are measured by GPS and laser metrology to ~mm
precision. The correlator — the instrument that computes
the cross-correlations between all pairs of antennas —
is the computational heart of the array: the VLA's WIDAR
correlator processes 27 antennas × 2 polarizations ×
8 GHz bandwidth into visibilities with ~16,000
channels; the ALMA correlator processes 64 antennas ×
2 polarizations × 4 GHz bandwidth into visibilities
with ~16 GHz of spectral resolution using a custom
FPGA-based architecture; the SKA correlator will
process thousands of antennas × hundreds of beams ×
petabytes of data per second using GPU-based and
custom silicon architectures. The data transport is
equally demanding: the VLA uses a custom fiber-optic
network to transport the signals from the antennas to
the correlator; ALMA uses a 16 Gbps fiber-optic link
from each antenna to the correlator; the SKA will use
a custom optical transport network with terabits per
second of bandwidth.

### S.3 VLBI and space interferometry engineering

Very Long Baseline Interferometry (VLBI) extends
interferometry to baselines of thousands to tens of
thousands of kilometers by using independent telescopes
at different sites and correlating their signals offline.
The engineering of VLBI is dominated by the need for
extreme timing precision: the signals from different
telescopes must be timestamped with atomic clocks
(hydrogen masers) accurate to ~10⁻¹⁵, and the
data must be recorded on high-speed media and shipped
to a correlator that can handle petabytes of data.
The Event Horizon Telescope (EHT) uses a global
network of ~10 telescopes (including ALMA, the SMT,
the JCMT, the SPT, and others) observing at 230 GHz
and 345 GHz; the observations generate ~2 PB of data
per campaign, which is shipped to correlators at MIT
Haystack and MPIfR Bonn for processing; the timing
is provided by hydrogen masers at each site, and the
data are recorded by custom VLBI backends (the R2DBE)
that sample at 64 Gbps per telescope. The space VLBI
missions — RadioAstron (a 10-m radio telescope on a
Spektr-R satellite with apogee ~350,000 km) and the
proposed ARISE and Millimetron missions — extend the
baseline to hundreds of thousands of kilometers,
achieving angular resolutions of ~10 μas at cm
wavelengths; the engineering challenges include the
stability of the satellite orbit, the synchronization
of the space and ground clocks, and the data downlink
from the satellite to the ground station. The next
generation of VLBI — the ngVLA and the SKA — will
use fiber-optic links to connect telescopes within
a continent (providing real-time correlation rather
than offline correlation) and will use custom
correlators that can process petabytes of data per
day; the SKA-VLBI will extend the baseline to
thousands of kilometers with real-time correlation
using a global fiber-optic network.

### S.4 Interferometric data reduction and imaging

The reduction of interferometric data is a complex inverse
problem that requires sophisticated algorithms and careful
calibration. The standard data reduction pipeline for
radio interferometry includes: (1) data flagging —
identifying and removing data corrupted by RFI, equipment
failures, or poor calibration; (2) calibration — applying
the calibration solutions (bandpass, flux, gain/phase,
polarization) to the raw visibilities; (3) imaging —
converting the calibrated visibilities into sky brightness
maps using deconvolution algorithms (CLEAN, MEM,
regularized methods); (4) self-calibration — using the
observed source itself as a phase calibrator to improve
the dynamic range; and (5) post-processing — measuring
source properties (flux, position, size, polarization)
from the images. The engineering of interferometric data
reduction includes: (1) visibility weighting — the
visibilities must be weighted by their uncertainties
and by the (u,v) coverage to optimize the image quality;
(2) deconvolution — the missing spatial frequencies in
the (u,v) coverage must be interpolated or modeled, and
the choice of algorithm (CLEAN, MEM, compressed sensing)
affects the image fidelity and the accuracy of measured
source properties; (3) self-calibration — the iterative
process of using the observed source to refine the
calibration must be applied carefully to avoid biasing
the results; and (4) error estimation — the uncertainties
in the measured source properties must be estimated
using bootstrap or Monte Carlo methods, and the systematic
errors (from calibration, deconvolution, and source
structure) must be propagated to the final results. The
data reduction pipelines for optical interferometry are
even more complex: the data must be corrected for
atmospheric turbulence (using rapid modulation and
calibration), for instrumental effects (using calibration
observations of known sources), and for the complex
visibility function (using model fitting or image
reconstruction algorithms); the standard pipelines
include the AMBER data reduction software, the PIONIER
pipeline, the GRAVITY pipeline, and the MATISSE
pipeline, each of which is a complex software system
with extensive testing and validation.

### S.5 Interferometric calibration sources and standards

The calibration of interferometric observations
requires a network of calibration sources that span
a range of flux densities, angular sizes, and
polarization properties. In radio interferometry,
the standard calibration sources include: (1) flux
calibrators — sources with known, stable flux
densities (e.g., 3C 286, 3C 48, 3C 147 at centimeter
wavelengths; Mars, Uranus, Neptune at millimeter
wavelengths); (2) phase calibrators — nearby,
bright, point-like sources observed frequently to
track atmospheric and instrumental phase
variations; (3) bandpass calibrators — bright,
flat-spectrum sources observed to calibrate the
frequency-dependent response; and (4) polarization
calibrators — sources with known polarization
properties (e.g., 3C 286, 3C 138) used to calibrate
the polarization response. In optical interferometry,
the calibration sources include: (1) unresolved
stars — used to calibrate the instrumental visibility
and phase; (2) binary stars — used to calibrate the
baseline and to test the interferometer's response;
(3) resolved stars — used to calibrate the angular
resolution and the field of view; and (4) polarized
stars — used to calibrate the polarization response.
The engineering of interferometric calibration
includes: (1) calibration source selection —
the calibration sources must be bright enough to
provide sufficient signal-to-noise, close enough to
the target to minimize atmospheric differences, and
stable enough to provide reliable calibration over
the course of the observation; (2) calibration
observing strategy — the calibration observations
must be interleaved with the science observations
in a way that minimizes the time between calibration
and science data; and (3) calibration pipeline —
the calibration data must be processed with the
same pipeline as the science data to ensure
consistency; the ALMA calibration pipeline, for
example, uses a standard set of calibration
observations and a sophisticated algorithm to
solve for the calibration parameters (gain,
bandpass, flux, polarization) that minimize the
residuals in the visibility data.

### S.6 Future interferometric instruments

The next generation of interferometric instruments
will push the boundaries of angular resolution and
sensitivity. In radio interferometry, the Square
Kilometre Array (SKA) will consist of thousands of
antennas distributed over thousands of kilometers,
achieving angular resolutions of ~10 mas at
centimeter wavelengths and collecting areas of
~1 km²; the SKA will operate in two phases (SKA1
and SKA2) with progressively larger collecting
areas and more sophisticated backends; the ngVLA
(National Radio Astronomy Observatory's next-
generation VLA) will be a ~244-antenna array
with baselines up to ~8,800 km, providing angular
resolutions of ~1 mas at millimeter wavelengths
and unprecedented sensitivity for studies of star
formation, galaxy evolution, and the interstellar
medium. In optical interferometry, the next
generation of instruments will build on the
success of the VLTI and CHARA: the Planet Formation
Imager (PFI) concept will use nulling
interferometry to image exoplanets and protoplanetary
disks at resolutions of ~0.1 mas; the Large
Binocular Telescope Interferometer (LBTI) will
combine the two 8.4-m mirrors of the LBT to achieve
the resolution of a 22.8-m telescope; and the
proposed space interferometers (e.g., the
Space-based Infrared Interferometry mission) will
achieve even higher resolution by avoiding
atmospheric turbulence. In millimeter
interferometry, the next generation of instruments
will include the CCAT-prime telescope (a 6-m
single-dish submm telescope with a large-format
KID camera), the LLAMA telescope (a 12-m single-dish
submm telescope in Argentina), and the proposed
space interferometers (e.g., the Millimetron mission
a 10-m space telescope for far-IR/submm
interferometry).
## 20. Bibliography

**Books**
- Thompson, A. R., Moran, J. M., & Swenson, G. W. (2017). *Interferometry
  and Synthesis in Radio Astronomy* (3rd ed.). Springer.
- Monnier, J. D. (2003). "Optical interferometry in astronomy."
  *Reports on Progress in Physics* 66, 789–857.
- Lawson, P. R. (2000). *Principles of Long Baseline Stellar
  Interferometry*. NASA JPL.
- Quirrenbach, A. (2001). "Optical interferometry." *ARA&A* 39,
  353–401.
- Tatarskii, V. I. (1971). *The Effects of the Turbulent Atmosphere
  on Wave Propagation*. Israel Program for Scientific Translations.

**Review articles**
- Monnier, J. D. (2007). "Optical interferometry in astronomy."
  *New Astronomy Reviews* 51, 604–616.
- Ireland, M. J., et al. (2008). "Optical interferometry for
  astronomy." *SPIE Proc.* 7013.
- Chael, A., et al. (2019). "High-resolution linear polarimetric
  imaging with the EHT." *ApJ* 871, 188.
- Blackburn, L., et al. (2019). "First M87 Event Horizon Telescope
  results." *ApJ* 875, L1.
- Event Horizon Telescope Collaboration (2022). "First Sgr A*
  Event Horizon Telescope results." *ApJ* 930, L12.
- Gravity Collaboration (2019). "A geometric distance measurement to
  the Galactic center black hole." *A&A* 625, L10.
- Gravity Collaboration (2020). "Detection of the gravitational
  redshift in the orbit of S2." *A&A* 636, L5.

**Project documents**
- EHT project documentation (eventhorizontelescope.org).
- VLTI instrument documentation (GRAVITY, MATISSE, PIONIER, AMBER,
  VEGA).
- CHARA Array documentation (chara.gsu.edu).
- ALMA documentation (almaobservatory.org).
- LBTI instrument documentation.
- LISA documentation (lisa.nasa.gov, lisa.esa.int).

## 21. Glossary

- **Aperture synthesis:** imaging by interferometric combination.
- **Baseline (B):** separation between telescopes.
- **Beam combiner:** optics combining light from multiple telescopes.
- **Closure phase:** sum of baseline phases around a triangle —
  immune to atmospheric errors.
- **Complex visibility:** V(u,v) = FT{I(l,m)} — measured coherence.
- **Delay line:** adjusts path length for geometric delay.
- **Dirty beam:** synthesized beam from (u,v) coverage.
- **Fringe spacing:** λ/B resolution element.
- **Fringe tracking:** real-time piston correction.
- **Nulling:** destructive interference to suppress starlight.
- **Self-calibration:** iterative gain solving from data.
- **(u,v) coverage:** baseline tracks in Fourier space.
- **Visibility:** normalized coherence (0–1).
- **VLBI:** very long baseline interferometry.

## 22. Equation and Symbol Index

- θ = λ/B — fringe spacing (rad)
- τ_g = **B**·**s**/c — geometric delay (s)
- φ = 2πB·s/λ — fringe phase (rad)
- V(u,v) = ∬I e^{−2πi(ul+vm)} dl dm — complex visibility
- V = 2J₁(x)/x — uniform disk visibility, x = πBθ/λ
- Φ_closure = φ_AB + φ_BC + φ_CA — closure phase
- u = B_x/λ, v = B_y/λ — spatial frequencies
- I = I₁ + I₂ + 2√(I₁I₂)V cos(φ) — interfered intensity
- λ — wavelength (m); B — baseline (m); c — light speed (m/s)
- l, m — direction cosines on sky

## 23. Suggested Further Study

- Thompson, Moran & Swenson, *Interferometry and Synthesis in Radio
  Astronomy* — the definitive reference.
- Monnier (2003) optical interferometry review.
- Lawson, *Principles of Long Baseline Stellar Interferometry*.
- EHT collaboration papers (2019, 2022).
- GRAVITY collaboration papers.
- Companion: AA-08-111 (radio telescopes), AA-08-110 (reflectors),
  AA-08-119 (adaptive optics), AA-08-126 (future technologies).

