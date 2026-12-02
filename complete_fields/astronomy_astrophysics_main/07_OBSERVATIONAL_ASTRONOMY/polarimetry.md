---
domain_id: AA-07-104
title: Polarimetry
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-07
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/07_OBSERVATIONAL_ASTRONOMY/polarimetry.md
document_type: document
last_reviewed: 2026-11-24
---

# Polarimetry

## Abstract

Polarimetry is the measurement of the polarization of electromagnetic radiation — the orientation and degree to which light waves oscillate in preferred directions. Unlike photometry (total brightness) or spectroscopy (wavelength distribution), polarimetry probes the *geometry and physics* of the emitting and scattering regions: magnetic fields, asymmetric structures, scattering angles, and the orientation of accretion disks and jets. This treatise covers the physics of polarization (linear and circular polarization, Stokes parameters, scattering processes), the instrumental techniques (polarimeters, waveplates, beam splitters, modulated polarimetry), the scientific applications (interstellar dust alignment, magnetic field mapping, AGN jets, exoplanet atmospheres, solar physics), and the major polarimetric surveys and instruments (Planck CMB polarization, RoboPol, DIPOL, POLISH, MOPTOP, IXPE for X-ray polarimetry). Polarimetry is a specialized but uniquely powerful probe of the three-dimensional geometry of astronomical objects.

## Keywords

polarimetry, polarization, Stokes parameters, linear polarization, circular polarization, scattering, magnetic fields, dust alignment, AGN jets, exoplanet atmospheres, Planck, IXPE, RoboPol

## 1. Definition and Scope

Polarimetry measures the polarization state of electromagnetic radiation. Light can be:

- **Unpolarized:** equal mixture of all polarization states (thermal emission from isotropic sources).
- **Linearly polarized:** electric field oscillates in a preferred plane (scattering, synchrotron emission).
- **Circularly polarized:** electric field rotates (Faraday conversion, Zeeman effect in strong fields).
- **Partially polarized:** mixture of polarized and unpolarized components.

Polarization is described by the four Stokes parameters (I, Q, U, V): I is total intensity; Q and U describe linear polarization (amplitude and position angle); V describes circular polarization. The degree of polarization $p = \sqrt{Q^2+U^2}/I$ (linear) or $|V|/I$ (circular); the position angle $\chi = \frac{1}{2}\arctan(U/Q)$.

Polarimetry is distinct from photometry (total flux), spectroscopy (wavelength distribution), and astrometry (position). It probes geometry and magnetic fields. This treatise covers optical/IR/radio polarimetry primarily; X-ray polarimetry is treated in AA-07-095; CMB polarization in AA-20.

## 2. Historical Origins

Polarization was discovered by Étienne-Louis Malus (1809) who found that light reflected from surfaces is partially polarized. Augustin-Jean Fresnel and Thomas Young developed the wave theory of polarization; Michael Faraday discovered magnetic rotation of polarization (1845, the Faraday effect). The first astronomical polarization measurements were of moonlight and starlight in the 19th century. The 20th century saw systematic polarimetry of stars (interstellar polarization), galaxies (synchrotron emission), and the Sun (Zeeman effect). The space era added UV/X-ray polarimetry and CMB polarization (COBE, WMAP, Planck).

## 3. Fundamental Physical Principles

### 3.1 Polarization mechanisms

- **Scattering:** Thomson scattering of unpolarized light produces linear polarization perpendicular to the scattering plane. The degree depends on scattering angle: maximum at 90°. This produces polarization in reflection nebulae, planetary atmospheres, and scattered light from disks.
- **Synchrotron emission:** relativistic electrons spiraling in magnetic fields emit highly polarized synchrotron radiation; the polarization position angle is perpendicular to the projected magnetic field. This dominates radio emission from AGN jets and supernova remnants.
- **Dust alignment:** elongated dust grains align with the Galactic magnetic field (via radiative torques or paramagnetic relaxation) and absorb/emit polarized light; the polarization traces the magnetic field direction projected on the sky. This is the basis of Galactic magnetic field mapping.
- **Zeeman effect:** magnetic fields split spectral lines and produce circular/linear polarization; measures stellar and interstellar magnetic fields.
- **Faraday rotation:** magnetized plasma rotates the polarization plane of linearly polarized radio waves; $\Delta\chi = RM \times \lambda^2$, where RM is the rotation measure.
- **Cyclotron/synchrotron self-absorption:** in strong magnetic fields, emission can be circularly polarized.

### 3.2 Stokes parameters

The four Stokes parameters describe polarization completely:

- $I$: total intensity (unpolarized + polarized).
- $Q$: difference between horizontal and vertical linear polarization.
- $U$: difference between +45° and −45° linear polarization.
- $V$: circular polarization (right vs. left).

For linear polarization: $p = \sqrt{Q^2+U^2}/I$, $\chi = \frac{1}{2}\arctan(U/Q)$. For circular: $p_c = |V|/I$.

**Worked example:** A source with $I=1$, $Q=0.05$, $U=0.03$, $V=0$ has linear polarization $p = \sqrt{0.05^2+0.03^2}/1 = \sqrt{0.0034} = 0.058$ (5.8%) and position angle $\chi = \frac{1}{2}\arctan(0.03/0.05) = \frac{1}{2}\arctan(0.6) = \frac{1}{2}\times31° = 15.5°$.

### 3.3 Depolarization

Polarization can be reduced by: multiple scattering (randomizes polarization vectors), Faraday rotation (frequency-dependent depolarization in radio), and unresolved structure (mixed polarization angles). Depolarization is a diagnostic of geometry and magnetic field structure.

## 4. Instrumentation and Measurement

### 4.1 Optical/IR polarimeters

- **Imaging polarimeters:** measure polarization across an image; use rotating waveplates + polarizing beamsplitters or Wollaston prisms (e.g., RoboPol, DIPOL, POLISH).
- **Spectropolarimeters:** measure polarization as a function of wavelength; probe magnetic fields via Zeeman splitting and scattering geometry (e.g., ESPaDOnS, NARVAL, PEPSI).
- **Aperture polarimeters:** measure integrated polarization of a source.

### 4.2 Radio polarimeters

- **Aperture synthesis polarimeters:** interferometers measure all four Stokes parameters (I, Q, U, V) across baselines; used for AGN jets, supernova remnants, Galactic magnetic fields (VLA, ALMA, MeerKAT).
- **Pulsar polarimeters:** measure polarization of pulsar pulses; probe magnetosphere geometry.

### 4.3 Space polarimeters

- **Planck (ESA, 2009–2013):** measured CMB polarization at 30–353 GHz; produced the definitive CMB polarization maps; detected E-mode polarization and constrained B-modes.
- **IXPE (NASA/ASI, 2021–present):** X-ray polarimetry mission; Gas Pixel Detectors measure polarization of X-rays (2–8 keV); first dedicated X-ray polarimeter; studying AGN, pulsars, magnetars.
- **Polaris/HXI (proposed):** future X-ray polarimeters.

### 4.4 Techniques

- **Modulated polarimetry:** rapidly rotating waveplates modulate the polarization signal; synchronous detection extracts Stokes parameters.
- **Dual-beam polarimetry:** simultaneous measurement of two orthogonal polarizations; eliminates seeing effects.
- **Spectropolarimetry:** polarization-resolved spectroscopy for magnetic field measurements.

## 5. Mathematical Foundations

### 5.1 Stokes parameters and Mueller calculus

Polarization can be described by Stokes vectors and Mueller matrices. The Mueller matrix of an optical element transforms the input Stokes vector to output. For a linear polarizer at angle θ:

$$M = \frac{1}{2}\begin{pmatrix} 1 & \cos2\theta & \sin2\theta & 0 \\ \cos2\theta & \cos^22\theta & \cos2\theta\sin2\theta & 0 \\ \sin2\theta & \sin2\theta\cos2\theta & \sin^22\theta & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}$$

### 5.2 Faraday rotation

Linearly polarized radio waves passing through magnetized plasma undergo rotation of the polarization plane:

$$\Delta\chi = RM \cdot \lambda^2$$

where $RM = 0.81\int n_e B_\parallel dl$ is the rotation measure (rad/m²), $n_e$ the electron density (cm⁻³), $B_\parallel$ the line-of-sight magnetic field (μG), and $dl$ the path length (pc).

**Worked example:** For a source with RM=100 rad/m² at λ=21 cm (1.4 GHz), $\Delta\chi = 100 \times 0.21^2 = 4.4$ rad ≈ 252° — significant rotation measurable by multi-frequency observations.

### 5.3 Dust polarization

Aligned dust grains produce polarization $p \approx p_{max} \times \tau$, where $p_{max}$ depends on grain shape and alignment efficiency, and $\tau$ is the optical depth. The polarization position angle traces the magnetic field direction (rotated by 90° for absorption).

## 6. Observational Evidence and Major Discoveries

- **Interstellar polarization:** starlight is polarized by aligned dust grains; maps the Galactic magnetic field; discovered by Hall (1949) and Hiltner (1949). [OBSERVATIONALLY INFERRED]
- **Galactic magnetic fields:** dust polarization (Planck, BLASTPol, POLARBEAR) maps the magnetic field structure of the Milky Way; reveals field geometry and turbulence. [OBSERVATIONALLY INFERRED]
- **AGN jets:** radio polarimetry maps magnetic field structure in jets; VLBI polarimetry resolves jet magnetic fields; Faraday rotation measures probe jet environments. [OBSERVATIONALLY INFERRED]
- **Supernova remnants:** radio/X-ray polarimetry measures magnetic field amplification at shocks; evidence for cosmic-ray acceleration. [OBSERVATIONALLY INFERRED]
- **Pulsars:** polarization of pulses reveals magnetosphere geometry; position angle swings constrain emission models.
- **Exoplanet atmospheres:** polarimetry of transiting exoplanets probes atmospheric scattering and magnetic fields; Rayleigh scattering polarization detected in some systems.
- **CMB polarization:** Planck measured E-mode polarization; B-mode constraints probe inflation and foregrounds.
- **Solar physics:** spectropolarimetry measures solar magnetic fields via Zeeman effect; vector magnetograms map active regions.
- **X-ray polarimetry:** IXPE measured polarization of accreting black holes and neutron stars; constrains accretion geometry and QED effects.

## 7. Classification Systems and Theoretical Models

Polarization is classified by degree (unpolarized, partially, fully) and type (linear, circular, elliptical). Theoretical models include: scattering models (Rayleigh, Thomson, Mie), synchrotron emission models, dust alignment models (radiative torques, paramagnetic relaxation), and magnetic field models.

## 8. Current Research and Unsolved Problems

- **Galactic magnetic field:** the 3D structure of the Milky Way's magnetic field is incomplete; dust polarization + Faraday rotation + synchrotron emission provide complementary probes.
- **AGN jet physics:** the magnetic field structure and particle acceleration in jets are debated; polarimetry is a key diagnostic.
- **Exoplanet atmospheres:** polarimetric signatures of atmospheric scattering, clouds, and magnetic fields are being explored.
- **CMB B-modes:** detection of primordial B-modes would probe inflation; foregrounds (dust polarization) are the main challenge.
- **Unsolved:** the mechanism of dust grain alignment; the origin of circular polarization in some sources; the detailed magnetic field geometry in accretion disks.

## 9. Interdisciplinary Relationships

Polarimetry intersects electromagnetic theory (Stokes parameters, Mueller calculus), plasma physics (synchrotron, Faraday rotation), condensed-matter physics (dust grains, alignment), stellar physics (Zeeman effect, magnetic fields), and cosmology (CMB polarization, inflation).

## 10. Future Directions

- **IXPE and future X-ray polarimeters:** expanding X-ray polarimetry to more sources.
- **CMB polarization:** next-generation CMB experiments (CMB-S4, LiteBIRD) aiming for B-mode detection.
- **Time-domain polarimetry:** polarimetric monitoring of transients and variables.
- **Exoplanet polarimetry:** direct imaging polarimetry of exoplanets.
- **Radio polarimetry:** SKA's polarimetric capabilities for magnetic field mapping.

## Extended Coverage (depth-expansion pass)

### 14. Polarimetric Instruments in Detail

#### 14.1 Optical and near-IR polarimeters

Optical polarimeters use photoelastic modulators (e.g., ferroelectric liquid crystals, FLCs) or rotating waveplates (quarter-wave and half-wave) to modulate the polarization state at kHz frequencies, with dual-beam analyzers (Wollaston prisms or polarizing beam splitters) splitting the beam into two orthogonal polarizations detected simultaneously or sequentially. Key instruments include: VLT/FORS2 (imaging polarimetry mode), VLT/X-shooter (not a polarimeter), VLT/ISAAC (retired near-IR polarimeter), VLT/ERIS (includes polarimetric modes), Keck/NIRC2 (dual-beam polarimeter behind AO), Keck/LRIS (optical imaging polarimeter), Gemini/GPI (integral-field polarimetry), VLT/SPHERE/ZIMPOL (visible-light imaging polarimeter with extreme AO — used for circumstellar disk polarimetry at ~10 mas resolution), Subaru/CORONAGOS? no — Subaru has HiCIAO (retired) and SCExAO with vector-vortex coronagraphy. ESO's FORS2 in polarimetric mode has produced extensive surveys of AGN polarization and interstellar polarization.

#### 14.2 Radio polarimeters

Radio interferometers measure polarization via correlations of orthogonal circular or linear feeds. The VLA (all four configurations), ATCA, MeerKAT, ASKAP, LOFAR, MWA, and ALMA all provide full-Stokes polarimetry. VLA polarimetry has mapped the polarization of radio galaxies, supernova remnants, pulsars, and the Galactic magnetic field; ALMA's full-polarization mode images dust polarization in protoplanetary disks at ~1 arcsec resolution (e.g., HL Tauri, VLA 1623). Rotation-measure synthesis (Brentjens & de Bruyn 2005) separates Faraday-rotated components along the line of sight, producing 'Faraday cubes' that reveal magnetic-field structure in galaxies and clusters.

#### 14.3 Sub-mm and far-IR polarimeters

Planck's High Frequency Instrument (HFI) provided the first all-sky polarized maps at 100–353 GHz, measuring dust polarization across the Milky Way and revealing the magnetic-field geometry of the Galactic plane and the CMB polarization. BLASTPol and PILOT (balloon-borne) mapped polarized dust emission at 250–500 μm with ~arcminute resolution; SOFIA/HAWC+ (far-IR polarimeter on the 2.5 m airborne telescope) mapped magnetic fields in molecular clouds, star-forming regions, and AGN at 53–214 μm. JCMT/POL-2 (SCUBA-2 polarimeter) and APEX/LABOCA+POLCAM provide sub-mm polarization of Galactic sources.

#### 14.4 X-ray and gamma-ray polarimeters

IXPE (Imaging X-ray Polarimetry Explorer; launched 2021) is the first dedicated X-ray polarimeter, using gas-pixel detectors to measure the polarization of X-ray emission via photoelectron track direction. IXPE has measured polarization of accreting black holes (e.g., Cyg X-1, MCG-05-23-16), magnetars (e.g., 4U 0142+61), and pulsar wind nebulae — revealing magnetic-field geometries in extreme environments. Earlier X-ray polarimeters include OSO-8 (1975, first detection of X-ray polarization from the Crab), and the polarization capabilities of INTEGRAL/SPI and IBIS. Gamma-ray polarimeters include POLAR (on the Chinese Space Station, 2016–2017, measured GRB polarization), GAP (on IKAROS), and proposed missions like COSI (Compton Spectrometer and Imager) and e-ASTROGAM.

#### 14.5 Solar polarimeters

DKIST's DL-NIRSP and ViSP (Visible Spectro-Polarimeter) and the Hinode/SOT Spectro-Polarimeter (SP) provide high-resolution spectropolarimetry of the solar photosphere and chromosphere, measuring the Zeeman effect and Hanle effect to infer magnetic-field strengths and directions. The Daniel K. Inouye Solar Telescope (DKIST, 4 m) is the world's largest solar telescope; its polarimetric instruments achieve ~0.03 arcsec resolution with polarization sensitivity ~10⁻³.

### 15. Polarization Mechanisms and Radiative Transfer

#### 15.1 Polarization by scattering

Scattering of unpolarized light produces linear polarization perpendicular to the scattering plane. The degree depends on scattering angle (maximum at 90°, zero at 0° and 180°) and particle properties. Examples: Rayleigh scattering by molecules (produces the blue sky and polarization of skylight), Thomson scattering by free electrons (produces polarization in AGN scattering regions, supernova envelopes, and the solar corona), Mie scattering by dust grains (produces polarization of starlight and reflection nebulae). Scattering polarization is the basis for: detecting exoplanet atmospheres via phase-resolved polarimetry, mapping dust grain properties via the wavelength dependence of polarization, and measuring electron densities in AGN via the polarized flux.

#### 15.2 Polarization by absorption and dichroism

Aligned dust grains absorb light more strongly along their long axis, producing linear polarization parallel to the magnetic field that aligns them (via radiative torques, Davis–Greenstein, or Gold mechanism). This produces: interstellar polarization of starlight (p ~ 1–5% in the optical for typical sightlines), polarization of thermal dust emission at sub-mm (p ~ 1–10% in molecular clouds, tracing magnetic-field geometry), and polarization in comets and protostellar envelopes. The Serkowski law describes the wavelength dependence of interstellar polarization: p(λ) = p_max exp[−K ln²(λ_max/λ)].

#### 15.3 Zeeman and Hanle effects

The Zeeman effect splits spectral lines into σ and π components with different polarization states; measuring the circular (V) and linear (Q,U) polarization across a line profile yields the magnetic-field strength and line-of-sight component. The Hanle effect depolarizes resonance-scattering polarization in the presence of weak magnetic fields (~10⁻⁵–10⁻² G), providing a diagnostic of turbulent magnetic fields in the ISM and solar atmosphere. These effects are the basis of solar magnetography (Hinode/SP, DKIST) and stellar magnetic-field measurements (e.g., via ESPaDOnS, NARVAL, PEPSI spectropolarimeters).

#### 15.4 Synchrotron polarization

Synchrotron emission from relativistic electrons in magnetic fields is intrinsically polarized: for a power-law electron distribution N(E)∝E⁻ᵖ, the degree of linear polarization is p = (p+1)/(p+7/3) (for optically thin emission), reaching ~70% for p=2–3 in a uniform magnetic field. Depolarization occurs due to: Faraday rotation along the line of sight, magnetic-field tangling on scales smaller than the resolution, and beam depolarization (integration over unresolved structure). Radio polarimetry of supernova remnants, radio galaxies, and pulsar wind nebulae measures magnetic-field strengths and structures.

#### 15.5 Faraday rotation and RM synthesis

Faraday rotation rotates the plane of linear polarization by Δχ = RM λ², where RM = 0.81 ∫ n_e B_∥ dl (rad m⁻²). Rotation-measure synthesis (Brentjens & de Bruyn 2005) Fourier-transforms polarization measurements across wavelength into 'Faraday depth' space, separating components at different Faraday depths along the line of sight. This technique has mapped magnetic fields in: the Milky Way's interstellar medium (via pulsar RMs), nearby galaxies (e.g., M51, M31), galaxy clusters (intracluster magnetic fields via radio halos and relics), and AGN jets. RM synthesis has become a standard tool in radio polarimetry, enabling 3D tomography of magnetized plasma.

### 16. Major Discoveries Enabled by Polarimetry

- **Interstellar magnetic fields**: Optical polarimetry of stars (Hall 1949; Hiltner 1949) discovered that starlight is polarized by aligned dust grains, revealing the Galactic magnetic field. This was the first direct evidence of interstellar magnetic fields.
- **CMB polarization**: Planck measured the polarization of the cosmic microwave background, revealing the E-mode polarization from Thomson scattering at recombination and constraining the optical depth to reionization (τ ~ 0.055) and the amplitude of primordial gravitational waves (B-mode upper limits).
- **Black hole accretion physics**: IXPE measured the polarization of X-ray emission from accreting black holes (e.g., Cyg X-1, MCG-05-23-16), revealing the geometry of the corona and accretion disk and testing models of black-hole spin and magnetic-field configuration.
- **Magnetic fields in molecular clouds**: Sub-mm polarimetry (Planck, BLASTPol, SOFIA/HAWC+, POL-2) mapped the magnetic-field geometry in star-forming regions (e.g., Orion, Vela C), showing that magnetic fields are dynamically important in cloud support and star formation.
- **Protoplanetary disk magnetic fields**: ALMA polarimetry of protoplanetary disks (e.g., HL Tauri, VLA 1623) traced magnetic-field structures in disks, providing evidence for magnetically driven accretion and planet formation.
- **AGN polarization**: Optical and radio polarimetry of AGN revealed the geometry of the central engine (obscuring torus, jets, scattering regions) and the magnetic-field structure in jets. Polarization variability on timescales of days to years probes the innermost regions of AGN.
- **Solar magnetic fields**: Spectropolarimetry (Hinode/SP, DKIST) maps the solar magnetic field with unprecedented resolution, revealing the fine structure of sunspots, faculae, and the chromospheric magnetic field.
- **Pulsar polarization**: Radio polarimetry of pulsars measures emission geometry, magnetic-field structure, and propagation effects (Faraday rotation, dispersion), constraining pulsar magnetosphere models.
- **Gravitational lensing polarization**: Polarization of lensed images (e.g., in the Cosmic Horseshoe, B1938+666) probes the mass distribution of lensing galaxies and tests general relativity.
- **Cosmic birefringence**: Polarization rotation of CMB photons by a hypothetical parity-violating interaction has been searched for (e.g., 'cosmic birefringence' claimed by some analyses of Planck data — PRELIMINARY/CONTESTED).

### 17. Uncertainties, Limitations, and Open Problems

The dominant polarimetric uncertainties are: instrumental polarization (IP) — leakage of unpolarized light into polarized channels, typically ~0.1–1% for ground-based instruments and must be calibrated to better than the science signal; atmospheric polarization (scattering by aerosols and molecules) for ground-based optical polarimetry; and calibration of the polarization angle reference (must be tied to the equatorial or Galactic coordinate system via standard polarized stars). For high-precision work (e.g., exoplanet polarimetry, CMB polarization), instrumental polarization must be controlled to <0.01%. Open problems include: detecting polarization from Earth-like exoplanets (requires ~10⁻⁶–10⁻⁸ precision); mapping magnetic fields in the Galactic halo and circumgalactic medium; understanding the origin of cosmic birefringence (if real); and characterizing the polarization of fast radio bursts and other transients. The upcoming generation of polarimeters (e.g., IXPE follow-ons, LiteBIRD, CMB-S4, POLAR-2, future X-ray polarimeters) will push precision by orders of magnitude.

### 18. Future Directions

Future polarimetric facilities include: IXPE (operating, with proposed extensions), LiteBIRD (Japanese CMB polarization mission, ~2032), CMB-S4 (US-led CMB polarization survey), Simons Observatory (CMB polarization), POLAR-2 (Chinese GRB polarimeter), COSI (NASA SMEX concept for MeV gamma-ray polarimetry), and e-ASTROGAM (proposed ESA gamma-ray mission). Ground-based facilities include VLT/SPHERE+ZIMPOL for disk polarimetry, Keck/NIRC2 for AO polarimetry, and ALMA full-polarization mode for sub-mm polarimetry. The key scientific drivers are: mapping magnetic fields across all scales (from the Galactic plane to galaxy clusters to the early universe), detecting polarization from exoplanets and protoplanetary disks, probing black-hole accretion physics via X-ray polarimetry, and searching for parity-violating physics via CMB polarization. Polarimetry remains one of the most powerful — and least exploited — observational tools in astronomy, providing information orthogonal to intensity and spectroscopy.

### 19. Polarimetric Techniques in Detail

#### 19.1 Dual-beam and single-beam polarimetry

Dual-beam polarimeters split the incoming light into two orthogonal polarization states and detect them simultaneously (or on the same detector with a beam splitter), cancelling most atmospheric and instrumental fluctuations. The standard optical design uses a Wollaston prism or polarizing beam splitter after a rotating waveplate or photoelastic modulator; the two beams land on different regions of the same detector or on two separate detectors. Single-beam polarimeters measure one polarization state at a time and are more susceptible to systematic errors but simpler to build — used historically (e.g., the early interstellar polarization surveys) and in some space instruments.

#### 19.2 Modulation and demodulation

Polarimeters modulate the polarization state at a frequency much higher than atmospheric fluctuations (~Hz–kHz) and demodulate the detected signal to recover the Stokes parameters. Techniques: rotating waveplates (half-wave plate rotates the polarization plane; quarter-wave plate converts circular to linear), photoelastic modulators (FLCs switch retardance at kHz rates), photoelastic modulators (PEMs — stress-induced birefringence modulated at ~50 kHz), and ferroelectric liquid crystals. The demodulation extracts Q, U, and V by fitting the modulated signal to the known modulation function; least-squares fitting over many modulation cycles reduces noise and systematic errors.

#### 19.3 Beam-switching and chopping

For ground-based optical/IR polarimetry, beam-switching (chopping between the source and a nearby sky position) cancels sky background and instrumental polarization. For sub-mm polarimetry (e.g., SOFIA/HAWC+, JCMT/POL-2), chopping/nodding between source and sky is essential to remove the bright thermal background; the chopping frequency (~Hz) must be faster than atmospheric fluctuations. For space-based polarimeters (Planck, IXPE), no chopping is needed — the detector stability is sufficient.

#### 19.4 Calibration of instrumental polarization

Instrumental polarization (IP) — the spurious polarization introduced by the instrument — must be calibrated to better than the science signal. Methods: observe unpolarized standard stars (to measure IP) and polarized standard stars (to calibrate the polarization angle and efficiency); use 'beam-switching' or 'dual-beam' designs that cancel IP to first order; and use 'modulation' techniques that average out IP over many cycles. For high-precision work (e.g., exoplanet polarimetry, CMB polarization), IP must be <0.01% — achieved by careful optical design, calibration, and data analysis.

#### 19.5 Polarization angle calibration

The polarization angle must be calibrated to the equatorial or Galactic coordinate system. Methods: observe polarized standard stars (e.g., HD 204827, HD 161056 — stars with known polarization angles), observe instrumental polarization standards (unpolarized stars to verify angle zero-point), and use 'crossed polarizers' or 'polarization calibrators' (devices that produce known polarization). For radio polarimetry, the angle is calibrated via 'polarization angle calibrators' (e.g., noise diodes, polarized sources like 3C 286) and via 'Faraday rotation' measurements of known sources.

### 20. Polarimetric Observations of Specific Targets

#### 20.1 Interstellar polarization

Optical polarimetry of stars measures the polarization produced by aligned dust grains along the line of sight. The polarization is typically p ~ 1–5% in the optical for sightlines through the Galactic plane, decreasing with Galactic latitude. The polarization vectors trace the projected magnetic-field direction (since dust grains align with their short axis along the field). Surveys: the Heiles catalog (1976, ~1800 stars), the Mathewson & Ford survey (1970, ~1800 stars), and modern surveys (e.g., the Polar-Areas Stellar Imaging in Polarization survey — PASIP; the RoboPol survey — King et al. 2014, ~170 fields). The wavelength dependence follows the Serkowski law: p(λ) = p_max exp[−K ln²(λ_max/λ)], with λ_max ~ 0.55 μm typical. The polarization efficiency p/A_V (polarization per extinction) is ~0.03–0.06 mag⁻¹ in the diffuse ISM, but drops in dense clouds (grain alignment is less efficient in dense, shielded environments).

#### 20.2 Protoplanetary disks

Near-IR polarimetry (e.g., VLT/SPHERE/ZIMPOL, Gemini/GPI) images the polarized scattered light from protoplanetary disks, revealing: spiral arms, gaps, rings, and asymmetries. The polarization is produced by scattering of starlight off dust grains; the polarization vectors trace the scattering geometry and grain properties. ALMA sub-mm polarimetry traces the thermal emission from aligned dust grains, revealing the magnetic-field geometry in the disk midplane — evidence for magnetically driven accretion and planet formation. Examples: HL Tauri (ALMA polarimetry showing magnetic-field structure), VLA 1623 (ALMA polarimetry showing magnetic-field pinching), and many SPHERE/GPI disk images.

#### 20.3 AGN and black holes

Optical polarimetry of AGN measures the polarization of scattered light from the central engine, revealing the geometry of the obscuring torus, the scattering region, and the jet. Radio polarimetry measures the polarization of synchrotron emission from jets, revealing magnetic-field structures and Faraday rotation. X-ray polarimetry (IXPE) measures the polarization of X-ray emission from the accretion flow, revealing the geometry of the corona and disk. Examples: M87 (EHT polarization showing ordered magnetic fields), Cyg X-1 (IXPE polarization showing a tilted accretion disk), MCG-05-23-16 (IXPE polarization showing a lamp-post corona), and many AGN polarization studies.

#### 20.4 Supernova remnants and pulsar wind nebulae

Radio and optical polarimetry of supernova remnants (e.g., Cassiopeia A, Tycho, Crab) measures the polarization of synchrotron emission, revealing magnetic-field structures and shock acceleration. Optical polarimetry of pulsar wind nebulae (e.g., the Crab Nebula) measures the polarization of synchrotron emission, revealing magnetic-field geometry. X-ray polarimetry (IXPE) of the Crab Nebula measured ~46% polarization — the highest X-ray polarization ever measured — revealing the magnetic-field structure in the pulsar wind.

#### 20.5 Galaxies and clusters

Radio polarimetry of galaxies measures the polarization of synchrotron emission, revealing magnetic-field structures and star formation. Optical polarimetry of galaxies measures the polarization of scattered light and dust emission, revealing dust geometry and magnetic fields. Sub-mm polarimetry (Planck, BLASTPol, SOFIA/HAWC+) maps the polarization of thermal dust emission across the Galaxy, revealing the large-scale magnetic-field structure. Radio polarimetry of galaxy clusters measures the polarization of radio halos and relics, revealing intracluster magnetic fields (~μG) and shock acceleration.

#### 20.6 Solar system objects

Optical polarimetry of asteroids and comets measures the polarization of reflected sunlight, revealing surface properties (composition, texture, regolith). Comets show polarization up to ~30% at large phase angles — evidence for porous, fluffy dust grains. Polarimetry of planetary atmospheres (e.g., Jupiter, Saturn, Venus) measures the polarization of scattered sunlight, revealing cloud properties and atmospheric composition. Radar polarimetry of asteroids and moons (e.g., Arecibo, Goldstone) measures surface properties and rotation.

### 21. Polarimetric Surveys and Catalogs

Major polarimetric surveys include: the Heiles catalog (1976, ~1800 stars with optical polarization), the Mathewson & Ford survey (1970, ~1800 stars), the RoboPol survey (King et al. 2014, ~170 fields), the PASIP survey (optical polarization of stars), the Planck polarization catalogs (all-sky dust and CMB polarization), the ALMA polarization surveys (protoplanetary disks, star-forming regions), and the VLA polarization surveys (radio galaxies, AGN, Galactic sources). These surveys provide the statistical samples needed for: mapping the Galactic magnetic field, studying dust grain alignment, and characterizing magnetic fields in galaxies and clusters. Future surveys (e.g., PASIP-2, RoboPol-2, ALMA polarization surveys, SKA polarization surveys) will expand the catalogs by orders of magnitude.

### 22. Polarimetry in Multi-Messenger Context

Polarimetry complements other observational techniques: it provides information orthogonal to intensity and spectroscopy. In multi-messenger astronomy, polarimetry of: gamma-ray bursts (measuring magnetic-field geometry in the jet), fast radio bursts (measuring propagation effects and magnetic fields), gravitational-wave events (measuring polarization of the kilonova and afterglow), and neutrino sources (measuring polarization of the jet) provides unique constraints on the physics of the sources. Polarimetry is also essential for: testing general relativity (via gravitational lensing polarization), probing parity-violating physics (via CMB polarization rotation), and searching for biosignatures (via polarimetric signatures of life). The combination of polarimetry with other techniques (spectroscopy, photometry, astrometry, interferometry) provides the most complete picture of celestial objects.

### 23. Worked Examples and Numerical Estimates

#### 23.1 Interstellar polarization

For a sightline with visual extinction A_V = 3 mag and a polarization efficiency p/A_V = 0.05 mag⁻¹, the expected polarization is p ≈ 0.15 = 15%. For a typical diffuse-ISM sightline with A_V = 1 mag and p/A_V = 0.03 mag⁻¹, p ≈ 3%. The Serkowski law gives the wavelength dependence: at λ = 0.55 μm (V band), p = p_max; at λ = 1.0 μm, p ≈ p_max exp[−K ln²(0.55/1.0)] ≈ p_max × 0.7 (for K~1.15); at λ = 2.0 μm, p ≈ p_max × 0.4. The polarization angle is constant with wavelength (for a single dust population) but can vary for multiple dust populations along the line of sight.

#### 23.2 Dust polarization in molecular clouds

For a molecular cloud with optical depth τ ~ 1 at 850 μm and a maximum polarization fraction p_max ~ 10%, the observed polarization is p ~ 5–10% (depending on beam dilution and magnetic-field tangling). The polarization vectors trace the plane-of-sky magnetic-field direction (dust grains align with their short axis along the field, producing emission polarized perpendicular to the field? — actually parallel to the field for emission? The convention: dust grains align with their long axis perpendicular to the magnetic field; the thermal emission is polarized perpendicular to the grain long axis, i.e., parallel to the magnetic field. For absorption, the polarization is perpendicular to the field. For emission, the polarization is parallel to the field.) The polarization fraction decreases with optical depth due to beam depolarization and magnetic-field tangling.

#### 23.3 Synchrotron polarization

For a power-law electron distribution N(E) ∝ E⁻ᵖ with p = 2.5, the intrinsic polarization of optically thin synchrotron emission is p = (p+1)/(p+7/3) = 3.5/4.83 ≈ 0.72 = 72%. For a tangled magnetic field (random orientations within the beam), the observed polarization is reduced by a factor ~√N (where N is the number of independent field cells) — e.g., for N ~ 100, p ~ 7%. Faraday rotation further reduces polarization at long wavelengths: the observed polarization fraction is p_obs = p_intrinsic × |∫ e^{2iRMλ²} dl| / ∫ dl — for a range of Faraday depths, this can depolarize the signal to near zero at long wavelengths.

#### 23.4 CMB polarization

The CMB polarization at recombination is ~10% of the temperature anisotropy (E-mode) and ~0.1% for B-mode (from gravitational lensing of E-mode; primordial B-mode from inflation is <0.01% — not yet detected). Planck measured the E-mode polarization power spectrum to high precision and placed upper limits on B-mode polarization. The polarization angle calibration must be accurate to <0.1° for B-mode searches — achieved by careful instrumental calibration and the use of polarized standard sources.

#### 23.5 X-ray polarization

IXPE measures X-ray polarization via photoelectron track direction in gas-pixel detectors. The polarization sensitivity (minimum detectable polarization, MDP) depends on source flux, exposure time, and detector efficiency: MDP ~ 4.29/(μ √N) × 100%, where μ is the modulation factor (~0.5 for IXPE) and N is the number of detected photons. For a source with flux ~1 mCrab (10⁻¹¹ erg s⁻¹ cm⁻² in 2–8 keV) observed for ~1 Ms, N ~ 10⁵–10⁶ photons → MDP ~ 1–3%. For brighter sources (e.g., Cyg X-1 at ~1 Crab), MDP ~0.5% in ~100 ks. IXPE has measured polarization of ~10–70% for various sources — revealing magnetic-field geometries in extreme environments.
## 11. Bibliography

*Books:* Bohren & Huffman, *Absorption and Scattering of Light by Small Particles*; Rybicki & Lightman, *Radiative Processes in Astrophysics* (polarization chapters).

*Reviews:* ARAA articles on polarimetry; Planck polarization papers; IXPE papers; Whittet on interstellar dust; Beck on Galactic magnetic fields.

*Original papers:* Malus 1809 (polarization); Faraday 1845 (magnetic rotation); Hall 1949, ApJ 109, 456 (interstellar polarization); Hiltner 1949, ApJ 109, 471; Planck polarization (Planck Collaboration 2018, A&A 641, A11); IXPE overview (Weisskopf et al. 2022, JATIS 8, 026002); IXPE first results (multiple 2022 papers); RoboPol (King et al. 2014, MNRAS 442, 1706); POLISH (Wiktorowicz et al. 2015, ApJ 812, 143).

*Catalogues:* Planck polarization maps; IXPE observations; RoboPol catalog; POLISH catalog; VLA polarimetric surveys.

## 12. Glossary

- **Polarization:** orientation of light wave oscillations.
- **Stokes parameters:** I, Q, U, V describing polarization.
- **Linear polarization:** oscillation in a preferred plane.
- **Circular polarization:** rotating electric field.
- **Faraday rotation:** rotation of polarization plane in magnetized plasma.
- **Zeeman effect:** magnetic splitting of spectral lines.
- **Dust alignment:** elongated grains aligned with magnetic field.
- **Synchrotron emission:** polarized emission from relativistic electrons.
- **IXPE:** Imaging X-ray Polarimetry Explorer.
- **RoboPol:** robotic polarimeter for AGN studies.

## 13. Equation and Symbol Index

- $p = \sqrt{Q^2+U^2}/I$, $\chi = \frac{1}{2}\arctan(U/Q)$ — linear polarization.
- $p_c = |V|/I$ — circular polarization.
- $\Delta\chi = RM \cdot \lambda^2$ — Faraday rotation.
- $RM = 0.81\int n_e B_\parallel dl$ — rotation measure.
- $p \approx p_{max} \times \tau$ — dust polarization.

