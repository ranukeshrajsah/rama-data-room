---
domain_id: AA-07-103
title: Spectroscopy
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-07
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/07_OBSERVATIONAL_ASTRONOMY/spectroscopy.md
document_type: document
last_reviewed: 2026-11-24
---

# Spectroscopy

## Abstract

Spectroscopy is the measurement of the distribution of light (or other electromagnetic radiation) as a function of wavelength or frequency. It is the most powerful tool in astronomy: by dispersing light into its component wavelengths, spectroscopy reveals the composition, temperature, density, velocity, and magnetic field of celestial objects. This treatise covers the physics of spectral formation (blackbody radiation, atomic and molecular transitions, scattering, and line broadening), the instrumentation (gratings, prisms, echelle spectrographs, fiber optics, integral field units), the major spectroscopic techniques (low-resolution classification, medium-resolution stellar/galaxy work, high-resolution precision work, time-domain spectroscopy), the scientific applications (stellar classification, chemical abundances, radial velocities, exoplanet atmospheres, cosmology), and the modern surveys that have produced spectra for millions of objects (SDSS, LAMOST, DESI, WEAVE, 4MOST, Gaia RVS). Spectroscopy is the primary means by which astronomy moved from description to quantitative physical understanding.

## Keywords

spectroscopy, spectra, absorption lines, emission lines, grating, echelle, fiber optics, integral field unit, resolution, Doppler shift, chemical abundances, radial velocity, exoplanet atmospheres, SDSS, DESI

## 1. Definition and Scope

Spectroscopy measures the intensity of radiation as a function of wavelength (or frequency, or energy). It produces a spectrum — a plot or data array of intensity vs. wavelength — that encodes physical information:

- **Continuous spectrum:** thermal radiation (blackbody) from hot objects.
- **Absorption lines:** dark features where atoms/molecules absorb specific wavelengths (stellar photospheres, interstellar gas).
- **Emission lines:** bright features where atoms/molecules emit at specific wavelengths (ionized gas, nebulae, AGN).
- **Broad features:** molecular bands, dust features, relativistic broadening.

Spectroscopy is distinct from photometry (integrated flux in bands) and astrometry (positions). It is the primary tool for determining physical properties of celestial objects. This treatise covers optical/IR spectroscopy primarily; X-ray and gamma-ray spectroscopy are treated in AA-07-095/096.

## 2. Historical Origins

Spectroscopy began with Newton's discovery of the spectrum (1666) and Fraunhofer's discovery of solar absorption lines (1814–1815). Kirchhoff and Bunsen (1859) established that each element produces characteristic spectral lines — the foundation of astrophysical spectroscopy. The Harvard College Observatory (Pickering, Cannon) classified stellar spectra photographically; the MK (Morgan–Keenan) classification system (1943) refined it. The 20th century brought photoelectric and electronic detectors; the 21st century brought massive spectroscopic surveys (SDSS, LAMOST, DESI) and space-based UV/X-ray spectroscopy (IUE, HST, FUSE, Chandra, XMM-Newton, XRISM).

## 3. Fundamental Physical Principles

### 3.1 Spectral formation

Spectra arise from three processes:

- **Thermal emission:** hot objects emit continuous blackbody radiation (Planck function). The spectrum's shape measures temperature.
- **Atomic transitions:** electrons transition between energy levels, absorbing or emitting photons at specific wavelengths. Each element/ion has unique transition wavelengths — the basis of chemical analysis.
- **Molecular transitions:** molecules have rotational, vibrational, and electronic transitions producing bands (e.g., TiO bands in cool stars, CO bands in cool stars/giants, H₂O in brown dwarfs).
- **Scattering:** Thomson scattering in ionized gas produces broad features; Rayleigh scattering affects blue light.

### 3.2 Line broadening

Spectral lines are broadened by:

- **Natural broadening:** uncertainty principle; smallest broadening.
- **Doppler broadening:** thermal motion of atoms; $\Delta\lambda/\lambda = v_{th}/c$ where $v_{th} = \sqrt{2k_BT/m}$.
- **Pressure (Stark) broadening:** collisions perturb energy levels; important in dense atmospheres.
- **Rotation:** stellar rotation broadens lines by $v\sin i$.
- **Zeeman splitting:** magnetic fields split lines; measures magnetic fields.
- **Instrumental broadening:** spectrograph resolution.

### 3.3 Doppler shift and radial velocity

The Doppler shift measures line-of-sight velocity:

$$\frac{\Delta\lambda}{\lambda_0} = \frac{v_r}{c}$$

For $v_r = 30$ km/s (typical stellar), $\Delta\lambda/\lambda = 10^{-4}$ — easily measurable at high resolution. Radial velocities measure stellar motions, binary orbits, exoplanet wobble, and cosmological redshift.

**Worked example:** For Hα at 6563 Å, a star with $v_r = +50$ km/s (receding) has $\Delta\lambda = 6563 \times 50/3\times10^5 = 1.09$ Å — a shift of ~1 Å, easily measured with R~5000 spectroscopy ($\Delta\lambda_{res} = 6563/5000 = 1.3$ Å — marginal; R~20000 needed for precision).

### 3.4 Spectral resolution

Resolution $R = \lambda/\Delta\lambda$ determines the ability to separate close features and measure precise velocities. Low resolution (R~100–1000) for classification; medium (R~1000–10000) for abundances; high (R~20000–100000+) for precision radial velocities, isotopic ratios, and exoplanet atmospheres.

## 4. Instrumentation and Measurement

### 4.1 Spectrograph designs

- **Prism spectrographs:** simple; low resolution; historical.
- **Grating spectrographs:** diffraction gratings disperse light; standard for most spectroscopy.
- **Echelle spectrographs:** high dispersion + cross-dispersion; produce many orders on a 2D detector; used for high-resolution work (e.g., HARPS, ESPRESSO, PEPSI).
- **Fiber-fed spectrographs:** optical fibers route light from telescope focal plane to spectrograph; enables multi-object spectroscopy (e.g., SDSS BOSS, DESI).
- **Integral field units (IFUs):** lenslet or image-slicer arrays produce spectra for every spatial element; used for extended sources (e.g., MUSE, KCWI, NIRSpec).
- **Slitless spectroscopy:** disperses all light in field without slit; used for surveys (e.g., Gaia RVS, Euclid NISP).

### 4.2 Major spectroscopic surveys

- **SDSS (Sloan Digital Sky Survey, 2000–present):** fiber-fed spectrographs; ~4 million spectra of galaxies, quasars, stars; defined modern survey spectroscopy.
- **LAMOST (Large Sky Area Multi-Object Fiber Spectroscopic Telescope, China, 2012–present):** 4000 fibers; ~10 million spectra; largest spectroscopic survey.
- **DESI (Dark Energy Spectroscopic Instrument, 2021–present):** 5000 robotic fiber positioners; ~40 million spectra planned; BAO and galaxy evolution.
- **WEAVE (William Herschel Telescope, 2023–present):** ~1000 fibers; multi-object spectroscopy.
- **4MOST (VISTA, planned ~2025):** ~2400 fibers; southern-hemisphere spectroscopic survey.
- **Gaia RVS (Radial Velocity Spectrometer):** slitless spectroscopy at 847–874 nm; radial velocities for ~30 million stars.
- **APOGEE (SDSS-IV, 2014–2020):** near-IR spectroscopy of ~700,000 stars; chemical abundances for Galactic archaeology.
- **GALAH (Australia):** ~1 million stellar spectra for chemical tagging.
- **Gaia-ESO Survey:** ~100,000 stars with high-resolution spectroscopy.

### 4.3 Space spectroscopy

- **IUE (1978–1996):** UV spectroscopy of ~100,000 sources.
- **FUSE (1999–2007):** far-UV spectroscopy of the hot ISM.
- **HST/STIS+COS (1990–present):** UV/optical spectroscopy; premier UV spectrograph.
- **Chandra/XMM-Newton gratings:** high-resolution X-ray spectroscopy.
- **XRISM/Resolve (2023–present):** microcalorimeter X-ray spectroscopy (~5 eV resolution).
- **JWST/NIRSpec:** near-IR spectroscopy (0.7–5.3 μm) with multi-object and IFU modes.

## 5. Mathematical Foundations

### 5.1 Doppler formula

$$\frac{\Delta\lambda}{\lambda_0} = \frac{v_r}{c} \quad \Rightarrow \quad v_r = c\frac{\lambda - \lambda_0}{\lambda_0}$$

For relativistic velocities, the relativistic Doppler formula applies:

$$\frac{\lambda}{\lambda_0} = \sqrt{\frac{1+\beta}{1-\beta}}$$

### 5.2 Equivalent width

The equivalent width (EW) measures line strength:

$$W = \int \left(1 - \frac{F_\lambda}{F_c}\right)d\lambda$$

for absorption lines (positive) or emission lines (negative). EW is independent of spectral resolution and measures the total absorbed/emitted energy.

### 5.3 Curve of growth

The relation between EW and column density $N$ has three regimes: linear (weak lines, $W \propto N$), square-root (saturated, $W \propto \sqrt{\ln N}$), and damping (very strong, $W \propto \sqrt{N}$). The curve of growth analysis derives abundances from EW.

### 5.4 Spectral resolution and sampling

The resolving power $R = \lambda/\Delta\lambda$; Nyquist sampling requires ≥2 pixels per resolution element. For precision radial velocities, instrumental stability is critical (e.g., HARPS achieves ~1 m/s precision via fiber scrambling and temperature control).

## 6. Observational Evidence and Major Discoveries

- **Stellar classification:** the MK system classifies stars by spectral type (temperature) and luminosity class; spectral lines reveal composition. [OBSERVATIONALLY INFERRED]
- **Chemical abundances:** high-resolution spectroscopy measures elemental abundances in stars; Galactic archaeology reconstructs the Milky Way's formation history. [OBSERVATIONALLY INFERRED]
- **Radial velocities:** spectroscopic binaries yield stellar masses; exoplanet RVs detect planets; Gaia RVS measures millions of stellar velocities. [OBSERVATIONALLY INFERRED]
- **Exoplanet atmospheres:** transmission spectroscopy (HST, JWST) and high-resolution spectroscopy (CRIRES, ESPRESSO) detect atmospheric molecules (H₂O, CO, CH₄, Na, K). [DIRECTLY OBSERVED]
- **AGN broad-line regions:** UV/optical spectra of quasars show broad emission lines from gas orbiting supermassive black holes; reverberation mapping constrains black hole masses.
- **Interstellar medium:** absorption lines (Na I D, Ca II H&K, diffuse interstellar bands) probe gas and dust along the line of sight.
- **Cosmology:** Lyman-alpha forest (high-z quasars) probes the intergalactic medium; BAO in galaxy spectra measures cosmic distances.
- **Solar system:** spectroscopy of planets, moons, asteroids, and comets reveals compositions.

## 7. Classification Systems and Theoretical Models

Spectral types: O, B, A, F, G, K, M (temperature sequence, hot to cool); luminosity classes I–V (supergiant to dwarf). Galaxy spectra: absorption-line (ellipticals), emission-line (star-forming), AGN (broad/narrow lines). Theoretical models include: stellar atmosphere models (TLUSTY, PHOENIX, ATLAS9), non-LTE line formation, molecular equilibrium, and spectral synthesis codes.

## 8. Current Research and Unsolved Problems

- **Exoplanet atmospheres:** JWST is revolutionizing transmission spectroscopy; biosignature searches are ongoing.
- **Galactic archaeology:** large spectroscopic surveys (APOGEE, GALAH, Gaia-ESO) map chemical abundances to reconstruct the Milky Way's formation.
- **Dark energy:** DESI's BAO measurements constrain dark energy; spectroscopic redshifts are essential.
- **Precision RV:** extreme-precision spectrographs (ESPRESSO, EXPRES, NEID) achieve <1 m/s precision for Earth-mass exoplanet detection.
- **Unsolved:** the detailed physics of line formation in complex atmospheres; the origin of abundance anomalies; the mechanism of broad-line region variability; the composition of exoplanet atmospheres.

## 9. Interdisciplinary Relationships

Spectroscopy intersects atomic physics (energy levels, transition probabilities), molecular physics (bands, isotopologues), plasma physics (ionization, excitation), radiative transfer (line formation), and statistics (abundance analysis, RV fitting).

## 10. Future Directions

- **ELT spectrographs:** ANDES (high-resolution optical), METIS (MIR), HARMONI (NIR IFU) on the ELT.
- **Massive multiplexed surveys:** DESI, 4MOST, WEAVE will produce tens of millions of spectra.
- **Space spectroscopy:** JWST continues; future UV/optical space telescopes proposed.
- **Time-domain spectroscopy:** rapid-response spectroscopy of transients (e.g., for GRBs, supernovae).
- **High-resolution IR spectroscopy:** CRIRES+, IGRINS, and future instruments for exoplanet atmospheres.

## Extended Coverage (depth-expansion pass)

### 14. Spectrograph Types and Architectures

#### 14.1 Long-slit spectrographs

Long-slit spectrographs disperse light from a narrow slit onto a detector, producing a 2D spectrum where one axis is wavelength and the other is position along the slit. They are the workhorse of ground-based spectroscopy, used for: stellar classification, galaxy redshifts, supernova spectroscopy, and spatially resolved spectroscopy of extended sources. Examples: VLT/FORS2 (long-slit mode), VLT/X-shooter (three-arm echelle spectrograph covering 300–2500 nm), Keck/DEIMOS (multi-object + long-slit), Keck/LRIS (dual-beam optical), Gemini/GMOS (multi-object + long-slit), Magellan/IMACS and LDSS, and the upcoming ELT/HARMONI (integral-field + long-slit).

#### 14.2 Echelle spectrographs

Echelle spectrographs use a high-order diffraction grating in near-Littrow configuration to achieve very high spectral resolution (R ~ 40,000–100,000) across a broad wavelength range by cross-dispersing the orders onto the detector. Examples: VLT/UVES (R~40,000–110,000, 300–1100 nm), Keck/HIRES (R~36,000–85,000), Keck/ESI (R~8,000–13,000, 390–1100 nm), Subaru/HDS (R~48,000–160,000), Magellan/MIKE (R~28,000–83,000, two arms 335–950 nm), VLT/ESPRESSO (R~140,000–190,000, 380–788 nm — the highest-resolution optical spectrograph), HARPS (R~115,000, 3.6 m ESO, dedicated to exoplanet radial velocities), and HARPS-N (TNG). Echelle spectrographs are essential for: precise radial velocities (exoplanets), chemical abundances (stellar archaeology), interstellar medium studies, and quasar absorption-line systems.

#### 14.3 Multi-object spectrographs

Multi-object spectrographs (MOS) obtain spectra of hundreds to thousands of targets simultaneously using fiber optics or slit masks. Fiber-fed systems: SDSS/BOSS/eBOSS (1000 fibers, R~2000), DESI (5000 robotically positioned fibers, R~2000–5000, 360–980 nm), 4MOST (2400 fibers, R~4000–20,000, southern sky), WEAVE (1000 fibers, R~4000–20,000, northern sky), Subaru/PFS (2400 fibers, R~2000–4000), SDSS-V (dual hemispheres). Slit-mask systems: VLT/VIMOS (retired), VLT/MUSE (integral-field), Keck/MOSFIRE (near-IR multi-object, R~3000–3600), Keck/DEIMOS (multi-object, R~2000–5000), Gemini/GMOS. MOS surveys have produced the largest spectroscopic datasets in astronomy: SDSS DR17 has ~5 million spectra; DESI will obtain ~40 million galaxy and quasar spectra over 5 years.

#### 14.4 Integral-field spectrographs (IFUs)

Integral-field spectrographs (IFS) obtain spectra at every spatial position in a 2D field of view, producing a data cube (x, y, λ). Examples: VLT/MUSE (optical, 1–2.5 arcmin FOV, R~3000, 480–930 nm — the 'MUSE galaxy survey' mapped thousands of galaxies), VLT/SINFONI (near-IR, adaptive optics + IFS, R~2000–4000), Keck/OSIRIS (near-IR AO IFS), Gemini/NIFS and GPI (IFU behind extreme AO for high-contrast spectroscopy), JWST/NIRSpec IFU and NIRISS (space-based IFU), and ELT/HARMONI (first-light ELT instrument, optical-NIR IFU). IFUs are essential for: spatially resolved kinematics of galaxies, star-forming regions, AGN, and protoplanetary disks; mapping chemical abundances across extended sources; and studying the ionized gas in galaxy clusters.

#### 14.5 Slitless spectrographs and grisms

Slitless spectrographs use grisms (grating + prism) to disperse all light in the field of view without a slit, enabling spectroscopy of every object in the field simultaneously. Examples: HST/WFC3 grisms (G102, G141; R~100–200, 0.8–1.7 μm), HST/ACS grisms (G800L; R~90, 0.55–1.0 μm), Euclid/NISP (slitless spectroscopy, R~380–250, 1.1–2.0 μm — will obtain spectra of ~50 million galaxies), Roman/Grism (slitless spectroscopy, R~460–880, 1.0–1.9 μm — will obtain spectra of ~10 million galaxies). Slitless spectroscopy trades spectral resolution for multiplex advantage and is ideal for surveys of faint, high-redshift galaxies where individual targeting is impractical.

#### 14.6 High-energy spectrographs

X-ray spectrographs: Chandra/HETG (High-Energy Transmission Grating; R~100–1000, 0.4–10 keV), Chandra/LETG (Low-Energy Transmission Grating; R~10–5000 depending on energy), XMM-Newton/RGS (Reflection Grating Spectrometer; R~100–500, 0.35–2.5 keV), XRISM/Resolve (microcalorimeter; R~1300 at 6 keV, 0.3–12 keV — the first high-resolution X-ray calorimeter, resolving Fe K lines), Astro-H/Hitomi/Resolve (predecessor, lost 2016), and proposed missions (Athena/X-IFU with R~3000 at 7 keV, Lynx/HDXI). X-ray spectroscopy resolves emission lines from highly ionized plasma (Fe, Si, S, O, Ne) and measures Doppler shifts and line widths for kinematics and turbulence.

Gamma-ray spectrographs: Fermi/LAT (pair-conversion telescope, ~20 MeV–300 GeV, energy resolution ~10% at 1 GeV), INTEGRAL/SPI (coded-mask spectrometer, 20 keV–8 MeV, R~500 at 1 MeV), Compton telescopes (COMPTEL, COSI). Gamma-ray spectroscopy measures nuclear lines (e.g., 26Al at 1.809 MeV, 60Fe at 1.173/1.332 MeV) from nucleosynthesis and annihilation lines (511 keV positron-electron annihilation).

#### 14.7 Radio and sub-mm spectrometers

Radio spectroscopy measures spectral lines (HI 21 cm, OH, H2O masers, molecular lines) and continuum spectra. Key instruments: Arecibo (retired, 305 m — discovered many pulsars and HI), GBT (100 m, Green Bank), FAST (500 m, China — world's largest filled-aperture radio telescope), Effelsus? no — Effelsberg 100 m (MPIfR), Parkes 64 m (Murriyang), and interferometers (VLA, VLBA, ATCA, MeerKAT, ASKAP, LOFAR, MWA, ALMA, NOEMA, SMA, IRAM PdBI). ALMA's correlator provides up to 3840 spectral windows with channel widths down to ~kHz, enabling high-resolution spectroscopy of molecular lines in protoplanetary disks, star-forming regions, and galaxy nuclei. NOEMA (NOrthern Extended Millimeter Array; upgraded IRAM array) and SMA provide northern sub-mm coverage. Single-dish spectrometers (e.g., GBT/VEGAS, FAST/19-beam receiver) provide wide-field spectral mapping of HI and molecules.

### 15. Spectroscopic Techniques and Calibration

#### 15.1 Wavelength calibration

Precise wavelength calibration is essential for Doppler measurements. Techniques: Th-Ar hollow-cathode lamps (standard for optical echelle spectrographs; ~1000–3000 lines covering 350–1100 nm), Fabry–Pérot etalons (provide a dense comb of lines for drift monitoring), laser frequency combs (provide a perfectly uniform grid of lines with known frequencies — used by ESPRESSO, EXPRES, NEID for exoplanet radial velocities to ~10 cm/s precision), and telluric absorption lines (O2, H2O lines used as secondary wavelength references for telluric correction and drift monitoring). For space-based spectrographs (HST/COS, STIS), wavelength calibration uses onboard Pt-Ne lamps or the known positions of geocoronal lines.

#### 15.2 Telluric correction

Ground-based spectroscopy is contaminated by telluric absorption (O2 bands at 686–695 nm and 758–775 nm, H2O bands throughout the optical and near-IR, CO2 at 1.4/2.0 μm, CH4 at 1.6/2.3 μm). Correction methods: (1) observe a telluric standard star (hot, rapidly rotating star with few intrinsic lines) at similar airmass and ratio it out; (2) model the telluric transmission using radiative-transfer codes (e.g., molecfit, TelFit) and atmospheric profiles (from radiosondes or numerical weather models); (3) use telluric lines themselves as wavelength references. Precise telluric correction is critical for exoplanet atmospheric spectroscopy (transmission spectroscopy of exoplanet atmospheres requires removing telluric contamination to <1% of the stellar flux) and for measuring weak interstellar lines.

#### 15.3 Flux calibration and response functions

Spectroscopic flux calibration converts detector counts to physical flux units (erg s⁻¹ cm⁻² Å⁻¹ or Jy). Methods: observe spectrophotometric standard stars (e.g., BD+17°4708, GD 71, G191-B2B — white dwarfs with known spectra) at similar airmass; or use flux-calibrated standard stars (e.g., Vega, Sirius). The instrument response function R(λ) = F_true(λ)/F_obs(λ) is derived from standard-star observations and applied to science targets. For surveys (e.g., SDSS), flux calibration is tied to the photometric system (the spectrum is calibrated to match the photometry). Telluric absorption and atmospheric extinction must be corrected before or during flux calibration; for precision work (e.g., exoplanet transmission spectroscopy), the response function must be stable to ~0.1%.

#### 15.4 Radial velocity precision

Precise radial velocities (RVs) are measured via Doppler shifts of spectral lines. Techniques: cross-correlation with a template spectrum (e.g., TODCOR for binary stars), least-squares deconvolution (LSD) for least-squares fitting of line profiles, and forward modeling of the full spectrum. Precision is limited by: photon noise (σ_RV ~ (c/R) × (S/N)⁻¹ × (line contrast)⁻¹), instrumental stability (spectrograph drift, controlled by temperature stabilization and wavelength calibration), and stellar variability (starspots, granulation, pulsations — the 'stellar jitter' floor ~1–10 m/s for Sun-like stars). State-of-the-art RV precision: ~10–30 cm/s for HARPS/ESPRESSO on bright, quiet stars (enabling detection of Earth-mass planets in the habitable zone), ~1–3 m/s for typical survey instruments, and ~10–100 m/s for multi-object surveys. The RV method has discovered ~70% of known exoplanets.

#### 15.5 Spectral classification and analysis

Stellar spectral classification (OBAFGKM + L/T/Y for brown dwarfs) is based on the presence and strength of absorption lines (e.g., Balmer lines peak at A0, Ca II H&K strong in F–K, TiO bands in M stars, methane in T dwarfs). Galaxy classification uses emission/absorption line ratios (e.g., BPT diagram: [O III]/Hβ vs [N II]/Hα separates star-forming galaxies, AGN, and LINERs) and 4000 Å break strength. Quasar classification uses broad emission lines (Lyα, C IV, C III], Mg II) and continuum slope. AGN classification uses line widths (broad vs narrow), line ratios, and variability. Supernova classification uses spectral features at specific phases (e.g., Si II λ6355 for Type Ia, Hα for Type II).

### 16. Major Discoveries Enabled by Spectroscopy

- **Chemical abundances and stellar archaeology**: High-resolution spectroscopy (e.g., VLT/UVES, Keck/HIRES, GALAH, APOGEE) measures elemental abundances in stars to ~0.01 dex precision, revealing the chemical evolution of the Galaxy, the origin of elements (r-process, s-process), and the accretion history of the Milky Way (via 'chemically tagged' stellar populations).
- **Exoplanet atmospheres**: Transmission spectroscopy (HST/WFC3, JWST/NIRSpec, Spitzer/IRAC) has detected water vapor, methane, CO, CO₂, and other molecules in the atmospheres of hot Jupiters and warm Neptunes; high-resolution spectroscopy (CRIRES+, ESPRESSO) has detected atomic and molecular species via cross-correlation techniques.
- **The accelerating universe**: Type Ia supernova spectroscopy (SDSS, DES, Pantheon+) provided the spectra used to measure redshifts and light-curve shapes, leading to the discovery of dark energy (Riess et al. 1998; Perlmutter et al. 1999).
- **Interstellar medium**: HI 21 cm spectroscopy (Arecibo, GBT, FAST, Parkes) mapped the neutral hydrogen in the Galaxy and nearby galaxies; molecular spectroscopy (ALMA, IRAM, GBT) mapped CO, HCN, and other molecules in star-forming regions; optical spectroscopy mapped diffuse interstellar bands (DIBs), Na I D, Ca II H&K, and other interstellar features.
- **Quasar absorption systems**: High-resolution spectroscopy of quasar sightlines probes the intervening intergalactic medium (Lyman-α forest, metal absorption systems) and measures the cosmic web's structure and chemical enrichment.
- **Galaxy kinematics and dynamics**: Integral-field spectroscopy (MUSE, SINFONI, KMOS) mapped the velocity fields and velocity dispersions of galaxies, revealing dark matter halos, supermassive black holes (via gas kinematics), and galaxy mergers.
- **Black hole masses**: Reverberation mapping and stellar/gas dynamical modeling (using spectroscopy + imaging) measure supermassive black hole masses in AGN and nearby galaxies.
- **Stellar winds and mass loss**: Spectroscopy of P Cygni profiles, emission lines, and P Cygni absorption troughs measures mass-loss rates and wind velocities in massive stars, evolved stars, and AGN.
- **Nucleosynthesis**: Spectroscopy of supernovae, novae, and stellar atmospheres measures the abundances of elements produced by stellar nucleosynthesis, constraining models of stellar evolution and the origin of the elements.
- **Planetary atmospheres**: Ground-based spectroscopy (e.g., Keck/NIRSPEC, VLT/CRIRES) has measured molecular absorption in exoplanet atmospheres and in the atmospheres of solar-system objects (Jupiter, Saturn, Titan, Mars).

### 17. Uncertainties, Limitations, and Open Problems

The dominant spectroscopic uncertainties are: wavelength calibration precision (for RV work, ~10 cm/s requires laser frequency combs and extreme stability), telluric correction accuracy (for exoplanet atmospheres and weak interstellar lines), flux calibration accuracy (for absolute abundances and photometric redshifts), and spectral resolution vs signal-to-noise trade-offs (high resolution requires longer exposures, reducing S/N for faint sources). Instrumental effects include: scattered light in spectrographs, detector fringing and non-linearity, and wavelength-dependent response. Open problems include: achieving the RV precision needed to detect Earth-mass planets around Sun-like stars (requires ~10 cm/s stability, limited by stellar jitter); characterizing exoplanet atmospheres at high spectral resolution (requires next-generation instruments like ANDES, ELT/HARMONI, and space missions like Ariel); mapping the chemical abundances of the oldest stars (to constrain the first stars and the origin of the elements); and using spectroscopy to probe the epoch of reionization (via high-redshift galaxy spectra from JWST and ELTs).

### 18. Future Directions

Future spectroscopic facilities include: the Extremely Large Telescope instruments (HARMONI IFU, ANDES high-resolution spectrograph, MICADO imager), the GMT instruments (GMTNIRS, GMACS), TMT instruments (MODS, IRIS), JWST (NIRSpec, MIRI, NIRISS — currently operating), Roman (slitless grism spectroscopy), Euclid (NISP slitless spectroscopy), DESI (operating), WEAVE and 4MOST (starting ~2025), and proposed missions (Ariel for exoplanet atmospheres, LUVOIR/HWO for UV-optical spectroscopy, Athena for X-ray spectroscopy, Lynx for X-ray spectroscopy). The key scientific drivers are: exoplanet characterization (atmospheres, habitability), galaxy evolution and chemical enrichment, the epoch of reionization, black-hole accretion physics, and the search for biosignatures. Spectroscopy remains the most information-rich observational technique — it provides not just positions and brightnesses but the physical state, composition, kinematics, and dynamics of celestial objects — and its resolution and precision continue to improve by orders of magnitude with each generation of instruments.

### 19. Spectroscopic Surveys and Catalogs

#### 19.1 Optical spectroscopic surveys

- **SDSS (Sloan Digital Sky Survey):** ~5 million spectra in DR17 — galaxies (r~17.7), quasars (r~19), and stars. BOSS/eBOSS added ~1.5 million galaxy and quasar spectra to z~1 and z~2.3 respectively. The definitive optical spectroscopic survey of the northern sky.
- **LAMOST (Large Sky Area Multi-Object Fiber Spectroscopic Telescope; China):** 4 m telescope, 4000 fibers, R~1800, ~10 million spectra (DR9). Used for: stellar parameters, galaxy redshifts, and Milky Way structure.
- **DESI (Dark Energy Spectroscopic Instrument; KPNO):** 4 m telescope, 5000 robotically positioned fibers, R~2000–5000, 360–980 nm, ~40 million galaxy and quasar spectra over 5 years (2021–2026). Used for: baryon acoustic oscillations, dark energy, and galaxy evolution.
- **WEAVE (William Herschel Telescope; La Palma):** 4.2 m telescope, 1000 fibers, R~4000–20,000, ~1 million spectra over 5 years (2025–2030). Used for: stellar populations, galaxy evolution, and Milky Way structure.
- **4MOST (4-metre Multi-Object Spectroscopic Telescope; Chile):** 4 m telescope, 2400 fibers, R~4000–20,000, ~15 million spectra over 5 years (2025–2030). Used for: southern-sky stellar populations, galaxy evolution, and Milky Way structure.
- **Subaru/PFS (Prime Focus Spectrograph):** 8.2 m telescope, 2400 fibers, R~2000–4000, ~1 million spectra over 5 years. Used for: galaxy evolution, dark energy, and stellar populations.
- **Hectospec/MMT (Multiple Mirror Telescope):** 6.5 m telescope, 300 fibers, R~1000–2000, ~500,000 spectra. Used for: galaxy clusters, AGN, and stellar populations.

#### 19.2 Near-IR spectroscopic surveys

- **APOGEE (Apache Point Observatory Galactic Evolution Experiment; SDSS-IV):** 2.5 m telescope, 300 fibers, R~22,500, 1.5–1.7 μm, ~1 million stellar spectra. Used for: stellar parameters, chemical abundances, and Milky Way structure.
- **GALAH (Galactic Archaeology with HERMES; AAT):** 3.9 m telescope, 400 fibers, R~28,000, 471–789 nm, ~1 million stellar spectra. Used for: chemical abundances and Galactic archaeology.
- **Gaia-ESO Survey (VLT):** FLAMES/GIRAFFE + UVES, R~16,000–47,000, ~100,000 stellar spectra. Used for: stellar parameters and chemical abundances.
- **RAVE (Radial Velocity Experiment; AAT):** 1.2 m telescope, 150 fibers, R~7500, 841–877 nm, ~500,000 stellar spectra. Used for: radial velocities and stellar parameters.
- **LAMOST-MRS (LAMOST Medium-Resolution Survey):** R~7500, ~10 million stellar spectra. Used for: stellar parameters and chemical abundances.

#### 19.3 Space-based spectroscopic surveys

- **Euclid/NISP (ESA; space):** Slitless spectroscopy, R~380–250, 1.1–2.0 μm, ~50 million galaxy spectra over 6 years. Used for: galaxy redshifts, clustering, and weak lensing.
- **Roman/Grism (NASA; space):** Slitless spectroscopy, R~460–880, 1.0–1.9 μm, ~10 million galaxy spectra over 5 years. Used for: galaxy redshifts, clustering, and weak lensing.
- **HST grism surveys (WFC3 G102/G141, ACS G800L):** Slitless spectroscopy of high-redshift galaxies, AGN, and supernovae — ~100,000 spectra. Used for: galaxy evolution, AGN, and supernovae.
- **JWST spectroscopic surveys (NIRSpec, NIRISS, MIRI):** Targeted spectroscopy of high-redshift galaxies, AGN, and exoplanet atmospheres — ~thousands of spectra. Used for: galaxy evolution, AGN, and exoplanet atmospheres.

#### 19.4 X-ray spectroscopic surveys

- **ROSAT All-Sky Survey (1990–1991):** ~100,000 X-ray sources — the first all-sky X-ray survey.
- **eROSITA (SRG/eROSITA; space, 2019–):** ~3 million X-ray sources — the deepest all-sky X-ray survey.
- **Chandra Deep Fields (CDF-N, CDF-S):** ~700 + ~1000 sources — the deepest X-ray surveys.
- **XMM-Newton serendipitous survey:** ~600,000 sources — the largest X-ray source catalog.
- **Swift/BAT (Burst Alert Telescope):** All-sky hard X-ray survey (15–150 keV) — ~1000 sources, mostly AGN.

### 20. Spectroscopic Data Products and Archives

Spectroscopic surveys produce enormous data volumes: SDSS DR17 has ~5 million spectra (~500 GB); DESI will produce ~40 million spectra (~2 TB); Euclid will produce ~50 million spectra (~5 TB); Roman will produce ~10 million spectra (~1 TB). Data are processed by dedicated pipelines (e.g., the SDSS spectroscopic pipeline, the DESI pipeline, the Euclid pipeline) and archived in public databases (e.g., SDSS SkyServer, DESI data portal, Euclid archive, Roman archive). Data products include: calibrated spectra (flux vs wavelength), redshifts, spectral classifications, stellar parameters, chemical abundances, and derived quantities (e.g., star formation rates, black hole masses). Machine-learning classification (e.g., for galaxy types, AGN types, stellar types) is increasingly integrated into survey pipelines.

### 21. Spectroscopy in Multi-Messenger Context

Spectroscopy complements other observational techniques: it provides the physical state, composition, kinematics, and dynamics of celestial objects. In multi-messenger astronomy, spectroscopy of: supernovae (measuring ejecta composition and kinematics), kilonovae (measuring r-process element abundances), tidal disruption events (measuring accretion-disk composition), gamma-ray bursts (measuring afterglow composition and redshift), fast radio bursts (measuring host-galaxy properties), and gravitational-wave events (measuring the host-galaxy redshift for standard-siren cosmology) is essential for understanding the sources. Spectroscopy is also essential for: measuring the Hubble constant (via standard candles — Type Ia supernovae — and standard sirens — gravitational-wave events with EM counterparts), testing general relativity (via strong-lensing spectroscopy), and searching for biosignatures (via atmospheric spectroscopy of exoplanets). The combination of spectroscopy with other techniques (photometry, astrometry, polarimetry, interferometry) provides the most complete picture of celestial objects.

### 22. Spectroscopic Techniques: Additional Detail

#### 22.1 Cross-correlation and template matching

Radial velocities and spectral classifications are often measured via cross-correlation with template spectra: the observed spectrum is cross-correlated with a library of template spectra (e.g., PHOENIX model atmospheres for stars, galaxy templates for galaxies) to find the best-matching template and the Doppler shift. For binary stars, TODCOR (Two-Dimensional CORrelation; Zucker & Mazeh 1994) cross-correlates the observed spectrum with two template spectra simultaneously to measure both components' velocities. For galaxy redshifts, template fitting (e.g., using SDSS galaxy templates) measures redshift by minimizing χ² between observed and template spectra. For supernovae, SNID (Supernova Identification) and GELATO match observed spectra to a library of supernova templates at various phases to classify and estimate redshift.

#### 22.2 Spectral synthesis and model atmospheres

Stellar parameters (temperature, surface gravity, metallicity, microturbulence) are derived by fitting observed spectra to synthetic spectra computed from model atmospheres (e.g., ATLAS9, MARCS, PHOENIX). The fitting minimizes χ² between observed and synthetic spectra over selected wavelength regions. For chemical abundances, individual spectral lines are measured (equivalent widths or spectrum synthesis) and compared to predictions from model atmospheres + atomic/molecular line lists (e.g., VALD, NIST, HITRAN). The precision of derived parameters depends on: spectral resolution (higher R → more precise), signal-to-noise (higher S/N → more precise), and model atmosphere accuracy (systematic errors ~0.05–0.1 dex for abundances).

#### 22.3 Time-series spectroscopy

Time-series spectroscopy monitors spectral variations over time: for binaries (RV curves → orbital parameters → masses), for pulsating stars (line-profile variations → pulsation modes), for AGN (line variability → reverberation mapping → black hole masses), for exoplanets (transmission spectroscopy → atmospheric composition), and for transients (spectral evolution → explosion physics). Time-series spectroscopy requires: stable instrumental calibration (wavelength, flux, resolution), high cadence (minutes to days depending on the science), and careful data reduction (telluric correction, flux calibration, continuum normalization).

#### 22.4 Integral-field spectroscopy data cubes

Integral-field spectrographs produce data cubes (x, y, λ) that require specialized analysis: spectral extraction (for each spaxel), kinematic mapping (velocity fields, velocity dispersions), line-ratio mapping (e.g., BPT diagram for ionization), and population synthesis (stellar populations). Data cubes are large (e.g., MUSE produces ~300 × 300 × 4000 pixel cubes) and require careful reduction (sky subtraction, telluric correction, flux calibration, astrometric solution). Analysis tools include: pPXF (penalized pixel-fitting for stellar kinematics), GandALF (gas and absorption line fitting), and spectral synthesis codes (e.g., STARLIGHT, FIREFLY). IFU spectroscopy has revolutionized the study of galaxy kinematics, star-forming regions, AGN, and protoplanetary disks.
## 11. Bibliography

*Books:* Gray & Corbally, *Stellar Spectral Classification*; Kitchin, *Astrophysical Techniques*; Crawford, *Spectral Data Reduction*.

*Reviews:* ARAA articles on spectroscopy; Gray on spectral classification; Allende Prieto on spectroscopic surveys; Sneden on chemical abundances.

*Original papers:* Fraunhofer 1814–1815 (solar spectrum); Kirchhoff & Bunsen 1859 (spectral analysis); Cannon 1901 (Harvard classification); Morgan, Keenan & Kellman 1943 (MK system); SDSS spectroscopy (York et al. 2000, AJ 120, 1579); DESI overview (DESI Collaboration 2016, arXiv:1611.00036); APOGEE (Majewski et al. 2017, AJ 154, 94); LAMOST (Zhao et al. 2012, RAA 12, 723); JWST/NIRSpec (Jakobsen et al. 2022, A&A 661, A80); ESPRESSO (Pepe et al. 2021, A&A 645, A96); XRISM/Resolve (Ishisaki et al. 2022, SPIE 12181, 121811G).

*Catalogues:* SDSS spectra; LAMOST; DESI (ongoing); APOGEE; GALAH; Gaia RVS; WEAVE; 4MOST; IUE; FUSE; HST; JWST.

## 12. Glossary

- **Spectrum:** intensity vs. wavelength distribution.
- **Absorption line:** dark feature from absorbed wavelengths.
- **Emission line:** bright feature from emitted wavelengths.
- **Equivalent width:** total line strength (EW).
- **Resolution:** $R = \lambda/\Delta\lambda$.
- **Doppler shift:** wavelength shift from radial velocity.
- **Radial velocity:** line-of-sight velocity.
- **MK classification:** Morgan–Keenan spectral/luminosity system.
- **IFU:** integral field unit; spectra for every spatial element.
- **Curve of growth:** EW vs. column density relation.

## 13. Equation and Symbol Index

- $\Delta\lambda/\lambda_0 = v_r/c$ — Doppler shift.
- $W = \int(1-F_\lambda/F_c)d\lambda$ — equivalent width.
- $R = \lambda/\Delta\lambda$ — spectral resolution.
- $v_{th} = \sqrt{2k_BT/m}$ — thermal Doppler width.
- $\lambda/\lambda_0 = \sqrt{(1+\beta)/(1-\beta)}$ — relativistic Doppler.

