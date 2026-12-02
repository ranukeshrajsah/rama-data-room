---
domain_id: AA-07-105
title: Interferometry
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-07
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/07_OBSERVATIONAL_ASTRONOMY/interferometry.md
document_type: document
last_reviewed: 2026-11-24
---

# Interferometry

## Abstract

Interferometry is the technique of combining signals from multiple telescopes or apertures to achieve angular resolution equivalent to a single aperture as large as the separation between the telescopes. It is the fundamental technique for high-resolution astronomy across the electromagnetic spectrum: optical interferometry (VLTI, CHARA, Keck Interferometer), radio interferometry (VLA, VLBA, ALMA, EHT), and space-based interferometry concepts. By measuring the interference fringes between wavefronts from different apertures, interferometry synthesizes the resolution of an aperture equal to the baseline length — enabling resolution of microarcseconds (VLBI) or milliarcseconds (optical) that would be physically impossible for single telescopes. This treatise covers the physics of interference (coherence, visibility, fringe formation), the mathematical framework (van Cittert–Zernike theorem, Fourier synthesis, aperture synthesis), the major interferometric facilities (optical: VLTI, CHARA; radio: VLA, VLBA, ALMA; EHT for black hole imaging), the calibration challenges (atmospheric turbulence, instrumental effects), and the scientific discoveries enabled — from the first radio interferometric images to the Event Horizon Telescope's images of black hole shadows.

## Keywords

interferometry, aperture synthesis, visibility, fringe, VLTI, CHARA, VLA, VLBA, ALMA, EHT, VLBI, optical interferometry, radio interferometry, aperture masking

## 1. Definition and Scope

Interferometry combines electromagnetic radiation from two or more apertures to produce interference fringes. The technique exploits the wave nature of light: when waves from the same source arrive at two detectors with a path difference, they interfere constructively or destructively depending on the phase difference. By measuring the interference pattern as a function of baseline separation and orientation, one can reconstruct the source's brightness distribution at angular resolution $\theta \approx \lambda/B$, where $B$ is the baseline length.

Interferometry is distinct from single-aperture imaging: it synthesizes a much larger effective aperture. It is the standard technique for radio astronomy (where wavelengths are large and apertures would be physically enormous) and is increasingly important for optical/IR astronomy (where atmospheric turbulence limits single-aperture resolution).

## 2. Historical Origins

Interferometry began with Albert Michelson's stellar interferometer (1890s) which measured the angular diameter of Betelgeuse (1920, ~45 mas). [DIRECTLY OBSERVED] Radio interferometry was pioneered by Ryle and Hewish at Cambridge (1940s–1950s), leading to the first synthesis telescopes and the Nobel Prize (1974). VLBI (very long baseline interferometry) began in the 1960s with transcontinental baselines; the first VLBI images achieved milliarcsecond resolution. Optical interferometry emerged in the 1990s with the Mark III interferometer and matured with VLTI (Very Large Telescope Interferometer, 2001–present) and CHARA (Center for High Angular Resolution Astronomy, 1994–present). The Event Horizon Telescope (EHT, 2017+) used VLBI at 230 GHz to image black hole shadows — the culmination of interferometric astronomy.

## 3. Fundamental Physical Principles

### 3.1 Wave interference and coherence

When radiation from a distant source arrives at two apertures separated by baseline $\vec{B}$, the path difference is $\Delta L = \vec{B} \cdot \hat{s}$ where $\hat{s}$ is the source direction. The phase difference is $\Delta\phi = 2\pi\Delta L/\lambda$. The measured quantity is the **visibility** $V$, the complex correlation of the signals:

$$V(u,v) = \langle E_1 E_2^* \rangle$$

where $u,v$ are baseline coordinates in wavelengths. For a point source, $|V| = 1$ (full coherence); for an extended source, $|V| < 1$ (partial coherence) and the phase encodes position.

### 3.2 The van Cittert–Zernike theorem

The fundamental theorem of interferometry relates the measured visibility function to the source brightness distribution $I(l,m)$ via a Fourier transform. [THEORETICALLY DERIVED]

$$V(u,v) = \frac{\iint I(l,m) e^{-2\pi i(ul+vm)} dl\,dm}{\iint I(l,m) dl\,dm}$$

where $u = B_x/\lambda$, $v = B_y/\lambda$ are baseline coordinates in wavelengths. This means interferometers measure the Fourier transform of the sky brightness — the "uv plane." By sampling enough $(u,v)$ points and performing an inverse Fourier transform, one reconstructs the image.

**Worked example:** For a uniform disk of angular diameter $\theta$, the visibility is $V(u) = 2J_1(\pi u\theta)/(\pi u\theta)$, where $J_1$ is the Bessel function. The first null occurs at $u\theta \approx 1.22$, giving the resolution limit $\theta_{min} \approx 1.22\lambda/B$ — the same as the Rayleigh criterion for a filled aperture of diameter B.

### 3.3 Aperture synthesis

A single interferometer baseline measures one $(u,v)$ point. To synthesize a full image, one needs many baselines at different lengths and orientations. Arrays of antennas provide many baselines simultaneously (an N-element array provides N(N-1)/2 baselines). Earth's rotation moves baselines in the uv plane, providing additional coverage (Earth-rotation synthesis). The VLA's four configurations provide different uv coverage for different angular scales.

### 3.4 Fringe tracking and phase

Atmospheric turbulence introduces rapidly varying phase errors. Fringe tracking measures and corrects these in real time (for bright sources) or via closure phase (for faint sources). Closure phase — the sum of phases around a triangle of baselines — is immune to atmospheric phase errors and is the key observable for faint-source interferometry.

## 4. Instrumentation and Measurement

### 4.1 Radio interferometers

- **VLA (Very Large Array, USA):** 27 antennas of 25 m; four configurations (A/B/C/D); baselines up to ~36 km; frequencies 1–50 GHz; the most versatile radio interferometer.
- **VLBA (Very Long Baseline Array, USA):** 10 stations across the USA; baselines up to ~8600 km; angular resolution ~0.2 mas at 43 GHz; the highest-resolution astronomical instrument.
- **ALMA (Atacama, Chile):** 66 antennas (50×12 m + 16×7 m); baselines up to ~16 km; frequencies 35–950 GHz; the premier mm/submm interferometer.
- **EHT (Event Horizon Telescope):** global VLBI network at 230 GHz; baselines up to Earth diameter; resolved the shadows of M87* and Sgr A*. [DIRECTLY OBSERVED]
- **MeerKAT, ASKAP, LOFAR, uGMRT, SKA:** other major radio interferometers (see AA-07-093).

### 4.2 Optical/IR interferometers

- **VLTI (Very Large Telescope Interferometer, ESO):** four 8.2 m Unit Telescopes + four 1.8 m Auxiliary Telescopes; baselines up to ~200 m; instruments: GRAVITY (K-band, astrometry + spectroscopy), PIONIER (H-band), MATISSE (L/M/N bands); achieved ~milliarcsecond resolution.
- **CHARA (Center for High Angular Resolution Astronomy, Georgia):** six 1 m telescopes; baselines up to ~330 m; instruments: MIRC-X (H-band imaging), VEGA, FLUOR; resolves stellar surfaces.
- **Keck Interferometer (decommissioned):** two 10 m Keck telescopes; baselines ~85 m.
- **LBT Interferometer:** two 8.4 m mirrors on a common mount; beam-combined.

### 4.3 Techniques

- **Aperture masking:** uses a non-redundant mask to create interferometric baselines within a single telescope; achieves high resolution for bright sources (e.g., NACO/SAMI on VLT).
- **Nulling interferometry:** destructive interference to suppress starlight and detect faint companions (e.g., LBTI/Host, planned ELT instruments).
- **Phase closure:** sums phases around triangles of baselines; immune to atmospheric errors.
- **Self-calibration:** uses the source itself to solve for instrumental/atmospheric phases.

## 5. Mathematical Foundations

### 5.1 Visibility and image reconstruction

The measured visibilities $V(u,v)$ are Fourier components of the sky brightness. Image reconstruction uses:

- **CLEAN:** iterative deconvolution algorithm; standard for radio interferometry.
- **Maximum Entropy Method (MEM):** maximizes image entropy subject to fitting visibilities.
- **Regularized maximum likelihood:** modern Bayesian approaches.

For optical interferometry, image reconstruction is more challenging due to limited uv coverage; model fitting is often used instead.

### 5.2 Baseline coordinates

The baseline vector $\vec{B}$ projected onto the plane perpendicular to the source direction gives $(u,v)$ coordinates:

$$u = \frac{B_x}{\lambda}, \quad v = \frac{B_y}{\lambda}$$

Earth's rotation changes $(u,v)$ over time, filling the uv plane (Earth-rotation synthesis).

### 5.3 Resolution and sensitivity

The angular resolution is $\theta \approx \lambda/B$. The sensitivity depends on collecting area, bandwidth, and integration time; for interferometers, sensitivity $\propto A_{eff}\sqrt{B \cdot \Delta\nu \cdot t}$ where B is bandwidth and t integration time.

## 6. Observational Evidence and Major Discoveries

- **Radio interferometry:** the first radio images (1960s) revealed the structure of radio galaxies and supernova remnants; VLBI resolved AGN jets and measured proper motions; EHT imaged black hole shadows.
- **Optical interferometry:** VLTI/GRAVITY measured the orbit of the star S2 around Sgr A* (testing general relativity); [DIRECTLY OBSERVED] CHARA resolved stellar surfaces (e.g., Altair's oblate shape); aperture masking on VLT resolved protoplanetary disks.
- **Astrometry:** VLBI provides the most precise positions of quasars and pulsars; defines the ICRF.
- **Cosmology:** VLBI measures cosmic distances via water masers (e.g., NGC 4258); EHT measures black hole masses. [MULTI-OBSERVATION SUPPORTED]
- **Stellar physics:** optical interferometry resolves stellar surfaces, measures diameters, and detects binaries.

## 7. Classification Systems and Theoretical Models

Interferometers are classified by wavelength (radio, mm, IR, optical), baseline length (connected vs. VLBI), and technique (aperture synthesis, aperture masking, nulling). Theoretical models include: Fourier optics, coherence theory, image reconstruction algorithms, and calibration models.

## 8. Current Research and Unsolved Problems

- **EHT:** expanding to more telescopes and frequencies; imaging more black holes; probing accretion physics.
- **Optical interferometry:** ELT interferometry (e.g., ANDES, METIS with interferometric modes) will extend capabilities.
- **Space interferometry:** concepts for space-based optical interferometry (e.g., the proposed "Stellar Imager").
- **Calibration challenges:** atmospheric turbulence remains the main limitation for optical interferometry; advanced adaptive optics and fringe tracking are improving this.
- **Unsolved:** the detailed structure of black hole accretion flows; the magnetic field geometry in AGN jets; the physics of stellar surface features; the population of planets detected by astrometric interferometry.

## 9. Interdisciplinary Relationships

Interferometry intersects Fourier optics (signal processing), atmospheric physics (turbulence, seeing), radio engineering (receivers, correlators), condensed-matter physics (detectors), and general relativity (black hole imaging, tests of GR).

## 10. Future Directions

- **SKA-VLBI:** the Square Kilometre Array will provide unprecedented radio interferometric sensitivity.
- **ngVLA:** next-generation VLA will extend radio interferometry to higher frequencies.
- **ELT interferometry:** interferometric modes on the Extremely Large Telescope.
- **Space interferometers:** proposed missions for space-based optical/IR interferometry.
- **EHT expansion:** adding telescopes and frequencies to the Event Horizon Telescope.

## Extended Coverage (depth-expansion pass)

### 14. Interferometer Arrays in Detail

#### 14.1 Radio interferometers

Radio interferometry combines signals from multiple antennas to synthesize a telescope with resolution λ/B. Key arrays:

- **VLA (Very Large Array; NRAO, New Mexico):** 27 antennas in a Y-shaped array, baselines up to ~36 km, frequencies 1–50 GHz. Four configurations (A/B/C/D) provide different resolutions (A: ~0.04 arcsec at 5 GHz; D: ~45 arcsec). The VLA is the workhorse of radio astronomy, used for: HI mapping, continuum surveys (FIRST, NVSS), pulsar timing, and solar/planetary radio emission.
- **VLBA (Very Long Baseline Array; NRAO):** Ten 25 m antennas across the US (Hawaii to St. Croix), baselines up to ~8600 km, frequencies 0.3–90 GHz. Provides ~1 mas resolution at 5 GHz — the highest-resolution radio imaging. Used for: pulsar parallaxes, AGN jet astrometry, geodesy, and the first VLBI images of AGN jets.
- **eMERLIN (UK):** Seven antennas (including the 76 m Lovell Telescope) across England, baselines up to ~217 km, frequencies 1.3–18 GHz. Provides ~0.05–0.2 arcsec resolution — intermediate between VLA and VLBA.
- **ATCA (Australia Telescope Compact Array; CSIRO):** Six 22 m antennas, baselines up to ~6 km, frequencies 1.1–50 GHz. Used for: HI surveys (HIPASS, WALLABY), pulsar timing, and southern-sky radio astronomy.
- **MeerKAT (South Africa):** 64 antennas (13.5 m each), baselines up to ~8 km, frequencies 0.58–14 GHz. Provides ~1–5 arcsec resolution and is the precursor to SKA-mid. Used for: deep continuum surveys (MIGHTEE), HI surveys (MHONGOOSE), pulsar timing, and the first MeerKAT images of the Galactic center.
- **ASKAP (Australian SKA Pathfinder):** 36 antennas (12 m each) with phased-array feeds (each antenna has 36 beams), baselines up to ~6 km, frequencies 0.7–1.8 GHz. Provides ~10 arcsec resolution and wide-field surveying capability — the fastest survey telescope in the world (~1.3 deg²/s). Used for: the Evolutionary Map of the Universe (EMU) survey, HI surveys (WALLABY), and transient searches.
- **LOFAR (LOw Frequency ARray; Europe):** ~20,000 dipole antennas in ~50 stations across Europe, frequencies 10–240 MHz, baselines up to ~2000 km. Provides ~1–10 arcsec resolution at the highest frequencies — the lowest-frequency radio interferometer. Used for: low-frequency sky surveys (LoTSS), cosmic-ray studies, and ionospheric science.
- **MWA (Murchison Widefield Array; Australia):** 256 tiles (each with 16 dipoles), baselines up to ~3 km, frequencies 70–300 MHz. Provides ~1 arcmin resolution and wide-field (~600 deg²) surveying — used for the GaLactic and Extragalactic All-sky MWA survey (GLEAM) and Epoch of Reionization studies.
- **HERA (Hydrogen Epoch of Reionization Array; South Africa):** 350 antennas (14 m each), baselines up to ~300 m, frequencies 50–250 MHz. Optimized for detecting the 21 cm signal from the Epoch of Reionization — the first-generation EoR array.
- **CHIME (Canadian Hydrogen Intensity Mapping Experiment):** Four 100 m × 20 m cylindrical reflectors with 1024 feeds, frequencies 400–800 MHz, no moving parts — it transit-scans the sky daily. Used for: fast radio burst detection (CHIME/FRB discovered hundreds of FRBs), 21 cm intensity mapping, and pulsar timing.
- **FAST (Five-hundred-meter Aperture Spherical radio Telescope; China):** 500 m filled aperture (active surface), single-dish (not interferometer), frequencies 0.07–3 GHz. World's largest filled-aperture radio telescope — used for: pulsar surveys (discovered hundreds of pulsars), HI mapping, FRB detection, and SETI.
- **Arecibo (retired 2020):** 305 m fixed dish, frequencies 0.3–10 GHz. Was the world's most sensitive radio telescope for 50 years — discovered the first pulsar planet (PSR B1257+12), detected the first FRB (Lorimer burst 2007), and performed radar studies of Mercury/Venus.
- **ALMA (Atacama Large Millimeter/submillimeter Array; Chile):** 66 antennas (12 m and 7 m) on the Chajnantor plateau, baselines up to ~16 km, frequencies 84–950 GHz. Provides ~0.01–1 arcsec resolution — the highest-resolution mm/sub-mm interferometer. Used for: protoplanetary disk imaging, molecular line spectroscopy, galaxy evolution, and the first image of a black hole shadow (EHT uses ALMA as one of its stations).
- **NOEMA (NOrthern Extended Millimeter Array; France):** 12 antennas (15 m each), baselines up to ~760 m, frequencies 80–365 GHz. Used for: molecular spectroscopy of star-forming regions, galaxy nuclei, and cometary science.
- **SMA (Submillimeter Array; Hawaii):** Eight 6 m antennas, baselines up to ~500 m, frequencies 180–950 GHz. Used for: sub-mm imaging of star-forming regions, galactic center, and AGN.
- **IRAM PdBI (Plateau de Bure Interferometer; France):** Six 15 m antennas, baselines up to ~760 m, frequencies 80–365 GHz. Now merged into NOEMA.

#### 14.2 Optical/near-IR interferometers

- **VLTI (Very Large Telescope Interferometer; ESO):** Four 8 m UTs and four 1.8 m ATs, baselines up to ~200 m, near-IR (JHKL M bands). Instruments: PIONIER (H-band four-telescope combiner), GRAVITY (K-band dual-field astrometry), MATISSE (L/M/N-band imager/spectrograph), AMBER (retired). Provides ~1 mas resolution — used for: stellar surface imaging, binary orbits, Galactic center astrometry (S2 around Sgr A*), and protoplanetary disk imaging.
- **CHARA (Center for High Angular Resolution Astronomy; Mt. Wilson):** Six 1 m telescopes, baselines up to ~330 m, optical/near-IR. Instruments: VEGA (visible-light combiner), MIRC-X (H/K-band six-telescope combiner), CLASSIC/CLIMB (two-telescope combiners), PAVO (visible-light visibility), FLUOR (retired K-band combiner). Provides ~0.5 mas resolution at 2 μm — used for: stellar diameters, oblateness, surface imaging, and binary orbits.
- **LBT Interferometer (LBTI; Arizona):** Two 8.4 m telescopes on a common mount, 22.8 m baseline, near-IR. Used for: exozodiacal dust imaging, binary star orbits, and nulling interferometry for exoplanet detection.
- **NPOI (Navy Precision Optical Interferometer; Arizona):** Six 50 cm siderostats + six 1.8 m telescopes, baselines up to ~430 m, visible light. Provides ~0.5 mas resolution — used for: stellar diameters, binary orbits, and precision astrometry.
- **MROI (Magdalena Ridge Observatory Interferometer; New Mexico):** Ten 1.4 m telescopes with relocatable stations, baselines up to ~400 m, near-IR. Under construction — will provide ~0.5 mas resolution for imaging stellar surfaces and circumstellar environments.
- **SUSI/SUSI2 (Sydney University Stellar Interferometer; Australia):** Two 20 cm siderostats (14 cm effective aperture) on a north–south array of eleven stations, baselines from 5 to 640 m, visible/near-IR (430–950 nm). Operated 1974–2017 (SUSI2 1991–2010); decommissioned and superseded by CHARA-class facilities.
- **IOTA (Infrared Optical Telescope Array; Arizona):** Three 45 cm telescopes, baselines up to ~38 m, near-IR. Operated 1993–2006; pioneered aperture-synthesis imaging of stellar surfaces (e.g., Betelgeuse). Now replaced by MROI.
- **GI2T (Grand Interféromètre à 2 Télescopes; France):** Two 1.5 m telescopes, baseline ~15 m, visible light. Operated 1985–2003; pioneered optical interferometry of stars (e.g., Capella, Vega). Superseded by VLTI/CHARA.
- **COAST (Cambridge Optical Aperture Synthesis Telescope; UK):** Four 40 cm telescopes, baselines up to ~100 m, visible light. Operated 1991–2003; pioneered optical interferometric imaging of stars (e.g., Altair). Superseded by VLTI/CHARA.

#### 14.3 Space interferometers

- **RadioAstron (Spektr-R; Russia):** Space radio telescope (10 m) + ground telescopes, baselines up to ~350,000 km (Earth-Moon distance), frequencies 0.3–25 GHz. Provides ~7 μas resolution at 22 GHz — the highest-resolution astronomical observations ever made. Used for: imaging AGN jets (e.g., 3C 273, M87), pulsar studies, and testing GR via light bending.
- **VSOP (VLBI Space Observatory Program; Japan):** 8 m space telescope (HALCA), operated 1997–2005, frequencies 1.6–23 GHz. First space-VLBI mission; paved the way for RadioAstron and future missions.
- **Proposed space interferometers:** LISA (Laser Interferometer Space Antenna — gravitational-wave, not electromagnetic), THEIA (proposed μas astrometry mission), and space-optical-interferometry concepts (e.g., THEIA, Microarcsecond Missions).

#### 14.4 EHT (Event Horizon Telescope)

The EHT is a global mm-VLBI array operating at 230 GHz (1.3 mm) and 345 GHz (0.87 mm), using: ALMA (12 m array phased), APEX (12 m), IRAM 30 m, JCMT (15 m), LMT (50 m), SMA (8×6 m phased), SMT (10 m), SPT (10 m), and other stations. Effective baseline ~Earth diameter (~12,700 km) → resolution ~20 μas at 230 GHz. The EHT uses VLBI correlation (recording raw data at each station and correlating offline), phase referencing (using calibrator sources), and closure-phase imaging (immune to station-based phase errors) to reconstruct images. EHT data are calibrated by the EHT calibration pipeline (using AIPS/CASA) and imaged by multiple independent algorithms (eht-imaging, SMILI, DoG-HiT) to ensure robustness. EHT has imaged: M87* (2019), Sgr A* (2022), and is expanding to more sources and frequencies.

### 15. Interferometric Techniques

#### 15.1 Aperture synthesis

Aperture synthesis uses the Earth's rotation to fill in the (u,v) plane — the Fourier plane of the sky brightness distribution. As the Earth rotates, each baseline traces an ellipse in the (u,v) plane; over 12 hours, a single baseline provides a range of (u,v) coverage. Multiple baselines provide simultaneous coverage. The (u,v) coverage determines the synthesized beam (the interferometer's point-spread function) — sparse coverage produces a beam with strong sidelobes, requiring deconvolution (CLEAN, MEM). Earth-rotation aperture synthesis is the standard mode for connected-element arrays (VLA, ATCA, ALMA); VLBI uses the same principle but with much longer baselines and requires phase calibration via VLBI-specific techniques.

#### 15.2 Visibility and the van Cittert–Zernike theorem

The measured quantity is the complex visibility V(u,v) = ∫∫ I(l,m) e^{−2πi(ul+vm)} dl dm, where (u,v) are baseline coordinates in wavelengths and (l,m) are sky coordinates. The visibility amplitude |V| measures the degree of spatial coherence (fringe contrast); the phase arg(V) measures the position of the fringe pattern. For a uniform disk of angular diameter θ, V(u) = 2J₁(πuθ)/(πuθ) — the first zero occurs at u = 1.22/θ. For a binary star, V oscillates sinusoidally with period 1/θ_sep. Closure phase — the sum of phases around a triangle of baselines — is immune to station-based phase errors (e.g., atmospheric or instrumental) and is the key observable for imaging asymmetric sources.

#### 15.3 Fringe tracking and phase referencing

For optical/IR interferometry, atmospheric turbulence causes rapid phase fluctuations (~10–100 Hz) that must be tracked in real time. Fringe tracking uses a bright reference star (or the target itself if bright enough) to measure and correct the phase in real time, enabling coherent integration over minutes to hours. Phase referencing uses a nearby calibrator star to measure and remove atmospheric and instrumental phase errors, enabling astrometric measurements at ~10–100 μas precision (e.g., GRAVITY's dual-field mode). For radio interferometry, phase referencing alternates between target and calibrator on timescales of ~1–10 minutes to remove tropospheric and ionospheric delays; for VLBI, this is done via 'phase calibration' using bright calibrators and 'global fringe fitting' across the array.

#### 15.4 VLBI correlation and imaging

VLBI records raw voltage data at each station on high-speed recorders (Mark 5/6, or e-VLBI streaming), then correlates the data offline at a correlator facility (e.g., the VLBA correlator in Socorro, the EVN correlator in JIVE, the ALMA correlator). The correlator computes cross-correlations between all pairs of stations, producing visibilities with amplitudes and phases. VLBI data are calibrated for: bandpass (frequency response), amplitude (system temperature and gain), and phase (tropospheric/ionospheric delays via phase referencing or global fringe fitting). Imaging uses standard radio-interferometry techniques (CLEAN, MEM) but with much sparser (u,v) coverage, requiring more sophisticated regularization and careful error analysis.

#### 15.5 Nulling and closure-phase imaging

Nulling interferometry combines the beams from two telescopes with a π phase shift to cancel the on-axis starlight, enabling detection of faint companions (exozodiacal dust, planets) at small separations. Closure-phase imaging uses only closure phases (immune to station-based phase errors) to reconstruct images of asymmetric sources — essential for EHT imaging of M87* and Sgr A*, where station-based phase errors would otherwise corrupt the image. Kernel-phase interferometry generalizes closure phase to the full pupil of a single telescope, enabling high-contrast imaging without a mask.

### 16. Major Discoveries Enabled by Interferometry

- **Stellar diameters and oblateness**: Michelson's 1890s measurements of Betelgeuse's diameter; modern interferometry (CHARA, VLTI) has measured diameters of thousands of stars, revealed oblateness in rapidly rotating stars (Altair, Achernar, Vega), and mapped stellar surfaces.
- **Binary star orbits and masses**: Interferometric orbits of close binaries (e.g., Capella, Algol) provided precise masses and distances; VLBI astrometry of pulsars provides distances and velocities.
- **AGN jets and black holes**: VLBI imaging of AGN jets (e.g., M87's jet, 3C 273) revealed superluminal motion, jet collimation, and magnetic-field structures; RadioAstron achieved ~7 μas resolution imaging of AGN jets; EHT imaged black hole shadows.
- **Protoplanetary disks**: VLTI/GRAVITY and MATISSE imaged the inner regions of protoplanetary disks (e.g., around T Tauri stars, Herbig Ae/Be stars), revealing dust sublimation fronts, inner gaps, and planet-induced structures; ALMA imaged disks at sub-mm wavelengths with rings, gaps, and spirals.
- **Exoplanet detection**: Interferometric nulling (LBTI) has detected exozodiacal dust around nearby stars; aperture masking and kernel-phase interferometry have detected companions at small separations; GRAVITY has directly imaged exoplanets (e.g., HR 8799 planets, β Pic b) and measured their orbits.
- **Galactic center**: VLTI/GRAVITY measured the orbit of S2 around Sgr A* with ~30–100 μas precision, detecting the gravitational redshift and Schwarzschild precession — a strong-field test of general relativity.
- **Cosmic microwave background**: Interferometers (e.g., DASI, CBI, SPT, ACT) measured CMB anisotropies and polarization, providing precision cosmological parameters.
- **Fast radio bursts**: Interferometric localization of FRBs (e.g., CHIME/FRB, ASKAP) has identified host galaxies and progenitors.
- **Pulsar timing arrays**: VLBI astrometry of pulsars provides the reference frame for pulsar timing arrays' gravitational-wave detection.
- **Stellar surfaces**: Optical interferometry (CHARA/MIRC-X, VLTI) has produced model-independent images of stellar surfaces, revealing starspots, granulation, and magnetic structures.

### 17. Uncertainties, Limitations, and Open Problems

The dominant interferometric uncertainties are: (u,v) coverage — sparse coverage produces sidelobes and limits image fidelity; calibration errors — amplitude and phase calibration are more complex than for single dishes; atmospheric/ionospheric effects — for optical/IR, rapid phase fluctuations require fringe tracking; for radio, tropospheric and ionospheric delays require phase referencing; and systematic errors in imaging algorithms (e.g., CLEAN bias, MEM priors). For VLBI, the sparse (u,v) coverage and low sensitivity per baseline make imaging challenging; closure phases help but lose absolute flux information. Open problems include: imaging the event horizons of more black holes (EHT expansion); achieving μas astrometry for exoplanet detection; mapping magnetic fields in AGN jets via polarization interferometry; and developing robust imaging algorithms for sparse (u,v) coverage (e.g., for ngEHT and future space interferometers).

### 18. Future Directions

Future interferometric facilities include: the next-generation EHT (ngEHT — more stations, 345 GHz, better sensitivity, imaging more black holes), the Square Kilometre Array (SKA-low and SKA-mid — the largest radio interferometer ever, providing ~arcsecond resolution over huge fields), the ngVLA (next-generation VLA — higher resolution and sensitivity than VLA), the ELT interferometers (VLTI successors, possibly ELT-LBTI), space interferometers (RadioAstron successors, proposed space-VLBI missions), and the proposed MROI completion. The key scientific drivers are: imaging black holes and AGN jets at event-horizon scales, detecting and characterizing exoplanets via interferometry, mapping magnetic fields via polarization interferometry, probing the Epoch of Reionization via 21 cm interferometry (HERA, SKA-low), and studying the solar system via radar and optical interferometry. Interferometry remains the technique that achieves the highest angular resolution in astronomy — from ~20 μas (EHT) to ~0.5 mas (CHARA/VLTI) to ~arcsec (VLA/ALMA) — and its sensitivity and imaging capability continue to improve with each generation of arrays.

### 19. Interferometric Observations of Specific Targets

#### 19.1 Stellar surfaces and binaries

Optical interferometry resolved stellar surfaces: CHARA measured diameters, oblateness, and gravity darkening of thousands of stars; MIRC-X/VEGA produced model-independent images of stellar surfaces (e.g., Altair, Vega); and VLTI/GRAVITY imaged the surfaces of nearby stars. Interferometry resolved close binaries: orbits of Capella, Algol, and thousands of other binaries provide precise masses and distances. Speckle interferometry (on single telescopes) resolved thousands of binaries at ~5–20 mas precision. Interferometric astrometry (CHARA, VLTI, GRAVITY) measures relative positions at ~0.1–1 mas precision — used for binary orbits, stellar surface features, and the Galactic center.

#### 19.2 Protoplanetary disks and planet formation

VLTI/GRAVITY and MATISSE imaged the inner regions of protoplanetary disks (e.g., around T Tauri stars, Herbig Ae/Be stars) — revealing dust sublimation fronts, inner gaps, and planet-induced structures. ALMA imaged disks at sub-mm wavelengths with rings, gaps, and spirals (e.g., HL Tauri, DSHARP survey). Aperture masking on Keck and JWST/NIRISS detected companions at ~0.1–1 arcsec separations. Interferometry has revealed: disk gaps carved by planets, spiral arms driven by planets or gravitational instability, and the early stages of planet formation.

#### 19.3 Exoplanets and substellar companions

Interferometric nulling (LBTI) detected exozodiacal dust around nearby stars; aperture masking and kernel-phase interferometry detected companions at small separations; GRAVITY directly imaged exoplanets (e.g., HR 8799 planets, β Pic b) and measured their orbits; and sparse aperture masking on ALMA achieved sub-beam resolution of disks and binaries. Interferometry is the only technique that achieves the highest angular resolution for exoplanet imaging — providing their spectra, colors, and orbits.

#### 19.4 Galaxy nuclei and AGN

VLBI imaging of AGN jets (e.g., M87, 3C 273, Centaurus A) revealed superluminal motion, jet collimation, and magnetic-field structures; RadioAstron achieved ~7 μas resolution imaging of AGN jets; and EHT imaged black hole shadows (M87*, Sgr A*). VLTI/GRAVITY measured the orbit of S2 around Sgr A* — the strongest evidence for a supermassive black hole. Interferometry of AGN reveals: the innermost accretion flow, jet launching regions, and the obscuring torus.

#### 19.5 Solar system objects

Interferometry (e.g., VLTI/MATISSE) imaged the surfaces of Mars and Titan at ~10–50 mas resolution; radar interferometry (Arecibo, Goldstone, Green Bank) mapped asteroid surfaces and measured rotations; and VLBI of spacecraft provided precise navigation. Interferometry of solar-system objects provides: surface composition, topography, and atmospheric properties.

#### 19.6 Cosmology and large-scale structure

Radio interferometers (e.g., VLA, ALMA, LOFAR, MWA, HERA, CHIME) measured: the cosmic microwave background (via SZ effect and 21 cm), large-scale structure (via HI mapping and galaxy surveys), and the Epoch of Reionization (via 21 cm tomography). Interferometers have also measured: the Hubble constant (via standard sirens — GW170817 + VLBI astrometry), dark matter (via weak lensing — though this is more photometric than interferometric), and the cosmic web (via galaxy surveys).

### 20. Interferometry in Multi-Wavelength Context

Interferometry complements other observational techniques: it provides the highest angular resolution — resolving structure that is invisible to single-dish observations. In multi-wavelength astronomy, interferometric imaging of: protoplanetary disks (combining ALMA sub-mm, VLTI IR, SPHERE optical, and JWST mid-IR), galaxy nuclei (combining EHT mm, VLTI IR, and HST optical), stellar surfaces (combining CHARA optical, VLTI IR, and AO near-IR), and solar-system objects (combining VLTI mid-IR, radar interferometry, and spacecraft imaging) provides the most complete picture of celestial objects. Interferometry is also essential for: measuring black hole masses (via stellar orbits around Sgr A*), detecting exoplanets (via direct imaging and nulling), mapping magnetic fields (via polarization interferometry), and studying planet formation (via disk imaging). The combination of interferometry with other techniques (photometry, spectroscopy, astrometry, polarimetry) provides the most complete picture of celestial objects.
## 11. Bibliography

*Books:* Thompson, Moran & Swenson, *Interferometry and Synthesis in Radio Astronomy*; Lawson, *Principles of Long Baseline Stellar Interferometry*.

*Reviews:* ARAA articles on interferometry; EHT collaboration papers; VLTI/GRAVITY papers; CHARA papers.

*Original papers:* Michelson 1890 (interferometer); Michelson & Pease 1921 (Betelgeuse diameter); Ryle 1962 (aperture synthesis); VLBI first images (Cohen et al. 1967); VLTI overview (Glindemann et al. 2003, SPIE 4838, 89); GRAVITY overview (Gravity Collaboration 2017, A&A 602, A94); EHT M87* paper (Event Horizon Telescope Collaboration 2019, ApJ 875, L1); EHT Sgr A* paper (Event Horizon Telescope Collaboration 2022, ApJ 930, L12); CHARA overview (ten Brummelaar et al. 2005, ApJ 628, 453).

*Catalogues:* VLA archive; VLBA archive; ALMA archive; VLTI/GRAVITY data; CHARA data; EHT data.

## 12. Glossary

- **Interferometer:** combines signals from multiple apertures.
- **Visibility:** complex correlation of signals from two apertures.
- **Baseline:** separation between two apertures.
- **Aperture synthesis:** synthesizing large aperture from multiple baselines.
- **VLBI:** very long baseline interferometry; Earth-diameter baselines.
- **Fringe tracking:** real-time atmospheric phase correction.
- **Closure phase:** phase sum around triangle; immune to atmospheric errors.
- **uv plane:** Fourier space of sky brightness.
- **EHT:** Event Horizon Telescope; imaged black hole shadows.
- **Aperture masking:** non-redundant mask creating interferometric baselines.

## 13. Equation and Symbol Index

- $V(u,v) = \iint I(l,m) e^{-2\pi i(ul+vm)} dl\,dm$ — van Cittert–Zernike.
- $V(u) = 2J_1(\pi u\theta)/(\pi u\theta)$ — uniform disk visibility.
- $\theta_{min} \approx 1.22\lambda/B$ — interferometer resolution.
- $u = B_x/\lambda$, $v = B_y/\lambda$ — baseline coordinates.
- $\Delta\phi = 2\pi\Delta L/\lambda$ — phase difference.

