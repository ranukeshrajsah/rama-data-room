---
domain_id: AA-08-119
title: Adaptive Optics Systems
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/adaptive_optics_systems.md
document_type: document
last_reviewed: 2026-11-24
---

# Adaptive Optics Systems

## Abstract

Adaptive optics (AO) measures and corrects the wavefront distortion
caused by atmospheric turbulence — and, in some cases, by telescope
optics — in real time, restoring diffraction-limited imaging from the
ground. It is the enabling technology for the largest telescopes
(VLT, Keck, Subaru, Gemini, ELT, TMT, GMT) and for high-contrast
imaging of exoplanets (SPHERE, GPI, SCExAO, MagAO-X). This treatise
covers the physics of atmospheric turbulence (Fried parameter r₀,
seeing, coherence time), wavefront sensing (Shack–Hartmann, pyramid,
curvature), deformable mirrors (piezo, MEMS, bimorph), guide stars
(natural and laser), correction modes (SCAO, MCAO, GLAO, LTAO,
extreme AO), the major AO systems on 8–10 m telescopes and their
instruments, AO for interferometry, and the AO systems planned for
the ELT/TMT/GMT generation. Companion treatises:
AA-08-113 (telescope optics), AA-08-110 (reflecting telescopes),
AA-08-118 (interferometry), AA-08-120 (coronagraphs),
AA-08-124 (observatory engineering).

**Keywords:** adaptive optics, atmospheric turbulence, Fried parameter,
r₀, seeing, Strehl ratio, wavefront sensor, Shack–Hartmann, pyramid
WFS, deformable mirror, laser guide star, sodium layer, natural guide
star, MCAO, GLAO, LTAO, extreme AO, XAO, ELT, MAORY, HARMONI,
NFIRAOS, SPHERE, GPI, SCExAO, MagAO-X.

## 1. Definition and Scope

Adaptive optics is a real-time feedback system that measures the
wavefront error introduced by the atmosphere (and optionally by the
telescope optics) and corrects it using a deformable mirror, restoring
near-diffraction-limited imaging. In scope:

- atmospheric turbulence physics: Fried parameter r₀, coherence time
  τ₀, isoplanatic angle θ₀, seeing;
- wavefront sensors: Shack–Hartmann, pyramid, curvature, interfero-
  metric, focal-plane;
- deformable mirrors: piezo-stack, MEMS, bimorph, segmented;
- guide stars: natural guide stars (NGS), laser guide stars (LGS —
  sodium and Rayleigh);
- AO modes: SCAO, MCAO, GLAO, LTAO, MOAO, XAO;
- major AO systems: VLT AOF (SPHERE SAXO, MUSE GALACSI, ERIS,
  HARMONI LTAO), Keck AO (NGS + LGS), Gemini GPI/GPI-2.0, Subaru
  AO188+SCExAO, LBT AO, MagAO/MagAO-X;
- AO for interferometry;
- AO for ELT/TMT/GMT: MAORY, HARMONI LTAO, NFIRAOS, GMT AO;
- AO-assisted coronagraphy.

## 2. Historical Origins

- **Atmospheric turbulence understood (1950s–):** David Fried's
  work on optical propagation through turbulence (1965–1966) —
  the Fried parameter r₀ quantifies coherence length.
- **Early AO concepts (1970s):** Horace Babcock proposed adaptive
  optics in 1953 ("The possibility of compensating astronomical
  seeing") — the theoretical foundation.
- **First AO systems (1980s–90s):** Come-ON (ESO, 1991), ADONIS
  (ESO, 1996), Hokupa'a (CFHT, 1996), ADONIS on ESO 3.6 m — first
  astronomical AO on large telescopes.
- **Laser guide stars:** first sodium LGS on the Lick 3-m Shane
  telescope (1994); Keck LGS (2001/2009); VLT LGS (2006).
- **Extreme AO (2000s–):** GPI (Gemini, 2014), SPHERE (VLT, 2014),
  SCExAO (Subaru, 2017), MagAO-X (Magellan, 2022) — high-contrast
  exoplanet imaging.
- **Facility AO (2010s–):** VLT AOF (2017) — GALACSI, ERIS, SAXO as
  facility AO; Keck AO upgrade; Gemini GPI-2.0.
- **ELT generation:** MAORY (ELT MCAO), HARMONI LTAO (ELT), NFIRAOS
  (TMT), GMT AO — multi-thousand-actuator systems for 30–40 m
  telescopes.

## 3. Development of Scientific Understanding

1. **Turbulence physics:** Kolmogorov turbulence creates a spectrum
   of phase distortions; r₀ (~10–20 cm at good sites) sets the
   coherence length — the effective aperture of a seeing-limited
   telescope is r₀, not D.
2. **Wavefront sensing:** measure the wavefront slope/curvature with
   a sensor; reconstruct the phase; command the DM.
3. **Deformable mirrors:** physical surfaces that change shape at
   kHz rates to cancel the measured wavefront.
4. **Guide stars:** natural (bright star near target) or laser
   (artificial star at ~90 km sodium layer or ~10–20 km Rayleigh).
5. **Tomography:** multiple LGS probe different parts of the
   turbulence → reconstruct the 3D turbulence → correct over a
   wide field (MCAO).
6. **Extreme AO:** very high actuator counts + fast loops for
   high-contrast imaging (coronagraphy).
7. **Facility AO:** AO as a facility instrument serving multiple
   science instruments (VLT AOF, ELT MAORY).

## 4. Fundamental Physical Principles

### 4.1 Atmospheric turbulence

Kolmogorov turbulence produces phase distortions with structure
function

    D_φ(r) = 6.88 (r/r₀)^{5/3}    (rad²)

where r₀ is the Fried parameter — the aperture diameter over which
the wavefront RMS is ~1 rad. Seeing (FWHM of long-exposure PSF):

    seeing ≈ 0.98 λ/r₀  (radians) ≈ 0.98 λ/r₀ × 206265 arcsec

For r₀ = 15 cm at λ = 500 nm: seeing ≈ 0.98×500e-9/0.15 × 206265 ≈
0.67″ — typical good-site seeing.

### 4.2 Strehl ratio

For residual wavefront error σ after AO correction:

    S ≈ exp[−(2πσ/λ)²]

Perfect correction → S = 1; seeing-limited → S ~ (r₀/D)² for D ≫ r₀.
Good AO delivers S ~ 0.3–0.8 in the near-IR.

### 4.3 Coherence time and isoplanatic angle

- **Coherence time** τ₀ ≈ 0.31 r₀/v_wind — the timescale over which
  the wavefront changes; AO must run faster than 1/τ₀ (typically
  hundreds to thousands of Hz).
- **Isoplanatic angle** θ₀ ≈ 0.31 r₀/h — the angular radius over
  which the turbulence is approximately the same; SCAO corrects only
  within θ₀ (~2–3″ in NIR); MCAO extends to arcminutes.

### 4.4 Wavefront reconstruction

The WFS measures slopes (Shack–Hartmann), gradients (curvature), or
focus (pyramid); a reconstructor (matrix or neural network) computes
the DM commands. Modal reconstruction (Zernike modes) or zonal
(actuator-space) methods are used.

### 4.5 Deformable mirror physics

- **Piezo-stack:** PZT actuators push/pull on the mirror back —
  high stroke, moderate bandwidth.
- **MEMS:** microelectromechanical mirrors — thousands of actuators,
  fast, but limited stroke.
- **Bimorph:** two piezo plates bend together — low cost, limited
  stroke.
- **Segmented:** multiple small segments — used for very large DMs
  (e.g., ELT M4 is segmented).

## 5. Mathematical Foundations

- **Fried parameter:** r₀ = [0.423 (2π/λ)² sec ζ ∫ C_n²(h) dh]^{−3/5}
  (m), where C_n² is the refractive index structure constant.
- **Seeing:** seeing ≈ 0.98 λ/r₀ (rad).
- **Strehl:** S ≈ exp[−(2πσ/λ)²].
- **Coherence time:** τ₀ ≈ 0.31 r₀/v (s).
- **Isoplanatic angle:** θ₀ ≈ 0.31 r₀/h (rad).
- **Zernike modes:** orthogonal basis for wavefront over circular
  pupil; AO typically corrects first ~100–1000 modes.
- **DM influence functions:** each actuator produces a local
  deformation; superposition = commanded shape.
- **Noise propagation:** WFS noise → DM command noise → residual
  wavefront error; optimal gain balances correction vs noise.

### Worked example: Keck AO performance

Keck II AO: 349-actuator Xinetics DM (NGS) or 2000-actuator for LGS.
At λ = 2.2 µm (K band), good seeing (r₀ ~ 20 cm), NGS within ~30″:

- Residual wavefront σ ~ 100–200 nm RMS.
- Strehl S ≈ exp[−(2π×150e-9/2.2e-6)²] ≈ exp[−(0.43)²] ≈ exp[−0.18]
  ≈ 0.84 — near diffraction-limited.
- FWHM ≈ λ/D = 2.2e-6/10 ≈ 4.5e-7 rad ≈ 0.09″ — vs seeing ~0.6″.

This is the AO promise: 0.6″ → 0.09″ — a 7× resolution improvement.

## 6. AO Modes — Details

### 6.1 Single conjugate AO (SCAO)

One guide star + one DM — corrects turbulence in one layer; works
within isoplanatic angle (~2–3″). Simplest mode; used on many
telescopes.

### 6.2 Multi-conjugate AO (MCAO)

Multiple LGS at different altitudes + multiple DMs (or one DM with
tomographic reconstruction) — corrects over wide field (arcminutes).
Used in: Gemini MCAO (GeMS, 5 LGS, retired), VLT GALACSI (MUSE WFM),
ELT MAORY, TMT NFIRAOS.

### 6.3 Ground-layer AO (GLAO)

Corrects only the low-altitude turbulence (ground layer) — improves
seeing over wide field (tens of arcminutes) but doesn't reach
diffraction limit; used for wide-field instruments (e.g., proposed
for some survey telescopes).

### 6.4 Laser tomography AO (LTAO)

Multiple LGS + tomographic reconstruction for diffraction-limited
imaging over moderate field — used in HARMONI (ELT), NFIRAOS (TMT).

### 6.5 Multi-object AO (MOAO)

Multiple DMs, one per science target — corrects each target
independently; used in proposed ELT instruments (e.g., MOSAIC?) and
the Giant Magellan AO system.

### 6.6 Extreme AO (XAO)

Very high actuator count (1000–5000+) + fast loop (kHz) +
coronagraph — for high-contrast exoplanet imaging. Examples: SPHERE
SAXO (1370 actuators), GPI (4096 MEMS), SCExAO (2000 actuators +
pyramid WFS), MagAO-X (2000 actuators), Keck LGS+ (upgrade).

## 7. Major AO Systems

### 7.1 VLT AOF (Adaptive Optics Facility)

- **SPHERE/SAXO:** extreme AO for high-contrast imaging — 1370-
  actuator DM, pyramid WFS, SAXO; feeds SPHERE (ZIMPOL, IRDIS,
  IFS) for exoplanet/disk imaging.
- **MUSE/GALACSI:** MCAO for MUSE wide-field mode — 4 LGS + 5 DM
  (or tomographic); diffraction-limited over ~1 arcmin².
- **ERIS:** AO-fed NIR imager/spectrograph — SCAO + LTAO.
- **HARMONI LTAO:** ELT's near-IR integral-field spectrograph with
  laser tomography AO — planned.
- **MAORY:** ELT's MCAO facility — 6 LGS + 2 DMs (or more); feeds
  MICADO, HARMONI, MORFEO?, METIS? (MAORY feeds MICADO and possibly
  others).

### 7.2 Keck AO

- **Keck I/II AO:** NGS + LGS; 349-actuator (NGS) and 2000-actuator
  (LGS) DMs; feeds NIRC2, OSIRIS, NIRES, NIRSPEC, MOSFIRE.
- **Keck LGS+:** upgrade with higher-order AO — PRELIMINARY.
- **KAPA:** Keck All-Sky Precision Adaptive optics? — proposed
  facility AO upgrade — PRELIMINARY.

### 7.3 Gemini

- **GPI (Gemini Planet Imager):** extreme AO + coronagraph — 4096-
  actuator MEMS DM, pyramid WFS, apodized pupil Lyot coronagraph;
  operated 2014–2019; retired for GPI-2.0 upgrade — PRELIMINARY.
- **GPI-2.0:** upgraded GPI — PRELIMINARY.
- **GeMS:** MCAO with 5 LGS — retired.

### 7.4 Subaru

- **AO188 + SCExAO:** facility AO (188 actuators) + extreme AO
  (SCExAO, 2000 actuators, pyramid WFS, multiple coronagraphs —
  vector vortex, Lyot, PIA?) — high-contrast imaging; feeds CHARIS,
  MEC, VAMPIRES, IRCS, FOCUS? — operational.

### 7.5 LBT

- **LBT AO:** single + binocular AO; feeds LBTI (nulling), LUCI,
  MODS, PEPSI.
- **MagAO/MagAO-X:** extreme AO on Magellan Clay — 2000-actuator
  DM, pyramid WFS, coronagraphs; high-contrast imaging.

### 7.6 Other

- **CFHT PUEO:** AO system — retired.
- **Palomar PALM/PALM-3000:** AO + coronagraph.
- **MMT AO, Lick AO, IRTF AO:** smaller telescopes.
- **DKIST:** solar AO — 1600-actuator DM, Shack–Hartmann; solar
  physics.

### 7.7 ELT/TMT/GMT (planned)

- **ELT:** M4 = 2.4 m adaptive mirror with ~5,000+ actuators (6
  petals); MAORY MCAO (6 LGS); HARMONI LTAO; MICADO SCAO? — the
  most complex AO ever.
- **TMT:** NFIRAOS — 2 DMs (~4,500 + ~4,500 actuators? NFIRAOS uses
  a woofer+tweeter design); feeds IRIS, NFIRAOS instruments;
  NFIRAOS+ upgrade planned — PRELIMINARY.
- **GMT:** GMT AO — 7 adaptive secondary mirrors? or AO at the
  Gregorian focus; feeds G-CLEF, GMTIFS, GMTNIRS — PRELIMINARY.

## 8. Experimental and Engineering Methods

- **Wavefront sensing:** Shack–Hartmann (lenslet array → spot
  displacements), pyramid (modulated pyramid → intensity gradients),
  curvature (extra-focal images), interferometric.
- **DM calibration:** influence function measurement, interaction
  matrix, regularization.
- **Reconstructor:** matrix-vector multiply or neural network;
  modal (Zernike) or zonal (actuator) reconstruction.
- **Real-time control:** dedicated hardware (DSP, FPGA, GPU); loop
  rates 100 Hz–10 kHz.
- **LGS:** sodium laser at 589 nm excites Na atoms at ~90 km;
  Rayleigh scattering at ~10–20 km for lower-altitude probing.
- **NGS:** bright star within isoplanatic angle or offset; tip-tilt
  star for faint targets.
- **Photon budget:** WFS needs enough photons for slope measurement —
  limits AO to bright guide stars or LGS.

## 9. Instrumentation and Measurement

- **WFS detectors:** EMCCD, sCMOS, HgCdTe — fast, low-noise.
- **DM:** piezo/MEMS/bimorph — stroke ~µm, bandwidth ~kHz.
- **RTC (real-time controller):** dedicated hardware for the AO
  loop.
- **Science instrument:** behind the DM — sees corrected wavefront.
- **Telemetry:** wavefront error, Strehl, loop performance —
  continuous monitoring.

## 10. Theoretical Models
n
- **Kolmogorov turbulence:** phase structure function D_φ = 6.88(r/r₀)^{5/3}.
- **Strehl:** S ≈ exp[−(2πσ/λ)²].
- **Zernike decomposition:** wavefront expanded in orthogonal modes.
- **Tomographic reconstruction:** multiple WFS measurements → 3D
  turbulence estimate.
- **Noise propagation:** WFS noise → DM command noise → residual
  error; optimal gain balances.
- **Predictive control:** machine learning / Kalman filter to
  anticipate turbulence — emerging technique.

## 11. Important Discoveries Enabled by AO

- **Direct imaging of exoplanets:** SPHERE, GPI, SCExAO, MagAO-X —
  imaged young giant planets (HR 8799, Beta Pic b, etc.). [DIRECTLY OBSERVED]
- **Protoplanetary disks:** AO imaging of disk structure, gaps,
  spirals. [DIRECTLY OBSERVED]
- **Stellar surfaces:** resolved starspots, surface features on
  nearby stars. [DIRECTLY OBSERVED]
- **Galactic center:** AO imaging of Sgr A* region — monitoring
  stellar orbits. [DIRECTLY OBSERVED]
- **AGN:** diffraction-limited imaging of AGN cores.
- **Solar physics:** DKIST AO delivers diffraction-limited solar
  images.

## 12. Major Contributors

- Horace Babcock — AO concept (1953).
- David Fried — turbulence theory (1960s).
- François Roddier — early AO systems (Come-ON, ADONIS).
- Claire Max — Keck AO development.
- Modern: ESO (SPHERE, GALACSI, MAORY, HARMONI), Keck Observatory,
  Gemini (GPI), Subaru (SCExAO), LBT, Magellan (MagAO-X), TMT
  (NFIRAOS), GMT, ESO ELT program.

## 13. Important Objects and Systems

All AO systems in §7; plus instruments they feed (SPHERE/ZIMPOL/
IRDIS/IFS, MUSE, ERIS, HARMONI, MICADO, METIS, GPI, SCExAO/CHARIS/
MEC/VAMPIRES, MagAO-X, OSIRIS, NIRC2, NIRES, NIRSPEC, MOSFIRE, LUCI,
MODS, PEPSI, G-CLEF, GMTIFS, GMTNIRS, IRIS, NFIRAOS instruments);
DKIST AO for solar physics.

## 14. Representative Case Studies

1. **SPHERE's first light and exoplanet imaging (2014–).** SPHERE on
   VLT UT3 delivers extreme AO + coronagraphy — imaging young giant
   planets, disks, and achieving contrasts ~10⁻⁶. One of the most
   productive high-contrast instruments.

2. **GRAVITY's gravity test (2020).** GRAVITY on VLTI tracked the
   star S2 around Sgr A* through pericenter passage — measuring the
   gravitational redshift predicted by general relativity — a
   landmark AO+interferometry result.

3. **SCExAO's pyramid WFS (2017–).** SCExAO on Subaru combines a
   2000-actuator DM with a pyramid wavefront sensor — achieving some
   of the highest Strehl ratios on any telescope (~0.8+ in H band).

4. **Keck LGS (2009–).** Keck's laser guide star system excites the
   sodium layer at ~90 km — providing an artificial guide star for
   AO on targets without bright natural stars — dramatically
   expanding AO sky coverage.

5. **ELT M4 adaptive mirror (under construction).** The ELT's M4 is
   a 2.4 m adaptive mirror with ~5,000+ actuators on 6 petals — the
   largest adaptive mirror ever; the heart of ELT's AO system.

## 15. Current Research and Applications

- **ELT/TMT/GMT AO:** MAORY, HARMONI LTAO, NFIRAOS, GMT AO —
  multi-thousand-actuator systems for the next generation.
- **Extreme AO:** SCExAO, MagAO-X, GPI-2.0, SPHERE+ upgrades —
  high-contrast exoplanet imaging.
- **Predictive control:** machine learning / Kalman filter AO —
  emerging technique to improve performance.
- **Photon-starved AO:** operating with fewer guide-star photons —
  extending AO to fainter targets.
- **Multi-object AO:** MOAO concepts for ELT instruments.
- **Solar AO:** DKIST's 1600-actuator DM for diffraction-limited
  solar imaging.

## 16. Uncertainties and Limitations

- **Isoplanatic patch:** SCAO corrects only within ~2–3″; MCAO needed
  for wider fields — adds complexity and cost.
- **Photon budget:** WFS needs enough photons; faint guide stars
  limit performance; LGS helps but has spot elongation and
  tip-tilt issues.
- **Temporal error:** turbulence changes faster than the loop can
  correct; predictive control may help.
- **Scintillation:** intensity fluctuations remain uncorrected by
  phase-only AO.
- **Laser guide star limitations:** sodium layer spot elongation,
  tip-tilt anisoplanatism, and Rayleigh backscatter — require an NGS
  for tip-tilt.
- **Cost and complexity:** AO systems are expensive and complex;
  facility AO (VLT AOF, ELT) is a major infrastructure investment.

## 17. Unsolved Problems / Open Questions

- Achieving diffraction-limited performance in the visible from the
  ground — requires extreme AO, excellent sites, and possibly
  predictive control.
- Scaling MCAO to ELT apertures — MAORY's 6 LGS + tomographic
  reconstruction is unproven at 39 m.
- Operating AO with photon-starved guide stars — machine learning
  and predictive control may help.
- AO for interferometry — combining AO with interferometric
  combination is technically demanding.
- In-space AO — wavefront control for space telescopes (JWST's
  WFSC, Roman's fine guidance) is a different problem.

## 18. Interdisciplinary Relationships

- Atmospheric physics (turbulence, Kolmogorov spectrum).
- Optics (wavefront sensing, deformable mirrors).
- Control engineering (real-time feedback, predictive control).
- Laser physics (sodium LGS).
- Astronomy (all wavebands — AO is waveband-general).
- Precision engineering (DM manufacturing, RTC hardware).

## 19. Future Directions

- **ELT/TMT/GMT AO:** MAORY, HARMONI LTAO, NFIRAOS, GMT AO —
  completion and commissioning in the 2030s.
- **Extreme AO upgrades:** GPI-2.0, SCExAO upgrades, MagAO-X
  upgrades — higher contrast, wider fields.
- **Predictive control:** machine learning AO — improving
  performance beyond the turbulence coherence time.
- **Photon-starved AO:** operating with fewer photons — extending
  to fainter targets.
- **Multi-object AO:** MOAO for ELT instruments.
- **Visible AO:** achieving diffraction-limited visible imaging —
  the ultimate challenge.
- **Space AO:** wavefront control for space telescopes (JWST,
  Roman, HWO).

## 20. Comprehensive Synthesis

Adaptive optics is the technology that removed the atmosphere from
ground-based astronomy — measuring and correcting wavefront
distortion in real time to restore diffraction-limited imaging. From
Babcock's 1953 concept to today's SPHERE, SCExAO, and the planned
ELT MAORY, AO has transformed what ground telescopes can do:
resolving stellar surfaces, imaging exoplanets, mapping the Galactic
center, and feeding the highest-resolution instruments. The physics
is atmospheric turbulence (r₀, τ₀, θ₀) corrected by wavefront
sensors and deformable mirrors; the engineering is real-time
control at kHz rates with thousands of actuators. The next
generation — ELT's M4 adaptive mirror and MAORY MCAO, TMT's
NFIRAOS, GMT's AO — will push actuator counts to ~10⁴ and fields to
arcminutes, while extreme AO continues to push contrast toward the
10⁻⁸–10⁻¹⁰ needed for Earth-like exoplanet imaging. AO is not just
an accessory; it is a fundamental capability that defines what
modern telescopes can achieve.

## Supplementary Detail — Engineering Deep Dives

### S.1 Wavefront sensor engineering

The wavefront sensor (WFS) is the eye of the adaptive optics
system: it measures the atmospheric turbulence-induced phase
distortions that must be corrected by the deformable mirror.
The Shack–Hartmann WFS — the most common design — images the
wavefront through an array of small lenslets (typically
20×20 to 60×60 across the pupil) onto a detector; each lenslet
produces a spot whose displacement from its reference position
is proportional to the local wavefront slope. The WFS must
operate at rates of hundreds to thousands of Hz to track the
turbulence, and the detector must have sufficient sensitivity
to work with faint guide stars (down to V ≈ 16–18 for natural-
star AO, or use a laser guide star for fainter targets). The
Shack–Hartmann WFS has several limitations: it measures slopes
rather than phase directly (requiring a reconstruction step),
it is sensitive to spot elongation for off-axis sources, and
it has limited sensitivity to high-order aberrations (the
lenslet size sets the maximum spatial frequency it can
measure). The pyramid WFS — developed for extreme AO systems —
uses a four-faced pyramid prism at the focal plane to
modulate the PSF; the four images produced encode the wavefront
phase and slope with high sensitivity, particularly for
faint sources and high-order modes. The pyramid WFS's
advantage is that it can operate with fewer photons than a
Shack–Hartmann for the same accuracy, making it the preferred
choice for extreme AO and high-contrast imaging; its
disadvantage is that it requires a bright reference source
(or a laser guide star) and is more sensitive to non-common-
path aberrations between the WFS and science paths. Other WFS
designs include the curvature WFS (used in some solar and
lunar AO systems), the interferometric WFS (used in some
astronomical applications), and the phase-contrast WFS
(used in some microscopy applications). The engineering of
the WFS detector is critical: modern WFS cameras use
EMCCDs or sCMOS detectors with high frame rates (1–10 kHz)
and low read noise; the EMCCD's electron-multiplication gain
amplifies the signal before readout, reducing effective read
noise to <1 electron, which is essential for faint guide
stars; the sCMOS detectors offer higher frame rates and
larger formats but higher read noise.

### S.2 Deformable mirror engineering

The deformable mirror (DM) is the actuator of the adaptive
optics system: it applies the corrective wavefront shape
measured by the WFS. DM technology has evolved through
several generations: (1) piezoelectric stack actuators —
used in early AO systems, with ~100–300 actuators on a
continuous facesheet; (2) voice-coil actuators — used in
some systems, with ~1000 actuators and higher stroke;
(3) MEMS (micro-electromechanical systems) DMs — used in
GPI, SPHERE, SCExAO, and most modern high-contrast
systems, with 1000–5000 actuators on a silicon substrate;
(4) magnetic deformable mirrors — used in some solar AO
systems, with ~1000 actuators and high stroke. The MEMS
DM is the dominant technology for astronomical AO because
it can achieve high actuator counts (up to ~5000) in a
compact package with low power consumption; the actuators
are electrostatic (voltage-controlled) or electromagnetic
(current-controlled) and drive small piston-tip-tilt
movements of the reflective facesheet. The engineering
challenges of MEMS DMs include: (1) stroke — the maximum
surface displacement, typically ~5–10 μm, which limits the
correction of large-amplitude turbulence; (2) bandwidth —
the maximum correction frequency, typically ~1–10 kHz,
which must exceed the turbulence coherence time; (3)
hysteresis and non-linearity — the DM response is not
perfectly linear, requiring calibration and possibly
non-linear control algorithms; (4) thermal stability —
the DM must maintain its calibration over the temperature
range of the telescope environment; and (5) calibration —
the interaction matrix (the relationship between actuator
commands and wavefront response) must be measured to
sub-nanometer precision and updated regularly as the DM
ages or the environment changes. The VLT's AOF uses two
DMs: a 1170-actuator ALPAO DM for ground-layer correction
and a 4×4 actuator DM for high-order correction; the Keck
AO system uses a 349-actuator Xinetics DM; the ELTs will
use DMs with ~5000–6000 actuators (e.g., the HARMONI DM
has 4676 actuators, the MICADO DM has ~5000).

### S.3 Laser guide star engineering

The laser guide star (LGS) extends adaptive optics to targets
without a sufficiently bright natural guide star: a laser
beam is projected into the atmosphere to create an artificial
reference source at the altitude of the sodium layer (~90 km)
or at lower altitudes for Rayleigh scattering (~10–20 km).
The sodium LGS is the most common type: a laser tuned to the
D2 line of neutral sodium (589 nm) excites sodium atoms in
the mesospheric sodium layer, producing a fluorescent spot
that appears as a point source at ~90 km altitude; the spot
is elongated by the finite thickness of the sodium layer
(~10 km) when viewed off-axis, which limits the accuracy of
the WFS for off-axis sources. The engineering of the LGS
system includes: (1) the laser — typically a sum-frequency-
generation (SFG) or dye laser producing ~10–20 W of
continuous-wave or pulsed 589-nm light; (2) the launch
optics — a telescope or beam-expander that projects the
laser beam into the atmosphere with the required pointing
and focus; (3) the safety system — laser safety interlocks
that prevent the beam from hitting aircraft or satellites;
and (4) the spot elongation correction — algorithms that
account for the elongated LGS spot in the WFS measurement.
The VLT's AOF uses four 22-W sodium lasers to create four
LGSs for MCAO; Keck uses one or two sodium lasers for
its LGS-AO system; Gemini's MCAO system uses five sodium
lasers; the ELTs will use multiple sodium lasers for their
MCAO systems. Rayleigh LGSs — created by scattering from
air molecules at ~10–20 km altitude — are simpler (no
sodium layer required, no spot elongation) but have lower
altitude and thus smaller isoplanatic angle; they are used
in some systems (e.g., the Gemini Planet Imager's
Rayleigh LGS mode) for specific applications. The next
generation of LGS systems will use multiple laser guide
stars and advanced tomography to correct a wider field of
view, and will explore new guide star technologies (e.g.,
Rayleigh+TSA hybrid systems, uplink laser guide stars,
and laser guide stars at other wavelengths).

### S.4 AO control loop engineering and performance budgets

The adaptive optics control loop is a real-time feedback
system that must operate at rates of hundreds to
thousands of Hz with latencies of microseconds to
milliseconds. The loop consists of: (1) the wavefront
sensor — which measures the wavefront distortion at a
frame rate of ~500–2000 Hz; (2) the reconstructor —
which converts the WFS measurements into DM actuator
commands using a pre-computed interaction matrix (the
"reconstructor" or "control matrix"); (3) the deformable
mirror — which applies the corrective shape; and (4)
the timing and synchronization — which ensures that the
DM command is applied before the atmosphere changes.
The engineering of the control loop includes: (1) latency —
the total delay from WFS measurement to DM application
must be less than the atmospheric coherence time
(~1–10 ms at optical wavelengths, ~10–100 ms at
infrared wavelengths); modern AO systems achieve
latencies of ~100–500 μs using FPGA-based processing;
(2) bandwidth — the control loop must have sufficient
bandwidth to correct the turbulence; the turbulence
power spectrum follows a power law (Kolmogorov), with
most of the power at low spatial frequencies and high
temporal frequencies, requiring a control loop that
corrects both; (3) stability — the control loop must be
stable, meaning that it does not oscillate or diverge;
stability is ensured by careful design of the control
gains and by the use of integral control to eliminate
steady-state errors; and (4) calibration — the
interaction matrix must be measured accurately and
updated regularly as the DM ages or the atmosphere
changes. The performance of an AO system is typically
characterized by the Strehl ratio (the ratio of the
peak intensity of the corrected PSF to the diffraction-
limited PSF) and by the encircled energy (the fraction
of the total energy within a given radius of the PSF
center); a good AO system achieves Strehl ratios of
~30–60% at optical wavelengths and ~60–90% at
infrared wavelengths under typical seeing conditions;
extreme AO systems achieve Strehl ratios of >80% at
infrared wavelengths under excellent seeing. The next
generation of AO systems — for the ELTs — will require
control loops with ~5000 actuators, multiple laser
guide stars, and sophisticated tomographic reconstruction
to correct a field of view of several arcminutes; the
engineering challenges are formidable but the
scientific payoff — diffraction-limited imaging and
spectroscopy over wide fields — is transformative.

### S.5 AO system testing and characterization

The testing and characterization of AO systems is
essential for ensuring their performance and for
understanding their limitations. The standard
testing includes: (1) laboratory testing — measuring
the performance of the WFS, DM, and control loop in
a laboratory environment with simulated turbulence;
(2) on-sky testing — measuring the performance of
the AO system on the telescope under real atmospheric
conditions; (3) performance monitoring — continuously
monitoring the AO system's performance during
observations to detect and correct problems; and
(4) calibration — regularly calibrating the AO system
(interaction matrix, WFS response, DM response) to
ensure its accuracy. The performance of an AO system
is characterized by: (1) the Strehl ratio — the
ratio of the peak intensity of the corrected PSF
to the diffraction-limited PSF; (2) the encircled
energy — the fraction of the total energy within
a given radius of the PSF center; (3) the full width
at half maximum (FWHM) — the width of the PSF at
half its peak intensity; and (4) the residual wavefront
error — the rms wavefront error after correction,
which determines the Strehl ratio through the
Maréchal approximation (Strehl ≈ exp(-(2πσ/λ)²)).
The VLT's AOF achieves Strehl ratios of ~30–50% at
optical wavelengths and ~60–80% at infrared
wavelengths under typical seeing conditions; the
Keck AO system achieves similar performance; the
extreme AO systems (SCExAO, MagAO-X) achieve
Strehl ratios of >80% at infrared wavelengths under
excellent seeing. The next generation of AO systems
— for the ELTs — will require even higher performance
(Strehl ratios of >90% at infrared wavelengths over
wide fields), which will require advances in WFS
technology, DM technology, and control algorithms.

### S.6 AO system science cases

The science cases for adaptive optics span a wide
range of astrophysical phenomena. In high-contrast
imaging, AO is essential for suppressing the
atmospheric turbulence that would otherwise blur
the image and prevent the detection of faint
companions; the extreme AO systems (SCExAO,
MagAO-X, GPI, SPHERE) have imaged exoplanets,
brown dwarfs, and circumstellar disks at contrasts
of 10⁻⁵–10⁻⁷. In crowded-field photometry and
astrometry, AO enables the resolution of
individual stars in dense stellar populations
(e.g., the Galactic center, globular clusters,
and nearby galaxies) that would be blended
without AO; the GALACSI instrument on the VLT
uses AO-fed integral-field spectroscopy to
study the Galactic center at ~0.1 arcsec
resolution. In galaxy evolution, AO enables the
resolution of individual star-forming regions
and supernova remnants in nearby galaxies;
the MUSE instrument on the VLT, when used with
AO, can resolve star-forming regions at ~50 pc
scales in galaxies at distances of ~10 Mpc.
In solar physics, AO is essential for resolving
the fine structure of the solar atmosphere;
the GREGOR and Daniel K. Inouye Solar
Telescopes use advanced AO systems to achieve
diffraction-limited resolution at visible and
near-IR wavelengths. In astrometry, AO can
improve the precision of ground-based
astrometry by reducing the effects of
atmospheric turbulence; the GRAVITY instrument
on the VLTI uses AO-fed interferometry to
achieve microarcsecond astrometry of stars
orbiting the Galactic center black hole.

## 21. Bibliography

**Books**
- Roddier, F. (1999). "Adaptive optics in astronomy." *Phys. Rep.*
  170, 97–242.
- Hardy, J. W. (1998). *Adaptive Optics for Astronomical Telescopes*.
  Oxford University Press.
- Tyson, R. K. (2016). *Principles of Adaptive Optics* (4th ed.).
  CRC Press.
- Davies, R., & Kasper, M. (2012). "Adaptive optics for astronomy."
  *ARA&A* 50, 305–351.
- Beckers, J. M. (1993). "Adaptive optics for astronomy: principles,
  performance, and applications." *ARA&A* 31, 13–62.

**Review articles**
- Ellerbroek, B. L. (2003). "First-order performance evaluation of
  adaptive-optics systems for atmospheric-turbulence compensation
  in extended-field-of-view astronomical telescopes." *JOSA A* 20,
  1563–1576.
- Fusco, T., et al. (2006). "Advanced LBT adaptive optics system.
  Architecture and software." *Proc. SPIE* 6272.
- Marchetti, E., et al. (2014). "MAORY: a MCAO system for the E-ELT."
  *Proc. SPIE* 9146.
- Fusco, T., et al. (2014). "HARMONI: an integral field spectrograph
  for the E-ELT." *Proc. SPIE* 9147.
- Ltaief, H., et al. (2018). "GPI 2.0: upgrading the Gemini Planet
  Imager." *Proc. SPIE* 10703.

**Instrument papers**
- Beuzit, J.-L., et al. (2019). "SPHERE: the exoplanet imager for
  the VLT." *A&A* 631, A155.
- Macintosh, B., et al. (2014). "The Gemini Planet Imager." *PNAS*
  111, 12661–12666.
- Jovanovic, N., et al. (2015). "The Subaru Coronagraphic Extreme
  Adaptive Optics system." *Proc. SPIE* 9605.
- Males, J. R., et al. (2018). "MagAO-X: extreme adaptive optics for
  the Magellan Telescopes." *Proc. SPIE* 10703.
- Close, L. M., et al. (2018). "The MagAO-X extreme AO system."
  *Proc. SPIE* 10703.

## 22. Glossary

- **DM:** deformable mirror.
- **Fried parameter (r₀):** coherence length of turbulence.
- **GLAO:** ground-layer adaptive optics.
- **Isoplanatic angle (θ₀):** angular radius of isoplanatic patch.
- **LGS:** laser guide star.
- **LTAO:** laser tomography adaptive optics.
- **MCAO:** multi-conjugate adaptive optics.
- **MOAO:** multi-object adaptive optics.
- **NGS:** natural guide star.
- **RTC:** real-time controller.
- **SCAO:** single conjugate adaptive optics.
- **Seeing:** long-exposure PSF FWHM from turbulence.
- **Strehl ratio:** peak intensity / diffraction limit.
- **WFS:** wavefront sensor.
- **XAO:** extreme adaptive optics.

## 23. Equation and Symbol Index

- D_φ(r) = 6.88(r/r₀)^{5/3} — phase structure function
- seeing ≈ 0.98λ/r₀ — seeing (rad)
- S ≈ exp[−(2πσ/λ)²] — Strehl ratio
- τ₀ ≈ 0.31r₀/v — coherence time
- θ₀ ≈ 0.31r₀/h — isoplanatic angle
- r₀ — Fried parameter (m)
- σ — residual wavefront RMS (m)
- λ — wavelength (m); v — wind speed (m/s); h — turbulence height (m)
- C_n² — refractive index structure constant (m^{−2/3})

## 24. Suggested Further Study

- Roddier (1999) AO review; Hardy, *Adaptive Optics for Astronomical
  Telescopes*; Tyson, *Principles of Adaptive Optics*.
- Davies & Kasper (2012) AO review.
- SPHERE, GPI, SCExAO, MagAO-X instrument papers.
- ELT MAORY/HARMONI/MICADO documentation; TMT NFIRAOS; GMT AO.
- Companion: AA-08-113 (optics), AA-08-110 (reflectors),
  AA-08-118 (interferometry), AA-08-120 (coronagraphs).

