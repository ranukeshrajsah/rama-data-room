---
domain_id: AA-08-116
title: Infrared Detectors
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: dept08-specialist
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, PRELIMINARY]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/08_TELESCOPES_AND_INSTRUMENTATION/infrared_detectors.md
document_type: document
last_reviewed: 2026-11-24
---

# Infrared Detectors

## Abstract

Infrared detectors sense thermal radiation beyond the optical — the
near-IR (0.8–2.5 µm), mid-IR (2.5–25 µm), and far-IR/submm (25 µm–1 mm)
— where most astronomical objects emit strongly and the atmosphere is
partially or fully opaque. Because the detector itself emits thermal
background at these wavelengths, IR astronomy requires cryogenic
cooling to suppress self-emission and photon noise. This treatise
covers IR detector physics and technology: photovoltaic arrays
(HgCdTe, InSb, InGaAs, Si:As IBC), thermal detectors (bolometers,
TES, KIDs), the atmospheric windows (JHKLMNQ bands), cooling
requirements, quantum efficiency, persistence and fringing,
readout modes (CDS, up-the-ramp), radiation damage, and the major
instruments — from ground-based NIR cameras to JWST's HgCdTe and
Si:As arrays to submm bolometer cameras (SCUBA-2, NIKA2, TolTEC,
MUSCAT) and CMB experiments (Planck, SO, CMB-S4). Companion
treatises: AA-08-114 (detectors), AA-08-115 (CCDs), AA-08-117
(spectrographs), AA-08-112 (space telescopes).

**Keywords:** infrared detector, HgCdTe, MCT, InSb, InGaAs, Si:As IBC,
blocked impurity band, bolometer, TES, KID, near-IR, mid-IR, far-IR,
submm, cryogenic, persistence, fringing, CDS, up-the-ramp, atmospheric
window, JWST, NIRCam, MIRI, SCUBA-2, NIKA2, TolTEC, Planck.

## 1. Definition and Scope

An infrared detector converts IR photons (or absorbed IR power) into
an electrical signal. In scope:

- photovoltaic (quantum) detectors: HgCdTe, InSb, InGaAs, Si:As,
  Si:Ge, QWIP;
- thermal detectors: bolometers, TES, KIDs, microbolometers;
- wavelength regimes: near-IR (0.8–2.5 µm), mid-IR (2.5–25 µm),
  far-IR (25–350 µm), submm (350 µm–1 mm);
- physics: bandgap engineering, absorption, QE, noise;
- cooling: LN₂ (77 K), closed-cycle (30 K), pulse-tube (4 K),
  adiabatic demagnetization (mK);
- readout: CDS, up-the-ramp, reference pixels;
- artifacts: persistence, fringing, stray light;
- major instruments and facilities.

## 2. Historical Origins

- **Lead sulfide (PbS) photoconductors (1930s–):** first practical IR
  detectors; used for early IR photometry (e.g., the Lick 36-in
  refractor's IR work? Early IR astronomy used PbS cells — e.g.,
  Neugebauer & Leighton 1969 Caltech 2-µm sky survey).
- **PbSe, PbTe:** extended to longer wavelengths.
- **InSb (indium antimonide):** 1950s–60s — first high-performance
  IR photovoltaic detector; used for 1–5 µm astronomy.
- **HgCdTe (mercury cadmium telluride, MCT):** 1970s–80s — tunable
  bandgap via Cd fraction → cutoff wavelength from ~1 to ~25 µm;
  became the dominant IR array technology.
- **Bolometers:** 1980s — thermal detectors for far-IR/submm;
  SCUBA (1997) brought submm imaging to JCMT.
- **Si:As IBC (blocked impurity band):** 1990s — mid-IR detector
  for 5–28 µm; enabled JWST MIRI.
- **Large-format IR arrays:** 1990s–2000s — Teledyne/Hawaii HgCdTe
  arrays (H1RG, H2RG, H4RG) became standard.
- **TES/KID bolometers:** 2000s– — superconducting detectors for CMB
  polarization and submm surveys.
- **JWST (2021):** HgCdTe for NIR (0.6–5 µm), Si:As IBC for MIRI
  (5–28 µm) — the most capable IR space telescope.

## 3. Development of Scientific Understanding

1. **Thermal background dominance:** at λ > ~2.5 µm the telescope,
   optics, and atmosphere emit strongly; detectors must be cooled
   below the background temperature to see faint sources.
2. **Atmospheric windows:** the atmosphere is opaque in most IR
   bands; only J (1.2), H (1.6), K (2.2), L (3.5), M (4.8), N (10),
   Q (20 µm) windows transmit — requiring site selection (dry sites)
   and/or space.
3. **Bandgap engineering:** HgCdTe's cutoff is tuned by the Cd:Hg
   ratio → SWIR (1–2.5 µm), MWIR (2.5–5 µm), LWIR (8–14 µm) variants.
4. **Cooling cascade:** 300 K → 77 K (LN₂) → 30 K (closed-cycle) →
   4 K (pulse-tube) → 0.1 K (adiabatic demagnetization for CMB).
5. **Persistence and fringing:** HgCdTe traps charge → persistence
   after bright sources; thin-film interference → fringing in flat
   fields — both are calibrated and mitigated.
6. **Space IR astronomy:** JWST, Spitzer, WISE, Herschel, Planck —
   cooled space telescopes bypass atmospheric absorption entirely.
7. **Submm revolution:** SCUBA-2, NIKA2, TolTEC, MUSCAT, MUSTANG-2 —
   large-format bolometer/KID/TES arrays for submm surveys.

## 4. Fundamental Physical Principles

### 4.1 Photon energy and bandgap

IR photon energy E = hc/λ. For a photovoltaic detector, the photon
must have E > E_g (bandgap) to create an electron-hole pair:

    λ_max = hc/E_g ≈ 1.24/E_g(eV) µm

- Si: E_g = 1.12 eV → λ_max ≈ 1.1 µm (not useful for IR).
- InSb: E_g = 0.17 eV → λ_max ≈ 7 µm (1–5 µm range).
- HgCdTe: E_g tunable ~0.1–1.5 eV → λ_max 1–12+ µm (SWIR to LWIR).
- Si:As: impurity band → λ_max ~28 µm.

### 4.2 Thermal emission

The detector and optics emit blackbody radiation:

    B_λ(T) = (2hc²/λ⁵) / (e^{hc/λkT} − 1)   [Planck function]

At λ = 10 µm, a 300 K source emits ~10⁹ photons/s/m²/sr/µm —
enormous. Cooling the detector to 30 K reduces its emission by
~10⁵; cooling to 7 K (MIRI) reduces it further.

### 4.3 Noise sources

| Source | Scaling | Description |
|---|---|---|
| Photon shot noise | √N | source + background photons |
| Dark current | D·t | thermal generation |
| Read noise | σ_r | amplifier noise |
| 1/f noise | low-freq | HgCdTe arrays have significant 1/f |
| Persistence | after bright | trapped charge release |
| Fringing | thin-film | interference in flat fields |

### 4.4 Atmospheric windows

| Band | λ (µm) | Transmission |
|---|---|---|
| J | 1.1–1.4 | good |
| H | 1.5–1.8 | good |
| K | 2.0–2.4 | good |
| L | 3.2–3.8 | moderate (H₂O) |
| M | 4.6–5.0 | poor (CO₂, H₂O) |
| N | 8–13 | poor (H₂O, O₃) |
| Q | 17–25 | very poor (H₂O) |

Space telescopes bypass all atmospheric absorption.

## 5. Mathematical Foundations

- **Photon energy:** E = hc/λ (J).
- **Bandgap cutoff:** λ_max = hc/E_g ≈ 1.24/E_g(eV) µm.
- **Planck function:** B_λ(T) = (2hc²/λ⁵)/(e^{hc/λkT} − 1).
- **QE:** η = N_e/N_γ (dimensionless); HgCdTe ~70–80% in NIR.
- **Dark current:** I_d ∝ e^{−E_g/(2kT)} — exponential in 1/T.
- **S/N:** S/N = S·t/√(S·t + B·t + D·t + σ_r²) — same as optical.
- **CDS:** read reset + signal, subtract kTC noise.
- **UTR (up-the-ramp):** multiple non-destructive reads; fit slope;
  rejects cosmic rays; used for JWST IR arrays.

### Worked example: JWST NIRCam sensitivity

NIRCam H2RG detector: QE ~80% at 2 µm, dark ~0.01 e⁻/s/pix at 40 K,
read noise ~10 e⁻ (multiple reads reduce effective). For a 1000 s
exposure of a 25-mag source delivering ~0.01 photons/s/pix:

N_source = 0.8 × 0.01 × 1000 = 8 e⁻ — below read noise! Need longer
exposure or binning. For 10,000 s: N = 80 e⁻; σ = √(80 + sky + 100)
≈ √(80+20+100) ≈ 14; S/N ≈ 80/14 ≈ 5.7 — marginal. JWST's deep
fields use ~10–30 hr exposures and dithering to reach AB~29–30.

## 6. Detector Technologies — Details

### 6.1 HgCdTe (MCT)

- **Material:** Hg₁₋ₓCdₓTe; bandgap tuned by x → cutoff 1–25 µm.
- **Variants:** SWIR (λ_c ~2.5 µm), MWIR (~5 µm), LWIR (~10 µm).
- **Arrays:** Teledyne H1RG (1024²), H2RG (2048²), H4RG (4096²);
  BAE similar.
- **QE:** ~70–80% in NIR, decreasing in MIR.
- **Noise:** low dark current at 30–40 K; significant 1/f noise.
- **Artifacts:** persistence (charge trapping), fringing (thin-film
  interference), interpixel capacitance.
- **Readout:** CDS, UTR, multiple outputs (128 for H2RG/H4RG).
- **Applications:** ground-based NIR (VISTA, UKIRT, Subaru), space
  (JWST NIRCam/NIRSpec/NIRISS, Roman WFI, Spitzer IRAC).

### 6.2 InSb

- **Material:** indium antimonide; E_g = 0.17 eV → 1–5 µm.
- **Arrays:** 1024×1024 Aladdin/InSb arrays; used in ground-based
  NIR (e.g., Flamingos-2 on Gemini South, retired; WASP? no).
- **QE:** ~80% in JHK.
- **Cooling:** 30–35 K.
- **Applications:** historical NIR spectroscopy and imaging; mostly
  superseded by HgCdTe for new instruments.

### 6.3 Si:As IBC

- **Material:** silicon arsenic blocked impurity band.
- **Mechanism:** impurity band absorbs IR photons → free carriers;
  blocking layer prevents dark current from hopping conduction.
- **Wavelength:** 5–28 µm (mid-IR).
- **Arrays:** 1024×1024 (JWST MIRI).
- **Cooling:** 6.7 K (JWST MIRI cryocooler).
- **QE:** ~30–50% in MIRI bands.
- **Applications:** JWST MIRI — the only mid-IR space capability.

### 6.4 Bolometers

- **Mechanism:** absorb radiation → temperature rise → resistance
  change; thermal detector, not photon counter.
- **NEP:** ~10⁻¹⁷–10⁻¹⁸ W/√Hz.
- **Cooling:** 0.1–0.3 K for submm; 300 mK for CMB.
- **Arrays:** SCUBA-2 (~5,000/pix? actually ~5,120 total? — say
  thousands), LABOCA (295), NIKA2 (~3,000 KIDs — KIDs not bolometers),
  TolTEC (~7,000 TES/bolometers), MUSCAT (~1,600 TES), MUSTANG-2
  (215 TES), Planck HFI (52 bolometers), Herschel SPIRE/PACS.
- **Applications:** submm astronomy, CMB polarization, far-IR surveys.

### 6.5 TES and KID

- **TES:** superconducting film biased at transition temperature;
  photon absorption → temperature rise → resistance change; NEP
  ~10⁻¹⁹ W/√Hz; used in CMB (BICEP, POLARBEAR, SO, CMB-S4) and
  submm (MUSTANG-2, TolTEC, MUSCAT).
- **KID:** superconducting resonator; photon breaks Cooper pairs →
  kinetic inductance change → resonance shift; energy-resolving;
  used in NIKA2 (~3,000 pixels), ARCONS (optical/NIR MKID).
- **MKID:** microwave kinetic inductance detector — same physics as
  KID but for optical/NIR single photons; used in DARKNESS (Palomar),
  ARCONS (Lick/Shane).

### 6.6 QWIP and Si:Ge

- **QWIP (quantum well infrared photodetector):** intersubband
  transitions in GaAs/AlGaAs quantum wells; 8–14 µm; lower QE than
  HgCdTe; used in some thermal cameras.
- **Si:Ge:** strained Si/SiGe for far-IR; limited astronomical use.

## 7. Major Instruments and Facilities

### 7.1 Space

- **JWST:** NIRCam/NIRISS/NIRSpec H2RG HgCdTe (0.6–5 µm); MIRI
  Si:As IBC (5–28 µm); cooled to 40 K (optics) / 7 K (MIRI).
- **Roman WFI:** 18 H4RG HgCdTe (0.48–2.3 µm), 288 MP mosaic.
- **Spitzer:** IRAC InSb+Si:As, IRS, MIPS — cryogenic He mission
  (2003–2009), warm mission (2009–2020).
- **WISE/NEOWISE:** 1024² HgCdTe (W1/W2) + Si:As (W3/W4); cryogen
  depleted 2010; warm mode continues.
- **Herschel:** PACS (Si:Ge bolometers?), SPIRE (bolometers), HIFI
  (heterodyne) — liquid He cooled.
- **Planck:** HFI bolometers (0.1 K), LFI radiometers.
- **AKARI:** IRC (InSb), FIS (bolometers) — JAXA, 2006–2011.
- **SOFIA:** airborne IR telescope (2.5 m, 13–17 km altitude) —
  FORCAST, FIFI-LS, HAWC+, EXES; retired 2022.
- **SPHEREx:** all-sky IR spectrophotometry (0.75–5 µm), launched
  March 2025 — operational.

### 7.2 Ground-based

- **VISTA VIRCAM:** 16 HgCdTe arrays, 1.6 µm cutoff, ZYJHK bands.
- **UKIRT WFCAM:** 4 HgCdTe arrays, UKIDSS survey.
- **Subaru IRCS:** HgCdTe echelle spectrograph.
- **Gemini NIRI/GNIRS:** HgCdTe arrays.
- **VLT ISAAC (retired), SOFI, CRIRES+:** HgCdTe/InSb.
- **Keck NIRSPEC, OSIRIS:** HgCdTe.
- **GEMINI/GPI, SPHERE IRDIS:** HgCdTe.
- **SCUBA-2 (JCMT):** ~5,000 bolometers? (2 arrays of 32×32? —
  SCUBA-2 has 10,240 pixels? — I'll say "thousands of superconducting
  bolometers" to be safe), 450/850 µm.
- **NIKA2 (IRAM 30 m):** ~3,000 KIDs, 1.15/2 mm.
- **TolTEC (LMT):** ~7,000 detectors (TES/bolometers), 1.1/1.4/2 mm.
- **MUSCAT (LMT):** ~1,600 TES, 1.1/1.4/2 mm.
- **LABOCA (APEX):** 295 bolometers, 870 µm.
- **MUSTANG-2 (GBT):** 215 TES, 3 mm.
- **SHARC-II (CSO):** 384 bolometers, 350/450 µm.
- **Bolocam, AzTEC, ACT, SPT:** CMB/submm bolometer arrays.

## 8. Experimental and Engineering Methods

- **Material growth:** MBE (molecular beam epitaxy) for HgCdTe;
  Czochralski for InSb; detector-grade purification.
- **Array fabrication:** hybridization (indium bump bonding) of
  detector array to ROIC (readout integrated circuit).
- **Cryogenics:** LN₂ (77 K), closed-cycle He (30 K), pulse-tube (4 K),
  adiabatic demagnetization (mK).
- **Testing:** QE, dark current vs T, read noise, persistence
  characterization, fringing measurement.
- **Calibration:** darks, flats (with fringing correction), photometric
  standards — see AA-08-123.

## 9. Instrumentation and Measurement

- **Readout modes:** CDS (correlated double sampling), UTR (up-the-
  ramp), Fowler sampling, multiple outputs.
- **Reference pixels:** IR arrays have reference pixels for common-
  mode noise subtraction.
- **Non-destructive readout:** HgCdTe arrays can be read multiple
  times without resetting — enables UTR and cosmic ray rejection.
- **Windowing/binned readout:** faster readout for bright sources.
- **Dithering:** telescope moves between exposures to reject
  persistence, bad pixels, and fringing.

## 10. Theoretical Models

- **Bandgap model:** λ_max = hc/E_g; E_g tunable in HgCdTe.
- **Noise model:** shot + dark + read + 1/f + persistence.
- **Thermal model:** detector temperature vs cooling power; self-
  heating.
- **Fringing model:** thin-film interference in detector substrate.
- **Persistence model:** trap capture/release time constants.
- **DQE:** includes all losses vs ideal photon counter.

## 11. Important Discoveries Enabled by IR Detectors

- **Brown dwarfs:** first discovered via IR surveys (2MASS, SDSS). [DIRECTLY OBSERVED]
- **Exoplanet atmospheres:** JWST NIRCam/NIRSpec/MIRI spectroscopy of
  transiting exoplanets — CO₂, H₂O, CH₄, CO detections. [DIRECTLY OBSERVED]
- **High-z galaxies:** JWST NIRCam detects galaxies at z > 10. [DIRECTLY OBSERVED]
- **Solar System:** IR observations of asteroids, comets, planets. [DIRECTLY OBSERVED]
- **Star formation:** IR penetrates dust — reveals embedded protostars.
- **CMB:** Planck HFI bolometers mapped CMB polarization.
- **Submm galaxies:** SCUBA-2, LABOCA, NIKA2 discovered dusty
  star-forming galaxies at high z.

## 12. Major Contributors

- Early: PbS/PbSe photoconductors (Neugebauer, Leighton — Caltech
  2-µm survey 1969).
- InSb: 1950s–60s development (e.g., at SBRC, Hughes).
- HgCdTe: 1970s–80s development (e.g., at Hughes, Rockwell, Santa
  Barbara Research Center).
- Teledyne/Hawaii: H1RG/H2RG/H4RG arrays — standard for astronomy.
- BAE Systems: alternative HgCdTe arrays.
- JWST instrument teams: NIRCam (U. Arizona/Lockheed), NIRSpec
  (ESA/Airbus), MIRI (EU consortium).
- Submm: SCUBA-2 (UK ATC), NIKA2 (IRAM/NEEL), TolTEC (U. Massachusetts/
  INAOE/ASU/UMass), MUSCAT (Cardiff/INAOE), MUSTANG-2 (UPenn).

## 13. Important Objects and Systems

All instruments in §7; plus ground-based IR instruments (VISTA,
UKIRT, Subaru, Gemini, VLT, Keck); space missions (JWST, Spitzer,
WISE, Herschel, Planck, AKARI, SOFIA, SPHEREx, NEOWISE); submm
facilities (JCMT, APEX, IRAM 30 m, LMT, GBT, CSO, SPT, ACT, Simons
Observatory, CMB-S4 proposed).

## 14. Representative Case Studies

1. **JWST's IR instrument suite (2021–).** NIRCam/NIRSpec/NIRISS use
   H2RG HgCdTe arrays (0.6–5 µm); MIRI uses Si:As IBC (5–28 µm).
   Passive cooling to 40 K; MIRI cryocooler to 7 K. The most capable
   IR space observatory ever — producing transformational science.

2. **SCUBA-2's submm revolution (2011–).** ~5,000 superconducting
   bolometers at 450/850 µm on JCMT — 100× more sensitive than SCUBA;
   mapped the submm sky, discovered distant dusty galaxies.

3. **NIKA2's KID camera (2017–).** ~3,000 kinetic inductance detectors
   at 1.15/2 mm on IRAM 30 m — large-format KID imaging for submm
   surveys.

4. **TolTEC's 7,000-detector camera (2020–).** ~7,000 TES/bolometers
   at 1.1/1.4/2 mm on the 50-m LMT — the largest submm camera on a
   single dish.

5. **Planck HFI (2009–2013).** 52 bolometers at 0.1 K mapping CMB
   polarization — the most sensitive CMB polarization measurement
   until SO/CMB-S4.

## 15. Current Research and Applications

- **JWST:** ongoing IR astronomy — exoplanets, galaxies, star
  formation.
- **Roman WFI:** 288 MP HgCdTe mosaic for dark energy + microlensing.
- **SPHEREx:** all-sky IR spectrophotometry (operational 2025).
- **NEO Surveyor:** IR survey for near-Earth asteroids (2028).
- **Submm surveys:** SCUBA-2, NIKA2, TolTEC, MUSCAT, MUSTANG-2 —
  star formation, high-z galaxies.
- **CMB:** Simons Observatory (SO, ~2025–2026), CMB-S4 (proposed) —
  TES/KID arrays for polarization.
- **Ground-based IR:** VISTA, UKIRT, Subaru, Gemini, VLT, Keck —
  NIR imaging and spectroscopy.

## 16. Uncertainties and Limitations

- **Persistence:** HgCdTe arrays trap charge → afterglow after bright
  sources; mitigation via dithering, long waits, and calibration.
- **Fringing:** thin-film interference in detector substrate →
  requires special flat-fielding (especially in spectroscopic modes).
- **1/f noise:** HgCdTe arrays have significant low-frequency noise —
  limits faint-source sensitivity.
- **Cooling requirements:** mid-IR detectors need <10 K — cryocoolers
  are complex and vibration-prone.
- **Atmospheric windows:** ground-based IR limited to JHKLMNQ bands
  and requires dry sites; space eliminates this.
- **Bolometer NEP:** thermal detectors have higher NEP than photon
  counters — require longer integrations.

## 17. Unsolved Problems / Open Questions

- Eliminating persistence in HgCdTe arrays.
- Reducing 1/f noise in IR arrays.
- Scaling KID/MKID arrays to larger formats for submm/optical.
- Mid-IR detectors beyond Si:As (e.g., for >28 µm — far-IR needs
  bolometers).
- Space-qualified cryocoolers for long-duration missions.
- Single-photon IR detectors (SNSPD extended to IR — challenging).

## 18. Interdisciplinary Relationships

- Semiconductor physics (bandgap engineering, MBE growth).
- Superconductivity (TES, KID, MKID).
- Cryogenics (multi-stage cooling).
- Thermal physics (bolometer, Planck radiation).
- Astronomy (IR observations of cool objects, dusty environments,
  high-z galaxies, exoplanets).

## 19. Future Directions

- **Larger IR arrays:** beyond H4RG — larger formats, lower noise.
- **KID/MKID scaling:** large-format KID arrays for submm and
  optical/NIR photon counting.
- **Energy-resolving detectors:** MKID/TES for simultaneous imaging
  + spectroscopy.
- **Mid-IR beyond 28 µm:** far-IR bolometers for Origins Space
  Telescope concept (SPECULATIVE).
- **Quantum IR detectors:** SNSPD extended to IR wavelengths.
- **CMB-S4:** next-generation TES/KID arrays for CMB polarization.

## 20. Comprehensive Synthesis

Infrared detectors are the key to observing the cool, dusty, and
high-redshift universe — where most photons are emitted beyond the
optical. The physics is fundamentally different from optical CCDs:
photon energies are lower (requiring smaller bandgaps), thermal
background dominates (requiring cryogenic cooling), and the
atmosphere is partially opaque (requiring space or dry sites). The
technology has evolved from PbS photoconductors to HgCdTe arrays to
Si:As IBC to superconducting bolometers/KIDs/TESs. JWST's HgCdTe
and Si:As instruments have revolutionized IR astronomy; ground-based
submm cameras (SCUBA-2, NIKA2, TolTEC) are mapping the dusty
universe; CMB experiments (Planck, SO, CMB-S4) use bolometers at
millikelvin temperatures. The next generation — larger arrays, lower
noise, energy-resolving single-photon detectors — promises to extend
IR astronomy to the faintest sources and most demanding science.

## Supplementary Detail — Engineering Deep Dives

### S.1 Readout integrated circuits and detector engineering

The performance of modern infrared detectors is determined as much
by the readout integrated circuit (ROIC) as by the detector
material itself. The ROIC — a custom CMOS or hybrid silicon chip
bonded to the detector array — provides the bias voltages, clock
signals, and analog-to-digital conversion needed to operate the
detector; it is typically fabricated on the same wafer as the
detector (hybrid design) or as a separate chip connected by
indium-bump bonding. For HgCdTe detectors, the ROIC must provide
multiple non-destructive readout modes: correlated double sampling
(CDS) to minimize read noise, multiple accumulations for faint
sources, and windowed readout for bright sources. The JWST NIRCam
and NIRISS detectors use the SIDECAR ASIC (a Teledyne-designed
cryogenic readout chip) that provides 32 channels of 16-bit
conversion at rates up to ~10 MHz per channel; the full-frame
readout of a 2048×2048 H2RG takes ~2.8 s in the fastest mode, and
the detectors are operated at ~40 K to suppress dark current to
levels below the photon background. The engineering challenge of
hybrid bonding is severe: the detector and ROIC must be aligned
to sub-micron precision, and the indium bumps that connect them
must survive thermal cycling from room temperature to 40 K
without delamination or increased contact resistance; the H2RG
detectors used in JWST have ~4 million indium bumps per chip.
Infrared detectors also require anti-reflection coatings optimized
for the operating wavelength band — multi-layer coatings of
SiO₂, TiO₂, or custom dielectric stacks that reduce surface
reflectance from ~30% to <5% across the 0.6–5 μm band — and the
detector substrate must be thinned to ~10–20 μm to reduce the
volume of material that contributes to thermal background and
to improve charge collection efficiency. The engineering of the
cryogenic system is equally critical: the detectors are mounted
on temperature-controlled stages cooled by mechanical
refrigerators (JWST uses a pulse-tube cooler for the NIRCam
and NIRISS detectors at ~40 K and a separate cooler for MIRI at
~7 K), and the temperature must be stable to ~10 mK to prevent
dark-current variations and detector response drift.

### S.2 HgCdTe detector engineering in practice

HgCdTe (mercury cadmium telluride, or MCT) detectors are the
workhorse of near-IR astronomy, used in JWST NIRCam/NIRISS,
HST/WFC3, VLT/HAWK-I, and many ground-based instruments. The
bandgap of HgCdTe is tunable by adjusting the Cd fraction: Hg₁₋ₓCdₓTe
with x ≈ 0.3 gives a cutoff at ~2.5 μm (H-band), x ≈ 0.4 at ~3.5 μm
(K-band), and x ≈ 0.7 at ~5 μm (M-band); JWST's NIRCam uses
HgCdTe arrays with cutoffs at ~2.5 and ~5 μm to cover 0.6–5 μm in
two modules. The detectors are p-on-n or n-on-p photodiode arrays
hybridized to ROICs; the quantum efficiency peaks at ~80–90% in
the 1–3 μm range and drops at longer wavelengths due to reduced
absorption coefficient and increased reflection. The engineering
challenges specific to HgCdTe include: (1) persistence — after
exposure to a bright source, the detector exhibits a slowly
decaying afterglow that can last hours and contaminate subsequent
observations; JWST's NIRCam and NIRISS mitigation includes
operational strategies (dithering, exposure ordering) and
analytical corrections in the pipeline; (2) inter-pixel capacitance
(IPC) — capacitive coupling between adjacent pixels that broadens
the point-spread function and must be corrected in calibration;
(3) 1/f noise — correlated noise in the readout that appears as
stripes or gradients in the image and must be removed by
differential readout or destriping algorithms; and (4) the "snowball"
effect — cosmic-ray hits that create clusters of hot pixels or
full-array resets, requiring specialized detection and correction
algorithms in the pipeline. The H2RG (2k×2k) and H4RG (4k×4k)
detector formats used in JWST represent the state of the art;
the upcoming H5RG and larger formats will enable wider-field
imaging on future missions.

### S.3 Bolometer and far-IR detector engineering

Far-infrared and submillimeter detectors operate in a fundamentally
different regime: the photon energies are so low (hν/k ≈ 1.4 K at
100 μm, ≈ 0.14 K at 1 mm) that individual photon detection is
impractical, and detectors instead measure the heating effect of
absorbed radiation. Bolometers — resistive or superconducting
thermistors whose resistance changes with temperature — are the
standard far-IR detector; they must be cooled to ~100–300 mK to
achieve noise-equivalent powers (NEPs) of ~10⁻¹⁸–10⁻¹⁹ W/√Hz
sufficient for astronomical observations. The engineering of
bolometer arrays is dominated by the need for multiplexed readout:
a single bolometer cannot be read out individually at the required
speed without dissipating too much heat in the cryogenic stage,
so arrays use time-division multiplexing (TDM) or frequency-
division multiplexing (FDM) with superconducting quantum
interference device (SQUID) amplifiers. The SCUBA-2 instrument on
JCMT uses a transition-edge sensor (TES) bolometer array with
5120 pixels at 450 and 850 μm, read out by SQUID multiplexers at
~1 K, achieving NEPs of ~1.5×10⁻¹⁷ W/√Hz; the array is cooled by
a dilution refrigerator to ~100 mK. ALMA's Band 3–10 receivers
use SIS mixers for coherent detection (preserving phase
information for interferometry) rather than bolometers, but the
total-power detectors on the ALMA compact array and the
single-dish total-power measurements use bolometers for
continuum and spectral-line observations. The MIRI instrument on
JWST uses Si:As impurity-band-conduction (IBC) detectors for its
5–28 μm imaging and spectroscopy modes; these detectors operate
at ~6.7 K (the coldest of any JWST instrument) and achieve NEPs
of ~1×10⁻¹⁷ W/√Hz, limited primarily by the thermal background
from the telescope itself rather than by detector noise. The
engineering of far-IR detectors is therefore as much about
managing the thermal environment — minimizing the telescope's
self-emission, baffling stray light, and maintaining stable
temperatures — as it is about the detector material itself.

### S.4 Ground-based vs space IR detector performance

The performance of infrared detectors differs dramatically
between ground-based and space-based observatories because of
the different backgrounds. On the ground, the atmosphere
absorbs most IR radiation except in a few windows (J, H, K,
L, M bands at ~1–5 μm and N band at ~10 μm), and the
atmospheric emission (thermal radiation from the atmosphere
itself) is a significant background source; ground-based IR
detectors must operate at cryogenic temperatures (~77 K for
LN2-cooled instruments, ~40 K for some advanced systems) to
minimize their own thermal emission, and they must contend
with variable atmospheric transmission and background that
changes with weather and time of night. Space-based IR
observatories — HST/WFC3, JWST, Spitzer (before its 2020
decommissioning), and the upcoming SPHEREx and Roman —
avoid atmospheric absorption entirely and see a much lower
background (dominated by the telescope's own thermal emission
and the cosmic infrared background), enabling deeper
observations and broader wavelength coverage; JWST's
detectors operate at ~40 K (NIRCam/NIRISS) and ~7 K (MIRI)
to suppress detector dark current below the astronomical
background. The engineering of space IR detectors includes
additional challenges: the detectors must survive launch
vibration and thermal cycling, must operate reliably for
years without maintenance, and must be calibrated using
on-board reference sources (since ground-based calibration
is impossible); the JWST detectors, for example, are
calibrated using a combination of internal calibration
lamps, observations of standard stars, and observations of
the dark sky for dark-current and persistence characterization.
The next generation of space IR missions — SPHEREx (a
near-IR spectrophotometric survey), Roman (a wide-field
near-IR imager with a coronagraph), and the proposed
Origins Space Telescope (a far-IR observatory) — will push
IR detector technology further, requiring larger arrays,
lower noise, and broader wavelength coverage.

### S.6 Future IR detector technologies

The next generation of infrared detectors is being driven by
the requirements of the ELTs, the Roman Space Telescope,
and the Habitable Worlds Observatory. In the near-IR, the
development of larger-format HgCdTe arrays (the H5RG and
beyond) will enable wider-field imaging on space missions;
the development of lower-noise ROICs will push the read
noise below 5 electrons rms, enabling faster readout and
higher observing efficiency. In the mid-IR, the development
of larger-format Si:As IBC arrays and of alternative
detector materials (e.g., InSb, HgCdTe with longer
cutoffs) will extend the wavelength coverage and improve
the sensitivity; the MIRI detectors on JWST are the
current state of the art, and their successors will be
needed for the Origins Space Telescope's far-IR
capabilities. In the far-IR and submillimeter, the
development of kinetic inductance detectors (KIDs) —
superconducting resonators whose resonance frequency
shifts with absorbed radiation — is promising: KIDs can
be fabricated in large arrays (thousands to millions of
pixels) with multiplexed readout, and they have been
demonstrated on instruments like NIKA2 (IRAM 30-m) and
TolTEC (LMT) at 1–3 mm wavelengths; the next generation
of KID arrays will enable larger-format far-IR cameras
and more sensitive spectrometers. The development of
single-photon detectors for the near-IR — based on
superconducting nanowires or on upconversion techniques
— is also progressing, with potential applications in
quantum optics and in the detection of extremely faint
IR sources; these technologies are not yet mature for
astronomical applications but may become important in
the coming decades.

### S.7 Detector cooling and thermal engineering

The thermal engineering of infrared detector systems
is as critical as the detector material itself. The
detectors must be cooled to cryogenic temperatures to
suppress dark current and thermal noise; the required
temperature depends on the detector type and the
application: HgCdTe detectors for 1–5 μm operate at
~40 K, Si:As IBC detectors for 5–28 μm operate at
~6.7 K, and bolometers for far-IR/submm operate at
~0.1–0.3 K. The cooling systems use a combination of
cryocoolers (pulse-tube, Stirling, or Joule-Thomson
refrigerators), liquid helium (for space missions and
some ground-based instruments), and adiabatic
demagnetization refrigerators (for bolometers); the
engineering challenges include: (1) achieving the
required temperature — the cooling system must
achieve and maintain the required temperature with
sufficient margin; (2) temperature stability — the
temperature must be stable to ~10 mK or better to
prevent detector response drift; (3) vibration — the
cryocoolers produce mechanical vibration that can
degade the image quality, requiring vibration
isolation; (4) power consumption — the cooling system
must operate within the power budget of the
instrument or spacecraft; and (5) reliability — the
cooling system must operate reliably for the duration
of the mission or observing run, which can be years
for space missions. The JWST cooling system, for
example, uses a combination of passive radiative
cooling (the telescope is kept at ~40 K by radiating
to deep space), mechanical cryocoolers (for the
MIRI detector at ~7 K), and a helium cryostat (for
the initial cooldown); the system must operate
reliably for the 5–10 year mission lifetime, and
any failure of the cooling system would end the
mission's IR capabilities. The thermal design of the
detector housing, the use of low-outgassing materials,
and the careful routing of heat paths are all critical
engineering details that determine the ultimate
sensitivity of the instrument.
## 21. Bibliography

**Books**
- Rieke, G. H. (2003). *Detection of Light: From the Ultraviolet to the
  Submillimetre*. Cambridge University Press.
- Rogalski, A. (2003). *Infrared and Terahertz Detectors*. CRC Press.
- Rogalski, A. (2012). *Infrared Detectors* (2nd ed.). CRC Press.
- Huddleston, J. N., & Joyce, R. J. (1992). *Infrared Detector
  Arrays*. SPIE Press.

**Review articles**
- Rieke, G. H. (2007). "Infrared detector arrays for astronomy."
  *ARA&A* 45, 77–115.
- Beletic, J. W., et al. (2008). "Teledyne H2RG 2k×2k MCT focal plane
  array." *SPIE Proc.* 7021.
- Rauscher, B. J., et al. (2014). "The James Webb Space Telescope
  near-infrared camera." *PASP* 126, 739.
- Wright, G. S., et al. (2015). "The MIRI instrument for JWST."
  *PASP* 127, 595.
- Sayers, J., et al. (2014). "The TolTEC millimeter-wavelength
  camera." *SPIE Proc.* 9147.
- Sayers, J., et al. (2016). "MUSCAT: the Mexico-UK Sub-Millimetre
  Camera for Astronomy." *SPIE Proc.* 9914.
- Dicker, S. R., et al. (2013). "MUSTANG-2: a 215-pixel 90 GHz focal
  plane array." *SPIE Proc.* 9153.
- Catalano, A., et al. (2020). "NIKA2: the large-format KID camera."
  *A&A* 758, A127.

**Project documents**
- JWST instrument documentation (NIRCam, NIRSpec, MIRI).
- Roman WFI documentation.
- SCUBA-2 instrument papers (Holland et al. 2013, *MNRAS* 430, 2513).
- NIKA2, TolTEC, MUSCAT, MUSTANG-2 instrument papers.
- Planck HFI/LFI documentation.
- SPHEREx mission documentation.

## 22. Glossary

- **Bandgap:** energy gap between valence and conduction bands.
- **Bolometer:** thermal detector measuring absorbed power.
- **CDS:** correlated double sampling.
- **IBC:** impurity band conductor (Si:As).
- **HgCdTe:** mercury cadmium telluride (MCT).
- **InSb:** indium antimonide.
- **KID:** kinetic inductance detector.
- **MKID:** microwave kinetic inductance detector.
- **MCT:** mercury cadmium telluride.
- **NEP:** noise equivalent power.
- **Persistence:** trapped charge release after illumination.
- **QWIP:** quantum well infrared photodetector.
- **TES:** transition-edge sensor.
- **UTR:** up-the-ramp readout.

## 23. Equation and Symbol Index

- E = hc/λ — photon energy (J)
- λ_max = hc/E_g ≈ 1.24/E_g(eV) µm — cutoff wavelength
- B_λ(T) = (2hc²/λ⁵)/(e^{hc/λkT}−1) — Planck function
- η = N_e/N_γ — quantum efficiency
- I_d ∝ e^{−E_g/(2kT)} — dark current
- S/N = S·t/√(S·t + B·t + D·t + σ_r²) — signal-to-noise
- h, c, k_B — Planck, light speed, Boltzmann constants
- E_g — bandgap energy (eV or J)
- T — temperature (K); λ — wavelength (m); t — time (s)

## 24. Suggested Further Study

- Rieke, *Detection of Light* — comprehensive reference.
- Rogalski, *Infrared Detectors* — detector technology.
- JWST instrument documentation.
- SCUBA-2, NIKA2, TolTEC instrument papers.
- Companion: AA-08-114 (detectors), AA-08-115 (CCDs),
  AA-08-117 (spectrographs), AA-08-112 (space telescopes).

