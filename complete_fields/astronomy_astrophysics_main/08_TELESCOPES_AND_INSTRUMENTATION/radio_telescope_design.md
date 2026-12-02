---
domain_id: AA-08-111
title: Radio Telescope Design
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/radio_telescope_design.md
document_type: document
last_reviewed: 2026-11-24
---

# Radio Telescope Design

## Abstract

Radio telescopes detect celestial radio emission (roughly 10 MHz–1 THz,
with most work between ~100 MHz and ~300 GHz) using antennas and
reflectors rather than optical glass. Because wavelengths are orders of
magnitude larger than optical, radio telescopes are engineered around
different physics: antenna feeds and receivers rather than lenses and
CCDs, cryogenic low-noise amplifiers and mixers rather than photon
counters, interferometric arrays rather than single filled apertures,
and correlators rather than cameras. This treatise covers single-dish
radio telescope design (parabolic and Gregorian antennas, aperture
efficiency, surface accuracy, feeds, receivers), interferometric arrays
(VLA, VLBA, ALMA, SKA, ngVLA), calibration, and the engineering
constraints — atmospheric transparency, RFI, surface tolerance, and
backend correlation — that shape the world's largest radio facilities.
Companion treatises: AA-08-110 (reflecting telescopes),
AA-08-118 (interferometric instruments), AA-08-114 (detectors).

**Keywords:** parabolic antenna, aperture efficiency, system
temperature, Cassegrain feed, single dish, interferometer, VLBI,
aperture synthesis, correlator, beamforming, RFI, surface accuracy,
Arecibo, FAST, GBT, Effelsberg, ALMA, VLA, SKA, ngVLA.

## 1. Definition and Scope

A radio telescope is an instrument that collects, amplifies, and
digitizes radio-frequency radiation from celestial sources. In scope:

- single-dish reflector telescopes (parabolic, Gregorian, shaped,
  offset, spherical);
- aperture efficiency and surface tolerance;
- feed horns, receivers, low-noise amplifiers (LNAs), mixers;
- heterodyne and direct-detection backends;
- interferometric arrays and aperture synthesis;
- very long baseline interferometry (VLBI);
- calibration (flux, phase, bandpass);
- major facilities: Arecibo (collapsed), FAST, GBT, Effelsberg,
  Parkes, Jodrell Bank, VLA/VLBA, ALMA, MeerKAT, ASKAP, SKA, ngVLA.

Radio telescopes are fundamentally interferometric because single-dish
resolution λ/D at centimetre wavelengths is poor for metre-scale dishes;
aperture synthesis over baselines of km–Earth-scale is required for
arcsecond–microarcsecond resolution.

## 2. Historical Origins

- **Karl Jansky (1932):** first detection of extraterrestrial radio
  emission (galactic centre) using a 20-ft rotating antenna at Bell
  Labs — the birth of radio astronomy.
- **Grote Reber (1937–1939):** built a 9-m parabolic reflector in his
  backyard (Wheaton, Illinois) — the first dedicated radio telescope —
  and mapped the Milky Way at 160 MHz.
- **WWII radar heritage:** the technology of microwave receivers and
  antennas transferred directly to astronomy (e.g., the Jodrell Bank
  Lovell Telescope, 76 m, operational 1957).
- **Interferometry:** Ryle's development of aperture synthesis (Nobel
  Prize 1974 with Hewish for pulsars) turned arrays into imaging
  telescopes.
- **VLBI:** first fringes on quasar 3C 279 in 1967; global VLBI networks
  achieved milliarcsecond and later microarcsecond resolution.

## 3. Development of Scientific Understanding

1. **From detection to imaging.** Early radio astronomy measured total
   power; interferometry enabled imaging with resolution set by
   baseline length B, not dish diameter D: θ ≈ λ/B.
2. **Aperture synthesis.** Earth rotation fills the (u,v) plane for
   Earth-bound arrays; arrays of dishes synthesize a large aperture.
3. **Single dish vs array.** Single dishes excel at surface-brightness
   sensitivity and spectral-line work (HI 21 cm, CO, masers); arrays
   excel at resolution and imaging fidelity.
4. **Cryogenic receivers.** Noise temperature of the receiver chain
   dominates system sensitivity; HEMT LNAs (1990s) and SIS mixers
   (submm) pushed T_sys toward the quantum limit.
5. **Wide fields and survey speed.** Phased-array feeds, focal-plane
   arrays, and multi-beam receivers increased survey speed by orders of
   magnitude (ASKAP, MeerKAT, FAST).
6. **SKA era.** The Square Kilometre Array (SKA-Low in Australia,
   SKA-Mid in South Africa) and ngVLA represent the next generation —
   see §15 and AA-08-126.

## 4. Fundamental Physical Principles

### 4.1 Diffraction and resolution

- Single dish: θ ≈ 1.22 λ/D (Airy); for a 100-m dish at 21 cm (HI),
  θ ≈ 4.2 arcmin.
- Interferometer: θ ≈ λ/B where B is the baseline; for VLA B ~ 36 km at
  21 cm, θ ≈ 1.4 arcsec; for VLBI B ~ 10⁴ km at 1.3 mm (EHT),
  θ ~ 25 µas.

### 4.2 Antenna theory

- **Gain:** G = η · 4πA/λ² where A is physical aperture, η aperture
  efficiency (typically 0.5–0.8 for well-designed dishes).
- **Beam solid angle:** Ω_A ≈ λ²/(η A) = 1/G.
- **Effective aperture:** A_eff = η A.

### 4.3 System temperature and sensitivity

The minimum detectable flux density for a total-power measurement:

    ΔS_min = (2 k_B T_sys) / (A_eff √(Δν · τ))     [Jy, with k_B T_sys in J, A_eff in m², Δν in Hz, τ in s]

where k_B is Boltzmann's constant, T_sys = T_receiver + T_sky +
T_ground (antenna noise temperature), Δν the bandwidth, τ the
integration time. For interferometers the correlated signal scales as
√(N(N−1)) for N antennas (or N(N−1)/2 baselines).

This is the radiometer equation — the fundamental sensitivity limit.
EXPERIMENTALLY ESTABLISHED (standard radio astronomy result).

### 4.4 Surface accuracy

For a reflector to approach its geometric gain at wavelength λ, the
rms surface error ε must satisfy

    ε <~ λ / (16–20)    (RMS, surface)

because path errors δ = 2ε sin θ_incidence ≈ 2ε for normal incidence;
λ/20 RMS is the standard rule. For mm-wave work (λ = 1 mm), ε < ~50 µm
— demanding but achievable; for submm (λ = 350 µm), ε < ~18 µm —
extremely demanding (ALMA panels ~8 µm rms).

### 4.5 Feed and receiver

- **Feed horn:** collects the focused beam at the secondary focus and
  couples it to a waveguide/coax; beam efficiency depends on feed
  illumination taper (~−10 to −12 dB edge taper is typical).
- **Heterodyne receiver:** mixes the RF signal with a local oscillator
  to an intermediate frequency (IF); amplifies with low-noise HEMT
  amplifiers. Preserves phase → enables interferometry.
- **Direct detection (bolometer):** measures total power; used at
  submm/far-IR where heterodyne is hard.
- **SIS mixer:** superconducting-insulator-superconductor tunnel
  junction for submm heterodyne; quantum-limited noise.

## 5. Mathematical Foundations

- **Radiometer equation:** ΔS_min = 2kT_sys/(A_eff √(Δν τ)).
  Derivation: noise fluctuations ∝ √(Δν τ) radiometer factor.
- **Antenna gain:** G = 4π A_eff/λ².
- **Interferometer fringe spacing:** θ = λ/B (fringes); the array's
  dirty beam is the Fourier transform of the (u,v) coverage.
- **Visibility:** V(u,v) = ∬ I(l,m) e^{−2πi(ul+vm)} dl dm — the
  measured complex correlation is the Fourier transform of the sky
  brightness distribution. Imaging = inverse Fourier transform after
  calibration and gridding.
- **Fringe stopping/time delay:** geometric delay τ_g = B·s/c must be
  compensated to λ/c accuracy (~ps for mm waves) — the correlator
  applies delays and fringe rotation.

### Worked example: VLA HI sensitivity

VLA: 27 antennas × 25 m, A_eff ≈ 0.5 × π(12.5)² ≈ 245 m² per dish
(η≈0.5); total collecting area ≈ 6600 m². At 21 cm (ν = 1420 MHz),
T_sys ≈ 30 K (L-band, good conditions), Δν = 0.1 MHz, τ = 1 hr = 3600 s.

ΔS_min = 2 × 1.38e-23 × 30 / (6600 × √(1e5 × 3600))
       = 8.28e-22 / (6600 × 6e5)
       ≈ 8.28e-22 / 4e9 ≈ 2.1e-31 W m⁻² Hz⁻¹ ≈ 0.02 Jy.

This is the classic order-of-magnitude for deep HI point-source
sensitivity in 1 hr — consistent with published VLA performance.

## 6. Physical Mechanisms

### 6.1 Antenna configurations

- **Parabolic (prime focus or Cassegrain):** standard; paraboloid gives
  stigmatic on-axis focus; Cassegrain folds to a convenient vertex focus.
- **Gregorian:** concave subreflector; used where feed must be at prime
  focus region or for wide-band feeds (Effelsberg uses a Gregorian with
  multiple receivers at prime focus? Actually Effelsberg is a Gregory
  with receivers at prime and Gregorian foci; GBT is an off-axis
  Gregorian).
- **Offset/unobscured:** GBT 100 m is an off-axis paraboloid → no
  blockage, better aperture efficiency and lower spillover.
- **Spherical (filled aperture):** Arecibo 305 m and FAST 500 m use a
  spherical aperture with a movable feed — the "filled aperture"
  corrects spherical aberration by moving the feed along the radius;
  FAST corrects via active surface panels (see §15).
- **Phased array:** electronic beamforming without moving parts (SKA-Low,
  LOFAR, MWA) — beams formed by summing signals from many fixed
  antennas with programmable delays.

### 6.2 Surface accuracy in practice

- Steel/aluminium panels on a backup structure; panels adjusted to a
  surface map measured by holography or photogrammetry.
- Active surface (FAST): 4,449 actuators adjust panel positions in real
  time to maintain the paraboloid as the telescope moves and the
  structure flexes — pushing a 500-m dish to ~mm accuracy.
- Homology design: the structure is designed so that under gravity the
  surface deforms in a way that preserves the paraboloid (the
  "homologous" deformation); Arecibo and FAST use this.

### 6.3 Receivers and backends

- **Cryogenics:** LNAs cooled to ~15–20 K (HEMT) or ~4 K (SIS); reduces
  thermal noise.
- **Digital backends:** after downconversion, signals are digitized;
  modern backends are FPGA/GPU-based, producing high spectral resolution
  (kHz) and many channels.
- **Correlator:** for interferometers, the correlator multiplies signals
  from all antenna pairs with appropriate delays — FX (FFT then
  correlate) or XF architectures.

## 7. Classification Systems

- **By aperture type:** parabolic, Gregorian, spherical/fill-aperture,
  offset, phased array.
- **By waveband:** metre-wave (SKA-Low, MWA, LOFAR), centimetre (VLA,
  ATCA, ASKAP, MeerKAT), millimetre/submm (ALMA, SMA, NOEMA, IRAM 30 m).
- **By configuration:** single dish, connected interferometer,
  VLBI, space VLBI (RadioAstron), lunar occultation/interferometry.
- **By science:** spectral line, continuum imaging, pulsar timing,
  VLBI astrometry, SETI, radar.

## 8. Observational Evidence and Major Facilities

### 8.1 Single dishes

| Facility | Aperture | Type | Location | Notes |
|---|---|---|---|---|
| Arecibo (collapsed 2020) | 305 m | spherical fill | Puerto Rico | was largest until FAST; cable failure Dec 2020; decommissioned |
| FAST | 500 m | active spherical | Guizhou, China | operational 2016; largest filled aperture |
| GBT | 100 m × 110 m | off-axis Gregorian | West Virginia | operational 2000; largest fully steerable |
| Effelsberg | 100 m | parabolic Gregorian | Germany | operational 1971 |
| Parkes (Murriyang) | 64 m | parabolic | Australia | operational 1961; Apollo support |
| Jodrell Bank Lovell | 76 m | steerable paraboloid | UK | operational 1957 |
| IRAM 30 m | 30 m | paraboloid | Pico Veleta | submm single dish |
| LMT/GTN | 50 m | paraboloid | Mexico | mm/submm single dish |
| CCAT-prime/FYST | 6 m | off-axis paraboloid | Chile | submm survey (renamed Fred Young Submillimeter Telescope) |

### 8.2 Interferometers

| Array | Configuration | Wavelength | Location |
|---|---|---|---|
| VLA | 27×25 m, reconfigurable | cm | New Mexico |
| VLBA | 10×25 m, ~8000 km | cm | USA |
| ATCA | 6×22 m | cm/mm | Australia |
| ASKAP | 36×12 m + phased array feeds | cm | Australia |
| MeerKAT | 64×13.5 m | cm | South Africa |
| ALMA | 66×12 m + 7×7 m ACA | mm/submm | Chile |
| SMA | 8×6 m | submm | Hawaii |
| NOEMA | 12×15 m | mm | France |
| EHT | global mm-VLBI | 1.3 mm | worldwide |
| LOFAR | ~20,000 dipoles | m | Europe |
| MWA | 256 tiles | m | Australia |
| SKA-Low | 131,072 dipoles | m | Australia (under construction) |
| SKA-Mid | 197×15 m | cm | South Africa (under construction) |
| ngVLA | ~200×18 m (proposed) | cm/mm | USA (proposed) |

Statuses: operational unless marked (under construction/proposed).

### 8.3 Space VLBI

- **RadioAstron (2011–2019):** 10-m space radio telescope on a highly
  elliptical orbit reaching ~350,000 km baseline — the largest
  interferometric baseline ever used, achieving ~7 µas resolution.
- **VSOP/HALCA (1997–2005):** 8-m Japanese space VLBI.

## 9. Experimental and Engineering Methods

- **Surface metrology:** holography at radio wavelengths (phase
  retrieval from measured beam patterns), photogrammetry, laser
  scanning; panel adjustment to ~µm–mm tolerances.
- **Pointing:** encoder + encoder-based servo; surface and pointing
  models fitted by pointing scans; windshake compensation.
- **RFI mitigation:** band allocation, shielding, digital excision,
  remote sites; RFI is a growing problem (satellite constellations).
- **Correlator design:** FX vs XF, GPU acceleration, huge data rates
  (ALMA correlator ~ tens of Tflops equivalent).
- **Calibration:** flux calibrators (3C286, 3C48 for cm; planets for
  mm/submm), phase calibrators (nearby point sources), bandpass
  calibrators, polarization calibration (see AA-08-122).

## 10. Instrumentation and Measurement

- **Feeds:** corrugated horn feeds, array feeds, phased-array feeds
  (ASKAP's 36 "chequerboard" PAFs give ~30 sq deg field of view).
- **Receivers:** multi-band cryogenic receivers; frequency agility;
  sideband-separating mixers.
- **Backends:** spectrometers (autocorrelation, chirp-Z, FFT),
  pulsar backends (dedispersion, coherent/incoherent folding), VLBI
  recording systems (mark5, DBBC).
- **Data:** FITS/UVFITS, ASDM (ALMA), MS/MIRIAD (CASA/AIPS), HDF5;
  archives at CADC, NRAO, ALMA.

## 11. Theoretical Models

- Antenna pattern theory (Huygens–Fresnel for aperture).
- Aperture synthesis imaging (van Cittert–Zernike theorem: measured
  visibilities are the Fourier transform of sky brightness).
- Calibration pipeline: bandpass → flux → phase self-calibration →
  imaging (CLEAN, MEM, multi-scale, multi-frequency synthesis).
- VLBI: geometric delay model, tropospheric/ionospheric calibration,
  fringe fitting.

## 12. Important Discoveries Enabled by Radio Telescopes

- First radio astronomy (Jansky 1932; Reber 1937–39).
- Pulsars (Hewish & Bell 1967, using a radio interferometer array —
  Nobel 1974). [DIRECTLY OBSERVED]
- Cosmic microwave background discovery (Penzias & Wilson 1965, Holmdel
  horn antenna). [DIRECTLY OBSERVED]
- HI 21-cm mapping of the Galaxy and external galaxies. [MULTI-OBSERVATION SUPPORTED]
- Quasars, AGN jets, synchrotron emission.
- Molecular clouds (CO, NH₃, masers) — star formation.
- First black-hole image (EHT, M87* 2017; Sgr A* 2022). [DIRECTLY OBSERVED]
- Fast radio bursts (Lorimer et al. 2007; CHIME 2018+ catalogues).
- Hydrogen maser timing, pulsar timing arrays (NANOGrav, EPTA, PPTA)
  — nanohertz gravitational-wave background evidence (2023).

## 13. Major Contributors

- Karl Jansky, Grote Reber (founders).
- Martin Ryle, Antony Hewish (interferometry, pulsars; Nobel 1974).
- Bernard Burke, Alan Maxwell (VLBI development).
- NRAO (VLA, VLBA, GBT), CSIRO (ATCA, Parkes, ASKAP), SARAO (MeerKAT,
  SKA-South Africa), ASTRON (LOFAR, SKA-Low), NAOC/CAS (FAST),
  ALMA partnership (ESO/NRAO/NAOJ), GMRT (India).

## 14. Uncertainties and Limitations

- Surface accuracy limits high-frequency performance; panels deform
  with temperature and gravity — active surface needed for mm/submm.
- RFI increasingly contaminates protected bands (satellite downlinks,
  5G/6G, radar).
- Single-dish sensitivity is limited by T_sys and aperture; surveys
  require huge collecting area (SKA motivation).
- Calibration of extended structure and spectral-index fidelity remains
  challenging; direction-dependent effects (ionosphere, beam).
- VLBI coherence limited by tropospheric/ionospheric phase noise;
  space VLBI helps but has limited sensitivity.

## 15. Unsolved Problems / Open Questions

- SKA construction timeline and first-light schedule (under
  construction; early science expected late 2020s).
- ngVLA is proposed but not yet funded/built — status SPECULATIVE.
- Extreme RFI environment and spectrum coexistence.
- Detecting the faintest HI at high redshift (cosmic dawn, EoR) —
  requires SKA-Low and careful foreground removal.
- Fast radio burst progenitors and repeating sources.
- Next-generation VLBI (space-ground, lunar far-side interferometry
  concepts — SPECULATIVE).

## 16. Interdisciplinary Relationships

- Microwave/electrical engineering (antennas, LNAs, mixers, correlators).
- Signal processing (DSP, FPGA/GPU correlators, fringe fitting).
- Plasma physics and ISM science.
- Geodesy and Earth orientation (VLBI for UT1, ITRF).
- SETI and time-domain astronomy.

## 17. Future Directions

- **SKA (under construction):** SKA-Low (131,072 dipoles in 512
  stations, Western Australia) and SKA-Mid (197×15 m dishes, South
  Africa) — the largest radio observatory ever; first science late
  2020s.
- **ngVLA (proposed):** ~200×18 m antennas + short-spacing core in the
  US Southwest, covering 1.2–116 GHz with ~10× VLA sensitivity;
  recommended by the Astro2020 Decadal Survey; not yet funded —
  PRELIMINARY/SPECULATIVE.
- **ALMA upgrades:** Wideband Sensitivity Upgrade (WSU) and future
  receiver/backend improvements; ALMA 2030 roadmap.
- **FAST upgrades:** multi-beam feeds, higher-frequency receivers.
- **CCAT-prime/FYST:** submm survey mapping.
- **Space VLBI revival:** concepts for a next-generation space
  interferometer (SPECULATIVE).
- **Lunar far-side radio observatory:** concepts for a radio-quiet
  telescope on the Moon's far side to observe the cosmic dawn below
  Earth's ionospheric cutoff (SPECULATIVE — e.g., FARSIDE/DAPPER
  concepts).

## 18. Comprehensive Synthesis

Radio telescope design is the engineering of detecting faint radio
waves across wavelengths from metres to submillimetres. It inherited
the microwave technology of WWII radar and transformed it into the most
sensitive instruments humanity has built. Single dishes collect total
power and spectra; interferometers synthesize apertures the size of
continents; VLBI reaches microarcsecond resolution; phased arrays scan
the sky electronically. The radiometer equation — ΔS ∝ T_sys/(A_eff
√(Δντ)) — is the universal sensitivity limit, and every engineering
advance (lower-noise receivers, larger collecting area, wider
bandwidth, longer integration) pushes against it. The field is now in
the SKA era: SKA-Low and SKA-Mid under construction, ngVLA proposed,
ALMA and FAST being upgraded, and space/VLBI concepts pointing to the
Moon and beyond. Radio telescopes are simultaneously the largest
structures on Earth (FAST's 500-m dish, SKA's hundreds of thousands of
elements) and the most precise measuring instruments (masers, pulsars,
EHT).

## Supplementary Detail — Engineering Deep Dives

### S.1 Single-dish antenna engineering in practice

The engineering of large single-dish radio telescopes is a study in
managing enormous structures under gravity, wind, and thermal
loads while maintaining surface accuracy at the micron level.
The Green Bank Telescope (GBT) — the world's largest fully
steerable single dish at 100 m — uses an off-axis Gregorian design
with a 100-m primary made of 2004 aluminum panels on a steel
girder structure; its surface is adjusted by a network of actuators
that compensate for gravitational deformation as the dish moves
in elevation, maintaining an rms surface accuracy of ~250 μm
sufficient for operation to ~100 GHz. The Five-hundred-meter
Aperture Spherical radio Telescope (FAST) in China — the largest
single dish ever built — is a 500-m fixed spherical aperture
composed of 4450 adjustable aluminum panels supported by a cable-
net structure; its active surface can deform into a 300-m parabola
for tracking sources within a ±26.4° zenith angle range, and its
feed cabin is suspended by cables over the dish. The Arecibo
telescope (before its 2020 collapse) used a fixed 305-m spherical
dish with a steerable feed suspended 150 m above, achieving
unmatched sensitivity at low frequencies; its engineering legacy
influenced FAST and other large fixed-dish designs. The Effelsberg
100-m telescope (MPIfR) and the Parkes 64-m dish (CSIRO) are
traditional steerable parabolic dishes with aluminum panel surfaces
adjusted by hand or motorized actuators; the Effelsberg dish
achieves ~1 mm surface accuracy sufficient for centimeter
wavelengths, while Parkes was upgraded for centimeter-to-mm
operation. The engineering trade-offs are fundamental: larger
dishes collect more photons but have poorer surface accuracy per
unit cost and narrower fields of view; fixed dishes achieve larger
apertures but limited sky coverage; steerable dishes require
massive support structures and drive systems that introduce
deformation under gravity. The surface accuracy requirement is set
by the operating wavelength: for diffraction-limited performance,
the rms surface error must be less than ~λ/20, so a 100-m dish
operating at 100 GHz (λ = 3 mm) needs ~150 μm accuracy — a factor
of ten tighter than the same dish at 10 GHz. Achieving this
requires active surface control systems that measure and correct
deformation in real time, using either laser metrology, radio
holography, or photogrammetry.

### S.2 Receiver and backend engineering

The sensitivity of a radio telescope is determined by the system
temperature T_sys = T_A + T_R + T_C + T_sky, where T_A is the
antenna temperature (source signal), T_R is the receiver noise
temperature, T_C is the cosmic background temperature (2.725 K at
cm wavelengths, rising at higher frequencies due to atmospheric
emission), and T_sky is the atmospheric emission. The receiver is
the critical component: modern radio receivers use cryogenically
cooled low-noise amplifiers (LNAs) based on high-electron-mobility
transistor (HEMT) technology, cooled to ~15–20 K to achieve noise
temperatures of ~10–30 K at centimeter wavelengths. At millimeter
and submillimeter wavelengths, the receivers use superconductor-
insulator-superconductor (SIS) mixers that exploit the nonlinear
I-V characteristic of Josephson junctions to downconvert the
incoming signal to an intermediate frequency; SIS mixers achieve
noise temperatures approaching the quantum limit (hν/2k) at
frequencies up to ~1 THz. The backend — the spectrometer or
correlator that processes the detected signal — has evolved from
analog filter banks to digital backends based on field-programmable
gate arrays (FPGAs) and graphics processing units (GPUs). Modern
spectrometers use fast analog-to-digital converters (ADCs) sampling
at rates of ~1–10 GS/s, followed by digital downconversion and
fast Fourier transform (FFT) spectrometers that produce spectra
with millions of channels. Correlators — the heart of interferometers —
compute the cross-correlation of signals from pairs of antennas;
the ALMA correlator, for example, processes 64 antennas × 2
polarizations × 2 sidebands × 4 GHz bandwidth into 16 GHz of
spectral resolution using a custom FPGA-based architecture that
performs ~1.2×10¹⁵ multiply-accumulate operations per second.
VLBI backends use a different architecture: the signals are
digitized at each telescope, timestamped with hydrogen maser
clocks, and recorded on high-speed disk or tape for later
correlation at a central facility; the Event Horizon Telescope
uses a custom VLBI backend (the "R2DBE" recorder) that samples
at 64 Gbps per telescope and ships the data to correlators at
MIT Haystack and MPIfR Bonn.

### S.3 Interferometer calibration and imaging

The calibration of interferometric data is a complex process that
must account for instrumental effects, atmospheric propagation,
and source structure simultaneously. The fundamental calibration
steps are: bandpass calibration (using observations of bright,
flat-spectrum sources like quasars to correct for frequency-
dependent gain and phase), flux calibration (using sources with
known flux densities, typically planets or primary calibrators
like 3C 286 at centimeter wavelengths), gain/phase calibration
(using a nearby point source observed frequently to track
atmospheric and instrumental phase variations), polarization
calibration (using polarized sources and parallactic-angle
rotation to solve for instrumental leakage), and, for VLBI,
fringe fitting (solving for residual delays and rates from the
fringe phase). The imaging process — converting calibrated
visibilities into sky brightness maps — is an inverse problem
that requires deconvolution because the interferometer samples
the Fourier transform of the sky only at discrete (u,v) points
determined by the baseline vectors; the missing spatial
frequencies must be interpolated or modeled. The standard
algorithm is CLEAN, which iteratively finds and subtracts point
sources ("clean components") convolved with the dirty beam;
variants include multiscale CLEAN (for extended emission),
MEM (maximum entropy method) for smooth sources, and modern
regularized methods (e.g., compressed sensing, uSARA) that
enforce sparsity or smoothness priors. Self-calibration — using
the observed source itself as a phase calibrator — can improve
the dynamic range by factors of 10–100 but requires a bright
enough source and can bias faint-source photometry if not
applied carefully. The (u,v) coverage — the distribution of
baseline lengths and orientations sampled during an observation —
determines the achievable angular resolution and image fidelity;
aperture synthesis observations typically track a source for
hours so that Earth's rotation sweeps the baselines through
a range of (u,v) points, filling in the aperture and improving
the synthesized beam. The angular resolution is set by the
longest baseline: λ/B radians, so the VLA's 36-km baseline at
1.4 GHz gives ~1.4″ resolution, while VLBI baselines of
10,000 km give ~1 mas at the same frequency.

### S.4 Radio frequency interference and spectrum management

Radio telescopes operate in a shared spectrum, and radio
frequency interference (RFI) from terrestrial sources — cell
phones, satellites, radar, and industrial equipment — is the
dominant source of data corruption for many observations.
Mitigation strategies include: spectral filtering (the telescope's
receivers are designed to reject out-of-band signals), spatial
filtering (the telescope's primary beam rejects signals from
outside its field of view), time-domain flagging (identifying and
removing RFI-contaminated integrations), and advanced algorithms
that model and subtract RFI in the visibility domain. The most
severe RFI environments are at frequencies below ~1 GHz, where
terrestrial emissions are strong; the most protected bands are
the "radio astronomy protected bands" allocated by the ITU
(e.g., the 21-cm HI line at 1420 MHz, the OH lines at 1612–1720
MHz, and the water maser line at 22 GHz). The Square Kilometre
Array and its pathfinders (SKA-Low, SKA-Mid, HERA, CHIME, HIRAX)
are designed with unprecedented RFI mitigation: SKA-Low uses a
digital beamforming architecture that can form hundreds of
independent beams and reject RFI in software; CHIME uses a
cylindrical reflector with 1024 dual-polarization feeds and a
FPGA/GPU correlator that produces 1024×1024 visibility matrices
in real time; HERA uses a close-packed hexagonal array of 350
14-m dishes optimized for 21-cm cosmology. The engineering
challenge of RFI is not just technical but regulatory: the
protection of radio astronomy bands requires international
coordination through the ITU and national spectrum regulators,
and the growth of satellite constellations (Starlink, OneWeb)
has created new challenges for radio astronomy at frequencies
above 10 GHz.

### S.5 Radio telescope site engineering and environmental factors

The site of a radio telescope is as important as its
design: the site must provide a stable, low-interference
environment with minimal RFI and good atmospheric
transmission. The VLA is located in the Plains of San
Agave in New Mexico, chosen for its remote location,
low RFI environment, and good atmospheric conditions;
the site is at an altitude of ~2,100 m and experiences
a continental climate with hot summers and cold winters.
The ALMA site is on the Chajnantor Plateau in the
Atacama Desert of Chile, at an altitude of ~5,000 m;
the extreme dryness (precipitable water vapor ~1 mm)
provides excellent atmospheric transmission at
millimeter and submillimeter wavelengths, and the
remote location provides a low-RFI environment; the
site's high altitude and thin air require special
engineering for the antennas and infrastructure.
The engineering of radio telescope sites includes:
(1) RFI monitoring — continuous monitoring of the
radio spectrum to detect and characterize RFI sources;
(2) atmospheric monitoring — measurement of the
atmospheric transmission, phase stability, and water
vapor content, which affect the observations;
(3) infrastructure — construction of access roads,
power lines, water systems, and communications
networks; and (4) environmental management —
compliance with local environmental regulations,
minimization of light pollution (less critical for
radio than optical), and management of waste and
water use. The next generation of radio telescopes —
the SKA and its pathfinders — will require even more
careful site selection and RFI management, as the
sensitivity of these instruments will make them
vulnerable to even weak RFI sources.

### S.6 Radio telescope operations and scheduling

The operations of a radio telescope array are
complex: the array must be scheduled to optimize the
scientific return while accounting for calibration,
maintenance, and RFI. The standard observing
strategy for interferometers is to observe a
sequence of targets (science targets, phase
calibrators, bandpass calibrators, flux calibrators)
in a carefully planned schedule that minimizes the
time between calibration and science observations
and maximizes the (u,v) coverage for each target.
The scheduling is typically done by the observatory
staff using sophisticated scheduling software that
accounts for the array configuration, the target
positions, the required observing times, and the
weather forecast; the scheduling must also account
for the array reconfiguration schedule (for arrays
like the VLA and ALMA that are moved between
configurations). The operations of a single-dish
radio telescope are simpler but still require careful
planning: the telescope must be pointed accurately,
the receiver must be tuned to the correct frequency,
and the backend must be configured to record the
required data; the observing schedule must account
for the source's position in the sky (which changes
with time), the atmospheric conditions, and the
availability of the telescope and instruments. The
engineering of radio telescope operations includes:
(1) remote observing — many radio telescopes are
operated remotely, with astronomers accessing the
telescope from their home institutions via
high-speed networks; (2) queue scheduling —
some observatories use queue-based observing where
the observatory staff selects the optimal targets
for each night based on weather and instrument
availability; and (3) automated operations —
modern radio telescopes are increasingly automated,
with software that can schedule observations,
monitor the telescope status, and respond to
problems automatically.
## 19. Bibliography

**Books**
- Thompson, A. R., Moran, J. M., & Swenson, G. W. (2017). *Interferometry
  and Synthesis in Radio Astronomy* (3rd ed.). Springer.
- Wilson, T. L., Rohlfs, K., & Hüttemeister, S. (2013). *Tools of
  Radio Astronomy* (5th ed.). Springer.
- Verschuur, G. L., & Kellermann, K. I. (eds.) (1988). *Galactic and
  Extragalactic Radio Astronomy* (2nd ed.). Springer.
- Sarma, A. (2020). *Astronomical Radio Astronomy*. CRC Press.

**Review articles**
- Wrobel, J. M., & Walker, R. C. (1999). "Very long baseline
  interferometry." *ARA&A* 37, 479–526.
- Greisen, E. W. (2009). "Very long baseline interferometry." In
  *Tools of Radio Astronomy*.
- Dewdney, P. E., et al. (2009). "The Square Kilometre Array." *IEEE
  Proc.* 97, 1482–1496.
- Carilli, C. L., & Rawlings, S. (2004). "Science with a next
  generation Very Large Array." *New Astronomy Reviews* 48, 979–1039.

**Project documents**
- SKA Observatory official documentation (skatelescope.org).
- NRAO VLA/VLBA/GBT technical documentation.
- ALMA Technical Handbook and ES documents.
- FAST project papers (Nan et al. 2011, *IJAA*).
- Arecibo Observatory historical reports (pre-2020).
- ngVLA Decadal Survey white paper (2019–2020, PRELIMINARY).

## 20. Glossary

- **Aperture efficiency (η):** fraction of geometric aperture effectively
  collecting power.
- **Aperture synthesis:** imaging by interferometric combination of
  multiple apertures.
- **Correlator:** device multiplying signals from antenna pairs to
  measure complex visibilities.
- **Feed:** horn/antenna at focus collecting the beam.
- **Fringe spacing:** λ/B resolution element of an interferometer.
- **Homology:** design where gravitational deformation preserves the
  surface figure.
- **LNA:** low-noise amplifier (HEMT) at the receiver front end.
- **Phased array:** electronic beamforming from fixed elements.
- **Radiometer equation:** ΔS_min = 2kT_sys/(A_eff √(Δν τ)).
- **System temperature (T_sys):** receiver + sky + ground noise
  temperature.
- **VLBI:** very long baseline interferometry across continents/globally.
- **Visibility (V):** complex correlation = Fourier transform of sky
  brightness.

## 21. Equation and Symbol Index

- θ = λ/D or λ/B — resolution (rad)
- G = 4πA_eff/λ² — gain (dimensionless)
- ΔS_min = 2k_B T_sys/(A_eff √(Δν τ)) — sensitivity (W m⁻² Hz⁻¹ or Jy)
- ε <~ λ/20 — surface RMS tolerance (m)
- τ_g = B·s/c — geometric delay (s)
- V(u,v) = ∬ I e^{−2πi(ul+vm)} dl dm — visibility (Jy)
- k_B — Boltzmann constant (J K⁻¹)
- T_sys, A_eff, Δν, τ — system temperature (K), effective area (m²),
  bandwidth (Hz), integration (s)

## 22. Suggested Further Study

- Thompson, Moran & Swenson, *Interferometry and Synthesis in Radio
  Astronomy* — the definitive reference.
- Wilson, Rohlfs & Hüttemeister, *Tools of Radio Astronomy*.
- SKA and ngVLA design documents.
- ALMA Technical Handbook.
- Companion: AA-08-118 (interferometric instruments), AA-08-114
  (detectors), AA-08-126 (future technologies).

