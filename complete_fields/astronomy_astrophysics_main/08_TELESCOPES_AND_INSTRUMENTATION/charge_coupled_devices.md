---
domain_id: AA-08-115
title: Charge-Coupled Devices
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/charge_coupled_devices.md
document_type: document
last_reviewed: 2026-11-24
---

# Charge-Coupled Devices

## Abstract

The charge-coupled device (CCD) is the detector that transformed
astronomy in the late twentieth century — replacing photographic
plates with digital, linear, high-quantum-efficiency imaging. Invented
by Willard Boyle and George Smith at Bell Labs in 1970, the CCD stores
photo-generated charge in a silicon array and reads it out serially or
in parallel. This treatise covers CCD physics (MOS capacitors, buried
channels, charge transfer), architectures (full-frame, frame-transfer,
interline, TDI), fabrication (front- vs back-illumination, thinning,
AR coatings, deep depletion), performance metrics (QE, read noise,
full well, CTE, dark current), radiation damage and mitigation
(traps, hot pixels, charge transfer inefficiency), electron-
multiplication CCDs, scientific CMOS as a successor, and the
astronomical instruments that depend on CCDs — from HST and Gaia to
the Rubin Observatory's 189-CCD, 3.2-gigapixel camera. Companion
treatises: AA-08-114 (detectors), AA-08-116 (IR detectors),
AA-08-121 (photometric instruments), AA-08-123 (calibration).

**Keywords:** CCD, charge-coupled device, MOS capacitor, buried
channel, frame transfer, interline, TDI, back-illuminated, deep
depleted, quantum efficiency, read noise, full well, charge transfer
efficiency, CTE, radiation damage, hot pixel, EMCCD, scientific CMOS,
sCMOS, astronomical imaging.

## 1. Definition and Scope

A charge-coupled device is a silicon-based imaging detector that
converts incident photons into electrons, stores them in potential
wells created by MOS (metal-oxide-semiconductor) capacitors, and
transfers the charge packets to a readout amplifier where they are
converted to a voltage signal. In scope:

- CCD physics: MOS capacitor, buried channel, charge storage and
  transfer;
- architectures: full-frame, frame-transfer, interline, TDI;
- fabrication: front- vs back-illumination, thinning, AR coatings,
  deep depletion, multi-phase vs single-phase;
- performance: QE, read noise, full well, CTE, dark current, linearity;
- radiation damage: traps, hot pixels, CTI, mitigation;
- EMCCD: electron-multiplying gain register;
- scientific CMOS (sCMOS): the competing/next technology;
- astronomical applications and major instruments.

## 2. Historical Origins

- **1969–1970:** Willard Boyle and George Smith at Bell Labs invented
  the CCD — a device that stores and transfers charge in a silicon
  array. Nobel Prize in Physics 2009 (with George Smoot for COBE).
- **1970s:** CCDs developed for memory and imaging; Texas Instruments
  and Fairchild produced early devices.
- **Late 1970s–1980s:** first astronomical CCDs — Michael Lesser
  (UCO/Lick) and James Janesick (JPL) pioneered their use; CCDs began
  replacing photographic plates.
- **1980s–1990s:** CCDs became the standard detector for optical
  astronomy — HST, ground-based surveys, spectroscopy.
- **1990s–2000s:** large-format mosaics (CFHT MegaCam, DECam, Subaru
  HSC), back-illuminated deep-depleted CCDs (e2v, STA), and space
  CCDs (HST, Gaia) pushed performance.
- **2000s–2010s:** EMCCDs for photon counting; sCMOS emerged as a
  competitor with lower read noise and faster readout.
- **2010s–present:** gigapixel mosaics (Rubin 189 CCDs), radiation-
  hardened space CCDs (JWST uses IR arrays, but HST/Kepler/TESS/Gaia
  use CCDs), and CMOS revival for specialized applications.

## 3. Development of Scientific Understanding

1. **From memory to imager:** CCDs were invented as memory devices;
   their imaging potential was recognized quickly — a 2D array of
   light-sensitive capacitors.
2. **MOS capacitor physics:** the heart of the CCD — a MOS structure
   creates a potential well that traps electrons; charge is stored
   and transferred by clocking the gates.
3. **Buried channel:** implanting a thin n-type layer below the
   surface creates a "buried channel" that improves charge transfer
   efficiency and reduces surface-state trapping — the standard for
   astronomical CCDs.
4. **Thinning and back-illumination:** front-illuminated CCDs lose
   blue/UV light to the gate structure; thinning the silicon and
   illuminating from the back (with AR coating) boosts QE to ~90%+
   across the visible.
5. **Deep depletion:** thick, high-resistivity silicon reduces
   fringing (thin-film interference) and improves NIR QE — critical
   for red/NIR astronomy.
6. **Radiation damage:** space and high-altitude CCDs suffer lattice
   damage creating traps that capture/release charge — degrading CTE,
   creating hot pixels, and trailing.
7. **EMCCD and sCMOS:** electron multiplication (EMCCD) achieves
   effectively zero read noise for photon counting; sCMOS offers
   ~1 e⁻ read noise at video rates — different trade-offs.

## 4. Fundamental Physical Principles

### 4.1 The MOS capacitor and potential well

A CCD pixel is a MOS capacitor: metal gate / oxide / p-type silicon.
Applying a positive voltage to the gate creates a depletion region and
an potential well at the Si-SiO₂ interface that traps electrons.
Photo-generated electron-hole pairs are separated by the electric
field; electrons collect in the well, holes are swept to the substrate.

### 4.2 Charge transfer

Charge is transferred pixel-to-pixel by clocking the gate voltages —
each pixel's well is emptied into its neighbor, shifting the charge
packet toward the serial register. The transfer must be efficient
(CTE → 1) or signal is lost and trails.

### 4.3 Architectures

- **Full-frame:** entire array integrates simultaneously; then all
  rows are shifted to a serial register and read out — slow (seconds
  to minutes) but lowest noise.
- **Frame-transfer:** half the array is a storage region; after
  exposure the image is shifted into storage in ~ms, then read out
  while the imaging area starts the next exposure — faster but half
  the area is storage.
- **Interline:** each imaging column has a masked storage column
  beside it; charge is shifted horizontally into storage in ~µs —
  video rate but half the fill factor unless microlenses are added.
- **TDI (time-delay integration):** charge is shifted synchronously
  with the image motion (e.g., Gaia's scanning) — effectively a long
  exposure in the scan direction; used for survey scanning.

### 4.4 Quantum efficiency

- **Front-illuminated:** light passes through gate/oxide structure →
  absorption losses, especially blue/UV; QE ~50–70% peak.
- **Back-illuminated:** silicon thinned to ~10–20 µm and illuminated
  from the back; AR coating enhances QE to ~90%+ visible.
- **Deep-depleted:** thick high-resistivity silicon → fringing-free
  NIR response to ~1 µm.

### 4.5 Noise sources

- **Read noise:** amplifier noise per pixel readout — typically
  2–10 e⁻ for astronomical CCDs; EMCCD ~0 (effective); sCMOS ~1 e⁻.
- **Dark current:** thermal generation — reduced by cooling; ~0.001–
  1 e⁻/pix/s depending on temperature and device.
- **Shot noise:** √N photon statistics.
- **CTE loss:** charge trapped during transfer → trailing and loss.
- **Cosmic rays:** high-energy particles create charge trails — a
  major problem for space CCDs.

## 5. Mathematical Foundations

- **QE:** η = N_e/N_γ (dimensionless); peak ~90% for back-illuminated
  deep-depleted.
- **Signal:** S = η·Φ·t (electrons), where Φ = photon flux (photons/s).
- **Read noise:** σ_r per pixel; for N_pix pixels read as one, total
  noise = σ_r·√N_pix.
- **CTE:** fraction of charge transferred per shift; after n shifts,
  fraction remaining = CTEⁿ; for CTE = 0.99999 and n = 2000, loss ~2%.
- **Full well:** FWC = C·V_well/q (electrons), where C is well
  capacitance and V_well the max voltage swing.
- **Dynamic range:** DR = FWC/σ_r.
- **Photon transfer curve:** variance vs mean → gain, read noise,
  full well — the standard CCD characterization method.

### Worked example: Keck/LRIS-style CCD

A back-illuminated deep-depleted CCD: QE ~90% at 600 nm, FWC ~
200,000 e⁻, read noise ~4 e⁻, dark ~0.001 e⁻/pix/s at −100 °C.
For a 300 s exposure of a 18th-mag star delivering ~10,000 photons/s:

N_signal = 0.9 × 10,000 × 300 = 2,700,000 e⁻ — exceeds FWC →
saturates. Need shorter exposure or binning. For 30 s: N = 270,000 e⁻
— still above FWC; use 15 s → 135,000 e⁻ (within FWC).
S/N = 135,000/√(135,000 + sky + 16) ≈ 135,000/√(135,000+5000+16)
≈ 135,000/374 ≈ 361 — source-shot-noise limited.

## 6. CCD Architectures — Details

### 6.1 Full-frame vs frame-transfer vs interline

- **Full-frame:** all pixels light-sensitive; slowest readout
  (seconds); best for faint, long-exposure imaging.
- **Frame-transfer:** masked storage half; faster readout (~seconds);
  half the area is storage — used in some space CCDs (e.g., early
  HST WFPC? actually WFPC used full-frame; Kepler used full-frame).
- **Interline:** masked columns beside each imaging column; video
  rate (~30 fps) but half fill factor — used in consumer cameras and
  some guide cameras; microlenses recover fill factor.
- **TDI:** charge shifted in sync with scan; used in Gaia (106 CCDs
  in TDI mode for all-sky astrometry).

### 6.2 Serial vs parallel readout

- **Serial:** single output amplifier; slowest but lowest noise.
- **Parallel:** multiple amplifiers read different regions
  simultaneously; faster but more read noise and complexity.
- **Multiple amplifiers:** e.g., Rubin's CCDs have 8 amplifiers per
  CCD for fast readout.

### 6.3 EMCCD

Electron-multiplying CCD adds a gain register (extra ~600 pixels)
where charge is multiplied by impact ionization — gain ~1000× before
the readout amplifier. Effectively zero read noise; used for photon
counting in lucky imaging and faint fast photometry (ULTRACAM,
HiPERCAM, AO wavefront sensors). Trade-off: excess noise factor ~√2
degrades DQE.

## 7. Radiation Damage and Mitigation

Space and high-altitude CCDs suffer radiation damage:

- **Traps:** lattice defects capture and release charge with time
  constants → charge trailing and CTE loss. Annealing (warming to
  ~+20 °C for hours) can depopulate some traps.
- **Hot pixels:** increased dark current at defect sites.
- **CTI (charge transfer inefficiency):** traps cause charge loss
  during transfer — worse for faint signals (traps are less likely to
  be filled by small packets).
- **Displacement damage:** proton/neutron damage creates the traps;
  dose accumulates over mission life.
- **Mitigation:** radiation-hardened design, shielding, annealing,
  software correction (trap modeling, charge injection — "flare
  injection" in HST WFC3), operating at lower temperature.

HST's WFC3 UVIS CCD suffers ongoing radiation damage; charge-injection
mitigation restores some CTE. Gaia's CCDs are heavily shielded and
radiation-tested.

## 8. Scientific CMOS (sCMOS)

sCMOS combines CMOS readout (each pixel has its own amplifier) with
low noise (~1 e⁻) and fast frame rates (tens of fps). Advantages:
lower read noise than CCD, faster readout, no charge transfer (no
CTI). Disadvantages: more complex, fixed-pattern noise, lower fill
factor for some designs. Used for lucky imaging, wavefront sensing,
fast photometry, and some survey applications. EMCCD still wins for
photon counting; sCMOS wins for fast, low-noise imaging.

## 9. Major Instruments and CCD Mosaics

| Instrument | Detector | Format | Notes |
|---|---|---|---|
| HST WFC3 UVIS | 2 CCDs (Marconi) | 4096×2051 | UV/optical; radiation-damaged |
| HST ACS WFC | 2 CCDs (e2v) | 4096×2048 | optical; CTE degraded |
| HST WFPC2 | 4 CCDs (Loral) | 800×800 | retired 2009 |
| Gaia | 106 CCDs | TDI mode | astrometry; radiation-hardened |
| Kepler | 42 CCDs | 2200×1024 | exoplanet transits |
| TESS | 16 CCDs (4×4) | 2048×2048 | all-sky transit survey |
| CFHT MegaCam | 40 CCDs | 2048×4096 | 1° field, 580 MP |
| Subaru HSC | 104 CCDs | 2048×4096 | 1.5° field, 870 MP |
| DECam | 62 CCDs | 2048×4096 | 3 deg², 570 MP |
| VST OmegaCam | 32 CCDs | 2048×4096 | 1° field, 268 MP |
| Rubin/LSST | 189 CCDs | 4096×4096 | 3.5° field, 3.2 GPix |
| VISTA VIRCAM | 16 HgCdTe | — | IR survey (not CCD) |

## 10. Experimental and Manufacturing Methods

- **Fabrication:** photolithography on high-resistivity silicon;
  ion implantation for buried channel; oxide growth for gate
dielectric.
- **Thinning:** mechanical grinding + chemical etching to ~10–20 µm;
  backside treatment (delta-doping, AR coating).
- **Deep depletion:** float-zone silicon, high resistivity (~10 kΩ·cm),
  thick depletion (~100 µm) for NIR/fringing-free response.
- **AR coating:** multi-layer dielectric on back surface.
- **Testing:** photon transfer curve, QE measurement, CTE measurement
  (Fe-55 X-rays or spot projection), dark current vs temperature.
- **Radiation testing:** proton/neutron irradiation to characterize
  damage.

## 11. Instrumentation and Measurement

- **Readout:** correlated double sampling (CDS) for CCDs — read reset
  level and signal level, subtract to remove kTC noise; slow-scan or
  fast-scan readout.
- **Amplifier:** on-chip or off-chip; output node capacitance
  determines read noise.
- **Clocking:** three-phase or two-phase clocks for charge transfer;
  frame-transfer or interline clocks.
- **Cooling:** LN₂ (77 K) or closed-cycle (−100 to −150 °C for
  astronomical CCDs) to suppress dark current.
- **Windowing/binned readout:** read only region of interest or bin
  pixels → faster readout at cost of resolution.

## 12. Theoretical Models

- **Charge transfer:** CTE model — traps capture/release charge with
  time constants; deferred charge tails.
- **Photon transfer:** variance vs mean → gain, read noise, FWC.
- **Noise propagation:** σ² = N_s + N_b + N_d + σ_r².
- **QE model:** absorption in silicon vs wavelength; reflection,
  transmission, and AR coating effects.
- **Fringing model:** thin-film interference in deep-depleted silicon
  at NIR wavelengths — requires flat-fielding.

## 13. Important Discoveries Enabled by CCDs

- Essentially all modern optical astronomy: deep fields, surveys,
  exoplanets, galaxy evolution, cosmology. [DIRECTLY OBSERVED]
- Hubble Deep Field (1995), Ultra Deep Field (2004), eXtreme Deep
  Field (2012) — all CCD imaging. [EXPERIMENTALLY ESTABLISHED]
- Sloan Digital Sky Survey (2000–2008) — 2.5 m telescope + CCD
  mosaic; mapped 1/3 of the sky. [MULTI-OBSERVATION SUPPORTED]
- Kepler exoplanet discoveries — transit photometry with CCDs. [DIRECTLY OBSERVED]
- Rubin/LSST will produce the largest optical dataset ever — 3.2
  gigapixel CCD camera.

## 14. Major Contributors

- Willard Boyle & George Smith (CCD invention, 1970 — Nobel 2009).
- Michael Lesser (UCO/Lick — early astronomical CCDs).
- James Janesick (JPL — CCD characterization, photon transfer).
- George Smith (also early CCD astronomy).
- John Turso? — no; correct: John Tonry (UH — CCD mosaic cameras,
  Pan-STARRS).
- Modern: e2v (now Teledyne e2v), STA (now Teledyne STA), Hamamatsu,
  MIT Lincoln Laboratory (CCD fabrication), Lawrence Berkeley
  National Laboratory (deep-depleted CCDs).

## 15. Important Objects and Systems

All instruments in §9; plus spectrographs using CCDs (UVES, HARPS,
ESPRESSO, X-SHOOTER, DEIMOS, LRIS, GMOS, FORS2, MUSE detectors);
photometric cameras; wavefront sensors (EMCCD/sCMOS); guide cameras;
and the Rubin Observatory camera (LSSTCam) — the largest CCD camera
ever built.

## 16. Representative Case Studies

1. **HST's CCDs and radiation damage.** HST's WFPC2, ACS, and WFC3
   CCDs have suffered progressive radiation damage — charge traps
   degrade CTE, creating trails and hot pixels. Mitigation includes
   charge injection (WFC3), annealing, and software correction. A
   35-year lesson in space radiation effects on detectors.

2. **Gaia's TDI CCDs.** 106 CCDs in time-delay-integration mode scan
   the sky continuously — charge shifted synchronously with the
  satellite's rotation, effectively a long exposure. Radiation-
  hardened, precision-figure CCDs enabling µas astrometry.

3. **Rubin/LSST camera (LSSTCam).** 189 CCDs, 3.2 gigapixels, 3.5°
  field of view — the largest CCD camera ever built. Commissioned
   2024–2025; will produce ~20 TB/night of data. The culmination of
   CCD mosaic technology.

4. **Subaru HSC's deep-depleted CCDs.** 104 Hamamatsu deep-depleted
   CCDs with high QE and low fringing — enabled the deepest wide-field
   optical survey before Rubin.

5. **EMCCD for lucky imaging.** EMCCDs on AO systems (e.g., ULTRACAM,
   HiPERCAM, AOLI) achieve photon-counting with ~0 read noise —
   enabling diffraction-limited lucky imaging and fast photometry.

## 17. Current Research and Applications

- **Rubin/LSST:** the largest CCD survey ever — 10-year, 18,000 deg²
  survey in 6 bands.
- **Euclid VIS:** 600 MP CCD mosaic for weak lensing.
- **Roman WFI:** 288 MP HgCdTe mosaic (IR, not CCD — but the WFI also
  has CCD-like HgCdTe arrays).
- **Spectroscopy:** CCDs at the focal plane of every major optical
  spectrograph.
- **Wavefront sensing:** EMCCD/sCMOS in AO systems.
- **Lucky imaging:** EMCCD photon counting.

## 18. Uncertainties and Limitations

- Radiation damage is progressive and irreversible; space CCDs degrade
  over mission life.
- CTE < 1 causes trailing and signal loss — worse for faint sources.
- Fringing in deep-depleted CCDs at NIR wavelengths requires careful
  flat-fielding.
- Full well capacity limits bright-object photometry — requires
  shorter exposures or ND filters.
- sCMOS fixed-pattern noise and lower fill factor vs CCD for some
  applications.

## 19. Unsolved Problems / Open Questions

- Radiation-hardened CCDs for long-duration missions (NewAthena,
  future flagship missions).
- Eliminating fringing and improving NIR QE in CCDs.
- Scaling sCMOS to gigapixel formats for surveys.
- Single-photon counting without EMCCD's excess noise (SNSPD,
  MKID — see AA-08-114).
- In-space CCD repair/replacement (robotic servicing — SPECULATIVE).

## 20. Interdisciplinary Relationships

- Semiconductor physics (MOS, depletion region, doping).
- Solid-state physics (charge transport, traps, defects).
- Cryogenics (cooling for dark current suppression).
- Signal processing (readout electronics, DSP).
- Astronomy (all optical/UV/NIR observations depend on CCDs).

## 21. Future Directions

- **Larger mosaics:** beyond Rubin's 3.2 GPix — future surveys may
  need 10+ GPix.
- **Radiation-hardened space CCDs:** for NewAthena, HWO, and future
  missions.
- **sCMOS for surveys:** lower noise, faster readout — may replace
  CCDs for some applications.
- **Hybrid detectors:** CCD+CMOS hybrids, stacked CCDs.
- **Photon counting:** SNSPD/MKID arrays for quantum-limited imaging.
- **In-situ repair:** robotic CCD replacement in orbit (SPECULATIVE).

## 22. Comprehensive Synthesis

The CCD is the detector that made modern astronomy possible. From
Boyle & Smith's 1970 invention to the 189-CCD Rubin camera, the CCD
has been the workhorse of optical astronomy for 50 years — enabling
deep fields, surveys, exoplanet transits, and essentially all
quantitative optical photometry. Its physics — MOS capacitors,
charge transfer, buried channels, thinning and back-illumination —
is well understood, but its engineering is demanding: radiation
damage, CTE degradation, fringing, and full well limits are ongoing
challenges. The CCD's successors — EMCCD for photon counting, sCMOS
for fast low-noise imaging, IR arrays for NIR, bolometers for submm,
and single-photon detectors for the quantum limit — are extending
detector capability, but the CCD remains the standard for optical
survey astronomy. Every major optical survey of the last 50 years —
Sloan, 2MASS (IR), Pan-STARRS, DES, HSC, and now Rubin — has been
built on CCD mosaics. The CCD is not just a detector; it is the
foundation of modern observational astronomy.

## Supplementary Detail — Engineering Deep Dives

### S.1 CCD fabrication and device physics

The fabrication of scientific CCDs is a specialized process that
differs from commercial CMOS sensor manufacturing in several key
ways. CCDs are typically fabricated on high-resistivity,
float-zone-refined silicon wafers (resistivity >10,000 Ω·cm)
that minimize bulk traps and dark current; the wafers are
thick (100–300 μm for fully depleted devices) to provide a deep
potential well and high quantum efficiency at red wavelengths.
The fabrication process begins with the formation of the
buried channel — a layer of n-type silicon implanted beneath
the surface p-type silicon that confines the charge carriers
and prevents surface-state noise; the channel depth determines
the spectral response and the maximum charge capacity. The
surface is then coated with a thin layer of SiO₂ (the gate
oxide) and a pattern of polysilicon or metal gates is deposited
and etched to form the pixel structure; each pixel consists of
a MOS capacitor with three or four phase gates that control
the potential well and enable charge transfer. The engineering
of the gate structure is critical: the gates must be transparent
to the wavelengths of interest (polysilicon gates absorb
blue/UV light, requiring backside illumination for high UV
quantum efficiency), and the gate thickness and doping profile
affect the charge transfer efficiency and the flatness of the
potential well. Backside-illuminated CCDs — used in most
scientific applications — are thinned to ~15–30 μm and coated
with an anti-reflection layer to achieve high quantum
efficiency across the visible and near-IR; the thinning process
must preserve the mechanical integrity of the wafer and
minimize the introduction of defects that increase dark
current or reduce charge transfer efficiency. The engineering
of the packaging is equally critical: the CCD is mounted on a
ceramic or silicon package that provides electrical connections
and thermal management; the package must maintain the CCD at
a stable temperature (typically -100°C to -150°C for low dark
current) while providing low-noise electrical connections to
the readout electronics.

### S.2 CCD readout electronics engineering

The readout electronics of a CCD are as critical as the detector
itself: they must amplify the tiny charge signals (a single
photoelectron corresponds to ~1.6×10⁻¹⁹ C, or ~100,000 electrons
for a full well) with minimal added noise, and must do so at
speeds of ~100 kHz to ~1 MHz per channel for large-format
arrays. The standard readout architecture uses a correlated
double-sampling (CDS) circuit that samples the video signal
twice — once before charge transfer (the "reset" level) and
once after (the "signal" level) — and subtracts the two to
eliminate the kTC noise (the noise associated with the reset
of the output amplifier) and 1/f noise; this reduces the
read noise to ~2–5 electrons rms for scientific CCDs. The
video signal is amplified by a low-noise JFET or CMOS
amplifier mounted close to the CCD output amplifier (often
on the same package), then digitized by a 16-bit or 18-bit
ADC; the dynamic range of the system is set by the full-well
capacity (typically ~100,000–500,000 electrons) divided by
the read noise, giving ~15–17 bits of effective dynamic range.
Modern CCD controllers — such as the ARC (Astronomical Research
Cameras) controllers used in many instruments, the Monsoon
controllers used in some ESO instruments, and the custom
controllers for JWST and HST — provide multiple readout
channels (typically 4–16 for scientific CCDs) to reduce the
readout time; a 4k×4k CCD with 16 channels can be read out
in ~30 s at 100 kHz per channel. The engineering of the
readout electronics includes: (1) clock generation — the
precise timing of the phase clocks that control charge
transfer, which must be stable to ~nanoseconds; (2) bias
voltage generation — the DC voltages that set the potential
wells, which must be stable to ~millivolts; (3) video
amplification — the low-noise amplification chain; and (4)
ADC — the digitization of the amplified signal. The readout
electronics must also operate at cryogenic temperatures
(some CCDs are read out at -100°C or colder) and must be
immune to electromagnetic interference from the telescope
electronics.

### S.3 CCD mosaics and large-format arrays

Modern astronomical cameras use mosaics of multiple CCDs to
achieve large field of view and high resolution. The mosaic
is a precisely aligned array of CCDs mounted on a common
substrate or focal plane; the alignment must be accurate to
~microns to ensure that the gaps between CCDs are small and
that the PSF is consistent across the mosaic. The DECam
camera on the Blanco 4-m telescope uses 62 CCDs (30 science
CCDs in a 5×6 array plus 12 guider/focus CCDs) covering a
3-square-degree field of view; the CCDs are thinned,
backside-illuminated devices with 0.27″ pixels, and the
mosaic is cooled to -100°C by a closed-cycle refrigerator.
The Hyper Suprime-Cam (HSC) on the Subaru 8.2-m telescope
uses 104 CCDs (104 science CCDs in a 10×10 array minus
edge CCDs) covering a 1.5-degree field of view; the CCDs
are 2k×4k devices with 0.17″ pixels, and the camera is
one of the largest CCD mosaics ever built for astronomy.
The Rubin Observatory's Legacy Survey of Space and Time
(LSST) camera — the largest digital camera ever built —
uses 189 CCDs (189 science CCDs in a 5×5 array of 4k×4k
devices plus 2 guider CCDs and 2 wavefront sensor CCDs)
covering a 9.6-square-degree field of view; the camera
weighs ~3,000 kg and generates ~3.2 GB of data per
exposure, requiring a dedicated data pipeline and a
petabyte-scale archive. The engineering of large mosaics
includes: (1) flatness — the CCDs must be coplanar to
within ~microns to maintain focus across the field;
(2) alignment — the CCDs must be aligned to sub-pixel
precision to ensure accurate astrometry and photometry;
(3) gaps — the gaps between CCDs (typically ~0.5–1 mm)
reduce the effective field of view and must be accounted
for in survey design; (4) thermal management — the mosaic
must be cooled uniformly to prevent temperature gradients
that cause differential dark current or bias drift; and
(5) readout — the mosaic must be read out efficiently,
which requires multiple readout channels and careful
synchronization to minimize readout time and maximize
observing efficiency.

### S.4 EMCCD and photon-counting engineering

The electron-multiplying CCD (EMCCD) is a specialized CCD
that achieves single-photon sensitivity by amplifying
the photoelectron signal before readout, effectively
eliminating read noise. The EMCCD uses a special
"multiplication register" — a long serial register with
high-voltage clocking that amplifies the charge by
factors of ~100–1000 through impact ionization; the
amplified signal is then read out by the normal CCD
readout electronics, but the effective read noise is
reduced to <1 electron because the multiplication
happens before the noisy readout stage. The engineering
of EMCCDs includes: (1) the multiplication register —
a long serial register (typically ~600 stages) with
high-voltage clocks that amplify the charge; the
clocking must be carefully designed to minimize
clock-induced charge (CIC) and to maximize the
gain stability; (2) the excess noise factor — the
multiplication process introduces excess noise that
degrades the SNR by a factor of √2 compared to an
ideal photon-counting detector; (3) the clock-induced
charge — the high-voltage clocking can generate spurious
charge that adds to the dark current and must be
minimized by careful clocking design and by operating
at low temperatures; and (4) the frame rate — the
multiplication register adds readout time, reducing
the frame rate compared to a conventional CCD; EMCCDs
are typically operated at frame rates of ~10–100 fps
for photon-counting applications. The EMCCD is used
in applications requiring single-photon sensitivity:
fast photometry of faint sources, lucky imaging, and
photon-counting polarimetry; the Andor iXon and
Photonmax cameras are commercial EMCCD systems used
in many astronomical applications; the upcoming
large-format EMCCDs (e.g., the 1k×1k and 2k×2k
devices) will enable wider-field photon-counting
applications.

### S.5 sCMOS and CMOS detector engineering

The scientific CMOS (sCMOS) detector is a newer
alternative to the CCD that offers several advantages:
higher frame rates (up to ~100 fps for large-format
devices), lower power consumption, and the ability to
read out small regions of interest (ROI) at very high
rates. The sCMOS detector uses a CMOS process with
integrated readout electronics on each pixel or in
small groups of pixels; each pixel has its own
amplifier and ADC, enabling parallel readout of the
entire array. The engineering of sCMOS detectors
includes: (1) the pixel design — each pixel has an
integrated amplifier and ADC, which increases the
pixel size and reduces the fill factor compared to
a CCD; (2) the read noise — the sCMOS read noise
is typically higher than a CCD (~1–2 electrons vs
~2–5 electrons for a CCD), but the parallel
readout can compensate by reducing the readout
time; (3) the dynamic range — the sCMOS dynamic
range is typically lower than a CCD because of the
smaller full-well capacity per pixel; and (4) the
radiation tolerance — the CMOS process is more
resistant to radiation damage than a CCD, which is
advantageous for space applications. The sCMOS
detectors are used in applications requiring high
frame rates and large fields of view: the ZWO ASI
and QHY cameras used in amateur astronomy, the
Andor Neo and Zyla cameras used in scientific
applications, and the detectors used in some
space missions (e.g., the Euclid mission's
visible imager uses sCMOS detectors); the next
generation of sCMOS detectors will improve the
read noise and dynamic range to compete with CCDs
for most astronomical applications.

### S.6 CCD radiation damage in space

The radiation environment of space poses a significant
challenge for CCDs: cosmic rays and solar particles
can damage the CCD's silicon lattice, creating traps
that increase the dark current and reduce the charge
transfer efficiency. The damage manifests as: (1)
increased dark current — radiation creates defects
in the silicon that generate thermal electrons even
at low temperatures; (2) charge transfer inefficiency
— radiation creates traps that capture electrons
during charge transfer, reducing the charge transfer
efficiency and degrading the image quality; (3) hot
pixels — radiation creates pixels with anomalously
high dark current that appear as bright spots in
the image; and (4) traps — radiation creates
individual traps that capture and release electrons
on timescales of milliseconds to seconds, producing
a characteristic "trailing" effect in the image.
The mitigation of radiation damage includes: (1)
operating at low temperatures — the dark current
and the trap emission are reduced at low
temperatures; (2) annealing — periodically warming
the CCD to room temperature can anneal some of the
radiation damage, reducing the dark current and
improving the charge transfer efficiency; (3)
shielding — the CCD can be shielded from some of
the radiation by placing it behind a radiation
shield; and (4) data correction — the radiation
damage can be corrected in the data reduction by
modeling the traps and the charge transfer
inefficiency; the HST and JWST CCDs are
periodically annealed and the radiation damage is
characterized and corrected in the calibration
pipeline; the Gaia CCDs are particularly sensitive
to radiation damage because of their long mission
lifetime and their operation in a high-radiation
environment, and the mission includes extensive
radiation monitoring and correction.

## 23. Bibliography

**Books**
- Janesick, J. R. (2001). *Scientific Charge-Coupled Devices*. SPIE
  Press.
- Howell, S. B. (2006). *Handbook of CCD Astronomy* (2nd ed.).
  Cambridge University Press.
- Howell, S. B. (2012). *Handbook of CCD Astronomy* (3rd ed.).
  Cambridge University Press.
- Rieke, G. H. (2003). *Detection of Light*. Cambridge University
  Press.

**Review articles**
- Janesick, J. R. (2001). "Scientific charge-coupled devices." *SPIE
  Proc.* 4657.
- Janesick, J. R. (2007). "Photon transfer: a mathematical formalism."
  *SPIE Proc.* 6657.
- Lesser, M. P. (1994). "CCD developments for astronomy." In
  *Astronomical Data Analysis Software and Systems III*.
- Tonry, J. L., et al. (2012). "The Pan-STARRS1 Surveys." *ApJ* 750,
  99.
- Ivezic, Z., et al. (2019). "LSST: from science drivers to reference
  design." *ApJ* 873, 111.
- Gaia Collaboration (2016). "The Gaia mission." *A&A* 595, A1.

**Project documents**
- LSST/Rubin camera documentation (LSSTDESC, SLAC).
- Subaru HSC instrument papers.
- DECam instrument papers (Flaugher et al. 2015, *AJ* 150, 150).
- CFHT MegaCam documentation.
- HST instrument handbooks (WFC3, ACS, STIS).
- Kepler/TESS instrument papers.

## 24. Glossary

- **CCD:** charge-coupled device.
- **CTE:** charge transfer efficiency.
- **CTI:** charge transfer inefficiency.
- **DQE:** detective quantum efficiency.
- **EMCCD:** electron-multiplying CCD.
- **FWC:** full well capacity.
- **MOS capacitor:** metal-oxide-semiconductor capacitor (CCD pixel).
- **Buried channel:** n-type implant below surface for better CTE.
- **Deep depletion:** thick high-resistivity silicon for NIR response.
- **Frame transfer:** CCD with masked storage region.
- **Interline:** CCD with masked columns for fast readout.
- **TDI:** time-delay integration (scanning mode).
- **sCMOS:** scientific CMOS.

## 25. Equation and Symbol Index

- η = N_e/N_γ — quantum efficiency
- S = ηΦt — signal electrons
- σ_r — read noise (e⁻)
- FWC — full well capacity (e⁻)
- DR = FWC/σ_r — dynamic range
- CTE — charge transfer efficiency (dimensionless)
- σ² = N_s + N_b + N_d + σ_r² — total noise
- Φ — photon flux (photons/s)
- t — integration time (s)
- N_pix — number of pixels

## 26. Suggested Further Study

- Janesick, *Scientific Charge-Coupled Devices* — the CCD bible.
- Howell, *Handbook of CCD Astronomy* — practical guide.
- LSST/Rubin camera papers and documentation.
- Gaia mission papers.
- Companion: AA-08-114 (detectors), AA-08-116 (IR detectors),
  AA-08-121 (photometric instruments), AA-08-123 (calibration).

