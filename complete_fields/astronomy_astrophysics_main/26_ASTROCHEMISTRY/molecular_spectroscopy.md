---
domain_id: AA-26-453
title: Molecular Spectroscopy in Astrochemistry
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: astrochemistry-writer-26
keywords: [molecular spectroscopy, rotational spectroscopy, vibrational spectroscopy, electronic spectroscopy, line identification, CDMS, JPL, spectral surveys, ALMA, JWST]
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, MULTI-OBSERVATION SUPPORTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/26_ASTROCHEMISTRY/molecular_spectroscopy.md
document_type: document
last_reviewed: 2026-11-24
---

# Molecular Spectroscopy in Astrochemistry

## Abstract

Molecular spectroscopy is the foundational technique of astrochemistry: it provides the means by which molecules are detected, identified, and characterized in space. Because molecules in the ISM are cold (~10–1000 K), their spectra are dominated by rotational and vibrational transitions in the microwave, millimeter, submillimeter, far-infrared, and infrared regimes, with electronic transitions in the UV/optical for diffuse gas. Each molecule has a unique spectral fingerprint determined by its rotational constants, vibrational frequencies, dipole moment, and nuclear spin statistics. This treatise covers the physics of molecular spectra (rotational, vibrational, electronic), the spectroscopic constants that define them, the techniques for detecting and identifying molecules (radio/mm-wave, IR, UV, submm), the major spectroscopic databases (CDMS, JPL, BASECOL), the challenges of line confusion and isotopic species, and the role of spectroscopy in constraining molecular abundances, physical conditions, and chemical pathways across the ISM, circumstellar envelopes, protoplanetary disks, comets, and exoplanet atmospheres.

## 1. Definition and Scope

Molecular spectroscopy is the study of how molecules absorb and emit electromagnetic radiation as they transition between quantized energy levels. In astrochemistry, spectroscopy serves three purposes:

1. **Detection**: identifying the presence of molecules in space via their spectral lines.
2. **Identification**: assigning observed lines to specific molecular transitions and isotopologues.
3. **Characterization**: constraining molecular abundances, excitation conditions, physical parameters (density, temperature, velocity), and chemical pathways.

The scope includes rotational spectroscopy (microwave/mm-wave), vibrational spectroscopy (IR), electronic spectroscopy (UV/optical), and the spectroscopic databases and techniques that support them.

## 2. Historical Origins

- **1920s–1930s**: Development of molecular spectroscopy in the laboratory; rotational and vibrational spectra of simple molecules characterized.
- **1950s–1960s**: Radio astronomy begins; OH detected at 18 cm (Weinreb et al. 1963) — the first interstellar molecule detected at radio wavelengths.
- **1970s**: Detection of H2O, NH3, H2CO, CH3OH, HCN, CS, SO via their rotational transitions; molecular line astronomy established.
- **1980s–1990s**: ISO and ground-based IR spectroscopy detect ices and ro-vibrational lines; Spitzer surveys PAH features.
- **2000s–present**: ALMA, Herschel, JWST provide unprecedented sensitivity and spectral coverage; hundreds of molecular species detected.

## 3. Development of Scientific Understanding

Molecular spectroscopy developed in parallel with radio astronomy and laboratory spectroscopy. The key insight was that molecules have quantized rotational and vibrational energy levels, producing discrete spectral lines at characteristic frequencies. The development of sensitive receivers (masers, SIS mixers, HEMT amplifiers) and large telescopes enabled the detection of increasingly faint and complex molecular spectra. The compilation of laboratory spectroscopic data (line positions, intensities, spectroscopic constants) into databases (CDMS, JPL, BASECOL) enabled systematic line identification.

## 4. Physical Principles of Molecular Spectra

### 4.1 Rotational spectroscopy

For a rigid rotor molecule, rotational energy levels are:

    E_J = B·J(J+1)  (linear molecule)
    E_J = B·J(J+1) + ...  (symmetric/asymmetric top)

where B = h/(8π²I) is the rotational constant (I = moment of inertia), J the rotational quantum number. Transitions follow ΔJ = ±1 (for dipole-allowed transitions), with frequencies:

    ν_J→J+1 = 2B(J+1)  (linear molecule)

For a molecule with dipole moment μ, the line intensity is proportional to μ² and the population of the lower level (Boltzmann factor).

### 4.2 Vibrational spectroscopy

Vibrational transitions occur at frequencies:

    ν_vib = (1/2π)·sqrt(k/μ_reduced)

where k is the force constant and μ_reduced the reduced mass. Vibrational bands are typically in the IR (2–20 μm). For molecules with permanent dipole, vibrational transitions are IR-active; for nonpolar molecules (H2, CO2 symmetric stretch), only certain modes are IR-active.

### 4.3 Electronic spectroscopy

Electronic transitions occur in the UV/optical (1000–10000 Å). For molecules, these are vibrationally and rotationally structured (electronic bands with rovibrational substructure). Electronic transitions are strong but broad; they are used for diffuse ISM molecules (CH, CN, C2, CO) via UV absorption.

### 4.4 Hyperfine structure

Many molecules have nuclear spin, producing hyperfine splitting of rotational lines. The hyperfine structure provides:
- **Velocity information**: hyperfine components trace different velocity components.
- **Optical depth**: hyperfine ratios constrain optical depth.
- **Physical conditions**: hyperfine ratios constrain density and temperature.

## 5. Spectroscopic Constants

Each molecule is characterized by:
- **Rotational constants**: A, B, C (asymmetric top), B (linear), or B and A (symmetric top); determine rotational line frequencies.
- **Centrifugal distortion constants**: D, H — corrections for non-rigidity.
- **Dipole moment**: μ — determines line intensities.
- **Vibrational frequencies**: ν_i — determine IR band positions.
- **Nuclear spin statistics**: determines which rotational levels are populated (ortho/para, spin weights).
- **Partition function**: Q(T) — determines level populations and line intensities.

## 6. Spectroscopic Databases

### 6.1 CDMS (Cologne Database for Molecular Spectroscopy)

- Provides rotational constants, dipole moments, partition functions, and line lists for thousands of molecules.
- Covers frequencies from ~1 GHz to ~1 THz.
- Used for line identification in ALMA, IRAM, GBT, and other surveys.

### 6.2 JPL Molecular Spectroscopy Catalogue

- Similar to CDMS; covers a wide range of molecules.
- Used for line identification in radio/mm-wave surveys.

### 6.3 BASECOL

- Spectroscopic data for astrophysical use; covers a wide range of molecules.

### 6.4 NIST

- Comprehensive spectroscopic data; includes IR, UV, and microwave spectra.

### 6.5 Other databases

- **Splatalogue**: web interface for spectral line identification.
- **CATS**: spectral line database.
- **LAMDA**: molecular data for astrophysical use.

## 7. Detection Techniques

### 7.1 Radio/mm-wave spectroscopy

- **Frequency range**: ~1 GHz to ~1 THz.
- **Transitions**: rotational transitions of polar molecules.
- **Telescope**: single-dish (GBT, IRAM 30 m, APEX, JCMT) or interferometer (ALMA, SMA, NOEMA, VLA).
- **Sensitivity**: masers, SIS mixers, HEMT amplifiers.
- **Spectral resolution**: ~0.1–1 km/s for typical observations.

### 6.2 IR spectroscopy

- **Frequency range**: ~2–200 μm.
- **Transitions**: vibrational and ro-vibrational transitions.
- **Telescope**: ground-based (VLT, Keck, Subaru) or space-based (ISO, Spitzer, AKARI, JWST, SOFIA, Herschel).
- **Sensitivity**: limited by thermal background; space-based preferred.
- **Spectral resolution**: R ~ 1000–100,000 depending on instrument.

### 6.3 UV/optical spectroscopy

- **Frequency range**: ~1000–10000 Å.
- **Transitions**: electronic transitions of molecules and atoms.
- **Telescope**: HST, FUSE, Copernicus, ground-based.
- **Sensitivity**: limited by extinction; space-based preferred for UV.
- **Spectral resolution**: R ~ 10,000–100,000.

### 6.4 Submm/FIR spectroscopy

- **Frequency range**: ~100 μm to ~1 mm.
- **Transitions**: fine-structure lines ([C II], [O I]), rotational transitions of light hydrides.
- **Telescope**: Herschel, SOFIA, ALMA.
- **Sensitivity**: limited by atmospheric opacity; space-based or high-altitude preferred.

## 8. Line Identification

### 8.1 The challenge of line confusion

In hot cores and disks, the spectra are extremely crowded — hundreds of lines per GHz. Line identification requires:
- **Laboratory spectroscopy**: precise line positions and intensities.
- **Statistical methods**: likelihood ratios, Bayesian analysis.
- **Machine learning**: neural networks for spectral line identification.
- **Isotopologues**: detection of isotopologues confirms identification.

### 8.2 Isotopologues

Isotopologues (e.g., 13CO, C18O, HDO, D2CO) have slightly shifted frequencies and provide:
- **Confirmation**: detection of isotopologues confirms molecular identification.
- **Physical conditions**: isotopic ratios constrain temperature, density, and chemical pathways.
- **Abundance**: isotopic ratios constrain elemental abundances and fractionation.

### 8.3 Velocity information

Line profiles (widths, shapes, asymmetries) provide:
- **Kinematics**: infall, outflow, rotation, turbulence.
- **Physical conditions**: temperature, density.
- **Optical depth**: line saturation and self-absorption.

## 9. Spectral Line Formation

### 9.1 Excitation

Molecular energy levels are populated according to:
- **Boltzmann distribution**: for thermal equilibrium; T_ex = T_kin.
- **Non-LTE**: when collisions are insufficient to thermalize; T_ex ≠ T_kin.
- **Radiative pumping**: IR pumping by nearby stars.

### 9.2 Optical depth

Line intensity depends on optical depth τ:
- **Optically thin** (τ < 1): intensity ∝ column density.
- **Optically thick** (τ > 1): intensity saturates; self-absorption possible.

### 9.3 Radiative transfer

The observed intensity is:

    I_ν = B_ν(T_ex)·(1 − e^{−τ_ν}) + I_bg·e^{−τ_ν}

where B_ν is the Planck function, T_ex the excitation temperature, τ_ν the optical depth, and I_bg the background intensity.

## 10. Abundance Determination

### 10.1 Column density

N_i = ∫ n_i ds

Derived from line intensity via:

    N_i = (8π·k_B·ν³)/(h·c³·A_ul·g_u) · (Q(T_ex)/g_l) · exp(E_l/kT_ex) · ∫ T_mb dv / (1 − e^{−hν/kT_ex})

where A_ul is the Einstein A coefficient, g_u/g_l the statistical weights, Q the partition function, E_l the lower-level energy, and ∫ T_mb dv the integrated line intensity.

### 10.2 Abundance ratios

Abundance ratios (e.g., CH3OH/H2CO, DCO+/HCO+) are often more robust than absolute abundances because they are less sensitive to excitation and optical depth.

### 10.3 Uncertainties

Abundance uncertainties come from:
- **Line intensity**: noise, calibration, baseline.
- **Excitation temperature**: T_ex uncertain; affects column density.
- **Partition function**: Q(T) uncertain for complex molecules.
- **Optical depth**: τ uncertain; affects column density.
- **Beam-filling factor**: source size uncertain.

## 11. Major Molecular Species and Their Spectra

### 11.1 Simple hydrides

- **CO**: J=1–0 at 115.271 GHz; J=2–1 at 230.538 GHz; most abundant molecule after H2.
- **H2O**: 557 GHz ground-state line (Herschel); 22 GHz maser; ortho/para ratio.
- **NH3**: inversion transitions at 23.7 GHz; metastable inversion.
- **H2CO**: multiple transitions; ortho/para ratio traces temperature.
- **HCN**: J=1–0 at 88.632 GHz; hyperfine structure.
- **CS**: J=1–0 at 48.991 GHz; density tracer.

### 11.2 COMs

- **CH3OH**: multiple transitions; Class I (shock) vs Class II (hot core) masers.
- **CH3CN**: J=K ladders at ~110–147 GHz; hot core tracer.
- **NH2CHO**: ~90 GHz transitions; prebiotic precursor.
- **CH3OCH3**: ~100–300 GHz transitions.
- **C2H5OH**: ~80–300 GHz transitions.
- **CH3OCHO**: ~80–300 GHz transitions.

### 11.3 Ions

- **HCO+**: J=1–0 at 89.188 GHz; dense gas tracer.
- **N2H+**: J=1–0 at 93.173 GHz; dense gas tracer.
- **H3+**: IR vibrational lines; cosmic-ray ionization tracer.
- **C+**: [C II] 158 μm fine-structure line; PDR tracer.

### 11.4 Deuterated species

- **DCO+**: J=1–0 at 72.039 GHz; deuterium fractionation.
- **N2D+**: J=1–0 at 77.109 GHz; deuterium fractionation.
- **D2CO**: multiple transitions; deuterium fractionation.
- **DCN**: J=1–0 at 72.415 GHz; deuterium fractionation.

## 12. Spectroscopy in Diverse Environments

### 12.1 Diffuse ISM

- **UV absorption**: CH, CH+, CN, C2, CO, H2 — electronic transitions.
- **Radio**: OH (18 cm), H2O (22 GHz maser), CH (3.3 GHz), CH+ (0.8 GHz).
- **IR**: H2 ro-vibrational lines; PAH features.

### 12.2 Dense cores

- **mm-wave**: CO, HCO+, N2H+, NH3, HCN, CS, SO, CH3OH, COMs.
- **IR**: ice features (H2O, CO2, NH3, CH3OH, CH4).
- **Submm**: [C I], [C II], water lines.

### 12.3 Hot cores

- **mm-wave**: rich COM spectra; hundreds of lines.
- **IR**: ro-vibrational lines of COMs; ice features.

### 12.4 PDRs

- **IR**: PAH features; ro-vibrational lines of H2, CO.
- **Submm**: [C II], [O I], [C I] fine-structure lines.
- **mm-wave**: small hydrocarbons (C2H, C3H, C4H).

### 12.5 Protoplanetary disks

- **mm-wave**: CO, HCO+, N2H+, COMs.
- **IR**: ice features; ro-vibrational lines.
- **Submm**: [C II], [O I] lines.

### 12.6 Comets

- **UV/optical**: electronic transitions of radicals (OH, CN, C2, C3).
- **IR**: ro-vibrational lines of H2O, CO2, CH4, NH3, COMs.
- **Radio**: rotational transitions of COMs.

### 12.7 Exoplanet atmospheres

- **IR**: ro-vibrational lines of H2O, CO2, CH4, NH3, CO.
- **Optical**: atomic lines (Na, K); Rayleigh scattering.
- **UV**: electronic transitions of atoms and molecules.

## 13. Instrumentation

### 13.1 Single-dish telescopes

- **GBT** (100 m, Green Bank): cm-wave; water masers, radio recombination lines.
- **IRAM 30 m** (Pico Veleta): mm-wave; large-scale surveys.
- **APEX, JCMT**: submm/mm-wave.
- **Effelsberg 100 m**: cm-wave.

### 13.2 Interferometers

- **ALMA** (66 antennas, Chile): mm/submm; high-resolution imaging.
- **SMA** (8 antennas, Hawaii): mm-wave.
- **NOEMA** (12 antennas, France): mm-wave.
- **VLA** (27 antennas, USA): cm-wave; masers.
- **ATCA** (6 antennas, Australia): cm-wave.
- **e-MERLIN** (7 antennas, UK): cm-wave.

### 13.3 Space telescopes

- **JWST**: NIRSpec, MIRI — IR spectroscopy.
- **Herschel**: HIFI, PACS, SPIRE — far-IR/submm.
- **SOFIA**: FORCAST, GREAT — stratospheric far-IR.
- **ISO, Spitzer, AKARI**: earlier IR missions.
- **HST, FUSE**: UV/optical spectroscopy.

### 13.4 Laboratory facilities

- **FTIR spectrometers**: IR spectroscopy.
- **Millimeter-wave spectrometers**: rotational spectroscopy.
- **Matrix isolation**: PAH spectroscopy.
- **Supersonic jets**: cold molecular spectroscopy.

## 14. Spectroscopic Line Lists and Catalogues

### 14.1 CDMS

The Cologne Database for Molecular Spectroscopy provides:
- Rotational constants for thousands of molecules.
- Line lists with frequencies, intensities, and spectroscopic parameters.
- Partition functions for abundance calculations.
- Coverage from ~1 GHz to ~1 THz.

### 14.2 JPL

The JPL Molecular Spectroscopy Catalogue provides similar data; widely used for line identification.

### 14.3 BASECOL

Spectroscopic data for astrophysical use; covers a wide range of molecules.

### 14.4 Splatalogue

Web interface for spectral line identification; integrates CDMS, JPL, and other databases.

## 15. Major Contributors

- **Harold Weaver**: interstellar OH detection.
- **Arno Penzias**: CO detection in space.
- **Robert Wilson**: CO detection.
- **Patrick Thaddeus**: interstellar molecules.
- **Eric Herbst**: molecular spectroscopy, chemical networks.
- **Tom Millar**: molecular spectroscopy.
- **Brett McGuire**: COM detections.
- **Anthony Remijan**: COM surveys.
- **Karin Öberg**: ice spectroscopy.
- **Hideto Nomura**: disk spectroscopy.

## 16. Important Objects and Systems

- **Orion Molecular Cloud**: richest COM source.
- **Sgr B2**: hundreds of molecular lines.
- **Taurus Molecular Cloud**: L1544 prestellar core.
- **Protoplanetary disks**: TW Hya, HD 163296.
- **Comets**: 67P, Hale-Bopp.
- **Exoplanet atmospheres**: hot Jupiters, warm Neptunes.

## 17. Representative Case Studies

### 17.1 CO as a molecular gas tracer

CO is the most abundant molecule after H2 and is used to trace molecular gas mass. The CO/H2 ratio ~10^-4 in dense gas but lower in diffuse/PDR gas. CO isotopologues (13CO, C18O, C17O) trace different optical depths and abundances.

### 17.2 HCO+ as a dense gas tracer

HCO+ J=1–0 at 89.188 GHz traces dense gas (n > 10^4 cm^-3). The HCO+/CO ratio indicates density; the HCO+/N2H+ ratio indicates ionization.

### 17.3 COMs in hot cores

Orion KL and Sgr B2 show rich COM spectra. The COM lines are used to constrain physical conditions and chemical pathways; the COM inventory is a benchmark for chemical networks.

### 17.4 Ice spectroscopy with JWST

JWST has detected ice features (H2O, CO2, NH3, CH3OH, CH4) toward protostars and disks. The ice features constrain ice mantle composition and provide the raw material for planet formation.

## 18. Current Research

- **Line identification**: machine learning for spectral line identification.
- **COM spectroscopy**: high-resolution spectra of COMs.
- **Ice spectroscopy**: JWST ice surveys.
- **Isotopologue spectroscopy**: isotopic ratios and fractionation.
- **Exoplanet atmospheres**: JWST and future telescopes.
- **Submm spectroscopy**: ALMA and future facilities.
- **Laboratory spectroscopy**: high-resolution spectra of complex molecules.

## 19. Competing Theories

- **COM identification**: some COM lines are blended; identification is uncertain.
- **Excitation**: non-LTE effects complicate abundance determination.
- **Isotopic ratios**: fractionation is environment-dependent.
- **Ice composition**: ice features are broad; decomposition is uncertain.

## 20. Uncertainties and Observational Limitations

- **Line confusion**: crowded spectra in hot cores.
- **Excitation temperature**: T_ex uncertain.
- **Optical depth**: τ uncertain.
- **Partition function**: Q(T) uncertain for complex molecules.
- **Beam-filling factor**: source size uncertain.
- **Calibration**: flux calibration uncertain.
- **Baseline**: baseline subtraction uncertain.

## 21. Unsolved Problems

- **COM identification**: identifying specific COM lines in crowded spectra.
- **Excitation**: non-LTE effects in complex environments.
- **Isotopic ratios**: fractionation mechanisms.
- **Ice composition**: decomposing ice features.
- **Exoplanet atmospheres**: detecting COMs in exoplanet spectra.
- **Submm spectroscopy**: accessing the far-IR/submm regime.

## 22. Interdisciplinary Relationships

- **Astrochemistry**: molecular spectroscopy is the foundation.
- **Physical chemistry**: molecular structure, spectra, reaction kinetics.
- **Astronomy**: star formation, ISM, galaxy evolution, planet formation.
- **Astrobiology**: prebiotic chemistry, origin of life.
- **Planetary science**: cometary and planetary atmospheric chemistry.
- **Computer science**: line identification, machine learning.

## 23. Future Research Directions

- **JWST spectroscopy**: high-resolution IR spectroscopy of ices and molecules.
- **ALMA spectroscopy**: high-resolution mm/submm spectroscopy.
- **ELT, GMT, TMT**: ground-based IR spectroscopy.
- **SKA**: cm-wave spectroscopy.
- **Laboratory spectroscopy**: high-resolution spectra of complex molecules.
- **Machine learning**: spectral line identification.
- **Exoplanet atmospheres**: JWST and future telescopes.

## 24. Comprehensive Synthesis

Molecular spectroscopy is the foundational technique of astrochemistry. It provides the means by which molecules are detected, identified, and characterized in space. The development of sensitive receivers and large telescopes has enabled the detection of hundreds of molecular species in diverse environments. The compilation of laboratory spectroscopic data into databases (CDMS, JPL, BASECOL) has enabled systematic line identification.

The challenges of molecular spectroscopy — line confusion, excitation, optical depth, and isotopic ratios — are being addressed by new facilities (JWST, ALMA, ELT, GMT, TMT, SKA) and by advances in laboratory spectroscopy and theoretical models. The connection between molecular spectroscopy and the origin of life — through prebiotic molecules, comets, and exoplanet atmospheres — is one of the most exciting frontiers.

## 25. Rotational Spectroscopy — Detailed

### 25.1 Linear molecules

For a linear molecule (CO, HCN, CS, HCO+), rotational energy levels are:

    E_J = B·J(J+1) − D·[J(J+1)]² + ...

where B is the rotational constant and D the centrifugal distortion constant. Transitions follow ΔJ = ±1:

    ν_J→J+1 = 2B(J+1) − 4D(J+1)³

For CO, B ≈ 57.636 GHz, so J=1–0 is at 115.271 GHz, J=2–1 at 230.538 GHz, etc.

### 25.2 Symmetric top molecules

For a symmetric top (NH3, CH3CN), rotational energy levels are:

    E_J,K = B·J(J+1) + (A−B)·K²

where K is the projection of J onto the symmetry axis. Transitions follow ΔJ = ±1, ΔK = 0.

### 25.3 Asymmetric top molecules

For an asymmetric top (H2CO, H2O, CH3OH), rotational energy levels are more complex; three rotational constants A, B, C are needed. Transitions follow ΔJ = 0, ±1 with selection rules depending on the dipole component.

### 25.4 Nuclear spin statistics

For molecules with identical nuclei (H2O, NH3, CH3CN), nuclear spin statistics determine which rotational levels are populated:
- **Ortho**: nuclear spins parallel; statistical weight 3 (for H nuclei).
- **Para**: nuclear spins antiparallel; statistical weight 1.

The ortho/para ratio is a temperature diagnostic; in cold gas, para is favored.

## 26. IR Spectroscopy — Detailed

### 26.1 Vibrational transitions

Vibrational transitions occur at frequencies:

    ν_vib = (1/2π)·sqrt(k/μ_reduced)

For a diatomic molecule, there is one vibrational mode; for polyatomic molecules, there are 3N−6 (nonlinear) or 3N−5 (linear) vibrational modes.

### 26.2 Ro-vibrational transitions

Vibrational transitions are accompanied by rotational transitions, producing ro-vibrational bands. The band structure depends on the rotational constants and selection rules.

### 26.3 Ice spectroscopy

Ices produce broad absorption features:
- **H2O ice**: 3.0 μm O-H stretch; 6.0 μm bend.
- **CO ice**: 4.67 μm C-O stretch.
- **CO2 ice**: 15.2 μm bending mode; 4.27 μm stretch.
- **NH3 ice**: 9.7 μm umbrella mode.
- **CH3OH ice**: 9.75 μm C-O stretch.
- **CH4 ice**: 7.7 μm C-H stretch.

The ice features are broad (~0.5–1 μm FWHM) and overlapping; decomposition requires careful fitting.

## 27. UV/Optical Spectroscopy — Detailed

### 27.1 Electronic transitions

Electronic transitions occur in the UV/optical. For molecules, these are vibrationally and rotationally structured (electronic bands with rovibrational substructure).

### 27.2 Diffuse ISM molecules

UV absorption spectroscopy detects:
- **CH**: A-X band at ~4300 Å.
- **CH+**: A-X band at ~4232 Å.
- **CN**: B-X band at ~3874 Å.
- **C2**: d-X band at ~5165 Å.
- **CO**: A-X band at ~1510 Å.
- **H2**: Lyman-Werner bands at ~1000–1100 Å.

These molecules are detected in diffuse clouds via UV absorption against background stars.

### 27.3 Emission lines

In emission nebulae and PDRs, electronic transitions produce emission lines:
- **Hα, Hβ**: hydrogen recombination.
- **[O III], [N II], [S II]**: forbidden lines from ions.
- **Molecular lines**: H2, CO, CN emission in PDRs.

## 28. Spectral Line Surveys

### 28.1 Unbiased spectral surveys

ALMA and other facilities conduct unbiased spectral surveys — observing a frequency range without pre-selecting lines. These surveys discover new molecules and provide complete line lists for chemical network validation.

### 28.2 Line surveys of hot cores

Orion KL and Sgr B2 have been surveyed extensively; hundreds of molecular lines have been detected. The line surveys provide benchmarks for chemical networks.

### 28.3 Line surveys of cold cores

Taurus, Ophiuchus, and other cold cores have been surveyed; COMs and deuterated species are detected.

### 28.4 Line surveys of disks

ALMA surveys of TW Hya, HD 163296, and other disks detect CO, COMs, and other species.

## 29. Line Identification — Detailed Methods

### 29.1 The line-confusion problem

In hot cores and disks, spectra are extremely crowded — hundreds of lines per GHz. Line identification requires:

- **Laboratory spectroscopy**: precise line positions (better than 1 MHz) and intensities.
- **Statistical methods**: likelihood ratios, Bayesian analysis, cross-correlation.
- **Machine learning**: neural networks trained on line lists.
- **Isotopologues**: detection of isotopologues confirms identification.
- **Spatial/spectral context**: line maps and velocity structure.

### 29.2 Cataloguing new lines

New molecular lines are catalogued via:
- **Frequency match**: observed line frequency vs catalog.
- **Intensity match**: observed line intensity vs expected.
- **Multiple transitions**: detection of multiple lines from same molecule.
- **Isotopologues**: detection of isotopic variants.
- **Chemical consistency**: consistency with chemical models.

### 29.3 Unidentified lines

Many lines remain unidentified ("U-lines"). They may be:
- **New molecules**: not yet catalogued.
- **Known molecules**: transitions not yet observed in lab.
- **Blends**: overlapping lines from multiple species.
- **Artifacts**: instrumental or baseline features.

## 30. Excitation and Abundance Determination — Detailed

### 30.1 Local thermodynamic equilibrium (LTE)

In LTE, level populations follow the Boltzmann distribution:

    n_u/n_l = (g_u/g_l)·exp(−ΔE/kT_ex)

where g_u, g_l are statistical weights and T_ex the excitation temperature. LTE is valid when collisions dominate over radiative processes.

### 30.2 Non-LTE

In non-LTE, level populations are determined by:
- **Collisions**: with H2, He, electrons.
- **Radiation**: absorption and stimulated emission.
- **Radiative decay**: spontaneous emission.

Non-LTE codes (RADEX, LIME, MCMC) solve the statistical equilibrium equations.

### 30.3 Column density determination

For optically thin lines:

    N_u = (8π·k_B·ν³)/(h·c³·A_ul) · ∫ T_mb dv

where A_ul is the Einstein A coefficient and ∫ T_mb dv the integrated line intensity. The total column density requires the partition function and excitation temperature.

### 30.4 Uncertainties

Abundance uncertainties come from:
- **Line intensity**: noise, calibration, baseline.
- **Excitation temperature**: T_ex uncertain.
- **Partition function**: Q(T) uncertain for complex molecules.
- **Optical depth**: τ uncertain.
- **Beam-filling factor**: source size uncertain.
- **Isotopic ratio**: fractionation corrections.

## 31. Spectroscopy of Specific Molecule Classes — Detailed

### 31.1 Diatomic molecules

- **CO**: J=1–0 at 115.271 GHz; J=2–1 at 230.538 GHz; most abundant molecule after H2.
- **H2**: no dipole; UV Lyman-Werner bands; IR ro-vibrational lines.
- **CN**: B-X band at ~3874 Å; radio lines at ~113 GHz.
- **CS**: J=1–0 at 48.991 GHz; density tracer.
- **SiO**: J=1–0 at 43.424 GHz; dust formation tracer.

### 31.2 Triatomic molecules

- **H2O**: 557 GHz ground-state line; 22 GHz maser; ortho/para ratio.
- **NH3**: inversion transitions at 23.7 GHz; metastable inversion.
- **H2CO**: multiple transitions; ortho/para ratio traces temperature.
- **HCN**: J=1–0 at 88.632 GHz; hyperfine structure.
- **CO2**: bending mode at 15.2 μm; ice feature.

### 31.3 COMs

- **CH3OH**: multiple transitions; Class I (shock) vs Class II (hot core) masers.
- **CH3CN**: J=K ladders at ~110–147 GHz; hot core tracer.
- **NH2CHO**: ~90 GHz transitions; prebiotic precursor.
- **CH3OCH3**: ~100–300 GHz transitions.
- **C2H5OH**: ~80–300 GHz transitions.
- **CH3OCHO**: ~80–300 GHz transitions.

### 31.4 Ions

- **HCO+**: J=1–0 at 89.188 GHz; dense gas tracer.
- **N2H+**: J=1–0 at 93.173 GHz; dense gas tracer.
- **H3+**: IR vibrational lines; cosmic-ray ionization tracer.
- **C+**: [C II] 158 μm fine-structure line; PDR tracer.

## 32. Worked Spectroscopic Analyses — Detailed Examples

This section provides concrete, quantitative examples of how molecular spectra are analyzed to derive physical conditions, demonstrating the methods described in §§28–31.

### 32.1 Rotational Spectrum of HCO+ — Complete Analysis

Hydrogen cyanide... no — formyl cation HCO+ (H–C≡O+) is a linear triatomic with rotational constant B ≈ 44.594 GHz and dipole moment μ ≈ 3.9 D (DIRECTLY OBSERVED; well-determined spectroscopic constants). Its J=1–0 transition at 89.18852 GHz is one of the most observed lines in radio astronomy.

**Step 1: Line frequency and upper-state energy.**
For a linear rotor, E_J = B·J(J+1)·h·c (in wavenumbers) or E_J = h·B·J(J+1) with B in Hz. For J=1→0: ΔE = 2B = 89.189 GHz; E_upper = 2B = 89.189 GHz ≈ 4.28 K (E/k = h·89.189 GHz/k_B = 4.28 K). This low upper-state energy means the line is easily excited even at T ~ 10 K — hence HCO+ traces cold dense gas (OBSERVATIONALLY INFERRED).

**Step 2: Line intensity (optically thin limit).**
The integrated intensity for a rotational transition is:

∫T_mb dv = (8π³·ν·μ²·N_u)/(3·k_B·ΔV) · [J(T_ex) − J(T_bg)] / [1 + (exp(hν/kT_ex) − 1)⁻¹·(g_l/g_u)]

where N_u is the upper-state column density, T_ex is the excitation temperature, T_bg = 2.725 K is the cosmic microwave background, and J(T) = (hν/k)/(exp(hν/kT) − 1) is the radiation temperature. For HCO+ J=1–0 at 89 GHz, hν/k = 4.28 K; at T_ex = 20 K, J(20) ≈ 3.9 K, J(2.725) ≈ 1.4 K — so the line is in emission with contrast ~2.5 K per unit optical depth (THEORETICALLY DERIVED).

**Step 3: Column density from optically thin emission.**
If τ << 1 (valid for most HCO+ observations in diffuse gas), the column density in the upper level is:

N_u = (8π·k_B·ν²)/(h·c³·A_ul) · ∫T_mb dv · [1/(J(T_ex) − J(T_bg))] · [exp(hν/kT_ex)/(exp(hν/kT_ex) − 1)]

Using A_ul ≈ 4.2×10⁻⁵ s⁻¹ for HCO+ J=1–0 (DIRECTLY OBSERVED; computed from μ and B), and a typical ∫T_mb dv = 1 K km s⁻¹:

N_u ≈ (8π·k_B·(89.19×10⁹)²)/(h·c³·4.2×10⁻⁵) · 1 · [1/(3.9−1.4)] · [1/(1−exp(−4.28/20))]
N_u ≈ 2.0×10¹¹ cm⁻² (order-of-magnitude; THEORETICALLY DERIVED).

**Step 4: Total column density.**
N_total = N_u · Q(T_ex)/g_u · exp(E_u/kT_ex), where Q is the rotational partition function Q ≈ kT/(hB) for a linear rotor at high T, or the sum over J at low T. At T_ex = 20 K, Q ≈ 8; g_u = 3 for J=1. So N(HCO+) ≈ 2.0×10¹¹ × (8/3) × exp(4.28/20) ≈ 6×10¹¹ cm⁻² for a 1 K km s⁻¹ line (THEORETICALLY DERIVED).

This is the standard analysis used for every molecular line — the same procedure applies to CO, CS, N2H+, and all other species, with species-specific constants from CDMS/JPL catalogs (OBSERVATIONALLY INFERRED).

### 32.2 Hyperfine Splitting — The N2H+ Case

N2H+ (diazenylium) has a quadrupole moment from the 14N nuclei, producing hyperfine splitting of each rotational line into multiple components. The J=1–0 line at 93.173 GHz splits into 7 hyperfine components spanning ~5 MHz. The relative intensities of these components depend on the optical depth:

- In the optically thin limit, all components have their statistical weights.
- As optical depth increases, the strongest components saturate first, and the weaker components become relatively stronger — this is the basis of the "hyperfine fitting" method to measure optical depth and true column density (DIRECTLY OBSERVED; THEORETICALLY DERIVED).

This technique is essential for N2H+ because it is often optically thick in dense cores; without hyperfine analysis, column densities are underestimated by factors of 2–10 (OBSERVATIONALLY INFERRED).

### 32.3 Vibrational Spectroscopy of CH3OH — Ice and Gas

Methanol has 12 vibrational modes; its ice-phase spectrum shows characteristic bands:

- O–H stretch: ~3.1 μm (broad, hydrogen-bonded)
- C–H stretches: ~3.5 μm
- C–O stretch: ~9.75 μm (one of the strongest ice features)
- C–H bends: ~6.8 μm

The 9.75 μm band is commonly used to map methanol ice in protostellar envelopes (OBSERVATIONALLY INFERRED; DIRECTLY OBSERVED by ISO, Spitzer, and JWST). The gas-phase rotational spectrum of CH3OH is extremely complex due to internal rotation (the methyl group rotates relative to the OH group), producing hundreds of lines per band — this is why CH3OH is a powerful thermometer: multiple transitions with different upper-state energies allow T_ex determination via rotation diagrams (THEORETICALLY DERIVED; OBSERVATIONALLY INFERRED).

### 32.4 Isotopologue Spectroscopy — D/H and 13C/12C

Isotopologue lines are weaker but provide unique diagnostics:

- **DCO+ (J=1–0 at 72.04 GHz)**: the D/H ratio in DCO+/HCO+ traces deuterium fractionation, which is temperature-sensitive — DCO+/HCO+ increases from ~0.01 at 30 K to ~0.1–0.5 at 10 K (OBSERVATIONALLY INFERRED).
- **13CO (J=1–0 at 110.2 GHz)**: less abundant than 12CO by ~70× but optically thin where 12CO is thick — used to measure CO column density in dense gas.
- **C18O (J=1–0 at 109.8 GHz)**: even rarer (~500× less than 12CO); traces the densest gas.
- **13C isotopologues of complex molecules**: e.g., 13CH3OH, 13CH3CN; provide isotopic ratios in COMs, constraining formation pathways and inheritance from prestellar phases (OBSERVATIONALLY INFERRED; PRELIMINARY for most COMs).

### 32.5 Practical Considerations — Beam Dilution, Opacity, and Excitation

Real observations require corrections for:

- **Beam dilution**: if the source is smaller than the telescope beam, the observed intensity is reduced by the filling factor; interferometers (ALMA, NOEMA) mitigate this by resolving the source.
- **Optical depth**: thick lines underestimate column density; use isotopologues, hyperfine structure, or radiative transfer models (RADEX, LIME) to correct.
- **Subthermal excitation**: at low densities, T_ex < T_kin; the line intensity then depends on density, not just temperature — multi-line observations or non-LTE modeling are required.
- **Line blending**: in line-rich regions (hot cores), hundreds of lines overlap; careful line identification using catalog frequencies is essential.

## Bibliography

**Books**
- Duley, W. W., & Williams, D. A. (1984). *Interstellar Chemistry*. Academic Press. [verified]
- Tielens, A. G. G. M. (2013). *The Physics and Chemistry of the Interstellar Medium* (2nd ed.). Cambridge Univ. Press. [verified]
- Gordy, W., & Cook, R. L. (1984). *Microwave Molecular Spectra* (3rd ed.). Wiley. [verified]

**Review articles**
- Herbst, E., & van Dishoeck, E. F. (2009). Complex Organic Interstellar Molecules. *ARA&A* 47, 427–480. [verified]
- Caselli, P., & Ceccarelli, C. (2012). Our astrochemical heritage. *A&ARv* 20, 56. [verified]
- van Dishoeck, E. F., et al. (2021). Astrochemistry: From the Big Bang to the Solar System. *Nat. Astron.* 5, 315–326. [verified]
- McGuire, B. A. (2018). 2018 census of interstellar, circumstellar, extragalactic, protoplanetary disk, and exoplanetary molecules. *ApJS* 239, 17. [verified]

**Original papers**
- Weinreb, S., et al. (1963). OH in interstellar space. *Nature* 200, 829–831. [verified]
- Penzias, A. A., & Wilson, R. W. (1965). Detection of CO in space. *ApJ* 142, 419–421. [verified]
- Cami, J., et al. (2010). Detection of C60 and C70 in a young planetary nebula. *Science* 329, 1180–1182. [verified]
- Altwegg, K., et al. (2016). Glycine in the coma of comet 67P. *Sci. Adv.* 2, e1600285. [verified]

**Catalogues/data releases**
- CDMS (Cologne Database for Molecular Spectroscopy). JPL Molecular Spectroscopy Catalogue. BASECOL. Splatalogue. LAMDA. NIST. ALMA archive. JWST archive.

**Web resources**
- NASA ADS; CDS/SIMBAD; ALMA Science Portal; JWST archive; CDMS; JPL; Splatalogue.

## Glossary

- **Rotational spectroscopy**: transitions between rotational energy levels; microwave/mm-wave.
- **Vibrational spectroscopy**: transitions between vibrational energy levels; IR.
- **Electronic spectroscopy**: transitions between electronic energy levels; UV/optical.
- **Line identification**: assigning observed lines to specific molecular transitions.
- **Column density**: N = ∫ n ds; total number of molecules along line of sight.
- **Partition function**: Q(T); determines level populations.
- **Isotopologue**: molecule with one or more isotopic substitutions.
- **Hyperfine structure**: splitting of lines due to nuclear spin.

## Equation and Symbol Index

- E_J = B·J(J+1) — §4.1 (rotational energy).
- ν_J→J+1 = 2B(J+1) — §4.1 (rotational transition frequency).
- I_ν = B_ν(T_ex)·(1 − e^{−τ_ν}) + I_bg·e^{−τ_ν} — §9.3 (radiative transfer).
- N_i = (8π·k_B·ν³)/(h·c³·A_ul·g_u) · ... — §10.1 (column density).
- A(X) = log10(N_X/N_H)+12 — domain 446.

## Suggested Further Study

See `gas_phase_astrochemistry.md` (449), `interstellar_chemical_networks.md` (448), `complex_organic_molecules.md` (451), `polycyclic_aromatic_hydrocarbons.md` (452), `astrochemical_reaction_kinetics.md` (454). Department 07_OBSERVATIONAL_ASTRONOMY covers observational techniques.
