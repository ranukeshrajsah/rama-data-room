---
domain_id: AA-08-117
title: Spectrographs
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/spectrographs.md
document_type: document
last_reviewed: 2026-11-24
---

# Spectrographs


## Abstract

A spectrograph disperses light into its constituent wavelengths,
enabling measurement of spectra — the fingerprints of atoms, molecules,
plasma, and continua that reveal composition, temperature, velocity,
and physical conditions. This treatise covers spectrograph design
and engineering: slit vs slitless, low/medium/high resolution, echelle
designs (classical, white pupil, double white pupil, cross-dispersed),
grating physics (reflection, transmission, VPH, echelle), Fabry–Pérot
interferometers, Fourier transform spectrometers, objective prisms,
integral field units (IFUs), multi-object spectrographs (MOS),
radial velocity instruments (HARPS, ESPRESSO, NEID, EXPRES),
high-resolution spectrographs (UVES, PEPSI, GIANO, NIRPS), and the
detector/camera optics at the output. It covers resolving power
R = λ/Δλ, spectral coverage, throughput, wavelength calibration
(Th-Ar lamps, laser frequency combs), telluric correction, and the
major instruments on VLT, Keck, Subaru, Gemini, LBT, Magellan, and
space telescopes (HST STIS/COS, JWST NIRSpec). Companion treatises:
AA-08-113 (telescope optics), AA-08-115 (CCDs), AA-08-116 (IR
detectors), AA-08-123 (calibration).

**Keywords:** spectrograph, echelle, grating, VPH, Fabry–Pérot,
Fourier transform spectrometer, FTS, slit, slitless, IFU, integral
field unit, multi-object spectrograph, MOS, fiber, resolving power,
R = λ/Δλ, cross-dispersed, white pupil, radial velocity, laser
frequency comb, telluric correction, wavelength calibration.

## 1. Definition and Scope

A spectrograph is an instrument that disperses light by wavelength
and records the resulting spectrum. In scope:

- dispersing elements: diffraction gratings, prisms, Fabry–Pérot
  etalons, Fourier transform spectrometers;
- configurations: slit spectrographs, slitless (grism/prism),
  integral field units (IFU), multi-object spectrographs (MOS);
- resolution regimes: low (R ~ 100–1,000), medium (R ~ 1,000–10,000),
  high (R ~ 10,000–100,000+);
- echelle designs: classical, white pupil, double white pupil,
  cross-dispersed;
- fiber-fed spectrographs;
- radial velocity precision instruments;
- space spectrographs;
- calibration and data reduction.

## 2. Historical Origins

- **Newton (1666):** first prism spectrum — discovered the solar
  spectrum is continuous with dark lines (later Fraunhofer lines).
- **Joseph von Fraunhofer (1814–1815):** catalogued ~574 dark lines
  in the solar spectrum — the first quantitative spectroscopy.
- **Gustav Kirchhoff & Robert Bunsen (1859):** identified spectral
  lines with chemical elements — founded astrophysics.
- **Huggins & Miller (1860s):** first stellar spectra — Doppler
  shifts measured.
- **Rowland (1880s–):** ruled reflection gratings — the foundation
  of modern spectroscopy; Rowland ghost ruled 20,000 lines/inch.
- **Michelson (1891):** first astronomical Fourier transform
  spectrometer (Michelson interferometer).
- **Echelle gratings (20th c.):** high-order, coarse-pitch gratings
  for high resolution — the standard for stellar spectroscopy.
- **Fiber optics (1970s–):** multi-fiber feeds for multi-object
  spectroscopy (e.g., FOCAS on Subaru, AAΩ on AAT).
- **Laser frequency combs (2000s–):** ultra-precise wavelength
  calibration for radial velocity planet hunting.
- **Modern:** large-format CCD/IR detectors, adaptive optics-fed
  IFUs, extreme precision spectrographs (ESPRESSO, EXPRES, NEID).

## 3. Development of Scientific Understanding

1. **Prism to grating:** prisms disperse nonlinearly and with limited
   resolution; gratings provide linear dispersion and high resolution.
2. **Resolution vs coverage:** high resolution requires long
   wavelengths or high orders — echelle designs trade coverage for
   resolution.
3. **Cross-dispersion:** a second disperser separates echelle orders
   → 2D spectrum on the detector.
4. **Fiber optics:** fibers decouple the telescope focal plane from
   the spectrograph — allowing the spectrograph to be stable and
   thermally controlled; enables multi-object spectroscopy.
5. **Stability for RV:** radial velocity planet hunting requires
   spectrograph stability to ~1 m/s (~3×10⁻⁹ fractional) — demanding
   vacuum enclosures, temperature control, and laser frequency comb
   calibration.
6. **Space spectrographs:** HST STIS/COS, JWST NIRSpec — no
   atmosphere, no telluric lines, full UV–NIR coverage.
7. **IFUs:** integral field units reformat a 2D field into a 1D
   slit — enabling spatially resolved spectroscopy of extended
   objects.

## 4. Fundamental Physical Principles

### 4.1 Diffraction grating equation

For a reflection grating with groove spacing d (m), incidence angle
α, diffraction angle β, and order m:

    mλ = d(sin α + sin β)

For a transmission grating: mλ = d(sin α + sin β) with appropriate
sign conventions. The angular dispersion is

    dβ/dλ = m/(d cos β)

### 4.2 Resolving power

The theoretical resolving power of a grating is

    R = λ/Δλ = mN

where N is the total number of illuminated grooves. For a 100-mm-wide
echelle with 31.6 grooves/mm (R2 or R4 echelle) at order m = 50:
N ≈ 3160 grooves → R ≈ 158,000 — the classic high-resolution limit.

For a prism: R = t·dn/dλ where t is base length and dn/dλ the
dispersion.

### 4.3 Echelle design

Echelle gratings have coarse grooves (e.g., 31.6/mm → d = 31.6 µm)
and operate in high orders (m ~ 10–100). The angular dispersion per
order is high but orders overlap → cross-disperser separates them.
The echelle equation with cross-dispersion gives a 2D format:

    position on detector = f(order, wavelength)

### 4.4 Fabry–Pérot interferometer

Two partially reflecting surfaces separated by gap d; transmission
peaks at λ = 2nd/m (m integer). Resolving power

    R = m·F = (2d/λ)·F

where F is the finesse (~30–100). Used for very high resolution
(R ~ 100,000–1,000,000) in narrow bands — e.g., solar spectroscopy,
planetary atmospheres, exoplanet transmission.

### 4.5 Fourier transform spectrometer (FTS)

A Michelson interferometer with one moving mirror records an
interferogram; Fourier transform gives the spectrum. Advantages:
high throughput (no slit), multiplex advantage; disadvantages:
no spatial resolution along the slit (unless imaging FTS).
Used in IR astronomy (e.g., TEXES, TEXES on Gemini, IGRINS? no —
IGRINS is an immersion grating spectrograph).

## 5. Mathematical Foundations

- **Grating equation:** mλ = d(sin α + sin β) — exact.
- **Resolving power:** R = mN (grating); R = t·dn/dλ (prism).
- **Angular dispersion:** dβ/dλ = m/(d cos β) (rad/m).
- **Linear dispersion:** dx/dλ = f_cam · dβ/dλ (mm/m).
- **Finesse:** F = π√R/(1−R) for mirror reflectivity R; FWHM of
  transmission peak = FSR/F.
- **FSR (free spectral range):** Δλ = λ²/(2nd) for F–P.
- **Étalon transmission:** Airy function T = 1/(1+F sin²(δ/2)).

### Worked example: Echelle resolving power

An R4 echelle (31.6 grooves/mm, blaze ~76°) at order m = 100, λ =
500 nm: d = 1/31600 m = 31.6 µm. Beam diameter 100 mm → N = 3160
grooves. R = mN = 100 × 3160 = 316,000 — but practical resolution
is limited by slit width, anamorphic magnification, and detector
sampling; real spectrographs achieve R ~ 100,000–150,000.

## 6. Spectrograph Types — Details

### 6.1 Slit spectrographs

- **Classical:** collimator → disperser → camera; slit defines
  spatial resolution along one axis.
- **Echelle spectrographs:** high resolution; cross-dispersed for
  2D format; used for stellar/planetary spectroscopy.
- **Examples:** UVES (VLT, R ~ 40,000–110,000), HARPS (3.6m La Silla,
  R ~ 115,000), ESPRESSO (VLT, R ~ 140,000–190,000), PEPSI (LBT,
  R ~ 120,000–250,000), X-SHOOTER (VLT, three arms UVB/VIS/NIR,
  R ~ 4,000–18,000), NIRPS (VLT, R ~ 100,000).

### 6.2 Slitless spectrographs

- **Grism:** transmission grating + prism; disperses without slit —
  used for surveys (HST WFC3 grisms, Euclid NISP, Roman grism).
- **Prism:** low resolution, high throughput; objective prisms for
  surveys (e.g., UK Schmidt objective prism).
- **Advantages:** no slit losses, high multiplex; **disadvantages:**
  no spatial resolution along dispersion, confusion in crowded fields.

### 6.3 Integral field units (IFU)

Reformat a 2D field into a pseudo-slit for spatially resolved
spectroscopy:

- **Lenslet array:** each lenslet focuses a spatial element onto a
  fiber or directly onto the detector — used in GMOS-IFU, VIRUS.
- **Image slicer:** mirrors slice the field into strips → pseudo-slit
  — used in MUSE, SINFONI, NIRSpec.
- **Fiber bundle:** fibers reformat the field — used in PMAS, INTEGRAL.
- **Examples:** MUSE (VLT, 1 arcmin², R ~ 2,000–4,000), SINFONI
  (VLT, NIR IFU), KCWI (Keck, blue-sensitive IFU), VIRUS (HET,
  156 spectrographs), MaNGA (SDSS-IV, 10,000 galaxies), DESI
  (5000 fibers).

### 6.4 Multi-object spectrographs (MOS)

- **Fiber-fed:** hundreds to thousands of fibers positioned on targets
  — 2dF (400 fibers), SDSS/BOSS (1000), DESI (5000), WEAVE (~1000),
  4MOST (~2400), PFS (Subaru, ~2400).
- **Multi-slit:** custom masks with slitlets — DEIMOS (Keck, 130
  slitlets), VIMOS (VLT), LRIS (Keck), GMOS (Gemini).
- **Multi-fiber + IFU:** some instruments combine both.

### 6.5 Radial velocity spectrographs

- **HARPS** (3.6 m, ESO, R ~ 115,000): stabilized in vacuum, temp
  controlled to mK; ~1 m/s precision; discovered hundreds of
  exoplanets.
- **ESPRESSO** (VLT, R ~ 140,000–190,000): four-UT combined or
  single-UT; ~10 cm/s precision goal; exoplanet + fundamental physics.
- **NEID** (WIYN, R ~ 110,000): ~27 cm/s precision; exoplanet RV.
- **EXPRES** (Lowell Discovery Telescope, R ~ 140,000): extreme
  precision RV; ~30 cm/s.
- **NIRPS** (VLT, R ~ 100,000): NIR RV for M dwarfs.
- **CARMENES** (Calar Alto, R ~ 80,000): optical+NIR RV for M dwarfs.
- **SPIRou** (CFHT, R ~ 70,000): NIR RV.
- **MAROON-X** (Gemini North, R ~ 85,000): optical RV.

### 6.6 Space spectrographs

- **HST STIS:** 0.115–1.03 µm, R ~ 500–100,000; long-slit + echelle.
- **HST COS:** 0.115–0.32 µm, R ~ 15,000–20,000; UV spectroscopy.
- **JWST NIRSpec:** 0.6–5 µm, R ~ 100–2,700 (MOS + IFU + long-slit);
  microshutter array for multi-object.
- **Gaia RVS:** R ~ 11,500 slitless spectroscopy.

## 7. Experimental and Engineering Methods

- **Grating manufacture:** ruled (diamond stylus), holographic,
  echelle ruling; VPH (volume phase holographic) gratings —
  transmission gratings with Bragg diffraction inside gelatin —
  high efficiency, low scatter.
- **Optical design:** collimator + disperser + camera; anamorphic
  magnification management; cross-disperser for echelle.
- **Stability:** vacuum enclosure, temperature control to mK,
  vibration isolation — critical for RV precision.
- **Fiber feeds:** fiber optics couple telescope to spectrograph;
  fiber modal noise, scrambling for illumination stability.
- **Calibration:** Th-Ar hollow cathode lamps, Fe-Ar, U-Ne lamps,
  laser frequency combs (LFC), Fabry–Pérot etalons for drift
  monitoring.
- **Telluric correction:** observe hot rapidly-rotating stars or
  asteroids; model with ATRAN/molecfit; remove H₂O/O₂ bands.

## 8. Instrumentation and Measurement

- **Detector:** CCD (optical), HgCdTe (NIR), Si:As (MIR), MCP (UV);
  see AA-08-115/116.
- **Camera optics:** fast camera to reimage dispersed spectrum;
  field flattener; order-sorting filters.
- **Slit:** defines spatial resolution; width trades resolution vs
  throughput; image slicers for IFU.
- **Baffles and stray light:** critical for faint-object spectroscopy.
- **Wavelength calibration:** arc lamps + LFC; vacuum FTIR for
  absolute calibration.
- **Flux calibration:** spectrophotometric standard stars (e.g.,
  CALSPEC standards — see AA-08-123).

## 9. Theoretical Models

- **Grating equation:** mλ = d(sin α + sin β) — exact.
- **Resolving power:** R = mN — theoretical maximum; practical R
  limited by slit width, anamorphic magnification, sampling.
- **Echelle format:** order m covers λ_m to λ_m+1; cross-disperser
  separates orders onto 2D detector.
- **RV measurement:** cross-correlation with template spectrum;
  precision ~1 m/s for HARPS-class instruments.
- **Telluric model:** ATRAN/molecfit synthetic transmission spectra.

## 10. Important Discoveries Enabled by Spectrographs

- **Chemical composition of stars:** Fraunhofer lines → element
  identification; stellar abundances. [DIRECTLY OBSERVED]
- **Doppler shifts:** stellar radial velocities; binary orbits;
  galactic rotation. [DIRECTLY OBSERVED]
- **Exoplanets:** HARPS/ESPRESSO RV planet detections; transmission
  spectroscopy with HST/JWST. [DIRECTLY OBSERVED]
- **AGN/quasars:** broad/narrow emission lines; black hole masses. [DIRECTLY OBSERVED]
- **Molecular clouds:** CO, NH₃, H₂O masers — star formation.
- **Solar physics:** high-resolution spectroscopy of the Sun.
- **Galaxy evolution:** absorption-line indices, stellar populations.
- **Cosmology:** Lyman-α forest, baryon acoustic oscillations (BOSS,
  DESI).

## 11. Major Contributors

- Fraunhofer, Kirchhoff, Bunsen — spectroscopy foundations.
- Henry Rowland — ruled gratings.
- Albert Michelson — FTS.
- Modern instrument scientists: ESO (UVES, HARPS, ESPRESSO,
  X-SHOOTER, NIRPS), Keck (HIRES, DEIMOS, NIRSPEC, MOSFIRE),
  Gemini (GRACES, IGRINS), Subaru (FOCAS, HDS), LBT (PEPSI),
  Magellan (MIKE, PFS), SDSS (BOSS, MARVELS?), DESI collaboration,
  WEAVE collaboration, 4MOST collaboration, HET (HETDEX, VIRUS),
  VLT (MUSE, SINFONI, X-SHOOTER, ESPRESSO, NIRPS), JWST NIRSpec
  team, HST STIS/COS teams.

## 12. Important Objects and Systems

All instruments in §6; plus historical spectrographs (coudé
spectrographs on 1–2 m telescopes, e.g., Mt Wilson 100-in coudé),
modern survey spectrographs (DESI, WEAVE, 4MOST, PFS), and space
spectrographs (STIS, COS, NIRSpec, Gaia RVS).

## 13. Representative Case Studies

1. **HARPS and exoplanet RV (2003–).** HARPS on the 3.6-m La Silla
telescope achieved ~1 m/s RV precision — discovering hundreds of
exoplanets including Proxima b (2016). The gold standard for RV
planet hunting.

2. **ESPRESSO's extreme precision (2018–).** ESPRESSO on VLT combines
up to four UTs or uses a single UT; ~10 cm/s precision goal —
searching for Earth-mass planets and testing fundamental physics.

3. **DESI's 5000-fiber MOS (2021–).** DESI (Dark Energy Spectroscopic
Instrument) on the Mayall 4-m telescope uses 5000 robotic fiber
positioners to obtain spectra of ~35 million galaxies/QUASARs over
5 years — the largest spectroscopic survey ever.

4. **MUSE's IFU (2014–).** MUSE (Multi-Unit Spectroscopic Explorer) on
VLT provides 1 arcmin² integral-field spectroscopy at R ~ 2,000–4,000
— mapping galaxies, nebulae, and stellar populations in 3D.

5. **JWST NIRSpec's microshutter array (2022–).** NIRSpec's
microelectromechanical microshutter array enables multi-object
spectroscopy of up to ~100 targets simultaneously over 0.6–5 µm —
the first space-based multi-object NIR spectrograph.

## 14. Current Research and Applications

- **Exoplanet RV:** HARPS, ESPRESSO, NEID, EXPRES, NIRPS, CARMENES,
  SPIRou — searching for Earth-mass planets.
- **Exoplanet atmospheres:** transmission spectroscopy (HST, JWST),
  high-resolution spectroscopy (CRIRES+, GIANO, iSHELL, NIRPS).
- **Galaxy surveys:** DESI, WEAVE, 4MOST, PFS — dark energy, galaxy
  evolution, BAO.
- **Stellar archaeology:** high-resolution spectroscopy of metal-poor
  stars — early universe chemistry.
- **Solar physics:** high-resolution spectroscopy of the Sun
  (DKIST, GREGOR, SST).
- **Time-domain:** rapid-response spectroscopy of transients (GRBs,
  SNe, kilonovae).

## 15. Uncertainties and Limitations

- **RV precision:** limited by stellar activity (spots, granulation)
  — the "RV jitter" floor ~1 m/s for Sun-like stars; extreme
  precision instruments push toward ~10 cm/s but stellar noise
  remains.
- **Telluric contamination:** atmospheric absorption lines contaminate
  spectra — requires careful correction.
- **Wavelength calibration:** LFCs provide ~cm/s precision but
  require stable spectrographs.
- **Throughput vs resolution:** high resolution requires narrow slits
  → lower throughput; trade-off.
- **Detector limitations:** fringing in IR, CTE in CCDs, persistence
  in HgCdTe.

## 16. Unsolved Problems / Open Questions

- Breaking the RV jitter floor for Earth-mass planet detection.
- Spectroscopy of the faintest objects (high-z galaxies, faint
  exoplanets) — requires larger telescopes (ELT) and better detectors.
- Multi-object spectroscopy at high resolution — currently MOS is
  low/medium resolution.
- Space-based high-resolution spectroscopy — NIRSpec is R ~ 2,700
  max; no space echelle yet.
- Real-time spectroscopy of transients — requires rapid response
  and automation.

## 17. Interdisciplinary Relationships

- Optics (spectrograph design, gratings, cameras).
- Detectors (CCD, HgCdTe — see AA-08-115/116).
- Atomic/molecular physics (energy levels, transition probabilities).
- Plasma physics (emission lines, ionization).
- Astronomy (all wavebands — spectroscopy is universal).
- Precision engineering (stability, vacuum, temperature control).

## 18. Future Directions

- **ELT spectrographs:** ANDES (high-res optical), HIRES (optical),
  METIS (MIR IFU), MOSAIC (multi-object), HARMONI (NIR IFU) —
  R ~ 100,000+ on 39-m aperture.
- **Extremely precise RV:** EXPRES-class instruments on ELTs;
  laser frequency combs; stellar activity mitigation.
- **Multi-object high-resolution:** concepts for MOS at R > 10,000.
- **Space spectroscopy:** future missions with high-resolution
  space spectrographs (e.g., LUVOIR-derived concepts — SPECULATIVE).
- **Quantum spectrometers:** emerging quantum optics approaches.

## 19. Comprehensive Synthesis

The spectrograph is the instrument that turned astronomy from
imaging to physics — revealing composition, temperature, velocity,
and physical conditions through spectral analysis. From Fraunhofer's
prism to Rowland's gratings to today's echelle spectrographs and
laser frequency combs, the field has pushed resolution from R ~ 100
to R ~ 300,000 while maintaining throughput and stability. The
modern spectrograph is a precision instrument: stabilized in vacuum,
temperature-controlled to mK, calibrated with laser frequency combs
to cm/s precision, and fed by fibers or IFUs for multi-object and
integral-field spectroscopy. The ELT generation will push resolution
and sensitivity further, while space spectrographs (STIS, COS,
NIRSpec) provide access to UV and NIR wavelengths impossible from
the ground. Spectroscopy remains the primary tool for understanding
the physical universe — every discovery in stellar, galactic,
extragalactic, and cosmological astrophysics depends on it.

## Supplementary Detail — Instrument Engineering Deep Dives

### S.1 Gratings, cross-dispersers, and disperser engineering

The heart of every high-resolution spectrograph is its disperser, and
the engineering of gratings determines the achievable resolution,
throughput, and stability. Reflection gratings for astronomy are
overwhelmingly ruled on aluminum-coated substrates with groove
densities of 30–2400 lines/mm; echelle gratings — used in virtually
all R > 30,000 astronomical spectrographs — operate in high diffraction
orders (m = 20–150) at grazing incidence angles near the Littrow
condition, giving high dispersion per unit grating length but requiring
cross-dispersion to separate the overlapping orders. Echelle rulings
are typically 31.6–79 grooves/mm with blaze angles optimized for the
working wavelength; the physical grating is often a mosaic of several
sub-gratings (e.g., ESPRESSO uses a single 240×840 mm echelle; HARPS
uses a single echelle; PEPSI uses a mosaic of four echelle gratings)
because no single ruled blank is large enough. Cross-dispersers —
usually lower-dispersion prisms or gratings placed after the echelle —
separate orders perpendicular to the dispersion direction, producing
the characteristic "order stack" format on the detector where each
spectral order is a short, tilted strip. The cross-disperser must be
achromatic enough to cover the full bandpass or be designed with
compensation; prism cross-dispersers (e.g., in HARPS) introduce
wavelength-dependent order curvature that must be modeled in the
wavelength solution. Modern spectrographs increasingly use Volume Phase
Holographic (VPH) gratings — a dichromated gelatin layer sandwiched
between prisms that acts as a transmission grating with high
efficiency (peak ~90%) and no ghost orders from surface reflections.
VPH gratings are the standard disperser for multi-object and
integral-field spectrographs (e.g., MUSE's blue and red arms use VPH
grism pairs; DESI uses three large VPH gratings covering 360–980 nm;
4MOST uses VPH gratings in its low-resolution mode) because they can
be mass-produced with custom groove densities and blaze angles for
each arm. Transmission gratings of the classic opaque type are used in
dedicated applications (e.g., the blue arm of some instruments). The
engineering challenge of grating stability is severe: a shift of one
part in 10⁶ in groove spacing or angle produces a wavelength shift of
~0.5 km/s at optical wavelengths, so high-precision spectrographs are
built in vacuum or hermetically sealed chambers with temperature
stabilization to ~1 mK and pressure control to ~1 mbar to suppress
refractive-index changes — the reason ESPRESSO, HARPS, and EXPRES
achieve ~10 cm/s radial-velocity precision where conventional
spectrographs achieve only ~1 km/s.

### S.2 Fiber-fed and multi-object spectrograph engineering

Fiber-fed spectrographs decouple the spectrograph from the telescope
focus, allowing the disperser to live in a stable, temperature- and
pressure-controlled room while the telescope moves. The fiber link
itself is an engineering challenge: multi-mode fibers scramble the
input illumination (good for flat-fielding the spectrograph response,
bad for preserving spatial information), while single-mode fibers
preserve diffraction-limited input but are extremely sensitive to
pointing and wavelength-dependent modal noise. Modern fiber-fed
instruments use octagonal or non-circular fibers to improve scrambling
and minimize modal noise. The spectrograph end uses a fiber slit — an
array of fibers, each producing a spectrum, or a pseudo-slit where
multiple fibers feed one aperture — and the slit is reimaged onto the
detector with the dispersion optics. Multi-object spectrographs scale
this to hundreds or thousands of targets: DESI's focal plane holds
5000 robotically positioned fibers (each with a back-illuminated
camera for target acquisition) covering a 3.2° field of view, feeding
a three-arm spectrograph (blue 360–593 nm, red 566–772 nm, NIR
747–980 nm) with R ≈ 2000–5500; 4MOST on VISTA will position 2436
fibers; PFS on Subaru positions ~2400 fibers over a 1.25° field.
Fiber positioners — whether DESI's theta-phi robotic positioners,
4MOST's spine actuators, or the earlier OzPoz/Echidna systems — must
achieve micron-level positioning accuracy over a focal plane the size
of a dinner plate, which is why these systems are among the most
mechanically complex components of modern survey instruments. Slitless
multi-object spectroscopy (grism/slitless MOS) takes a different
approach — e.g., HST/WFC3's grism modes image hundreds of spectra
simultaneously but suffer from overlapping spectra and wavelength-
dependent spatial resolution; Euclid's NISP slitless mode will obtain
R ≈ 250 spectra for ~10⁷ galaxies over 15,000 deg², relying on the
known grism dispersion to deblend overlapping spectra in software.

### S.3 Integral field unit engineering

Integral field units (IFUs) capture spectra at every position in a
small field, producing a data cube (x, y, λ). Three architectures
dominate. Lenslet arrays (e.g., the original TIGER/SAURON design, and
the lenslet mode of some instruments) image the field through an array
of small lenses that produce a grid of spectra on the detector;
they are compact but limited by cross-talk between adjacent spectra
and by the need for a large-format detector. Fiber IFUs (e.g.,
VIMOS/IFU on VLT, the PMAS/PPAK integral field unit on Calar Alto)
use a two-dimensional array of fibers — often with microlenses at
the input — to reformat the field into a pseudo-slit; the fibers
scramble the input illumination, simplifying flat-fielding, but
focal-ratio degradation (FRD) in the fibers broadens the output beam
and reduces throughput. Image slicers (e.g., the MUSE IFU, the
SINFONI IFU, the JWST NIRSpec IFU modes) use stacks of thin mirrors
to slice the image into strips that are rearranged into a long slit;
they preserve spatial resolution along one axis and are the
high-resolution choice for diffraction-limited instruments. MUSE —
the Multi-Unit Spectroscopic Explorer on the VLT — is the benchmark
optical IFU: 24 identical integral-field units, each a 48×48 image
slicer covering a 1 arcmin² field at R ≈ 2000–4000 across 480–930 nm,
with a second-resolution mode (R ≈ 300) for high-throughput surveys;
its 24 modules produce a single 96×96×3700 data cube after
combination. JWST's NIRSpec offers three IFU modes (0.1″×0.1″,
0.2″×0.3″, 0.6″×3″ fields) at R ≈ 1000–2700 across 0.6–5.3 μm, with
micro-shutter array (MSA) spectroscopy as a parallel MOS mode;
the engineering challenge there is cryogenic operation at ~40 K
with microelectromechanical shutters that open and close
individually.

### S.4 Radial-velocity spectrograph engineering

The extreme-precision radial-velocity (EPRV) spectrographs —
HARPS (3.6-m, R ≈ 115,000, stable to ~1 m/s), ESPRESSO (VLT 4-UT,
R ≈ 140,000–190,000, ~10 cm/s goal), EXPRES (DCT, R ≈ 150,000,
~30 cm/s demonstrated), NEID (WIYN 3.5-m), KPF (Keck), and
MAROON-X (Gemini North) — are the most mechanically and
environmentally controlled instruments ever built for astronomy.
Their precision derives from a combination of: (1) vacuum or
hermetic sealing to eliminate pressure-induced refractive-index
changes (1 mbar ≈ 0.03% index change ≈ 1 km/s velocity error at
500 nm); (2) millikelvin-level temperature stability over the
optical bench (thermal expansion of invar or Zerodur benches is
suppressed by active control); (3) simultaneous wavelength
calibration — HARPS uses a ThAr lamp in a second fiber, ESPRESSO
and EXPRES use laser frequency combs with ~25 GHz spacing that
provide absolute wavelength references to cm/s precision; (4)
double scramblers and fiber feeds that homogenize the input
illumination so that guiding errors do not shift the line spread
function; and (5) the use of a Fabry–Pérot etalon or iodine cell
as an additional wavelength standard. The remaining error budget
is dominated by stellar activity (pulsations, granulation,
spots) rather than instrumental effects — the so-called "activity
floor" of ~0.5–1 m/s for quiet Sun-like stars — which is why
next-generation instruments (ANDES on the ELT, HIRES on the ELT,
G-CLEF on GMT) combine extreme stability with simultaneous
reference sources and advanced data-analysis techniques (Gaussian
process regression, line-by-line analysis) to separate instrumental
from stellar signals. The scientific payoff is the detection of
Earth-mass planets in the habitable zones of nearby stars, which
requires radial-velocity precision of ~10 cm/s sustained over
years — a measurement that pushes every component of the
instrument to its engineering limit.

### S.5 Space and future spectrographs

Space spectrographs avoid atmospheric absorption and seeing,
enabling continuous wavelength coverage and stable line spread
functions. HST's STIS and COS provide R ≈ 30,000–100,000 UV/optical
spectroscopy; JWST's NIRSpec and MIRI MRS extend this to the
near- and mid-IR at R ≈ 1,000–3,000. Future space missions —
HWO's high-resolution spectrograph concepts, LUVOIR/HabEx UV
spectrographs, and the proposed Origins Space Telescope's far-IR
heterodyne spectrometer — aim to combine the throughput of space
with the resolution of ground-based EPRV instruments, enabling
biosignature searches via high-resolution transmission
spectroscopy of transiting exoplanet atmospheres. On the ground,
the ELTs will host first-light spectrographs (HARMONI on the ELT,
MODHIS on TMT, GMACS on GMT) that combine adaptive-optics-fed
diffraction-limited spatial resolution with R ≈ 3,000–20,000
spectroscopy, enabling spatially resolved spectroscopy of
galaxies and protoplanetary disks at scales impossible for
current facilities.

### S.6 Data reduction and pipeline engineering

Modern spectrographs produce data cubes and two-dimensional
spectral images that require sophisticated reduction pipelines.
The standard steps are: bias and dark subtraction; flat-fielding
(using continuum lamp flats to correct pixel-to-pixel response and
order-by-order throughput, and ThAr or laser-comb flats for
wavelength calibration); scattered-light subtraction (measured
from inter-order regions); spectral extraction (optimal
extraction algorithms that weight pixels by their expected signal
to maximize S/N, following the Horne 1986 method); wavelength
calibration (fitting a two-dimensional Chebyshev or spline model
to identified ThAr/comb lines across all orders); flux
calibration (using standard stars observed through the same
instrument configuration, or, for precision work, atmospheric
extinction and telluric correction); and, for radial-velocity
work, the construction of a stellar template and the cross-
correlation function (CCF) or line-by-line analysis that extracts
the Doppler shift. The engineering of these pipelines is as
critical as the optics: a systematic error in the flat-field at
the 0.1% level translates to a wavelength error that can mimic a
radial-velocity shift of several m/s, and the choice of extraction
aperture, background region, and order-merging algorithm can
introduce correlated errors across the spectrum. Modern pipelines
(DRAGONS for Gemini, the ESO Reflex workflows, the HARPS/ESPRESSO
data reduction software, the JWST calibration pipeline) are
distributed as versioned software with extensive regression
testing, because a change in the pipeline version can systematically
shift the derived radial velocities or equivalent widths of all
archival data. The archive model — where raw and reduced data are
both preserved — ensures that reprocessing with improved pipelines
can recover additional precision from old observations, which is
essential for long-term radial-velocity monitoring programs that
span decades and multiple instrument generations.

### S.7 Telluric correction and atmospheric modeling

For ground-based spectroscopy, the Earth's atmosphere
introduces absorption features (telluric lines) that
must be removed to recover the true stellar or
galactic spectrum. The telluric absorption is
primarily due to water vapor and oxygen, with
additional contributions from CO₂ and other
molecules; the strength and wavelength of the
absorption varies with airmass, humidity, and
temperature, making precise correction challenging.
The standard approach uses observations of "telluric
standard" stars — hot, rapidly rotating stars with
few intrinsic spectral features — observed at
similar airmass and time as the science target;
the telluric standard's spectrum is then divided
into the science spectrum to remove the telluric
absorption. For high-precision work, atmospheric
models (e.g., MODTRAN, TAPAS) are used to model
the telluric absorption and to correct for residual
features; the models must be constrained by
measurements of the atmospheric state (temperature,
pressure, humidity) at the observatory. For
infrared spectroscopy, where the telluric absorption
is severe, the telluric correction is often the
dominant source of systematic error; the best
instruments use simultaneous observations of the
target and a telluric standard (using a second
fiber or a separate spectrograph) to track the
atmospheric changes in real time. The upcoming
generation of extremely large telescopes will
require even more sophisticated telluric correction,
as the longer baselines and higher altitudes will
expose the instruments to more variable atmospheric
conditions; the development of adaptive optics-fed
spectrographs and advanced atmospheric modeling
will be essential for achieving the required
precision.

### S.8 Spectrograph testing and characterization

The testing and characterization of spectrographs
is essential for ensuring their performance and for
understanding their limitations. The standard
testing includes laboratory testing with continuum
and emission-line lamps, on-sky observations of
standard stars and radial-velocity standards,
throughput measurements as a function of wavelength
and position on the detector, and long-term stability
monitoring using calibration sources observed nightly.
The performance of a spectrograph is characterized by
its resolving power, throughput, wavelength coverage,
long-term stability, and instrumental line profile;
the VLT's UVES reaches R ≈ 40,000–110,000, HARPS
achieves R ≈ 115,000 with ~1 m/s stability, ESPRESSO
reaches R ≈ 140,000–190,000 with ~10 cm/s stability,
JWST's NIRSpec covers 0.6–5.3 μm at R ≈ 1,000–3,000,
and the upcoming ELT spectrographs (HARMONI, MODHIS,
GMACS, ANDES) will combine R ≈ 3,000–100,000 with
adaptive-optics-fed spatial resolution impossible for
current facilities.
## 20. Bibliography

**Books**
- Schroeder, D. J. (2000). *Astronomical Optics*. Academic Press.
- Gray, D. F., & Corbally, C. J. (2009). *Stellar Spectral
  Classification*. Princeton University Press.
- Kitchin, C. R. (2010). *Astrophysical Techniques* (5th ed.).
  Institute of Physics.
- Massey, P., & Hanson, M. M. (2013). *Stellar Atmospheres and
  Spectral Disentangling*. arXiv:1302.2612.
- Hooks, L. T., et al. (2004). *Practical Astronomy with your
  Calculator*. Cambridge University Press.

**Review articles**
- Blackman, R. T., et al. (2001). "High-resolution spectroscopy."
  In *Astronomical Techniques*.
- Mayor, M., & Udry, S. (2008). "Exoplanet detection with radial
  velocity measurements." In *Exoplanets* (Univ. Arizona Press).
- Fischer, D. A., et al. (2016). "State of the field: extreme
  precision radial velocities." *PASP* 128, 066001.
- Robertson, P., et al. (2019). "Stellar activity and exoplanet
  detection." *Nature Astronomy* 3, 554–558.
- Maiolino, R., et al. (2019). "A community-built calibration
  database for active galactic nuclei." *The Messenger* 177, 32–37.

**Instrument papers**
- Mayor, M., et al. (2003). "Setting new standards with HARPS."
  *The Messenger* 114, 20–24.
- Pepe, F., et al. (2021). "ESPRESSO at VLT." *A&A* 645, A96.
- Schiavon, R., et al. (2017). "The DESI Experiment." *Proc. SPIE*
  9908.
- Bacon, R., et al. (2010). "The MUSE integral-field spectrograph."
  *Proc. SPIE* 7735.
- Jakobsen, P., et al. (2022). "The Near-Infrared Spectrograph
  (NIRSpec) on JWST." *A&A* 661, A80.
- Brammer, G., et al. (2012). "The MOSFIRE instrument." *ApJ* 765,
  9.
- Egami, E., et al. (2010). "The NIRSpec instrument." *Proc. SPIE*
  7731.

## 21. Glossary

- **Blaze angle:** grating angle of maximum efficiency.
- **Collimated beam:** parallel light from collimator.
- **Cross-dispersed:** echelle with second disperser separating orders.
- **Echelle:** high-order, coarse-pitch grating.
- **Étalon:** Fabry–Pérot interferometer.
- **Finesse:** F–P effective number of reflections.
- **FSR:** free spectral range.
- **Grism:** transmission grating + prism.
- **IFU:** integral field unit.
- **LFC:** laser frequency comb.
- **MOS:** multi-object spectrograph.
- **RV:** radial velocity.
- **VPH:** volume phase holographic grating.
- **White pupil:** echelle design with pupil relay.

## 22. Equation and Symbol Index

- mλ = d(sin α + sin β) — grating equation
- R = mN — resolving power (grating)
- R = t·dn/dλ — resolving power (prism)
- dβ/dλ = m/(d cos β) — angular dispersion
- FSR = λ²/(2nd) — free spectral range (F–P)
- R = m·F — F–P resolving power
- m — diffraction order; d — groove spacing (m); N — number of grooves
- α, β — incidence/diffraction angles; n — refractive index
- λ — wavelength (m); Δλ — resolution element (m)
- F — finesse (dimensionless)

## 23. Suggested Further Study

- Schroeder, *Astronomical Optics* — spectrograph design.
- Gray & Corbally, *Stellar Spectral Classification* — spectral
  analysis.
- Kitchin, *Astrophysical Techniques* — practical spectroscopy.
- DESI, MUSE, ESPRESSO, NIRSpec instrument papers.
- Companion: AA-08-113 (telescope optics), AA-08-115 (CCDs),
  AA-08-116 (IR detectors), AA-08-123 (calibration).

