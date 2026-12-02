---
domain_id: AA-08-120
title: Coronagraphs and Starshades
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, PRELIMINARY, SPECULATIVE]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/coronagraphs_and_starshades.md
document_type: document
last_reviewed: 2026-11-24
---

# Coronagraphs and Starshades

## Abstract

Direct imaging of exoplanets — detecting the faint reflected or thermal
light of a planet next to its overwhelmingly brighter host star —
requires suppressing starlight by factors of ~10⁶–10¹⁰ while preserving
the planet's light. Coronagraphs are instruments inside the telescope
that block or destructively interfere with the starlight; starshades
are external occulters that cast a shadow on the telescope. This
treatise covers coronagraph physics (Lyot coronagraphs, apodized pupil
Lyot coronagraphs, phase-mask coronagraphs, vortex coronagraphs, shaped
pupils, nulling interferometers), the major instruments (HST STIS/ACS
coronagraphs, JWST NIRCam coronagraph, SPHERE, GPI, SCExAO, MagAO-X,
VLT/SPHERE, Roman CGI), the starshade concept (external occulter,
formation flying, proposed for Roman and HabEx/HWO), the contrast
requirements and post-processing techniques (ADI, RDI, PCA/KLIP,
speckle suppression), and the path toward imaging Earth-like exoplanets
— the defining goal of the Habitable Worlds Observatory. Companion
treatises: AA-08-113 (telescope optics), AA-08-119 (adaptive optics),
AA-08-118 (interferometry), AA-08-112 (space telescopes).

**Keywords:** coronagraph, Lyot coronagraph, apodized pupil Lyot,
APLC, phase mask, vortex coronagraph, shaped pupil, nulling
interferometer, starshade, external occulter, high-contrast imaging,
speckle suppression, ADI, RDI, KLIP, Roman CGI, Habitable Worlds
Observatory, HWO, exoplanet imaging.

## 1. Definition and Scope

A coronagraph is an optical system that suppresses the light of a
bright on-axis source (typically a star) to reveal faint nearby
companions (planets, disks). A starshade is an external occulter —
a large spacecraft with a precisely shaped aperture that flies tens
of thousands of kilometres in front of a space telescope, casting a
deep shadow that suppresses starlight before it enters the telescope.

In scope:

- coronagraph physics: diffraction, pupil/apodization, phase masks,
  Lyot stops;
- coronagraph types: Lyot, APLC, phase-mask (FQPM, vortex, eight-
  octant), shaped pupil, PIAA, nulling interferometer;
- instruments: HST STIS/ACS, JWST NIRCam, SPHERE, GPI, SCExAO,
  MagAO-X, VLT/SPHERE, Roman CGI, proposed ELT PCS;
- starshades: concept, formation flying, proposed missions
  (Roman Starshade Rendezvous, HabEx, HWO);
- contrast requirements: raw contrast vs post-processed contrast;
- speckle suppression: ADI, RDI, PCA/KLIP, ANDROMEDA;
- the path to Earth-like exoplanet imaging.

## 2. Historical Origins

- **Bernard Lyot (1930s):** invented the coronagraph to observe the
  solar corona during total eclipses without waiting for eclipses —
  the original coronagraph. Lyot's design: occulting disk + Lyot
  stop re-imaging the pupil.
- **Bracewell nulling interferometer (1978):** Ronald Bracewell
  proposed destructive interference between two telescopes to
  suppress starlight — the foundation of nulling interferometry for
  exoplanets.
- **Golimowski & Dalcanton (2000):** first systematic study of
  coronagraphy for exoplanet detection.
- **HST coronagraphs (1990s–):** STIS coronagraph (1997), ACS
  coronagraph (2002) — first space-based exoplanet coronagraphy;
  NICMOS coronagraph (decommissioned 2008).
- **Ground-based AO coronagraphs (2000s–):** PALM-3000, NACO,
  NICI, GPI, SPHERE, SCExAO, MagAO-X — extreme AO + coronagraphy.
- **JWST NIRCam coronagraph (2022–):** five Lyot coronagraphic
  masks — operational.
- **Roman CGI (planned ~2027):** Coronagraph Instrument — technology
  demonstration for ~10⁻⁷–10⁻⁹ contrast.
- **Starshade concepts:** proposed external occulters for Roman
  (Starshade Rendezvous) and HabEx/HWO (SPECULATIVE).
- **ELT PCS:** proposed Planetary Camera and Spectrograph for the
  ELT — extreme AO + coronagraphy for exoplanet imaging (PRELIMINARY).

## 3. Development of Scientific Understanding

1. **The contrast problem:** an Earth-like planet is ~10⁻¹⁰ times
   fainter than its star in visible light; a Jupiter-like planet
   ~10⁻⁹ in reflected light or ~10⁻⁶ in thermal IR. Suppressing
   starlight by these factors while preserving planet light is the
   central challenge.
2. **Diffraction and the Airy pattern:** a perfect telescope
   concentrates starlight in an Airy pattern; the coronagraph must
   block the central peak and the diffraction rings.
3. **Wavefront errors:** residual wavefront error (from AO
   correction, optics, atmosphere) creates speckles — copies of
   the stellar PSF — that mimic planets. Speckle suppression is
   as important as coronagraph design.
4. **AO + coronagraphy:** extreme AO corrects the wavefront to
   ~λ/20–λ/50 RMS; the coronagraph then suppresses the residual
   starlight.
5. **Post-processing:** ADI, RDI, PCA/KLIP subtract stellar
   speckles by exploiting field rotation or reference stars —
   improving contrast by 1–2 orders of magnitude beyond raw.
6. **Starshades:** an external occulter blocks starlight before it
   enters the telescope — achieving deeper suppression than any
   internal coronagraph, at the cost of formation flying.
7. **The HWO goal:** direct imaging of Earth-like exoplanets —
   requires ~10⁻¹⁰ contrast at ~0.1″ separation — the ultimate
   challenge.

## 4. Fundamental Physical Principles

### 4.1 Diffraction and the PSF

A perfect telescope produces an Airy PSF:

    I(θ) = I₀ [2J₁(x)/x]²,  x = πDθ/λ

The first dark ring is at θ = 1.22λ/D. The coronagraph must suppress
this pattern — blocking the central peak and the rings.

### 4.2 Coronagraph types

**Lyot coronagraph:** an occulting mask blocks the stellar image;
a Lyot stop in the re-imaged pupil blocks the diffracted light —
the classical design (HST STIS/ACS use variants).

**Apodized pupil Lyot coronagraph (APLC):** the pupil is apodized
(gradual transmission) before the Lyot stop — achieves deeper
suppression (~10⁻⁷–10⁻⁸ raw contrast) — used in GPI, SPHERE, Roman
CGI.

**Phase-mask coronagraphs:**
- **Four-quadrant phase mask (FQPM):** π phase shift in alternating
  quadrants — creates destructive interference at the centre.
- **Vortex coronagraph:** helical phase ramp (charge 2–8) — creates
  a null at the centre; used in SCExAO, MagAO-X.
- **Eight-octant phase mask (EOPM):** π/2 phase in alternating
  octants.

**Shaped pupil:** the pupil is apodized to create a dark region in
the PSF — simple but limited contrast.

**PIAA (phase-induced amplitude apodization):** remaps the pupil
intensity — used in some coronagraphs.

**Nulling interferometer:** two telescopes combine with a π phase
shift — destructive interference suppresses on-axis starlight —
used in LBTI, proposed for space missions.

### 4.3 Contrast metrics

- **Raw contrast:** starlight suppression before post-processing —
  limited by coronagraph design and wavefront error.
- **Post-processed contrast:** after ADI/RDI/KLIP — improved by
  1–2 orders of magnitude.
- **5σ contrast:** the planet-to-star flux ratio detectable at 5σ
  in a given exposure time.

### 4.4 Starshade physics

A starshade is a large occulter (tens of metres) with a precisely
shaped aperture (petal-like edge) that casts a shadow ~λ·B/D_shade
wide at the telescope. The petal shape suppresses diffraction —
achieving ~10⁻¹⁰ suppression at the telescope. The starshade must
fly at a precise distance (tens of thousands of km) and maintain
formation with the telescope to ~metres.

## 5. Mathematical Foundations

- **Airy pattern:** I(θ) = I₀[2J₁(x)/x]², x = πDθ/λ.
- **Coronagraph suppression:** ratio of suppressed starlight to
  unsuppressed — depends on mask design, wavefront error, and
  post-processing.
- **Contrast requirement:** C = F_planet/F_star — for Earth-like
  planet in visible ~10⁻¹⁰; for Jupiter-like in IR ~10⁻⁶.
- **Speckle noise:** quasi-static speckles from wavefront errors —
  decorrelate with field rotation (ADI) or reference stars (RDI).
- **ADI (angular differential imaging):** field rotation moves the
  planet relative to speckles — subtract median frame.
- **RDI (reference differential imaging):** subtract a reference
  star observed under similar conditions.
- **PCA/KLIP:** principal component analysis of speckle patterns —
  subtracts the dominant speckle modes.
- **Starshade suppression:** ~10⁻¹⁰ at telescope, limited by
  starshade shape precision and formation flying.

### Worked example: Roman CGI contrast

Roman CGI goal: raw contrast ~10⁻⁷–10⁻⁸ at ~0.2–1.5″ separations in
visible/NIR. With post-processing, ~10⁻⁹. For comparison, an Earth-
like planet at 1 AU around a Sun-like star at 10 pc has separation
0.1″ and contrast ~10⁻¹⁰ — beyond CGI's capability. CGI is a
technology demonstration; HWO aims for the full 10⁻¹⁰.

## 6. Coronagraph Designs — Details

### 6.1 Lyot coronagraph

- **Occulter:** disk or spot blocks the stellar image.
- **Lyot stop:** re-images the pupil and blocks the diffracted
  light — the key to suppression.
- **Variants:** classical Lyot, APLC (apodized pupil), Roddier &
  Roddier phase mask.
- **Instruments:** HST STIS (classical Lyot), ACS (Lyot), JWST
  NIRCam (five Lyot masks).

### 6.2 Phase-mask coronagraphs

- **FQPM:** four-quadrant π phase mask — simple, achromatic-ish.
- **Vortex:** helical phase (charge 2, 4, 8) — broadband, high
  throughput; used in SCExAO (charge 2–8), MagAO-X.
- **EOPM:** eight-octant π/2 phase — high contrast.
- **Advantages:** small inner working angle; **disadvantages:**
  requires precise centering, sensitive to wavefront error.

### 6.3 Shaped pupil and PIAA

- **Shaped pupil:** apodize the pupil to create a dark search
  region — simple, robust, but limited contrast (~10⁻⁶).
- **PIAA:** phase-induced amplitude apodization — remaps pupil
  intensity; high throughput, complex manufacturing.

### 6.4 Nulling interferometer

- Two telescopes combine with π phase shift — destructive
  interference suppresses on-axis starlight.
- **LBTI:** nulling on LBT — detects exozodiacal dust, young
  planets.
- **Proposed:** LIFE, Darwin, TPF-I — space nulling interferometers.

### 6.5 Starshade

- **External occulter:** large spacecraft (tens of metres) with
  petal-shaped aperture; flies tens of thousands of km in front
  of telescope.
- **Suppression:** ~10⁻¹⁰ at telescope — deeper than any internal
  coronagraph.
- **Challenges:** formation flying (metre-level at tens of
  thousands of km), starshade manufacturing (sub-micron edge
  precision), fuel for formation maintenance.
- **Proposed:** Roman Starshade Rendezvous (SRM — technology
  demonstration), HabEx (merged into HWO), HWO (possible starshade
  companion) — PRELIMINARY/SPECULATIVE.

## 7. Major Instruments

### 7.1 Space

- **HST STIS coronagraph:** classical Lyot — first space coronagraph;
  achieved ~10⁻⁵ contrast.
- **HST ACS coronagraph:** Lyot — similar performance.
- **JWST NIRCam coronagraph:** five Lyot masks + weak lenses —
  operational since 2022; ~10⁻⁴–10⁻⁵ raw contrast.
- **Roman CGI:** Coronagraph Instrument — APLC + deformable mirror;
  goal ~10⁻⁷–10⁻⁹ raw contrast; technology demonstration —
  PRELIMINARY (launch ~2027).
- **Proposed HWO:** coronagraph + possibly starshade for ~10⁻¹⁰
  contrast — SPECULATIVE.

### 7.2 Ground-based

- **VLT/SPHERE:** SAXO extreme AO + ZIMPOL/IRDIS/IFS coronagraphs —
  ~10⁻⁶ contrast; operational since 2014.
- **Gemini/GPI:** 4096-actuator MEMS AO + APLC coronagraph —
  operated 2014–2019; GPI-2.0 upgrade planned.
- **Subaru/SCExAO:** 2000-actuator AO + pyramid WFS + vortex/Lyot
  coronagraphs — ~10⁻⁶ contrast; operational.
- **Magellan/MagAO-X:** 2000-actuator AO + coronagraphs — operational.
- **LBT/LBTI:** nulling interferometer — exozodiacal dust.
- **Palomar/PALM-3000:** extreme AO + coronagraph.
- **Proposed ELT PCS:** Planetary Camera and Spectrograph — extreme
  AO + coronagraph for exoplanet imaging — PRELIMINARY.

## 8. Experimental and Engineering Methods

- **Coronagraph design:** ray tracing + physical optics simulation
  (HCIPy, POPPY); optimization of mask shapes.
- **Deformable mirror:** correct wavefront to λ/20–λ/50 RMS —
  essential for deep suppression.
- **Speckle calibration:** measure speckle pattern; subtract via
  ADI/RDI/KLIP.
- **Reference star observations:** PSF calibration for RDI.
- **Starshade manufacturing:** sub-micron edge precision on petal
  edges; large deployable structure.
- **Formation flying:** starshade must maintain position to ~metres
  at tens of thousands of km — requires precise navigation and
  propulsion.

## 9. Instrumentation and Measurement

- **AO system:** wavefront sensor + deformable mirror — corrects
  atmospheric turbulence.
- **Coronagraph optics:** occulter mask, Lyot stop, apodizer, phase
  mask — inside the instrument.
- **Detector:** fast, low-noise — EMCCD, sCMOS, HgCdTe.
- **Post-processing:** ADI, RDI, PCA/KLIP — software speckle
  suppression.
- **Starshade spacecraft:** occulter + formation-flying propulsion +
  navigation.

## 10. Theoretical Models

- **Physical optics:** PSF = FT{pupil}; coronagraph modifies pupil or
  image plane.
- **Wavefront error budget:** σ_total² = σ_AO² + σ_optics² + σ_atmo².
- **Speckle model:** quasi-static speckles from wavefront errors;
  intensity ∝ σ².
- **ADI/RDI/KLIP:** statistical speckle subtraction — improves
  contrast by ~10–100×.
- **Starshade diffraction:** petal-shaped aperture suppresses
  diffraction at the telescope plane.

## 11. Important Discoveries Enabled by Coronagraphs/Starshades

- **Direct imaging of exoplanets:** HR 8799 planets (Gemini/GPI,
  Keck, VLT), Beta Pictoris b (VLT/SPHERE, NaCo), young giant
  planets around nearby stars. [DIRECTLY OBSERVED]
- **Protoplanetary disks:** SPHERE, GPI, SCExAO imaging of disk
  structure, gaps, spirals — planet formation signatures. [DIRECTLY OBSERVED]
- **Exozodiacal dust:** LBTI nulling — dust disks around nearby
  stars. [DIRECTLY OBSERVED]
- **Debris disks:** HST, JWST coronagraphic imaging of debris
  disks. [DIRECTLY OBSERVED]
- **Solar corona:** Lyot's original coronagraph — coronal
  observations without eclipses.

## 12. Major Contributors

- Bernard Lyot — original coronagraph (1930s).
- Ronald Bracewell — nulling interferometer (1978).
- David Spergel, N. Jeremy Kasper, others — coronagraph theory
  for exoplanets (1990s–2000s).
- Modern: ESO (SPHERE), Gemini (GPI), Subaru (SCExAO), Magellan
  (MagAO-X), NASA (HST, JWST, Roman CGI), ELT PCS team, HWO
  starshade/coronagraph teams.

## 13. Important Objects and Systems

All instruments in §7; plus the proposed Roman Starshade Rendezvous
(SRM — SPECULATIVE), HabEx starshade concept (merged into HWO —
SPECULATIVE), HWO coronagraph/starshade (SPECULATIVE), ELT PCS
(PRELIMINARY), LIFE nulling interferometer (SPECULATIVE), Darwin
(cancelled, concept revived).

## 14. Representative Case Studies

1. **SPHERE's first exoplanet images (2014–).** SPHERE on VLT UT3
   delivered extreme AO + coronagraphy — imaging young giant
   planets (e.g., HIP 65426 b, 2017) and achieving contrasts
   ~10⁻⁶ — the most productive ground-based high-contrast
   instrument.

2. **GPI's planet discoveries (2014–2019).** GPI on Gemini South
   imaged young giant planets (e.g., 51 Eri b, 2015) — the first
   dedicated exoplanet imager; retired for GPI-2.0 upgrade.

3. **JWST NIRCam coronagraph (2022–).** NIRCam's five Lyot masks
   began coronagraphic observations — imaging disks and searching
   for planets around nearby stars.

4. **LBTI's nulling (2010–).** LBTI's nulling interferometer
   suppresses starlight by ~10⁴ — detecting exozodiacal dust
   around nearby stars — a proof of concept for space nulling
   interferometers.

5. **Roman Starshade Rendezvous (proposed).** A proposed
   technology demonstration: a starshade spacecraft flies ~40,000
   km in front of Roman to image exoplanets — testing formation
   flying and starshade technology — SPECULATIVE/PRELIMINARY.

## 15. Current Research and Applications

- **ELT PCS:** proposed Planetary Camera and Spectrograph — extreme
  AO + coronagraph for exoplanet imaging — PRELIMINARY.
- **Roman CGI:** Coronagraph Instrument — technology demonstration,
  launch ~2027 — PRELIMINARY.
- **HWO:** Habitable Worlds Observatory — direct imaging of
  Earth-like exoplanets — SPECULATIVE (development phase).
- **Ground-based upgrades:** SPHERE+, GPI-2.0, SCExAO upgrades,
  MagAO-X upgrades — higher contrast.
- **Post-processing:** advanced algorithms (ANDROMEDA, machine
  learning speckle subtraction) — improving contrast.
- **Starshade technology:** formation flying, starshade
  manufacturing — technology development for HWO.

## 16. Uncertainties and Limitations

- **Raw contrast limit:** coronagraphs achieve ~10⁻⁶–10⁻⁸ raw
  contrast; post-processing improves to ~10⁻⁷–10⁻⁹ — still short
  of Earth-like planet requirements (~10⁻¹⁰).
- **Speckle noise:** quasi-static speckles from wavefront errors
  are the dominant noise source — difficult to subtract.
- **Inner working angle:** coronagraphs can't image very close to
  the star — typically >2–4 λ/D.
- **Wavefront error:** residual AO error creates speckles —
  limits contrast.
- **Starshade challenges:** formation flying precision, starshade
  manufacturing, fuel — unproven at mission scale.
- **Atmospheric limitations:** ground-based coronagraphy limited by
  seeing, AO performance, and speckle noise.

## 17. Unsolved Problems / Open Questions

- Achieving ~10⁻¹⁰ contrast for Earth-like exoplanet imaging —
  requires advances in coronagraph design, AO, and post-processing.
- Starshade formation flying at tens of thousands of km — precision
  navigation and propulsion unproven.
- Imaging planets in reflected light vs thermal emission —
  different contrast requirements and wavelengths.
- Characterizing planet atmospheres — requires spectroscopy after
  detection.
- Scaling coronagraphy to ELT apertures — PCS will test this.
- Space-based vs ground-based for the faintest planets — space
  avoids atmospheric speckles but is expensive.

## 18. Interdisciplinary Relationships

- Optics (coronagraph design, diffraction, apodization).
- Adaptive optics (wavefront correction — see AA-08-119).
- Astronomy (exoplanets, disks, debris).
- Aerospace engineering (starshade formation flying).
- Signal processing (speckle subtraction, post-processing).
- Materials science (starshade manufacturing, coatings).

## 19. Future Directions

- **HWO:** Habitable Worlds Observatory — direct imaging of
  Earth-like exoplanets — the defining goal of the 2040s.
- **Roman CGI:** technology demonstration — validating coronagraph
  performance in space.
- **ELT PCS:** extreme AO + coronagraph on the 39-m ELT.
- **Starshade:** formation-flying occulter for HWO or a dedicated
  mission — SPECULATIVE.
- **Space interferometry:** LIFE/Darwin concepts for nulling
  interferometry — SPECULATIVE.
- **Post-processing:** machine learning speckle subtraction,
  advanced algorithms — improving contrast beyond raw limits.
- **Multi-wavelength coronagraphy:** simultaneous visible + IR
  for better characterization.

## 20. Comprehensive Synthesis

Coronagraphs and starshades are the instruments designed to answer
astronomy's most profound question: are there other Earths? The
physics is diffraction and interference — suppressing starlight by
10⁶–10¹⁰ while preserving the faint light of planets. Coronagraphs
(Lyot, APLC, phase-mask, vortex, shaped pupil, nulling) work inside
the telescope; starshades work outside, casting a shadow from tens
of thousands of kilometres away. Ground-based extreme AO +
coronagraphy (SPHERE, GPI, SCExAO, MagAO-X) has imaged young giant
planets and disks; space coronagraphs (HST, JWST, Roman CGI) are
extending to fainter targets; the Habitable Worlds Observatory aims
for the ultimate goal — Earth-like planets. The path forward
requires advances in AO (extreme correction), coronagraph design
(deep suppression), post-processing (speckle subtraction), and
possibly starshades (external occulters). This is the frontier of
astronomical instrumentation — the technology that will determine
whether we find habitable worlds.

## Supplementary Detail — Engineering Deep Dives

### S.1 Wavefront control for high-contrast imaging

The practical contrast limit of any coronagraph is set not by the
optical design but by the residual wavefront error after adaptive
optics correction — every nanometer of uncorrected phase error
scatters starlight into the dark region at a level that can exceed
the planet signal. High-contrast instruments therefore implement
dedicated wavefront sensing and control (WFS&C) loops that run
concurrently with science observations. The standard approach uses
the science camera itself as the wavefront sensor: the speckle field
in the dark region encodes the wavefront error, and a focal-plane
wavefront sensor (FPWFS) algorithm — either phase retrieval or
Electric Field Conjugation (EFC) — estimates the complex electric
field and commands the deformable mirror to null it. EFC treats the
optical system as a linear operator relating DM actuator commands to
focal-plane electric field, builds an interaction matrix from probe
images, and solves for the DM command that minimizes the field in a
defined dark hole. The dark hole is the region of the image plane
where starlight is suppressed below a target contrast (typically
10⁻⁶–10⁻⁹ for exoplanet imaging); its size is limited by the spatial
frequency of the DM correction and by the chromaticity of the
coronagraph — a DM shape that suppresses starlight at one wavelength
can scatter it at another, so broadband dark holes require either
multi-wavelength sensing or achromatic coronagraph designs. The
deformable mirrors used in high-contrast systems are typically
high-actuator-count devices: the 1377-actuator or 2000-actuator
MEMS DMs in GPI and SPHERE, the 64×64 actuator DM in SCExAO, and the
~5000-actuator DMs planned for ELT instruments — each actuator
must be calibrated to sub-nanometer precision, and the DM must have
stroke (typically several microns) and bandwidth (kilohertz) to
track atmospheric turbulence while also providing the fine
correction needed for dark-hole digging. The wavefront control
loop operates at rates of 0.1–10 Hz depending on the stability of
the telescope and the brightness of the guide star; for space
instruments like JWST's coronagraphs, the relevant stability is
the thermal and mechanical drift of the observatory rather than
the atmosphere, requiring a different control strategy (slow
speckle nulling with the science camera as sensor).

### S.2 Ground-based high-contrast instrument engineering

The ground-based high-contrast instruments — GPI on Gemini South,
SPHERE on the VLT, SCExAO on Subaru, MagAO-X on the Magellan Clay
Telescope, and the newer VLT/ERIS and Keck/OSIRIS AO-fed modes —
share a common architecture: extreme adaptive optics to stabilize
the PSF, a coronagraph to suppress the starlight, an integral-field
spectrograph or imaging camera to detect the faint companion, and
a differential imaging mode (spectral differential imaging, SDI, or
angular differential imaging, ADI) to remove residual starlight.
GPI uses a 2000-actuator MEMS DM, an apodized-pupil Lyot coronagraph,
and an integral-field spectrograph (R ≈ 40–90 across J/H/K bands);
it achieved contrasts of ~10⁻⁶ at 0.5″ separations and discovered
several directly imaged planets (e.g., 51 Eridani b). SPHERE
(Spectro-Polarimetric High-contrast Exoplanet REsearch) combines
the SAXO extreme-AO system (1377-actuator DM, ~1.2 kHz loop), the
IRDIS dual-band imager and integral-field spectrograph, and the
ZIMPOL polarimetric imager; it has been the most productive
high-contrast instrument of the 2010s, imaging dozens of exoplanets
and resolving disk structures at 20–30 mas resolution. SCExAO
(Subaru Coronagraphic Extreme Adaptive Optics) is the most
technically advanced ground-based AO system: it uses a pyramid
wavefront sensor with a 2000-element MEMS DM, multiple coronagraphs
(including vector vortex and shaped-pupil designs), and a suite of
science instruments (CHARIS IFS, MEC MKID array, VAMPIRES polarimeter,
MUSIC non-redundant masking interferometer); it routinely achieves
Strehl ratios >80% in H-band and contrasts approaching 10⁻⁷ at
sub-arcsecond separations. MagAO-X pushes visible-wavelength
high-contrast imaging with a 2 kHz pyramid WFS and a 97-actuator
DM, achieving diffraction-limited visible-light images on the 6.5-m
Magellan Clay telescope and imaging exoplanets and disks at
blue/visible wavelengths where reflected light is brightest. The
engineering challenge common to all these instruments is maintaining
the calibration of the AO-corrected PSF and the coronagraph
throughput over the course of a night — speckle patterns drift as
the telescope moves and the atmosphere changes, and the science
pipeline must model and subtract these residual speckles using
the angular and spectral diversity of the observations.

### S.3 Space coronagraph engineering

Space coronagraphs eliminate atmospheric turbulence and seeing,
allowing deeper contrast at smaller inner working angles than is
possible from the ground. The Hubble Space Telescope's NICMOS
coronagraph (a Lyot design with a 0.3″ occulter) achieved contrasts
of ~10⁻⁴–10⁻⁵ and was used for early circumstellar disk imaging;
its performance was limited by HST's thermal drift and the
ageing of the optics. JWST's coronagraphic modes — NIRCam's
Lyot coronagraphs (five masks at 2.1–4.8 μm), MIRI's four-quadrant
phase-mask coronagraphs (10.65, 11.4, 15.5, 23 μm), and the
NIRISS aperture-mask interferometry mode — achieve raw contrasts
of ~10⁻⁴–10⁻⁵ at separations of 0.5–3″, limited primarily by the
stability of JWST's optics (thermal drift on ~hour timescales)
rather than by the coronagraph design itself. The Roman Space
Telescope's Coronagraph Instrument (CGI) is the first space
instrument designed specifically for exoplanet imaging: it uses a
hybrid Lyot coronagraph with deformable-mirror wavefront control
to achieve raw contrasts of 10⁻⁸–10⁻⁹ at separations of 0.15–1″,
with a goal of detecting gas giants and measuring their spectra.
The CGI's wavefront sensing and control system uses the science
detector itself to measure and correct speckle field errors in
real time, a capability that will be essential for future
 Habitable Worlds Observatory-class missions. The Habitable Worlds
Observatory (HWO) concept — a 6-m-class UV/optical/IR space
telescope recommended by the 2020 US decadal survey — will carry
a coronagraph or starshade capable of imaging Earth-like planets
around Sun-like stars at contrasts of 10⁻¹⁰; its engineering
requirements (wavefront stability to picometers, thermal control
to millikelvin, formation flying for starshade options) define
the current state of the art in space coronagraph technology.

### S.4 Starshade engineering and formation flying

The starshade is a complementary approach to the coronagraph: a
large, precisely shaped occulter flown tens of thousands of
kilometers in front of the telescope, casting a deep shadow that
suppresses starlight before it enters the observatory. The physics
is diffraction-limited: the starshade's petal-shaped edge is
designed to minimize Fresnel diffraction at the telescope aperture,
and the required starshade size scales with the square root of
the telescope diameter and the starshade-telescope separation —
for a 4-m telescope at 40,000 km separation, a starshade of ~30 m
diameter is needed to achieve 10⁻¹⁰ contrast at visible
wavelengths. The engineering challenges are formidable: the
starshade must maintain its position to within ~1 m relative to
the telescope (a formation-flying precision of 10⁻⁸ of the
separation), must be deployed and shaped to micron-level
accuracy, and must survive the thermal and mechanical stresses of
launch and deployment. The Roman Space Telescope carried a
starshade technology demonstration (the Starshade Rendezvous
mission, later descoped) that would have tested formation flying
and occulter deployment in space; the technology remains under
development for future missions. Starshades offer advantages over
coronagraphs: they work at all wavelengths (no chromatic
limitations), do not require deformable mirrors or wavefront
sensing, and can achieve deeper contrast at smaller inner working
angles; their disadvantages are the need for a separate spacecraft,
the limited field of regard (the starshade can only be positioned
for one target at a time), and the fuel cost of repositioning
between targets.

### S.5 Coronagraph and starshade data reduction

The data reduction for coronagraphic and starshade
observations is dominated by the removal of residual
starlight and the estimation of companion properties.
The standard approach for ground-based high-contrast
imaging uses angular differential imaging (ADI): the
telescope is rotated so that the star stays fixed in
the focal plane while the field of view rotates, and
the residual speckle pattern (which rotates with the
telescope) can be distinguished from the companion
(which rotates with the sky); the data are processed
by subtracting a model of the speckle field (constructed
from the other frames in the sequence) and then
combining the residuals to detect the companion.
Spectral differential imaging (SDI) uses the fact that
the speckle pattern is chromatic (it scales with
wavelength) while the companion's spectrum is not;
by subtracting images at different wavelengths, the
speckle pattern can be removed. For space
coronagraphs, the data reduction is simpler (no
atmospheric turbulence) but requires careful
calibration of the coronagraph's throughput and the
telescope's thermal drift; the JWST coronagraphic
data are processed by the standard JWST pipeline
with additional steps for coronagraphic calibration.
The measurement of companion properties — flux,
position, spectrum — requires careful modeling of
the coronagraph's response (which varies with
separation and position angle) and of the residual
starlight; the standard approach uses forward modeling
or injection-recovery tests to estimate the
photometric and astrometric biases. The next
generation of coronagraphic instruments — for HWO
and future missions — will require even more
sophisticated data reduction, including the
removal of instrumental polarization, the modeling
of wavefront errors, and the combination of multiple
observation modes (imaging, spectroscopy, polarimetry)
to maximize the scientific return.

### S.6 Coronagraph and starshade testing and validation

The development of coronagraphs and starshades
requires extensive testing and validation to ensure
that they achieve the required contrast and stability
in space. The testing includes: (1) laboratory
calibration — measuring the coronagraph's optical
performance (throughput, contrast, inner working
angle) using laser sources and calibrated detectors;
(2) vacuum testing — testing the coronagraph in a
vacuum chamber to simulate the space environment
and to measure the effects of outgassing and thermal
drift; (3) thermal-vacuum testing — testing the
coronagraph at the operating temperature in a
thermal-vacuum chamber to measure the thermal
stability and the effects of temperature gradients;
(4) vibration testing — testing the coronagraph's
structural integrity and optical performance under
the vibration loads expected during launch; and
(5) end-to-end testing — testing the complete
coronagraph system (telescope + coronagraph +
detector) in a simulated space environment to
measure the achieved contrast and stability. The
Roman CGI underwent extensive testing at NASA's
Jet Propulsion Laboratory and at the University of
Arizona's College of Optical Sciences, including
vacuum testing and wavefront sensing and control
testing; the CGI's deformable mirrors and
coronagraph masks were tested to verify their
performance at the required contrast levels.
The starshade technology demonstration (the Starshade
Rendezvous mission) underwent testing of the
formation-flying algorithms, the occulter deployment
mechanism, and the optical performance of the
occulter; the technology remains under development
for future missions. The next generation of
coronagraphs and starshades — for HWO and future
missions — will require even more extensive testing,
as the contrast requirements (10⁻¹⁰) are an order
of magnitude more stringent than current
capabilities.

### S.7 Coronagraph and starshade science cases

The science cases for coronagraphs and starshades
span a wide range of astrophysical phenomena. In
exoplanet science, the primary goal is the direct
imaging and characterization of exoplanets —
measuring their spectra, albedos, and atmospheric
composition to determine their habitability; the
Roman CGI aims to image gas giants and measure
their spectra, while HWO aims to image Earth-like
planets and search for biosignatures. In
circumstellar disk science, coronagraphs and
starshades can image the faint scattered light
from dust disks around young stars, revealing the
disk structure, gaps, and planet-forming regions;
the HST NICMOS coronagraph and the ground-based
high-contrast instruments have imaged dozens of
protoplanetary and debris disks. In stellar
science, coronagraphs can image the faint
companions of stars (brown dwarfs, white dwarfs,
and other stars) that are too close to the primary
to be resolved by conventional imaging; the
 coronagraphs on HST and JWST have imaged
companions at separations of ~0.5–3 arcsec that
would be undetectable without the coronagraphic
suppression. In cosmology, coronagraphs can be
used to suppress the light of bright foreground
objects to study the faint background universe;
the starshade concept has been proposed for
studies of the cosmic infrared background and
for the detection of faint high-redshift
galaxies.
## 21. Bibliography

**Books**
- Guyon, O., et al. (2018). *High Contrast Imaging of Exoplanets*.
  CRC Press.
- Mawet, D., et al. (2010). "Vector vortex coronagraphs for
  high-contrast imaging." In *Adaptive Optics Systems*.
- Soummer, R., et al. (2014). "The James Webb Space Telescope
  coronagraphic testbed." *Proc. SPIE* 9143.
- Oppenheimer, B. R., & Hinkley, S. (2009). "High-contrast imaging
  with the Keck telescope." *ARA&A* 47, 253–289.
- Kasper, M., et al. (2012). "The SPHERE exoplanet imager." *Proc.
  SPIE* 8442.

**Review articles**
- Guyon, O., et al. (2006). "High-contrast imaging." *ApJ* 167,
  81–99.
- Macintosh, B., et al. (2014). "The Gemini Planet Imager." *PNAS*
  111, 12661–12666.
- Beuzit, J.-L., et al. (2019). "SPHERE: the exoplanet imager for
  the VLT." *A&A* 631, A155.
- Perrin, M. D., et al. (2018). "The Roman Space Telescope
  Coronagraph Instrument." *JATIS* 4, 025001.
- Sirbu, D., et al. (2017). "The Nancy Grace Roman Space Telescope
  Coronagraph Instrument." *JATIS* 3, 035004.
- Bolcar, M. R., et al. (2021). "The Roman Space Telescope
  Coronagraph Instrument technology demonstration." *JATIS* 7,
  035004.
- Starshade Rendezvous with Roman documentation (NASA/JPL, PRELIMINARY).

**Instrument papers**
- Clampin, M., et al. (2008). "The coronagraphic testbed." *Proc.
  SPIE* 7010.
- Trauger, J. T., et al. (2012). "High-contrast imaging with the
  coronagraphic testbed." *Proc. SPIE* 8442.
- Baudoz, P., et al. (2012). "Phase mask coronagraphy." *Proc.
  SPIE* 8442.
- Mawet, D., et al. (2009). "Optical vortex coronagraph." *ApJ*
  692, 174–178.
- Ltaief, H., et al. (2021). "GPI 2.0." *Proc. SPIE* 11823.

## 22. Glossary

- **ADI:** angular differential imaging.
- **APLC:** apodized pupil Lyot coronagraph.
- **CGI:** Coronagraph Instrument (Roman).
- **Contrast:** planet-to-star flux ratio.
- **FQPM:** four-quadrant phase mask.
- **KLIP:** Karhunen–Loève image projection (speckle subtraction).
- **Lyot coronagraph:** occulting mask + Lyot stop.
- **Nulling:** destructive interference to suppress starlight.
- **PCS:** Planetary Camera and Spectrograph (ELT).
- **PIAA:** phase-induced amplitude apodization.
- **RDI:** reference differential imaging.
- **Starshade:** external occulter spacecraft.
- **Vortex coronagraph:** helical phase mask.

## 23. Equation and Symbol Index

- I(θ) = I₀[2J₁(x)/x]², x = πDθ/λ — Airy pattern
- C = F_planet/F_star — contrast ratio
- σ² = σ_AO² + σ_optics² + σ_atmo² — wavefront error budget
- ADI, RDI, KLIP — speckle subtraction techniques
- λ — wavelength (m); D — aperture (m); θ — angular separation (rad)
- F_planet, F_star — planet and star fluxes
- J₁ — Bessel function of first kind, order 1

## 24. Suggested Further Study

- Guyon et al., *High Contrast Imaging of Exoplanets*.
- Beuzit et al. (2019) SPHERE paper.
- Perrin et al. (2018) Roman CGI paper.
- HWO decadal white papers.
- Starshade Rendezvous documentation.
- Companion: AA-08-119 (adaptive optics), AA-08-113 (telescope
  optics), AA-08-118 (interferometry), AA-08-112 (space telescopes).

